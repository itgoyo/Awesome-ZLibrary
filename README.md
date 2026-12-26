# Awesome Z-Library

> 全网 Z-Library 可用入口、镜像与访问方式汇总（持续更新）。只做地址导航与安全提示，不托管、不代理、不提供任何书籍文件。

[![Awesome](https://img.shields.io/badge/Awesome-Z--Library-6f42c1?style=flat-square)](https://github.com/itgoyo/Awesome-ZLibrary)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)
[![Last Update](https://img.shields.io/badge/updated-2026--12--26-orange?style=flat-square)](#更新日志)
[![Auto Probe](https://img.shields.io/badge/mirror%20status-auto--probed%20daily%2000%3A00%20UTC%2B8-2ea44f?style=flat-square)](#自动探测说明github-actions)
[![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

**最近一次自动探测：2026-12-26 15:43（UTC+8）** — 各表状态列每日 00:00（北京时间）由 GitHub Actions 自动探测刷新，详见 [自动探测说明](#自动探测说明github-actions)；口径与局限见 [核验说明与局限](#六核验说明与局限)。

---

## 免责声明（必读）

- 本项目**只汇总互联网上公开传播的域名与访问方式信息**，不搭建、不托管、不镜像、不代理任何 Z-Library 内容，也不提供任何电子书下载。
- Z-Library 分发的绝大多数书籍和论文**未获得版权方授权**，在多国已被封禁、其域名多次被查封。是否访问、是否下载，由你自行判断并承担全部风险（包括版权与当地法律风险）。
- 域名、镜像随时可能失效，也可能被第三方**改指向钓鱼站**。本表不代表任何官方背书，**任何要求你输入银行卡号、密码、短信验证码、或充值"永久会员"的"Z-Library"都是诈骗**（官方注册只需邮箱）。
- 如果你需要的是正当阅读，优先考虑：公共图书馆 / 高校图书馆数据库 / 国家数字图书馆 / Open Access（如 DOAJ、Open Library、Project Gutenberg）/ 直接购买正版。

---

## 一张图看懂现状（TL;DR）

```
找地址顺序：  Z-Access 官方入口页  →  官方 Telegram / 官方 X  →  官方文件页脚
                    │
                    ├─ 官方 Web 地址：z-lib.sk
                    ├─ 官方页脚域名：z-library.sk / z-lib.gs / z-lib.fm
                    ├─ 核心落地域名：z-lib.by   （一堆镜像/别名都 301 指向它）
                    ├─ 官方列出的用户镜像：libb.la
                    ├─ 官方客户端：Windows / macOS / Linux 桌面端（Android 已停更）
                    └─ 魔法邮箱：blackbox@z-library.so
```

| 你最需要记住的 | 地址 | 说明 |
|---|---|---|
| 官方入口页（Z-Access） | https://go-to-library.sk/ | 官方公布当前有效访问方式的唯一权威页面 |
| 官方 Web 地址 | https://z-lib.sk | Z-Access 页面 "Official links" 栏写明 |
| 当前核心落地域名 | https://z-lib.by/ | 15+ 个"镜像/别名"实测均 301 跳到这里 |
| 官方通知渠道 | https://t.me/zlibrary_official | 域名变更、维护公告首发处 |
| 官方魔法邮箱 | blackbox@z-library.so | 任意邮箱发一封信，3–5 分钟自动回复个人专属访问地址 |

---

## 目录

- [免责声明（必读）](#免责声明必读)
- [一张图看懂现状（TL;DR）](#一张图看懂现状tldr)
- [一、官方渠道](#一官方渠道)
  - [1.1 官方 Web 域名](#11-官方-web-域名)
  - [1.2 官方社区与通知渠道](#12-官方社区与通知渠道)
  - [1.3 官方客户端、扩展与工具](#13-官方客户端扩展与工具)
  - [1.4 官方认可的用户镜像](#14-官方认可的用户镜像)
- [二、镜像与别名（社区汇总，2026-12-26 实测）](#二镜像与别名社区汇总2026-12-26-实测)
  - [2.1 全部 301 到 z-lib.by 的别名族](#21-全部-301-到-z-libby-的别名族)
  - [2.2 独立解析的社区镜像](#22-独立解析的社区镜像)
  - [2.3 无法连通 / 存疑的地址](#23-无法连通--存疑的地址)
- [三、第三方导航与找入口页（非官方）](#三第三方导航与找入口页非官方)
- [四、真假辨别与防骗清单](#四真假辨别与防骗清单)
- [五、常见问题 FAQ](#五常见问题-faq)
- [六、核验说明与局限](#六核验说明与局限)
  - [自动探测说明（GitHub Actions）](#自动探测说明github-actions)
  - [人工首版核验与局限](#人工首版核验与局限)
- [七、来源](#七来源)
- [八、贡献方式](#八贡献方式)
- [更新日志](#更新日志)
- [English Overview](#english-overview)

---

## 一、官方渠道

### 1.1 官方 Web 域名

可信度标注：`[官方页]` = 直接出现在 Z-Access 官方页或官方导出文件页脚；`[官方域+社区]` = 域名属官方命名体系且被多方社区来源列为官方入口。

> 读表提示：下方"最新探测结果"来自 GitHub Actions 机房 IP 的自动探测。若官方域名显示「探测端被拒（连接被重置）」或「无法连通」，多数是该 IP 被 DiamWall 等防火墙直接断开，**不代表站点打不开**；请以你本机浏览器/官方 Z-Access 页为准，详见 [自动探测说明](#自动探测说明github-actions)。

| 地址 | 可信度 | 最新探测结果（自动） | 备注 |
|---|---|---|---|
| https://z-lib.sk | `[官方页]` | 探测端被拒（连接被重置） | Z-Access "Official links → Web" 唯一列出的地址 |
| https://z-library.sk | `[官方页]` | 在线 · HTTP 517（DiamWall 人机验证） | 官方下载文件页脚固定列出的主域名 |
| https://zh.z-library.sk | `[官方域+社区]` | 在线 · HTTP 517（DiamWall 人机验证） | 中文界面入口，知乎汇总文所列 |
| https://zh.z-lib.sk | `[官方域+社区]` | 在线 · HTTP 517（DiamWall 人机验证） | z-lib.sk 的中文入口，社区文章列为"官网" |
| https://1lib.sk | `[官方域+社区]` | 在线 · HTTP 517（DiamWall 人机验证） | 旧品牌 1lib，社区文章列为官网入口 |
| https://zh.1lib.sk | `[官方域+社区]` | 在线 · HTTP 517（DiamWall 人机验证） | 1lib.sk 中文入口 |
| https://z-lib.gd | `[官方域+社区]` | 在线 · HTTP 503（浏览器校验页） | 2025 年以来长期被社区列为主要入口 |
| https://zh.z-lib.gd | `[官方域+社区]` | 在线 · HTTP 503（浏览器校验页） | z-lib.gd 中文入口 |
| https://z-lib.gl | `[官方域+社区]` | 在线 · HTTP 503（浏览器校验页） | 社区列为官网入口之一 |
| https://z-lib.gs | `[官方页]` | 无法连通（域名解析失败） | 官方文件页脚名单；失败可能是本机网络环境所致，以 Z-Access 为准 |
| https://z-lib.fm | `[官方页]` | 无法连通（TLS/证书错误） | 同上 |
| https://go-to-library.sk | `[官方页]` | 在线 · HTTP 517（DiamWall 人机验证） | **Z-Access 官方入口页**，找最新地址第一站 |

> 说明：`517 / 503` 是 DiamWall、Cloudflare 一类反爬网关返回的"人机验证"页面，**不等于站点挂掉**，正常浏览器完成一次点击验证即可进入。本机是用脚本 + 代理出口 IP 探测，被这类网关拦是正常现象。

### 1.2 官方社区与通知渠道

| 渠道 | 地址 | 参考状态 | 说明 |
|---|---|---|---|
| Z-Access 入口页 | https://go-to-library.sk/ | 页面可读 | 官方发布"当前怎么进"的地方，含客户端、扩展、魔法邮箱、镜像说明 |
| Telegram 官方频道 | https://t.me/zlibrary_official | HTTP 200 | 域名变化与维护公告首发渠道 |
| X / Twitter | https://x.com/Z_Lib_official | HTTP 200 | 官方账号，同步公告 |
| Reddit 社区 | https://www.reddit.com/r/zlibrary/ | HTTP 200 | 被 Z-Access 页面列为官方链接之一 |
| LibTalks 论坛 | https://lib-talk.io/ | HTTP 200（正常渲染） | 被 Z-Access 页面列为官方链接之一 |
| 维基百科词条 | https://en.wikipedia.org/wiki/Z-Library | 可读 | 非官方渠道，用于核对域名查封历史与仿冒站前科 |

> 核验原则：**只有出现在 Z-Access 页面、官方 Telegram 频道、官方导出文件页脚（文件末尾那张 "This file was downloaded from Z-Library project" 卡片）的域名，才算官方背书**。搜索引擎广告位、公众号"每日更新"、微信群转发的域名，都不算。

### 1.3 官方客户端、扩展与工具

以下均摘自 2026-12-26 读取的 Z-Access 页面原文（版本号随官方更新变化，下载链接失效时请回 Z-Access 页重新获取）：

| 工具 | 平台 / 版本 | 下载地址（Z-Access 页面原文） | 说明 |
|---|---|---|---|
| 桌面客户端 | Windows 10+，v3.3.3 | https://s3proxy-alp.cdn-zlib.sk/swfs_second_public_files/soft/desktop/Z-Library-latest.exe | 提供安装版（约 181 MB）与便携版 |
| 桌面客户端 | Linux，v3.3.3 | https://s3proxy-alp.cdn-zlib.sk/swfs_second_public_files/soft/desktop/Z-Library_3.3.3_amd64.deb | Debian / Ubuntu 包；另有 Fedora 与通用包 |
| 桌面客户端 | macOS 11+，v2.1.2 | https://s3proxy-alp.cdn-zlib.sk/swfs_second_public_files/soft/desktop/zlibrary-setup-latest.dmg | 约 122 MB |
| 浏览器扩展 | Firefox | https://go-to-library.sk/soft/mozilla-addon-latest.xpi?2 | 一键获取当前可用域名，免去手动找镜像 |
| Telegram 个人机器人 | Telegram | 登录后在 Z-Access 页绑定创建 | 官方现推的移动端方案，可在 TG 内搜索和下载 |
| 魔法邮箱（Magic Email） | 任意邮箱 | 收件人填 `blackbox@z-library.so`，标题正文随意 | 3–5 分钟自动回复个人专属访问地址；可用于注册、找回密码、补发个人域名 |
| 自建镜像 | 自备域名 | https://z-lib.sk/mirrors | 官方鼓励用户按步骤自建镜像 |
| Android 客户端 | — | **已停止支持** | Z-Access 原文：因安卓新规限制，官方无法继续维护，最后版本 1.11.4，不再更新；请改用网页版 / Telegram 机器人 / 邮箱推送 |
| 桌面启动器（Launcher） | 桌面端 | 见 Z-Access 页说明 | 官方 alpha 功能，可自动找可用站点，并支持走 TOR 网络 |

> 注意：官方客户端只应从 Z-Access 页或官方域名内的下载入口获取。**GitHub 上同名"Z-Library 客户端"、网盘里的"破解版 / 绿色版 / 加速版"基本都是二次打包的仿冒或带毒版本。**

### 1.4 官方认可的用户镜像

Z-Access 页面 "Web Mirrors → Check out these user mirrors" 栏目目前只列出一个：

| 地址 | 最新探测（自动） | 说明 |
|---|---|---|
| https://libb.la | 在线 · HTTP 503（浏览器校验页） | 官方 Z-Access 页明确列出的用户自建镜像 |

---

## 二、镜像与别名（社区汇总，2026-12-26 实测）

> 以下为社区（知乎、微信公众号、视频号、论坛）公开传播的地址，**不属于官方页脚名单**。它们的域名由第三方持有，今天 301 到官方，明天可能被改指向钓鱼页——打开后请务必看最终域名是否仍是 `z-lib.by` 等已知域名，且页面底部是否保留 Z-Access 链接。

### 2.1 全部 301 到 z-lib.by 的别名族

实测（`curl -I`，2026-12-26）：以下域名均返回 `301`，`Location: https://z-lib.by/`。也就是说，**它们现在是同一个站点的不同门牌号，能打开一个就等于能打开 z-lib.by**。

| 地址 | 自动探测跳转 | 来源 / 备注 |
|---|---|---|
| https://zlib.ch | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 2026 年社区贴、视频号反复推荐的"国内地址" |
| https://zlib.by | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 知乎等社区列为"推荐镜像" |
| https://zlib.su | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 社区镜像清单 |
| https://zlib.re | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 社区镜像清单 |
| https://z-lib.rest | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 社区镜像清单 |
| https://zh.101sun.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 社区整理的"国内可用镜像"中文入口 |
| https://zh.kgb101.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 同上 |
| https://zh.googlebeevil.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 同上；2026-12 微信文章"阅读原文"跳转入口 |
| https://zh.vvv101.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 同上 |
| https://zh.zzz101.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 同上 |
| https://zh.jiaoyuan.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 同上 |
| https://zh.tmdgoogle.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 同上 |
| https://zh.mex101.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 同上 |
| https://zh.can101.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 同上 |
| https://zh.nyu101.ru | 301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页） | 同上 |

### 2.2 独立解析的社区镜像

实测直接返回校验页 / 验证页，没有跳转到 z-lib.by，属于独立部署或独立门面：

| 地址 | 最新探测（自动） | 来源 / 备注 |
|---|---|---|
| https://z-lib.by | 在线 · HTTP 503（浏览器校验页） | **当前核心落地域名**；zlib.ch 等一众别名均跳至此，社区反馈国内可直连（视地区/运营商） |
| https://zlib.bz | 在线 · HTTP 503（浏览器校验页） | 2026-12 社区文章列为"国内可用镜像 3"；社区联系邮箱域名亦为 z-lib.bz |
| https://z-lib.bz | 在线 · HTTP 503（浏览器校验页） | zlib.bz 的另一种写法，同一批社区来源 |
| https://zlib.li | 在线 · HTTP 503（浏览器校验页） | 2026-12 社区文章列为"国内可用镜像 2" |
| https://z-lib.su | 在线 · HTTP 503（浏览器校验页） | 知乎 2026 汇总文列为"最新镜像 可用"；实测直接返回校验页、未见稳定跳转（个别节点曾落到 z-lib.by） |
| https://z-library.im | 在线 · HTTP 517（DiamWall 人机验证） | 2026-10 视频号分享的中文入口，页面底部带官方 Z-Access 链接；未列入 Z-Access |
| https://zh.z-library.im | 在线 · HTTP 517（DiamWall 人机验证） | 同上，中文子域 |
| https://zh.fuckanthropic.ru | 在线 · HTTP 503（浏览器校验页） | 2026-12 微信文章给出的中文入口，域名带调侃性质、属社区自建，谨慎对待 |
| https://zh.fuckfbi.ru | 在线 · HTTP 503（浏览器校验页） | 同上 |
| https://z-library.website | 在线 · HTTP 503（浏览器校验页） | 部分中文教程称官方曾在社媒回复推荐；**本次未能在官方渠道核实**，谨慎对待 |

### 2.3 无法连通 / 存疑的地址

| 地址 | 最新探测（自动） | 说明 |
|---|---|---|
| https://z-lib.gs | 无法连通（域名解析失败） | 官方页脚名单成员，可能只是本机网络/地区原因；不要据此判定失效，请以 Z-Access 为准 |
| https://z-lib.fm | 无法连通（TLS/证书错误） | 同上 |
| https://zlibrary.tk | 无法连通（域名解析失败） | 个别视频声称的"镜像站 1"，不可用 |
| https://zlibrary.ml | 无法连通（域名解析失败） | 个别视频声称的"镜像站 2"，不可用 |
| https://zlibrary.to | 无法连通（连接被拒绝） | 历史传播过的地址，当前探测不通 |
| https://zlib.pub | 无法连通（超时） | 历史传播过的地址，当前探测不通 |
| https://z-lib.is | 在线 · HTTP 200 | 维基百科记载其为**仿冒钓鱼克隆站**，2024-06 安全媒体 Cybernews 报道其泄露约 1000 万用户数据。即使现在能打开也**绝对不要登录**，列入风险名单 |
| 各类 `zlibrary-xxx.com`、`zlib-入口.cn`、`z-lib-vip.*` | 未列入 | 命名不符合官方体系（固定词干 + 随机短后缀），基本为蹭搜索流量的仿冒站或带推广的导航页 |

---

## 三、第三方导航与找入口页（非官方）

当官方渠道一时打不开、需要"交叉参考最近几天大家在用哪个域名"时，可以看看这些页面。**它们全部是第三方个人/商业站点，不属于 Z-Library 官方**，只提供地址线索，不要在其上输入账号密码，不要下载它们打包的"客户端合集"。

| 地址 | 名称 / 性质 | 最新探测（自动） | 风险提示 |
|---|---|---|---|
| https://zhuanlan.zhihu.com/p/1992242921613853569 | 知乎《2026年ZLibrary最新镜像入口及官网中文网址(持续更新)》，作者 李狗蛋LGD，最后编辑 2026-01-07 | 在线 · HTTP 403（访问受限） | 本 README 的主要来源之一；其"客户端网盘下载"为第三方转存（夸克网盘 / PikPak），并非官方下载渠道；文中"国内导航入口"含带广告的导航站 |
| https://book.clouds.pp.ua/ | "电子书最新地址"，个人维护的地址发布页 | 在线 · HTTP 200 | 页面自述"获取 Z-Library 最新地址、镜像、客户端下载"，可用来对照最近可用域名；非官方 |
| https://zlib.wwwnav.com/ | "ZLibrary入口 - 官方Z-Library镜像网址（2026更新）" | 在线 · HTTP 200 | 标题自称官方实为 SEO 导航页，页面挂 Google 广告并引流至网盘/其他导航站；仅作参考，勿信"官方"字样 |
| https://appxiazai.pages.dev/ | 综合资源导航（影视 / 动漫 / 磁力 / 电子书） | 在线 · HTTP 200 | 知乎文中的"电子书合集"入口，属泛资源导航，与 Z-Library 官方无关 |
| https://tboxn.com/sites/320.html | Tbox 导航的 Z-Library 收录页 | 301 → https://www.tboxn.com/sites/320.html｜在线 · HTTP 200 | 2026 年视频教程引用，仅供参考 |

---

## 四、真假辨别与防骗清单

### 4.1 三步识别官网

1. **看域名结构**：官方域名 = 固定词干（`z-library` / `z-lib` / `zlibrary` / `1lib`）+ 随机两字母后缀（`.sk` / `.gs` / `.fm` / `.gd` / `.gl` / `.by`），或 `zh.` / `go-to-library.` 前缀。凡是 `zlibrary-xxx.com`、`zlib.xxx.site`、带"vip / 加速 / 永久"的，基本是仿冒或带货导航。
2. **逐字符核对**：注意 `0` 与 `O`、`1` 与 `l/I`、`rn` 与 `m`、`-` 与 `.` 的替换（如 `z-llib`、`z1ib`、`z-lib.by` 写成 `z-lib.bv`）。
3. **看页面自证**：正版页面底部有 `Z-Access`、`DMCA`、`我们的任务` 等页脚链接，点击 `Z-Access` 应能跳到 `go-to-library.sk` 或说明页；仿冒站往往有死链、多余弹窗、要求"登录后才能搜索"。

### 4.2 官方绝不会做的事

- 不会要你的**银行卡号、CVV、身份证、短信验证码**；注册只用邮箱。
- 不会卖"永久会员 / 终身 VIP / 一次性激活费"；Z-Library 只有自愿捐赠（Premium），没有强制付费解锁下载。
- 不会让你**关闭杀毒软件**、安装来路不明的"下载器 / 加速器 / 证书"。
- 不会通过 WhatsApp / Telegram 私信、陌生邮件向你索要账号密码或收款。
- 官方客户端不会从网盘、GitHub 第三方仓库、公众号"回复关键词"发放。

### 4.3 已经被点名的仿冒 / 泄露事件

- `z-lib.is`：维基百科记载为仿冒克隆站；2024 年 6 月 Cybernews 报道其泄露约 1000 万条用户数据。
- 2024 年 5 月起，Z-Library 在国内的社交宣传渠道中断，随后出现大量蹭"最新入口""每日更新"的钓鱼站，常见套路是仿页面 + 诱导登录 + 导流到"加速会员"充值。
- Z-Library 从未发行过官方手机 App 客户端以外的付费软件；任何"Z-Library Pro / 加速版"都是假的。

### 4.4 遇到可疑站点怎么办

1. 立刻关掉，不要输入任何账号密码。
2. 若已在可疑站登录过，立刻到官方入口改密码（各站账号是同一套）。
3. 把域名贴到搜索引擎看收录量：刚注册、零收录的大概率是仿冒站。
4. 用国家反诈中心 App 的"风险查询"扫链接。

---

## 五、常见问题 FAQ

**Q1：为什么我打不开这些域名？**
先换 Z-Access 页看官方此刻公布的地址；再试官方客户端或魔法邮箱获取个人专属地址。官方域名在不同地区、不同运营商的可达性差异很大，社区也反馈部分镜像"有的省能开、有的省不能开"。

**Q2：访问需要代理吗？**
官方域名（z-library.sk、z-lib.gd 等）在部分网络环境需要代理；部分社区镜像（z-lib.by 及 zh.*.ru 系列）被反馈国内可直连，但**随时可能变化**。是否使用代理请遵守所在地法律法规。

**Q3：每天能下载几本？**
社区经验（非官方书面承诺，会调整，以站内实际提示为准）：未登录游客约 5 本/天，邮箱登录约 10 本/天，桌面客户端约 20 本/天，配额按北京时间零点重置。

**Q4：必须注册吗？**
不强制。但注册（只需邮箱，或用魔法邮箱一键生成）后下载额度更高，还能拿到个人专属访问域名。

**Q5：还有官方 App 吗？**
- 桌面端（Windows / macOS / Linux）：有，仍在维护，从 Z-Access 页下载。
- Android：Z-Access 已明确写明停止支持（最后版本 1.11.4），改用网页、Telegram 机器人或邮箱推送。
- iOS：官方未提供 iOS 客户端，用 Safari 打开网页版，或走 Telegram 机器人 / 邮箱推送。

**Q6：收到"你的账号异常，请点此验证/续费"的邮件怎么办？**
官方不会发这类邮件。只认 Z-Access 页、官方 Telegram 频道、官方 X 的公告，其余一律当钓鱼处理。

**Q7：这些镜像之间账号互通吗？**
本 README 列出的官方域名与指向同一核心（z-lib.by）的别名共享同一账号体系；第三方自建站、导航站是否接入官方后端无法保证，**不要在非官方页面登录**。

**Q8：我该把哪个地址存到书签？**
只存一个就存 `https://go-to-library.sk/`（Z-Access 官方入口页）。

---

## 六、核验说明与局限

### 自动探测说明（GitHub Actions）

- **工作流**：`.github/workflows/update-status.yml`，每天 **UTC 16:00（北京时间 00:00）** 自动运行，也可在仓库 Actions 页手动点 `Run workflow` 触发。
- **脚本**：`scripts/update_status.py`，只用 Python 3 标准库，无第三方依赖；也可本地运行 `python3 scripts/update_status.py` 预览效果（只改 README，不提交）。
- **改哪里**：只改表头带"自动"二字的状态列（当前为 1.1、1.4、2.1、2.2、2.3 与第三节，共 6 张表、50 个地址条目）以及顶部"最近一次自动探测"时间戳；**可信度、备注、来源、说明等人工列一概不动**。即使 50 个地址状态全部未变，时间戳也会刷新并留下一条每日提交记录（用于证明任务仍在运行）。
- **判定规则**：

  | 探测结果 | 写入状态列的文本 |
  |---|---|
  | `2xx` | `在线 · HTTP 200` |
  | `301/302/303/307/308` | 记录跳转链与落地地址，例如 `301 → https://z-lib.by/｜在线 · HTTP 503（浏览器校验页）` |
  | `517`（DiamWall） / `503`+`Checking your browser` / `403`+人机验证标题 | 视为**在线**（反爬人机验证页），例如 `在线 · HTTP 517（DiamWall 人机验证）` |
  | `403/429` 无验证页标题 | `在线 · HTTP 403（访问受限）` |
  | 连接失败 / 超时 / TLS 错误 / DNS 失败 | `无法连通（超时）`、`无法连通（域名解析失败）`、`无法连通（TLS/证书错误）` 等；若 TCP 连接被对端重置则记为 `探测端被拒（连接被重置）`，Actions 日志方括号里会打印具体异常 |

- **局限（重要）**：探测出口是 GitHub Actions 的机房 IP（美国/欧洲），和你家宽带完全不同。被反爬网关拦是常态，所以"在线（人机验证）"只说明**域名有人应答**，不代表你浏览器一定能打开；"无法连通"也可能只是 runner 到该域名不通，**不等于站点已下线**。
- **实测中的典型误报**（2026-12-26 两次 Actions 运行）：runner 请求官方主域 `z-lib.sk`、`z-library.sk`、`zh.z-lib.sk`、`1lib.sk`、`zh.1lib.sk` 时 TCP 连接被对端直接重置（表中显示 `探测端被拒（连接被重置）`），而在普通浏览器/本机代理网络下这些域名返回的是 517 人机验证页；遇到这类显示请以你本机浏览器和 Z-Access 为准。`z-lib.fm` 是证书已过期（`CERTIFICATE_VERIFY_FAILED: certificate has expired`）、`z-lib.gs` 是域名解析失败（NXDOMAIN），属于探测当时的真实状态。
- **定时不准时**：GitHub Actions 的 cron 在整点高峰期常延迟几分钟到几十分钟，属正常现象；不是"每天 00:00 整"精确触发。
- 工作流需要仓库 `Settings → Actions → General → Workflow permissions` 保持默认的 `Read and write permissions`（本仓库已在 yml 中声明 `permissions: contents: write`）；如果给 `main` 开了分支保护，需允许 `github-actions[bot]` 推送，或改为走 PR 流程。

### 人工首版核验与局限

- **时间**：2026-12-26 15:10–15:30 (UTC+8)。
- **方法**：对每个候选域名执行 `curl -sIL`（跟随跳转）读取 HTTP 状态码、`Location` 与 `<title>`；Z-Access 页面内容通过可渲染的读取工具获取全文。
- **局限 1**：首版在本机代理 IP 下完成，被 DiamWall（517）和 Cloudflare（503）的人机验证页拦截是常态，因此**只能确认"域名在线且有响应"**，无法替代真实浏览器的打开测试；`301` 跳转链可信，因为它不经过人机验证。
- **局限 2**：首版不在中国大陆网络内，"国内可直连"的结论来自社区反馈，**未在境内实测**。
- **局限 3**：标注 `[官方页]` 的条目有官方页面/文件页脚依据；标注社区来源的条目仅代表"2026 年 12 月社区报告可用且域名在线"，不代表官方认可。
- 每一条目的探测结果详见上文各表；如与你的实测不一致，欢迎提 Issue 或在 PR 中更新。

---

## 七、来源

1. Z-Library 官方 Z-Access 入口页：https://go-to-library.sk/ （2026-12-26 读取，包含官方 Web 地址 z-lib.sk、官方客户端版本与下载链接、魔法邮箱、Telegram 机器人、用户镜像 libb.la、Android 客户端停止支持公告）
2. 知乎《2026年ZLibrary最新镜像入口及官网中文网址(持续更新)》：https://zhuanlan.zhihu.com/p/1992242921613853569
3. 维基百科 Z-Library 词条：https://en.wikipedia.org/wiki/Z-Library （域名查封历史、z-lib.is 仿冒与数据泄露、访问方式背景）
4. 微信公众号 / 视频号 2026 年 3 月、10 月、12 月多篇《最新地址》类文章（zlib.ch、z-lib.gd、zh.*.ru 系列、zlib.bz、zlib.li、z-library.im 等域名来源）
5. 社区地址发布页 电子书最新地址：https://book.clouds.pp.ua/
6. 第三方导航页：https://zlib.wwwnav.com/ 、https://appxiazai.pages.dev/

---

## 八、贡献方式

欢迎提交 PR 或 Issue，但请遵守以下规则（详见 [CONTRIBUTING.md](CONTRIBUTING.md)）：

- 只收录**可公开复核**的地址：附上来源（官方页面 / 官方文件页脚 / 社区帖子链接）+ 你的测试时间、所在地区与运营商。
- 禁止收录：网盘转存的"客户端 / 破解版"、代充代购、"加速器 / 会员"推广链接、带返利的导航页。
- 新增条目必须标明类别：`官方页` / `官方域+社区` / `社区镜像` / `第三方导航`。
- 报告失效请直接提 Issue，注明"域名 + 测试时间 + 地区 + 看到的现象（超时 / 跳转到某域名 / 仿冒页）"。

一条可用的自测命令：

```bash
curl -sIL -m 10 https://example.com | grep -iE '^(HTTP/|location:)'
```

---

## 更新日志

| 日期 | 内容 |
|---|---|
| 2026-12-26 | 首版：整理官方 Z-Access 页、知乎汇总文与社区来源；实测 40+ 个候选域名，确认 15 个别名 301 至 z-lib.by、10 个独立在线镜像，列出 4 个第三方导航页与 1 个已确认仿冒站（z-lib.is） |
| 2026-12-26 | 接入自动探测：新增 `scripts/update_status.py` 与 `.github/workflows/update-status.yml`，每天北京时间 00:00 探测 6 张状态表并回写 README 状态列（人工列不动） |

---

## English Overview

A curated, continuously updated index of **currently reachable Z-Library entry points, mirrors and access methods**, aggregated from the official Z-Access page (go-to-library.sk) and public community sources.

- **Official Web (per Z-Access):** `z-lib.sk` — footer-listed official domains: `z-library.sk`, `z-lib.gs`, `z-lib.fm`
- **Core landing domain (2026-12-26):** `z-lib.by` — 16 reported mirrors/aliases 301-redirect here
- **Official community:** Telegram `t.me/zlibrary_official`, X `@Z_Lib_official`, Reddit `r/zlibrary`, LibTalks `lib-talk.io`
- **Magic email:** `blackbox@z-library.so`
- **Official user mirror listed on Z-Access:** `libb.la`
- **Clients:** Windows / macOS / Linux desktop apps (Android app discontinued per Z-Access), Firefox extension, personal Telegram bot

> **Disclaimer:** This repository only indexes publicly circulated URLs. It hosts no books, mirrors no content, and is not affiliated with Z-Library. Much of the material distributed there is copyrighted and unlicensed; mirror domains change frequently and can be hijacked into phishing sites. Never enter banking details or verification codes on any "Z-Library" site. Use at your own risk and follow the laws of your jurisdiction.
