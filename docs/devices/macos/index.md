---
title: macOS 电脑订阅与客户端专题
seoTitle: Mac机场订阅与macOS客户端指南：Apple Silicon适配与网络扩展权限｜clash订阅云
h1: macOS 电脑代理订阅与客户端配置指南
breadcrumbTitle: macOS 电脑
description: macOS 代理订阅与客户端深度实战指南：完整汇总本站 11 款 macOS 收录客户端、区分 Apple Silicon（arm64）与 Intel（x86_64）架构、详解系统代理与网络扩展授权机制、附 .zshrc 终端代理函数、networksetup/scutil 诊断命令与 Apple 全家桶选型建议。
schemaType: TechArticle
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faqItems:
  - q: Apple Silicon（M1/M2/M3/M4）Mac 可以直接安装 Intel（x86_64）版本的代理客户端吗？
    a: 不建议混装。虽然 macOS 的 Rosetta 2 能够转译运行部分 x86_64 应用，但网络代理内核属于高频持续封包转发进程，长期经由转译层运行会带来额外的内存开销、发热与电池续航损耗，且部分涉及底层虚拟网卡驱动或系统扩展的组件可能出现权限异常。下载安装包前务必通过 uname -m 确认架构，M 系列芯片优先选择 arm64、aarch64 或 Universal 通用包。
  - q: 为什么在 macOS 上开启了系统代理，Safari 和 Chrome 可以正常访问，但终端里的 Homebrew、Git 和 curl 却全部超时？
    a: 因为 macOS 图形界面的“系统代理”写入的是系统网络偏好设置（scutil --proxy），主要由 Safari、Chrome 等浏览器及遵循系统代理 API 的桌面应用读取；而终端 Zsh 中的 Homebrew、curl、git、pip、uv 与 npm 默认读取的是 HTTP_PROXY、HTTPS_PROXY 和 ALL_PROXY 环境变量。解决办法是在 .zshrc 中添加一键代理助手函数，或者在客户端启用 TUN 模式与增强模式在三层统一接管流量。
  - q: macOS 客户端提示需要输入管理员密码安装“系统网络扩展”或“特权辅助程序”是否安全？
    a: 仅在软件来源绝对正版且哈希校验通过的前提下才可按需授权。macOS 沙盒机制禁止普通权限应用创建 utun 虚拟网卡或修改系统路由表，因此启用 TUN 模式、SFM 系统扩展或 Surge 增强模式时，系统必然要求输入管理员密码授权。请始终保持 macOS Gatekeeper 保护开启，切勿对来源不明的第三方修改版软件或未验证脚本输入管理员密码。
  - q: Surge Mac 为什么在 Mac App Store 里搜不到？怎么辨别正版入口？
    a: 根据 Surge 官方网站购买常见问题与发布说明，Surge Mac 并非通过 Mac App Store 分发，而是由开发者官网独立提供安装包与授权管理，这与在 App Store 分发的 Surge 5（iOS 版）属于不同渠道。选购与升级前务必直接访问其官方发布说明页核对最新版本与授权条款，避免轻信第三方低价代购或盗版破解包。
  - q: MacBook 合盖休眠再唤醒后，代理客户端显示还在运行却彻底断网怎么办？
    a: 这是 macOS 上启用 TUN 虚拟网卡或长期保持长连接后常见的问题：休眠期间网络接口状态重置，唤醒后旧 utun 路由表或 DNS 缓存未能及时刷新。最快排查顺序是先在客户端内关闭再重新开启 TUN 或切换一次节点；若仍无法恢复解析，在终端执行 dscacheutil -flushcache 配合重启 mDNSResponder 刷新系统 DNS 缓存即可快速恢复。
  - q: 开启 TUN 模式后，Mac 的隔空投送（AirDrop）、通用控制或酒店 Wi-Fi 认证页打不开怎么办？
    a: 根源通常是 Fake-IP 与全局路由拦截了苹果 Bonjour 局域网广播域名（*.local）以及 Captive Portal 连通性探测域名（captive.apple.com）。只需在 Mihomo/Clash 配置文件的 fake-ip-filter 与 sniffer.skip-domain 中加入 *.local、captive.apple.com、+.apple.com 与私有局域网网段直连规则，即可同时保证隔空投送、接力与酒店认证顺畅运行。
  - q: 客户端异常崩溃退出后，Mac 连国内网页和微信也打不开怎么快速恢复？
    a: 这属于 macOS 系统网络代理残留：客户端在意外退出前没来得及还原 Wi-Fi 或以太网接口的代理开关。打开“系统设置 → 网络 → 当前 Wi-Fi → 详细信息 → 代理”手动关闭网页代理与安全网页代理开关，或者直接在终端运行 networksetup -setwebproxystate "Wi-Fi" off 等一键重置命令即可在 5 秒内恢复联网。
  - q: 苹果全家桶用户（MacBook + iPhone + iPad）选购机场套餐时最该看重什么？
    a: 首要硬条件是“必须向所购档位开放标准第三方通用订阅（Clash YAML 或通用节点）”且支持多端同时在线。这样 Mac 端可以自由选用 Clash Verge Rev、FlClash、Surge Mac 或 SFM，iPhone/iPad 端搭配正版 Stash、Shadowrocket 或 Surge 5，通过一套订阅与 iCloud/覆写规则统一管理；如果误买隐形人、灵猫网络、SOGO云、闪跃或全球云等仅限专属客户端的品牌，跨苹果设备的高阶规则与无缝联动将直接受阻。
  - q: 光速云的四档已确认套餐中，Mac 用户应该如何按使用强度挑选？
    a: 根据本站专项资料，光速云支持自研客户端及 Clash、Shadowrocket 第三方订阅，四档已确认在售套餐均记载不限设备：主力 Mac 办公、开发与多设备共用优先评估极速版 ¥25/月（168GB/月，半年 9 折至三年 7 折）；仅轻度查资料与文字办公可评估轻量版 ¥99/年（69GB/月，折合 ¥8.25/月但并非月付，不打折）；需要第二条不按月清零的应急备用线可选致敬斯诺克147永久套餐 ¥147 一次性（247GB 总量而非每月重置，不打折）；团队专线独立部署对应定制版 ¥680/月（500GB/月）。历史综合清单中出现的 34/68/138 元三档属待核实冲突记录，暂不作确认在售推荐。
---

# macOS 电脑代理订阅与客户端配置指南

> **Answer-First 核心结论**：在 macOS（Apple Silicon M 系列与 Intel Mac）上配置代理订阅，最容易被忽略的四道核心门槛是：**1. 严格匹配芯片架构**（Apple Silicon `arm64`/`aarch64` 与 Intel `x86_64` 切忌长期混装转译，通用包标记 `Universal`）；**2. 选对官方正版客户端生态**（本站共收录 11 款支持 macOS 的客户端，免费开源首选 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或原生 [SFM](/clients/sing-box-macos/)，专业调试可选独立官网分发的 [Surge Mac](/clients/surge-mac/)）；**3. 理解系统代理、`utun` 虚拟网卡与系统网络扩展授权边界**，并用 `.zshrc` 代理助手或 TUN 优雅接管 Homebrew 与 Git；**4. 保护苹果原生体验**，在配置中豁免 `*.local`、`captive.apple.com` 与 iCloud 私有网段，避免隔空投送 AirDrop 与酒店认证页异常。

## 一、macOS 本平台已收录客户端全景档案（11 款完整对照）

根据本站 `data/clients.json` 完整核验清单，目前支持 macOS 平台的收录客户端共有 **11 款**，覆盖免费开源 Clash/Mihomo 系、现代化 sing-box 原生与跨平台系、多核心管理系以及苹果生态商业调试软件。下表完整呈现全部 11 款客户端的内核、配置格式、分发特征与官方核验入口（严格区分软件工具本身与机场订阅服务）。

| 序号 | 客户端名称（本站档案） | 关联内核 | 常用配置格式 | 授权与分发特征 | 核心研究方向与核验事实 | 官方来源入口 |
|---:|---|---|---|---|---|---|
| 1 | [Clash Verge Rev](/clients/clash-verge-rev/) | Mihomo / Clash | Clash YAML | 开源免费（GitHub Releases） | macOS 免费桌面规则主力；支持系统代理、服务模式 TUN 与全局规则覆写 | [GitHub 官方仓库](https://github.com/clash-verge-rev/clash-verge-rev) |
| 2 | [FlClash](/clients/flclash/) | Clash（基于 ClashMeta） | Clash YAML | 开源免费（GitHub Releases） | 跨 macOS、Windows、Android、Linux 统一交互；注意原仓库 `chen08209` 已跳转至 `concord-net/FlClash` | [GitHub 官方仓库](https://github.com/concord-net/FlClash) |
| 3 | [Surge Mac](/clients/surge-mac/) | Surge | Surge 专属配置 | 商业付费（**非 Mac App Store 分发**） | 桌面端深度网络调试、HTTP 抓包、网关模式与规则引擎标杆；官网明确并非通过 MAS 分发 | [Surge 官方发布页](https://nssurge.com/support/mac/release-notes/) |
| 4 | [SFM、sing-box for macOS](/clients/sing-box-macos/) | sing-box | sing-box JSON | 开源免费（官方 Apple 文档入口） | 苹果平台原生 Swift 客户端架构，系统集成度高；具体安装方式与 CPU 架构以官方文档为准 | [sing-box Apple 文档](https://sing-box.sagernet.org/clients/apple/) |
| 5 | [Clash Nyanpasu](/clients/clash-nyanpasu/) | Clash | Clash YAML | 开源免费（GitHub Releases） | 注重桌面配置增强、多内核切换与配置迁移，macOS 发行资产按官方版本核对 | [GitHub 官方仓库](https://github.com/LibNyanpasu/clash-nyanpasu) |
| 6 | [Mihomo Party、Clash Party](/clients/clash-party/) | Mihomo / Clash | Clash YAML | 开源免费（GitHub Releases） | 原名 Mihomo Party 现已更名 Clash Party；macOS 安装包须按官方发行版实际资产核对 | [GitHub 官方仓库](https://github.com/mihomo-party-org/clash-party) |
| 7 | [Hiddify、Hiddify App](/clients/hiddify/) | sing-box / Xray | sing-box JSON | 开源免费（GitHub Releases） | 覆盖五大平台的跨端多协议客户端，适合希望在 Mac 与手机共用 sing-box 生态的用户 | [GitHub 官方仓库](https://github.com/hiddify/hiddify-app) |
| 8 | [Karing](/clients/karing/) | sing-box / Clash | Clash YAML / sing-box JSON | 开源免费（GitHub Releases） | 面向多订阅融合与路由规则管理的 sing-box 系跨平台客户端，支持 Clash/sing-box 规则 | [GitHub 官方仓库](https://github.com/KaringX/karing) |
| 9 | [Clash Mi](/clients/clash-mi/) | Mihomo / Clash | Clash YAML | 开源免费（GitHub Releases） | 覆盖五大系统的跨平台 Mihomo 客户端；注意与 Karing 为同组织下的不同独立软件实体 | [GitHub 官方仓库](https://github.com/KaringX/clashmi) |
| 10 | [v2rayN](/clients/v2rayn/) | sing-box / Xray / V2Ray | sing-box JSON / 节点 URI | 开源免费（GitHub Releases） | 多核心节点管理工具，项目说明支持三大桌面平台，适合需要自由切换 Xray/sing-box 的进阶用户 | [GitHub 官方仓库](https://github.com/2dust/v2rayN) |
| 11 | [v2rayA](/clients/v2raya/) | Xray / V2Ray | 以官方文档为准 | 开源免费（GitHub Releases） | Web 浏览器界面管理客户端，侧重 Linux 与网关，项目同时提供 macOS 入口（透明代理能力按文档确认） | [GitHub 官方仓库](https://github.com/v2rayA/v2rayA) |

### macOS 四类典型人群客户端选型决策

1. **绝大多数 MacBook 日常办公、AI 与多设备用户**（免费首选）：选 **[Clash Verge Rev](/clients/clash-verge-rev/)** 或 **[FlClash](/clients/flclash/)**。前者规则覆写与桌面细节打磨成熟，后者适合同时持有 Android 手机、希望跨端操作完全统一的用户。
2. **追求原生 Swift 低资源占用与现代协议生态的开发者**：选 **[SFM（sing-box for macOS）](/clients/sing-box-macos/)** 或 **[Karing](/clients/karing/)**，与 iPhone 端的 SFI / Karing 形成原生配置联动。
3. **重度网络调试、HTTPS 请求重写、iCloud 跨苹果全家桶同步的商业用户**：评估 **[Surge Mac](/clients/surge-mac/)**（务必通过开发者官网核对授权模式与版本迁移政策，切勿在非官方途径购买所谓共享激活码）。
4. **多协议节点测试与自建线路管理玩家**：选 **[v2rayN](/clients/v2rayn/)** 或 **[Clash Party](/clients/clash-party/)**，灵活验证不同底层内核对特定传输协议的兼容表现。

### macOS 四大主力客户端深度对比与无损切换步骤

不少 Mac 用户在 Clash Verge Rev、FlClash、SFM 与 Surge Mac 之间反复摇摆。下表聚焦 macOS 实际体验中最关键的五个维度展开客观对照（不构成性能排名，具体功能与授权条件请以各项目官方最新说明为准）：

| 对比维度 | Clash Verge Rev | FlClash | SFM（sing-box for macOS） | Surge Mac |
|---|---|---|---|---|
| **官方分发与授权** | GitHub 开源免费分发 | GitHub 开源免费分发 | 官方 Apple 文档入口开源免费 | 开发者官网独立商业授权（非 Mac App Store） |
| **原生配置与规则** | Clash YAML，支持完整覆写与脚本扩展 | Clash YAML，统一跨平台配置视图 | 原生 sing-box JSON 配置生态 | Surge 专属配置，内置请求重写与 HTTP 调试 |
| **系统接管与休眠** | 支持系统代理与特权服务 TUN 模式 | 支持系统代理与桌面端虚拟网卡接管 | 契合苹果系统网络扩展与原生框架 | 增强模式、模块脚本与局域网网关模式成熟 |
| **跨设备协同体验** | 与 Windows/Linux 桌面端体验高度一致 | 与 Android/Windows/Linux 保持统一界面 | 与 iOS 端 SFI 共享 sing-box 原生生态 | 可借助 iCloud 与 iOS 端 Surge 5 无缝同步配置 |
| **典型适配人群** | 绝大多数追求零软件成本、稳定规则分流的 Mac 用户 | 同时使用 Mac 与 Android 手机的多端统一用户 | 熟悉 sing-box 配置体系、注重苹果原生轻量架构的开发者 | 有高频抓包调试、复杂重写需求或重度苹果全家桶用户 |

当你决定在 macOS 上彻底更换另一款代理客户端时，仅仅把旧应用拖进废纸篓往往会留下后台辅助程序与残留系统扩展，极易与新客户端抢端口或争抢 `utun` 网卡。规范的无损切换流程包含四步：

1. **先关闭接管再卸载特权服务**：先在旧客户端内关闭“系统代理”“TUN 模式”“开机自启”，并在其设置页手动点击卸载系统服务或特权辅助程序；
2. **清理系统网络扩展与登录项**：打开“系统设置 → 通用 → 登录项与扩展”，检查并移除已停用旧客户端遗留的后台允许项与网络扩展；
3. **核查旧配置目录并备份个人规则**：确认手写规则与订阅链接均已安全保存后，再按需清理用户目录下对应旧应用的残留缓存（位于 `~/Library/Application Support/` 对应子目录），避免错误删除其他软件数据；
4. **验证端口净空后全新安装**：在终端运行 `lsof -nP -iTCP:7897 -sTCP:LISTEN` 与 `networksetup -getwebproxy "Wi-Fi"`，确认无旧进程占口且系统代理处于关闭状态，再安装新客户端并拉取官方订阅。

## 二、Apple Silicon（arm64）与 Intel（x86_64）架构核对与安全校验

macOS 自 2020 年迈入 Apple Silicon（M1/M2/M3/M4 系列）时代后，几乎所有开源客户端的 Releases 页面都会同时放出至少两个甚至三个 DMG/PKG 文件。选错架构包不仅浪费性能，更可能在触发底层网络权限时引发莫名崩溃。

### 1. 为什么不建议在 M 系列 Mac 上用 Rosetta 2 长期运行 Intel 版代理客户端？

很多用户觉得“反正 Rosetta 2 能打开，随便下个 x64 版一样用”。对于偶尔打开一次的文档工具或许问题不大，但代理内核是**开机即驻留、每分钟处理数千个 TCP/UDP 连接与加解密运算**的高频后台进程：

- **额外 CPU 唤醒与续航损耗**：经由转译层执行 TLS/AEAD 加解密与规则匹配，在 MacBook 离电办公时容易造成后台功耗偏高与机身温热；
- **虚拟网卡与特权助手兼容隐患**：部分客户端内置的 `mihomo` / `sing-box` 二进制子进程或特权服务组件对架构严格敏感，混装极易出现主界面能打开但内核启动失败或 TUN 开关无响应的怪象。

### 2. 下载安装前的 4 条终端核验命令（直接复制运行）

打开 macOS“终端（Terminal）”或 iTerm2，逐一核查本机芯片架构、安装包完整性与数字签名状态：

```bash
# 1. 确认本机芯片架构（arm64 = Apple Silicon M系列；x86_64 = Intel 处理器）
uname -m && sysctl -n machdep.cpu.brand_string

# 2. 校验已下载 DMG 安装包的 SHA-256 哈希值（与 GitHub Releases 公布值比对）
shasum -a 256 ~/Downloads/Clash.Verge_*_aarch64.dmg

# 3. 安装到 /Applications 后，检查应用实际包含的二进制架构（确认非误装 x86_64）
file "/Applications/Clash Verge.app/Contents/MacOS/"*

# 4. 查看应用数字签名与 Gatekeeper 公证评估信息（只读核查，不破坏系统安全）
codesign -dv --verbose=4 "/Applications/Clash Verge.app" 2>&1 | head -n 15
spctl -a -vv "/Applications/Clash Verge.app"
```

### 3. DMG 文件命名对照表与 Gatekeeper 安全红线

| Releases 文件名关键词 | 适用 Mac 机型 | 安全与使用建议 |
|---|---|---|
| `aarch64.dmg` / `arm64.dmg` | Apple Silicon（M1 / M2 / M3 / M4 全系） | **M 系列 Mac 唯一首选**，原生性能最高、续航表现最佳 |
| `x64.dmg` / `x86_64.dmg` / `intel.dmg` | 旧款 Intel 处理器 MacBook / iMac / Mac mini | 仅限 Intel Mac 下载，不要装到 M 系列芯片上 |
| `universal.dmg` | Apple Silicon 与 Intel 双架构通用 | 体积略大但绝不会选错架构，适合多台不同代际 Mac 共享安装包 |

> **macOS 安全红线提醒**：请始终保持 macOS 系统完整性保护（SIP）与 Gatekeeper 处于开启状态。如果从 GitHub 官方仓库下载的开源软件因开发者未购买苹果付费公证证书而弹出“无法验证开发者”提示，应先完成 **SHA-256 官方校验确认来源绝对可信**，再通过“系统设置 → 隐私与安全性”按正规流程单独核准该单个应用；**绝对不要在终端里盲目复制运行来路不明的 `curl | bash` 一键脚本，也不要全局关闭 Gatekeeper 防护**。

## 三、macOS 四种流量接管机制深度拆解

相比 Windows，macOS 的网络栈管理更加严谨且分层清晰。理解下面四种接管机制的本质差异，能帮你避免 80% 的权限报错、耗电焦虑与睡眠断网问题。

| 接管机制 | 典型实现方式与代表客户端 | 系统权限要求 | 覆盖应用范围 | 续航与休眠稳定性 | 典型注意事项 |
|---|---|---|---|---|---|
| **系统代理**（System Proxy） | 通过 `networksetup` 写入当前网络接口的 HTTP/HTTPS/SOCKS 代理配置（全系桌面客户端均支持） | **无需管理员密码**，零侵入 | Safari、Chrome、Edge、Firefox（系统代理模式）及部分遵循 macOS 网络框架的应用 | **极佳**：无虚拟网卡常驻，合盖休眠恢复几乎零异常 | 终端 Zsh、Homebrew、Git、Python、Docker 默认不走系统代理，需配合 `.zshrc` 环境变量 |
| **用户态 `utun` TUN 模式** | 通过特权辅助服务创建 `utun` 虚拟接口并接管路由表（Clash Verge Rev、FlClash、Clash Party） | 首次需输入管理员密码授予特权服务 / 授权内核 `chmod` 能力 | 几乎全部 TCP/UDP 应用：包含终端、Homebrew、Git、SSH、桌面 IM 与游戏 | 良好；极少数老旧网络环境下合盖唤醒需重连一次 | 需在 `fake-ip-filter` 中豁免 `*.local` 与 `captive.apple.com`，否则易影响 AirDrop 与酒店登录页 |
| **Apple 系统网络扩展**（System Extension / VPN） | 基于苹果官方 `NEPacketTunnelProvider` 框架（SFM、Karing、部分 App Store 版客户端） | 系统设置中批准系统网络扩展并添加本地 VPN 描述文件 | 全局三层接管，高度契合 macOS 原生网络切换通知机制 | **优秀**：原生感知 Wi-Fi 切换与休眠唤醒，稳定性接近系统原生组件 | 配置与权限受苹果框架严格约束，更新大版本后偶尔需重新核准系统扩展 |
| **Surge Mac 增强模式与网关模式** | 商业软件深度虚拟网卡 + 内置 DHCP 局域网网关（Surge Mac 专属） | 需官方正版授权及管理员辅助程序授权 | 本机全应用 + 可接管同一 Wi-Fi 下 Apple TV、PS5、Switch 等无客户端设备 | 极佳，工程打磨成熟 | 属独立商业付费软件，且开启网关模式时需确保 Mac 常开不休眠以免全屋断网 |

## 四、macOS 开发者终端实战：`.zshrc` 代理助手与 `networksetup`/`scutil` 诊断命令

在 macOS 上写代码、跑 AI 脚本、装 Homebrew 软件包时，很多开发者并不想 24 小时常开 TUN 虚拟网卡，而是希望**浏览器走系统代理，终端按需一键开关代理**。下面四组开箱即用的命令是 Mac 开发者效率倍增的必备工具箱。

### 1. `.zshrc` 终端代理一键开关助手（零入侵、带内网排除）

打开 `~/.zshrc`（运行 `open -e ~/.zshrc` 或 `nano ~/.zshrc`），在文件末尾粘贴以下函数，保存后执行 `source ~/.zshrc` 生效（默认端口 `7897` 适配 Clash Verge Rev，如使用 Surge Mac 常为 `6152`/`6153`，v2rayN 常为 `10808`，只需传入端口号如 `pxon 6152` 即可动态切换）：

```zsh
# macOS Zsh 代理一键助手（支持动态端口、内网直连免代理与状态一键诊断）
pxon() {
  local port="${1:-7897}"
  export http_proxy="http://127.0.0.1:${port}"
  export https_proxy="http://127.0.0.1:${port}"
  export HTTP_PROXY="http://127.0.0.1:${port}"
  export HTTPS_PROXY="http://127.0.0.1:${port}"
  export all_proxy="socks5://127.0.0.1:${port}"
  export ALL_PROXY="socks5://127.0.0.1:${port}"
  export no_proxy="localhost,127.0.0.1,::1,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16,.local,.lan"
  export NO_PROXY="$no_proxy"
  echo "[OK] Zsh 终端代理已启用 -> 127.0.0.1:${port}"
}

pxoff() {
  unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY all_proxy ALL_PROXY no_proxy NO_PROXY
  echo "[OFF] Zsh 终端代理环境变量已清空"
}

pxcheck() {
  echo "=== 1. 当前终端代理环境变量 ==="
  env | grep -iE '^(http|https|all|no)_proxy=' || echo "(未设置终端环境变量)"
  echo "=== 2. macOS 系统网络代理状态 (scutil --proxy) ==="
  scutil --proxy
  echo "=== 3. 当前本地代理端口监听状态 ==="
  lsof -nP -iTCP:7897 -sTCP:LISTEN 2>/dev/null || echo "(7897 端口当前未监听，如用其他端口请手动核对)"
}
```

> **为什么同时写入小写 `http_proxy` 和大写 `HTTP_PROXY`？** 因为 macOS 上不同语言的 CLI 工具习惯并不统一：`curl` 与多数 Python 工具优先读小写，而 Go、部分 Node.js 工具及 Homebrew 衍生组件可能读大写。双写之后可以彻底消除“curl 通但某工具不通”的诡异差异。

### 2. `networksetup` 系统代理精准审计与 5 秒断网救急命令

当客户端意外崩溃导致 Wi-Fi 系统代理开关卡死，或者你想核查本机有线扩展坞与 Wi-Fi 接口到底哪一个挂着残留代理时，直接在终端运行：

```bash
# 1. 列出本机全部网络服务名称（常见为 "Wi-Fi"、"USB 10/100/1000 LAN"、"Thunderbolt Bridge"）
networksetup -listallnetworkservices

# 2. 查看 Wi-Fi 当前的 HTTP / HTTPS / SOCKS 代理配置
networksetup -getwebproxy "Wi-Fi"
networksetup -getsecurewebproxy "Wi-Fi"
networksetup -getsocksfirewallproxy "Wi-Fi"

# 3. 客户端崩溃断网救急：一键关闭 Wi-Fi 全部残留系统代理（如有线网卡则替换为对应服务名）
networksetup -setwebproxystate "Wi-Fi" off
networksetup -setsecurewebproxystate "Wi-Fi" off
networksetup -setsocksfirewallproxystate "Wi-Fi" off
```

### 3. `scutil --dns` 与 DNS 缓存一键刷新（根治假断网与 Fake-IP 残留）

macOS 的 `mDNSResponder` 守护进程缓存策略非常积极。切换网络、合盖唤醒或关闭 TUN 后，如果发现 `ping` IP 能通但浏览器一直提示“找不到服务器 DNS 地址”，立刻运行以下诊断与刷新命令：

```bash
# 查看当前 macOS 全部 DNS 解析器顺序（检查是否残留 198.18.0.2 等 Fake-IP DNS）
scutil --dns | head -n 45

# 一键清空 macOS 系统 DNS 缓存并重载 mDNSResponder（需输入管理员密码）
sudo dscacheutil -flushcache && sudo killall -HUP mDNSResponder
```

### 4. Homebrew、Git、OrbStack 与 Docker Desktop 代理联动细节

- **Homebrew 加速更新**：在终端先运行 `pxon` 再执行 `brew update && brew upgrade`，由于 Homebrew 底层调用 `curl` 与 `git`，会无缝继承终端环境变量；同时建议把 `HOMEBREW_NO_AUTO_UPDATE=1` 按需搭配使用避免每次装小工具都全量刷新。
- **Git 按域名条件代理**：与 Windows 同理，使用 `git config --global http.https://github.com.proxy http://127.0.0.1:7897` 仅让 GitHub 走代理，确保公司内网 GitLab 与国内托管仓库直连零干扰。
- **OrbStack / Docker Desktop / Colima**：苹果芯片上极受欢迎的轻量容器引擎 **OrbStack** 能够智能读取 macOS 系统网络代理状态并在后台平滑透传；如果使用 **Docker Desktop for Mac**，可在 `Settings → Resources → Proxies` 中明确填入 `http://127.0.0.1:7897` 并排除 `localhost,127.0.0.1,.local,192.168.0.0/16`，防止镜像拉取绕过代理。

## 五、macOS 专属 Mihomo / Clash YAML 调优模板（保护 AirDrop 与苹果生态）

macOS 与 Windows 最大的不同在于苹果生态深度依赖局域网 mDNS / Bonjour 广播（隔空投送 AirDrop、接力 Handoff、通用控制、隔空播放 AirPlay、时间机器 Time Machine 备份）以及大量苹果推送与校验域名。直接把一套为 Windows 写的粗暴配置照搬到 Mac 上，很容易把这些引以为傲的生态功能一起弄瘫。

下面这份专为 macOS 调优的 Mihomo / Clash 覆写参考模板，核心解决了**苹果生态无损共存 + 系统大体积更新省流直连 + 酒店认证页免拦截**三大痛点：

```yaml
# macOS（Apple Silicon / Intel）专属 Mihomo / Clash 调优覆写模板
mixed-port: 7897
allow-lan: false
mode: rule
log-level: warning
unified-delay: true
tcp-concurrent: true
find-process-mode: strict

# 流量嗅探：明确跳过苹果核心推送与局域网 mDNS 域名，防止断连或证书校验异常
sniffer:
  enable: true
  force-dns-mapping: true
  parse-pure-ip: true
  sniff:
    HTTP:
      ports: [80, 8080-8880]
      override-destination: true
    TLS:
      ports: [443, 8443]
    QUIC:
      ports: [443, 8443]
  skip-domain:
    - "+.push.apple.com"
    - "+.apple.com"
    - "+.icloud.com"
    - "*.local"
    - "*.lan"

# TUN 模式（使用 Clash Verge Rev / FlClash 开启 TUN 时生效）
tun:
  enable: true
  stack: system
  auto-route: true
  auto-detect-interface: true
  strict-route: true
  dns-hijack:
    - "any:53"
    - "tcp://any:53"
  # 排除局域网、链路本地（AirDrop/Bonjour 依赖 169.254.0.0/16 与私有网段）及 Tailscale 网段
  route-exclude-address:
    - 127.0.0.0/8
    - 10.0.0.0/8
    - 172.16.0.0/12
    - 192.168.0.0/16
    - 169.254.0.0/16
    - 100.64.0.0/10

dns:
  enable: true
  ipv6: false
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  fake-ip-filter:
    # 保护 Bonjour / AirDrop / 局域网 NAS 与时间机器备份
    - "*.lan"
    - "*.local"
    - "*.home.arpa"
    # 保护酒店、机场、高铁、高校 Wi-Fi Captive Portal 弹窗认证
    - "captive.apple.com"
    - "connectivitycheck.gstatic.com"
    # 保护苹果时间同步与系统核心检测
    - "time.apple.com"
    - "time-ios.apple.com"
    - "time.*.com"
    - "ntp.*.com"
    - "+.push.apple.com"
    - "localhost.ptlogin2.qq.com"

# 建议通过 prepend-rules 前置挂载的 macOS 省流与生态保护规则
rules:
  # 1. 本地与局域网强制直连
  - IP-CIDR,127.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,10.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,172.16.0.0/12,DIRECT,no-resolve
  - IP-CIDR,192.168.0.0/16,DIRECT,no-resolve
  - IP-CIDR,169.254.0.0/16,DIRECT,no-resolve
  # 2. macOS 系统大体积更新与 App Store CDN 直连（单次系统更新可达 10GB+，务必直连省流）
  - DOMAIN-SUFFIX,swcdn.apple.com,DIRECT
  - DOMAIN-SUFFIX,updates-http.cdn-apple.com,DIRECT
  - DOMAIN-SUFFIX,updates.cdn-apple.com,DIRECT
  - DOMAIN-SUFFIX,osxapps.itunes.apple.com,DIRECT
  - DOMAIN-SUFFIX,aod.itunes.apple.com,DIRECT
  - DOMAIN-SUFFIX,icloud-content.com,DIRECT
  # 3. 常见国内高速应用直连
  - DOMAIN-SUFFIX,cn,DIRECT
  - GEOIP,CN,DIRECT
```

> **关于 iCloud 私人中继（Private Relay）与代理的共存提示**：如果你订阅了 iCloud+ 并在 macOS 系统设置中开启了“专用代理（Private Relay）”，当它与本地 Clash/sing-box 代理同时生效时，经常导致 Safari 分流规则失效或网页加载缓慢。在开启自定义代理客户端时，建议在“系统设置 → Apple 账户 → iCloud → 专用代理”中按需暂停专用代理，将路由权统一交给本地客户端掌控。

## 六、macOS 高频故障排查手册（6 大真实场景与终端诊断路径）

### 故障 1：MacBook 合盖休眠唤醒后彻底断网或网页无限转圈

**根因**：休眠期间 Wi-Fi 断电释放了默认网关，唤醒后部分用户态 `utun` 虚拟网卡未能及时重建路由表，或者系统 DNS 仍残留睡眠前的异常解析记录。
**排查与恢复步骤**：
1. 先用菜单栏快捷开关关闭再重新打开一次 TUN 模式（通常 3 秒恢复）；
2. 若仍打不开网页，在终端执行 `scutil --dns | head -n 25` 查看 DNS 是否卡死在旧地址，并执行 `sudo dscacheutil -flushcache && sudo killall -HUP mDNSResponder` 刷新缓存；
3. 如果你每天频繁合盖携带移动办公，且仅浏览器需要外网，日常改用**系统代理 + `.zshrc` 终端代理**（仅在确实需要三层接管时临时开 TUN），休眠唤醒稳定性最高。

### 故障 2：连上酒店、机场、咖啡馆或校园 Wi-Fi 后弹不出登录认证页

**根因**：macOS 依靠访问 `captive.apple.com` 判断当前 Wi-Fi 是否需要网页登录认证。若该域名被 Fake-IP 或海外代理节点接管，系统会误判“已经联网”或直接超时，导致登录弹窗完全不出现。
**排查与恢复步骤**：先临时点击关闭代理客户端的系统代理与 TUN，等待系统自动弹出 Wi-Fi 认证页（或浏览器手动打开任意非 HTTPS 的内网网关页完成认证），联网成功后再重新开启代理；长期根治方案是确保上文配置中的 `captive.apple.com` 已加入 `fake-ip-filter`。

### 故障 3：开启 TUN 后隔空投送（AirDrop）、通用控制或接力失效

**根因**：隔空投送与接力在发现附近苹果设备时强依赖蓝牙握手加局域网 `169.254.0.0/16` 链路本地地址及 `*.local` mDNS 广播。如果 TUN 规则开启了过于激进的全流量兜底且未排除链路本地网段，广播包会被误吸入虚拟网卡。
**排查与恢复步骤**：核对配置文件中 `route-exclude-address` 是否包含 `169.254.0.0/16` 与 `192.168.0.0/16`，`fake-ip-filter` 是否包含 `*.local`；同时在“系统设置 → 通用 → 隔空投送与接力”中确认开关处于正常开启状态。

### 故障 4：强退或升级客户端后，所有浏览器均提示代理连接失败

**根因**：系统网络偏好设置中的 HTTP/HTTPS/SOCKS 代理开关残留在开启状态，但本地 `127.0.0.1:7897` 监听进程已经退出。
**排查与恢复步骤**：执行 `networksetup -listallnetworkservices` 确认当前活跃网卡名，再执行第四节中的三条 `networksetup -set...proxystate "<网卡名>" off` 命令，即可瞬间清除残留恢复上网。

### 故障 5：Apple Silicon Mac 双击打开 DMG 后提示“已损坏，无法打开”或内核启动失败

**根因**：一是在 M 系列 Mac 上误下载了 `x64` 安装包或未完整下载导致包体截断；二是未经过苹果公证的开源软件触发了 macOS 隔离属性拦截。
**排查与恢复步骤**：第一时间不要盲目照抄网上的终端解除隔离命令！先核对两点：**第一，下载页是否确为本站核验的官方 GitHub Releases 仓库**；**第二，用 `shasum -a 256` 比对安装包哈希与官方发布页是否一字不差**。确认是架构下错则重下 `aarch64`/`arm64` 包；确认哈希完全吻合官方发布版后再在“系统设置 → 隐私与安全性”中手动点击“仍要打开”。

### 故障 6：同时开启公司 VPN（Cisco AnyConnect / GlobalProtect / Tailscale）导致内外网全断

**根因**：企业 VPN 同样会在 macOS 中创建一个新的 `utun` 接口（可通过 `ifconfig | grep -E '^utun'` 查看数量），并下发高优先级企业默认路由或内网 DNS。当它与本地代理客户端的 TUN 并发运行时，两个 `utun` 接口互相争夺默认出口与 DNS 控制权。
**排查与恢复步骤**：运行 `netstat -rn -f inet | head -n 25` 查看默认路由归属；在必须接入公司全流量 VPN 的时段，**优先关闭本地代理客户端的 TUN 模式**，改用仅作用于个人浏览器的系统代理或特定浏览器配置文件代理，彻底隔离工作内网与个人代理链路。

### 进阶诊断：扩展坞多网卡切换失灵与活动监视器能耗/流量审计

很多 MacBook Pro 与 Mac mini 用户在办公桌面上使用 **USB-C / 雷雳扩展坞有线网口**，出门又切回 **Wi-Fi 或 iPhone 个人热点**，常遇到两个高频细节问题：

1. **插上扩展坞有线网口后，突然全部走直连或代理失效**：macOS 的系统代理开关是**按单个网络服务接口分别记录的**。如果在客户端未自动同步新插上的有线网卡，系统按照“系统设置 → 网络 → 设定服务顺序”优先走以太网时，只在 Wi-Fi 接口生效的系统代理就会完全失灵。用 `networksetup -listallnetworkservices` 查清扩展坞网卡准确名称后，在客户端里关闭再重新开启一次系统代理，或直接启用开启了 `auto-detect-interface: true` 的 TUN 模式即可彻底解决。
2. **用 macOS 活动监视器排查异常发热与后台流量偷跑**：打开系统自带的“活动监视器（Activity Monitor）”，分别检查两个标签页——在“**网络**”标签页按“已接收字节”降序排列，结合客户端“连接”日志快速抓出后台偷偷走代理的 `cloudd`（iCloud 同步）、`nsurlsessiond`（系统软件更新与商店下载）或大型云盘客户端；在“**能耗**”标签页查看“12 小时能耗影响”，如果发现代理客户端核心长期高居前三，优先检查三件事：是否误装了通过 Rosetta 2 转译的 `x86_64` 版本、是否把规则集里的自动测速 `interval` 设得过短（建议不低于 300–600 秒）、以及是否在日志级别开启了高 IO 的 `debug` 调试日志。

| macOS 典型使用画像 | 核心日常联网负载 | 未做直连优化月估消耗 | 豁免系统更新与 iCloud 直连后 | 建议套餐流量池与周期策略 |
|---|---|---:|---:|---|
| **高校科研 / 轻度文档写作** | Safari/Chrome 查资料、翻译、少量 AI 对话 | 55–85 GB/月 | 35–55 GB/月 | 69–100 GB/月即可从容应对（如光速云轻量版 ¥99/年 69GB/月，注意一次付清且不打折） |
| **MacBook 主力办公 + iPhone 协同** | AI 工具、在线会议、GitHub、每天 1–1.5 小时 1080p 视频 | 155–215 GB/月 | 115–155 GB/月 | 优先评估 **150–200 GB/月** 主力月付档（如光速云极速版 ¥25/月 168GB/月），先月付验证再评估半年或年付折扣 |
| **全栈开发 / 容器与 AI 编程重度** | Homebrew、Docker/OrbStack、高频 AI IDE、4K 教程与跨国会议 | 250–380 GB/月 | 170–260 GB/月 | 推荐主力月付 168–300 GB/月 搭配一条不按月清零的一次性备用包（如光速云 147 永久套餐 247GB 总量），确保线上交付零中断 |

## 七、macOS 电脑与苹果全家桶选购机场套餐的策略与品牌切片

macOS 用户往往同时持有 **iPhone、iPad 甚至 Apple TV**，构成高度协同的苹果生态工作流。相比单机 Windows 用户，苹果生态选购机场套餐时有一条不可妥协的铁律：**千万不要只看 Mac 端有没有专属客户端，而必须确认品牌向你所购档位开放标准第三方通用订阅**（Clash YAML 或通用节点 URI）。只有开放了通用订阅，你的 Mac 才能用 Clash Verge Rev / Surge Mac / SFM，同时你的 iPhone/iPad 才能顺滑对接正版 Stash / Shadowrocket / Surge 5，真正实现全生态丝滑联动。

### 1. 商业第一主推与 macOS 生态适配分析：光速云

> **透明商业披露**：本站将 [光速云](/brands/guangsuyun/) 作为商业第一主推品牌（包含合作推广链接），全部在售套餐口径、实测留档及历史冲突记录均严格按原始资料客观呈现。

在 macOS 与苹果全家桶场景下，光速云具备良好的跨端通用基础：品牌资料记载其支持**自研客户端及 Clash、Shadowrocket 第三方订阅**（实际兼容性以所购账户与客户端版本核验为准），四档已确认在售套餐均记载不限设备，且本站保有 **6 张原始测速截图**。Mac 用户可按以下定位精准对号入座：

| 光速云已确认在售档位 | 售价与折扣口径 | 流量与重置口径 | macOS 与苹果全家桶适配定位 |
|---|---|---|---|
| **极速版** | ¥25/月（半年 9 折 / 年付 8 折 / 两年 75 折 / 三年 7 折） | 168GB/月（每月重置，全节点 ×1） | **MacBook 主力办公 + iPhone/iPad 协同首选**：覆盖开发、AI 助手、视频会议与日常高清影音；2.5Gbps 属品牌标称单节点规格而非用户实测速率 |
| **轻量版** | ¥99/年（**不打折**，折合 ¥8.25/月但并非实际月付价） | 69GB/月（全年名义 828GB） | 适合做好 macOS 系统更新与 iCloud 照片直连分流后的轻度文档检索与学术阅读用户 |
| **致敬斯诺克147永久套餐** | ¥147 一次性（**不打折**） | **247GB 总量**（非每月重置） | 极适合作为 MacBook 出差党或远程开发者的第二条应急备用订阅；“永久版”并非无限流量或永久运营保证 |
| **定制版** | ¥680/月（半年 9 折至三年 7 折） | 500GB/月（按需独立部署与专属原生 IP） | 面向工作室与企业团队独立部署需求，需线下联系客服一对一确认 |

> **历史冲突透明备注**：V2.2 综合品牌清单中保留的光速云流光版（¥34/月、268GB/月）、量子版（¥68/月、568GB/月）、无界版（¥138/月、900GB/月）三档，在最新专项资料中并未列出，本站按**待核实冲突记录**保留在数据底座中，不作为已确认在售方案推荐。

### 2. macOS 与苹果全家桶用户的 34 家品牌筛选清单

为了避免买完才发现无法导入 Mac 的 Clash Verge Rev / Surge Mac 或 iPhone 的 Stash / Shadowrocket，请严格参照本站 34 家品牌档案的四类边界：

- **优先核验开放通用订阅与月付灵活试错的品牌**：除第一主推光速云外，已保留原始测速截图且具备常规月付参考的品牌包括 [微风网络](/brands/breezenet/)（¥27/月 200GB）、[星岛梦](/brands/xingdaomeng/)（¥25/月 150GB）、[U1S1](/brands/u1s1/)（¥20/月 120GB）、[唯兔云](/brands/weitu/)（¥19.9/月 150GB）、[一翻云](/brands/yifanyun/)（¥20/月 150GB）、[速界](/brands/speedworld/)（¥25/月 150GB）、[光年梯](/brands/guangnianti/)（¥18/月 110GB）、[可信云](/brands/kexinyun/)（¥25/月 150GB）；另有尚未实测但提供月付参考的 [暮光加速](/brands/twilight/) 与显式限制同时在线台数的 [Roxi](/brands/roxi/)（VIP 3 台 / SVIP 5 台）。购买前均需核验具体支持的 Clash/通用订阅格式。
- **苹果全家桶应重点规避的“专属端锁死”与冲突品牌**：[隐形人](/brands/invisible/)、[灵猫网络](/brands/civetnet/)、[SOGO云](/brands/sogoyun/)、[闪跃](/brands/flashleap/)、[全球云](/brands/globalcloud/) 正文均明确仅限专属客户端、不提供第三方订阅链接；[快狸](/brands/kuaili/) 明确 Clash 与 Shadowrocket **仅限一次性订阅**且当前无对应一次性价表；[无忧链接](/brands/worryfree/) 与 [Firefly](/brands/firefly/) 存在专属端与第三方订阅资料冲突待核实。这类品牌无法配合 Surge Mac、SFM、Stash 等原生苹果高阶生态发挥威力。
- **7 家低价年付仅折算参考品牌**：[大佬云](/brands/dalaoyun/)、[闪电鼠](/brands/shandianshu/)、[云界线](/brands/yunjiexian/)、[榴莲云](/brands/liulianyun/)、[神行加速](/brands/shenxing/)、[环球梯](/brands/huanqiuti/)、[梯子云](/brands/tiziyun/) 均处于**尚未实测**状态且仅提供近似折算月价，严禁据此反推年付实付总额。
- **4 家历史归档品牌排除在现行排序外**：[宇宙云](/brands/yuzoucloud/)、[灵动云](/brands/lingdongcloud/)、[浪网](/brands/wavenet/)、[边缘节点](/brands/edgenova/) 已归类为历史档案，不纳入现行推荐。全站 34 家品牌中，仅 18 家保留了原始测速截图（共 24 张），其余 16 家均为尚未实测状态，务必保持先短周期小额验证的习惯。

### 3. 苹果生态软件与订阅年度预算拆分提醒

如果你同时使用 MacBook + iPhone + iPad，预算规划时务必把“商业软件一次性支出”与“机场周期订阅支出”分开记账：

- **零软件买断方案**：Mac 端用开源免费的 Clash Verge Rev 或 FlClash，搭配已拥有的 iOS 正版客户端（或免费入口客户端按商店实际情况核对），首年仅需承担机场订阅月费/年费；
- **进阶苹果原生体验方案**：Mac 端用 Clash Verge Rev（免费）或官网独立分发的 Surge Mac（商业付费），iPhone/iPad 端在官方 App Store 购入 Stash、Shadowrocket 或 Surge 5，将一次性软件买断费按 3 年设备换机周期摊销，能更清晰地对比长期真实月均成本。可使用 [多设备订阅成本核算工具](/tools/#subscription-cost) 直接测算。

## 八、macOS 电脑代理部署 10 项验收清单

在 Mac 上完成安装与配置后，按顺序完成以下 10 项核查即可安心投入长期高强度办公与开发：

1. **芯片架构绝对匹配**：通过 `uname -m` 与 `file` 确认已安装原生 `arm64`/`aarch64`（M 系列）或 `x86_64`（Intel）版本，绝非 Rosetta 2 长期转译；
2. **官方来源与完整性校验**：确认下载自官方 GitHub Releases 或开发者官网，已完成 SHA-256 哈希核对，Gatekeeper 与 SIP 保持开启；
3. **规则模式与国内直连**：确认运行于 `Rule` 规则模式，国内高频站点、网银与局域网 NAS 直连延迟正常；
4. **苹果生态无损校验**：验证隔空投送 AirDrop、接力 Handoff、iCloud 同步及 `captive.apple.com` 已纳入保护列表；
5. **系统更新省流直连**：确认 `swcdn.apple.com` 与 `updates-http.cdn-apple.com` 命中 `DIRECT`，防止单次 15GB 系统更新吞掉代理流量；
6. **终端开发工具联调**：验证 `.zshrc` 的 `pxon` / `pxoff` / `pxcheck` 函数可用，Homebrew 与 GitHub 仓库拉取流畅；
7. **权限模型清晰可控**：明确日常以系统代理为主还是以 TUN / 系统扩展为主，并知晓如何在“系统设置 → 登录项与扩展”中管理后台扩展；
8. **合盖休眠恢复演练**：合盖休眠 5 分钟后唤醒测试网页与终端连通性，确认无 `utun` 僵死现象；
9. **企业 VPN 共存预案**：若需使用公司 VPN，确认已掌握关闭 TUN 避免双 `utun` 抢路由的切换流程；
10. **断网 5 秒急救备忘**：已收藏 `networksetup` 清除代理残留命令与 `mDNSResponder` 刷新 DNS 缓存命令。

## 九、macOS 电脑代理与客户端常见问题（FAQ）

### Apple Silicon（M1/M2/M3/M4）Mac 可以直接安装 Intel（x86_64）版本的代理客户端吗？

不建议混装。虽然 macOS 的 Rosetta 2 能够转译运行部分 x86_64 应用，但网络代理内核属于高频持续封包转发进程，长期经由转译层运行会带来额外的内存开销、发热与电池续航损耗，且部分涉及底层虚拟网卡驱动或系统扩展的组件可能出现权限异常。下载安装包前务必通过 uname -m 确认架构，M 系列芯片优先选择 arm64、aarch64 或 Universal 通用包。

### 为什么在 macOS 上开启了系统代理，Safari 和 Chrome 可以正常访问，但终端里的 Homebrew、Git 和 curl 却全部超时？

因为 macOS 图形界面的“系统代理”写入的是系统网络偏好设置（scutil --proxy），主要由 Safari、Chrome 等浏览器及遵循系统代理 API 的桌面应用读取；而终端 Zsh 中的 Homebrew、curl、git、pip、uv 与 npm 默认读取的是 HTTP_PROXY、HTTPS_PROXY 和 ALL_PROXY 环境变量。解决办法是在 .zshrc 中添加一键代理助手函数，或者在客户端启用 TUN 模式与增强模式在三层统一接管流量。

### macOS 客户端提示需要输入管理员密码安装“系统网络扩展”或“特权辅助程序”是否安全？

仅在软件来源绝对正版且哈希校验通过的前提下才可按需授权。macOS 沙盒机制禁止普通权限应用创建 utun 虚拟网卡或修改系统路由表，因此启用 TUN 模式、SFM 系统扩展或 Surge 增强模式时，系统必然要求输入管理员密码授权。请始终保持 macOS Gatekeeper 保护开启，切勿对来源不明的第三方修改版软件或未验证脚本输入管理员密码。

### Surge Mac 为什么在 Mac App Store 里搜不到？怎么辨别正版入口？

根据 Surge 官方网站购买常见问题与发布说明，Surge Mac 并非通过 Mac App Store 分发，而是由开发者官网独立提供安装包与授权管理，这与在 App Store 分发的 Surge 5（iOS 版）属于不同渠道。选购与升级前务必直接访问其官方发布说明页核对最新版本与授权条款，避免轻信第三方低价代购或盗版破解包。

### MacBook 合盖休眠再唤醒后，代理客户端显示还在运行却彻底断网怎么办？

这是 macOS 上启用 TUN 虚拟网卡或长期保持长连接后常见的问题：休眠期间网络接口状态重置，唤醒后旧 utun 路由表或 DNS 缓存未能及时刷新。最快排查顺序是先在客户端内关闭再重新开启 TUN 或切换一次节点；若仍无法恢复解析，在终端执行 dscacheutil -flushcache 配合重启 mDNSResponder 刷新系统 DNS 缓存即可快速恢复。

### 开启 TUN 模式后，Mac 的隔空投送（AirDrop）、通用控制或酒店 Wi-Fi 认证页打不开怎么办？

根源通常是 Fake-IP 与全局路由拦截了苹果 Bonjour 局域网广播域名（*.local）以及 Captive Portal 连通性探测域名（captive.apple.com）。只需在 Mihomo/Clash 配置文件的 fake-ip-filter 与 sniffer.skip-domain 中加入 *.local、captive.apple.com、+.apple.com 与私有局域网网段直连规则，即可同时保证隔空投送、接力与酒店认证顺畅运行。

### 客户端异常崩溃退出后，Mac 连国内网页和微信也打不开怎么快速恢复？

这属于 macOS 系统网络代理残留：客户端在意外退出前没来得及还原 Wi-Fi 或以太网接口的代理开关。打开“系统设置 → 网络 → 当前 Wi-Fi → 详细信息 → 代理”手动关闭网页代理与安全网页代理开关，或者直接在终端运行 networksetup -setwebproxystate "Wi-Fi" off 等一键重置命令即可在 5 秒内恢复联网。

### 苹果全家桶用户（MacBook + iPhone + iPad）选购机场套餐时最该看重什么？

首要硬条件是“必须向所购档位开放标准第三方通用订阅（Clash YAML 或通用节点）”且支持多端同时在线。这样 Mac 端可以自由选用 Clash Verge Rev、FlClash、Surge Mac 或 SFM，iPhone/iPad 端搭配正版 Stash、Shadowrocket 或 Surge 5，通过一套订阅与 iCloud/覆写规则统一管理；如果误买隐形人、灵猫网络、SOGO云、闪跃或全球云等仅限专属客户端的品牌，跨苹果设备的高阶规则与无缝联动将直接受阻。

### 光速云的四档已确认套餐中，Mac 用户应该如何按使用强度挑选？

根据本站专项资料，光速云支持自研客户端及 Clash、Shadowrocket 第三方订阅，四档已确认在售套餐均记载不限设备：主力 Mac 办公、开发与多设备共用优先评估极速版 ¥25/月（168GB/月，半年 9 折至三年 7 折）；仅轻度查资料与文字办公可评估轻量版 ¥99/年（69GB/月，折合 ¥8.25/月但并非月付，不打折）；需要第二条不按月清零的应急备用线可选致敬斯诺克147永久套餐 ¥147 一次性（247GB 总量而非每月重置，不打折）；团队专线独立部署对应定制版 ¥680/月（500GB/月）。历史综合清单中出现的 34/68/138 元三档属待核实冲突记录，暂不作确认在售推荐。

---

**延伸阅读**：[多设备流量估算器](/tools/#traffic-estimator) · [多设备兼容性查询](/tools/#compat-query) · [iPhone 与 iPad 订阅专题](/devices/ios/) · [多设备共用完整方法论](/devices/multi-device/) · [系统代理、TUN 与 DNS 原理](/guides/tun-dns/) · [故障排查指南](/guides/troubleshooting/)
