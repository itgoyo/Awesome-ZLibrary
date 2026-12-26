#!/usr/bin/env python3
"""Probe every URL in the auto-maintained status columns of README.md and rewrite those cells.

Design rules
- Only tables whose first header cell is "地址" AND which contain a header cell with "自动"
  in it are touched (the status column). Human columns (可信度 / 备注 / 来源 / 说明) are never modified.
- The top timestamp line "**最近一次自动探测：...**" is refreshed.
- Pure standard library, no third-party dependencies (GitHub Actions runner has Python 3.12).
"""

from __future__ import annotations

import http.client
import re
import socket
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Cache-Control": "no-cache",
}
TIMEOUT = 12
MAX_HOPS = 6
MAX_BYTES = 65536
REDIRECT_CODES = {301, 302, 303, 307, 308}
GATE_HINTS = (
    "checking your browser",
    "just a moment",
    "access denied",
    "diamwall",
    "attention required",
    "verify you are human",
    "ddos-guard",
    "enable javascript and cookies",
)
CST = timezone(timedelta(hours=8))
SEP_RE = re.compile(r"^:?-{3,}:?$")
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)
URL_RE = re.compile(r"https?://[^\s|)\]>）」，。]+")
TIMESTAMP_RE = re.compile(r"^\*\*最近一次自动探测：.*?\*\*")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D401
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def title_of(raw: bytes) -> str:
    text = raw.decode("utf-8", "replace")
    m = TITLE_RE.search(text)
    if not m:
        return ""
    return re.sub(r"\s+", " ", m.group(1)).strip()[:120]


def fail_label(exc: BaseException) -> str:
    reason = getattr(exc, "reason", exc)
    if isinstance(reason, socket.gaierror):
        return "无法连通（域名解析失败）"
    if isinstance(reason, (socket.timeout, TimeoutError)):
        return "无法连通（超时）"
    if isinstance(reason, ssl.SSLError):
        return "无法连通（TLS/证书错误）"
    if isinstance(reason, (ConnectionResetError, ConnectionAbortedError, http.client.RemoteDisconnected)):
        return "探测端被拒（连接被重置）"
    if isinstance(reason, ConnectionRefusedError):
        return "无法连通（连接被拒绝）"
    return "无法连通（连接失败）"


def fail_detail(exc: BaseException) -> str:
    reason = getattr(exc, "reason", exc)
    text = f"{type(reason).__name__}: {reason}"
    return text.replace("\n", " ")[:200]


def classify(code: int, title: str) -> str:
    t = title.lower()
    gate = any(k in t for k in GATE_HINTS)
    if 200 <= code < 300:
        return f"在线 · HTTP {code}"
    if code == 517:
        return "在线 · HTTP 517（DiamWall 人机验证）"
    if code == 503 and gate:
        return "在线 · HTTP 503（浏览器校验页）"
    if code in (403, 429) and gate:
        return f"在线 · HTTP {code}（人机验证）"
    if code in (403, 429):
        return f"在线 · HTTP {code}（访问受限）"
    if code == 503:
        return "在线 · HTTP 503（网关校验或服务暂不可用）"
    if code >= 500:
        return f"异常 · HTTP {code}"
    return f"异常 · HTTP {code}"


def compose(hops: list[str], final_url: str, final_label: str) -> str:
    if not hops:
        return final_label
    chain = "→".join(hops)
    return f"{chain} → {final_url}｜{final_label}"


def probe(url: str) -> tuple[str, str]:
    """Return (status_label, error_detail). error_detail is "" unless the request failed."""
    cur = url
    hops: list[str] = []
    seen = {cur}
    while True:
        req = urllib.request.Request(cur, headers=HEADERS, method="GET")
        try:
            with OPENER.open(req, timeout=TIMEOUT) as resp:
                raw = resp.read(MAX_BYTES)
                return compose(hops, cur, classify(resp.status, title_of(raw))), ""
        except urllib.error.HTTPError as exc:
            code = exc.code
            loc = exc.headers.get("Location") if exc.headers else None
            if code in REDIRECT_CODES and loc:
                nxt = urllib.parse.urljoin(cur, loc.strip())
                hops.append(str(code))
                if nxt in seen or len(hops) > MAX_HOPS:
                    return compose(hops, nxt, "重定向循环或层数过多"), ""
                seen.add(nxt)
                cur = nxt
                continue
            raw = b""
            try:
                raw = exc.read(MAX_BYTES)
            except Exception:
                pass
            return compose(hops, cur, classify(code, title_of(raw))), ""
        except Exception as exc:  # noqa: BLE001 - network errors are open-ended
            return compose(hops, cur, fail_label(exc)), fail_detail(exc)


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_targets(lines: list[str]) -> list[tuple[int, int, str]]:
    """Return (line_index, status_col_index, url) for every auto-status cell."""
    targets: list[tuple[int, int, str]] = []
    i = 0
    n = len(lines)
    while i < n - 1:
        if lines[i].startswith("|") and lines[i + 1].startswith("|"):
            sep_cells = split_row(lines[i + 1])
            if sep_cells and all(SEP_RE.match(c) for c in sep_cells):
                header = split_row(lines[i])
                status_col = next((k for k, h in enumerate(header) if "自动" in h), None)
                if header and header[0] == "地址" and status_col is not None:
                    j = i + 2
                    while j < n and lines[j].startswith("|"):
                        cells = split_row(lines[j])
                        if len(cells) > max(status_col, 0):
                            m = URL_RE.search(cells[0])
                            if m:
                                targets.append((j, status_col, m.group(0)))
                        j += 1
                    i = j
                    continue
        i += 1
    return targets


def main() -> int:
    original = README.read_text(encoding="utf-8")
    lines = original.split("\n")
    targets = parse_targets(lines)
    if not targets:
        print("No auto-status cells found in README.md; nothing to do.")
        return 1

    urls = list(dict.fromkeys(u for _, _, u in targets))
    print(f"Probing {len(urls)} unique URLs ...")
    with ThreadPoolExecutor(max_workers=8) as pool:
        raw_results = list(pool.map(probe, urls))
    results = {u: label for u, (label, _) in zip(urls, raw_results)}
    details = {u: detail for u, (_, detail) in zip(urls, raw_results)}

    for url in urls:
        line = f"  {url}  ->  {results[url]}"
        if details[url]:
            line += f"    [{details[url]}]"
        print(line)

    failed = [u for u in urls if details[u]]
    if failed:
        print(f"\n{len(failed)} URL(s) could not be reached from this runner "
              f"(details in brackets above). This is a network-level result of the probe machine, "
              f"not proof that a domain is offline.")

    for line_idx, col_idx, url in targets:
        cells = split_row(lines[line_idx])
        cells[col_idx] = results[url].replace("|", "/")
        lines[line_idx] = "| " + " | ".join(cells) + " |"

    now = datetime.now(CST)
    stamp = f"**最近一次自动探测：{now:%Y-%m-%d %H:%M}（UTC+8）**"
    for idx, line in enumerate(lines):
        if TIMESTAMP_RE.match(line):
            lines[idx] = TIMESTAMP_RE.sub(stamp, line)
            break

    updated = "\n".join(lines)
    if updated == original:
        print("README.md unchanged.")
    else:
        README.write_text(updated, encoding="utf-8")
        print(f"README.md updated at {now:%Y-%m-%d %H:%M} (UTC+8).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
