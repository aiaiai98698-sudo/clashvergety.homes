---
title: 28份代理客户端与内核协议关系指南
seoTitle: 机场代理客户端大全（28款）：Clash Verge Rev、FlClash、Shadowrocket与六大平台兼容指南｜clash订阅云
h1: 机场代理客户端、网络内核、传输协议与订阅格式关系全指南（28 份独立档案）
breadcrumbTitle: 客户端知识库
description: 完整收录 28 份主流代理客户端档案，覆盖 Windows、macOS、Android、iOS/iPadOS、Linux 与 OpenWrt 六大平台，深入拆解 GUI 客户端、Mihomo/sing-box/Xray 内核、协议及订阅格式四层边界，附全平台安全验真命令与机场兼容性核查手册。
schemaType: CollectionPage
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faqItems:
  - q: 客户端软件支持 VLESS 或 Hysteria 2，是否就代表能用所有机场套餐？
    a: 不代表。能否正常连接同时取决于三个独立条件：机场目标套餐是否开放第三方通用订阅、订阅输出格式是否与客户端解析器匹配（如 Clash YAML 或 sing-box JSON），以及客户端内置内核版本是否完整支持该协议及传输参数。
  - q: 为什么不建议从第三方网盘或聚合站下载代理客户端安装包？
    a: 代理客户端具备接管本地网络流量的高权限，来源不明的安装包、魔改 APK 或所谓“免费共享苹果账号”存在篡改配置、窃取订阅链接甚至植入恶意代码的安全风险。本站仅列出 2026-12-09 核对的官方项目仓库或官方应用商店入口。
  - q: Clash Verge Rev、FlClash、v2rayN 和 Shadowrocket 应该如何按设备搭配？
    a: Windows/macOS/Linux 桌面端可优先研究基于 Mihomo 内核的 Clash Verge Rev 或跨平台 FlClash，偏好 Xray/sing-box 多核心管理可选 v2rayN；Android 端可按架构核对 FlClash、v2rayNG 或 Hiddify；iPhone/iPad 需通过官方 App Store 获取 Shadowrocket、Stash 或 Surge 5；OpenWrt 软路由则对应 OpenClash、Nikki 或 HomeProxy。
  - q: 系统代理模式和 TUN 虚拟网卡模式有什么区别，什么场景下必须开启 TUN？
    a: 系统代理仅在操作系统层面写入 HTTP/SOCKS5 代理地址，只能接管主动遵循系统代理设置的浏览器与部分应用；对于终端命令行工具、Docker、UWP 应用、部分桌面游戏或忽略系统代理的原生客户端，流量会直接绕过系统代理。TUN 模式则通过创建虚拟网卡在网络层接管全局数据包并按路由规则分流，通常需要管理员或系统服务权限。
  - q: Mihomo、sing-box 和 Xray-core 三大内核应该如何选择？
    a: 如果你购买的机场默认下发 Clash YAML 订阅并依赖规则集与策略组切换，基于 Mihomo 内核的客户端（如 Clash Verge Rev、FlClash、Clash Party、OpenClash、Nikki）开箱体验最顺滑；如果你需要单二进制轻量多协议支持、跨 Apple/Android/Linux 统一原生配置或使用 ImmortalWrt 的 HomeProxy，可重点研究 sing-box 系生态；若偏向手动维护单节点 URI、自建 XTLS/REALITY 或多核心灵活切换，v2rayN 与 v2rayNG 搭配 Xray-core 更具掌控力。
  - q: 为什么 Clash YAML 订阅链接不能直接粘贴到纯 sing-box 内核里运行？
    a: 因为两者属于完全不同的配置文件语法与架构体系。Clash YAML 使用 proxies、proxy-groups 与 rules 键定义规则策略，而 sing-box 原生采用严格强类型的 JSON 结构（inbounds、outbounds、dns、route）。除非客户端 GUI 内置了双向格式转换器（例如 Karing 资料说明同时支持 Clash 与 sing-box 路由规则），或使用可信订阅转换服务，否则直接导入必然报语法解析错误。
  - q: 为什么机场节点列表里出现 AnyTLS 协议后，旧版 Clash 客户端会导入报错或无法测速？
    a: 协议解析能力完全取决于客户端底层内置内核的版本，而非 GUI 外壳名称。以光速云 70 节点测试样本为例，其中同时包含 VLESS 与 AnyTLS 节点；如果用户电脑上仍停留在早已停更的旧版 Clash Premium 内核或过旧版本 Mihomo，内核根本不认识 AnyTLS 字段，就会出现解析报错或整组超时，升级至新版 Mihomo 或对应支持该协议的内核版本即可定位解决。
  - q: NekoBox for Android 和 Mihomo Party 现在还能直接按旧教程下载吗？
    a: 必须先核对项目最新状态。根据 2026-12-09 官方仓库核查记录，Mihomo Party 已更名为 Clash Party 并迁移至 mihomo-party-org/clash-party 继续发布；而 NekoBox for Android 原项目已于 2026-11-21 归档，且原资料明确记录其同名 Google Play 版本存在被第三方控制的警告，切勿在应用商店直接搜索下载同名包，建议迁移至维护活跃的 FlClash、Clash Meta for Android、v2rayNG 或 SFA。
  - q: 购买支持自研专属客户端的机场后，是否还需要额外花钱买 Shadowrocket 或 Surge？
    a: 需先核清品牌政策与个人设备需求。隐形人、闪跃、全球云、灵猫网络与 SOGO云在原始资料中明确注明仅提供专属客户端、不提供第三方订阅链接，这类品牌买了 Shadowrocket 也无法导入；相反，若品牌同时提供 Clash/Shadowrocket 通用订阅（如光速云），且你希望在 iPhone 上用原生规则分流或管理多个机场备份节点，才需要评估是否通过官方 App Store 购买商业客户端。
  - q: 客户端里的 Fake-IP 和 Redir-Host 两种 DNS 增强模式有什么区别，怎么选？
    a: Fake-IP 会对域名查询立刻返回一个保留私网段内的虚拟 IP（如 198.18.0.0/16），大幅减少远程 DNS 解析等待并有效防止本地 DNS 泄漏，适合绝大多数日常浏览与跨国办公场景；但部分依赖真实目标 IP 进行校验的企业内网客户端、游戏加速器或局域网 NAS 服务可能与 Fake-IP 冲突。遇到此类兼容性问题时，可通过覆写规则将相关域名加入 Fake-IP 过滤白名单，或临时切换为 Redir-Host 模式排障。
---

# 机场代理客户端、网络内核、传输协议与订阅格式关系全指南（28 份独立档案）

> **Answer-First 核心结论**：代理客户端（如 [Clash Verge Rev](/clients/clash-verge-rev/)、[v2rayN](/clients/v2rayn/)、[Shadowrocket](/clients/shadowrocket/)）、网络内核（Mihomo、sing-box、Xray-core）、传输协议（Shadowsocks、VLESS、Trojan、Hysteria 2、AnyTLS）与订阅格式（Clash YAML、sing-box JSON、Base64/节点 URI）属于**四个相互独立的技术实体**。客户端软件本身不自带任何机场订阅节点；购买机场套餐也不必然包含商业客户端授权。本页汇总全站 **28 份独立客户端档案**（2026-12-09 统一核对官方仓库与官方商店入口），完整拆解四层架构、三大内核对比、六大平台安全验真命令以及客户端与 34 家机场的兼容性边界。

许多用户在初次配置多端代理时，最常陷入四类认知误区：以为下载了 Clash Verge Rev 或 Shadowrocket 就自带免费节点；以为买了任意一家机场就一定能导出订阅链接放进 OpenWrt 软路由；以为客户端支持 VLESS 就等于能直接跑通所有新式协议参数；或者图省事从第三方网盘、陌生聚合站甚至淘宝低价共享苹果账号安装来历不明的客户端。

代理客户端在操作系统中往往拥有接管全部网络栈（系统代理、TUN 虚拟网卡或路由器防火墙规则）的最高级权限。搞懂客户端生态的底层层级、选对与订阅匹配的开源内核、并严格执行下载验真，是保障多设备稳定连接与账号隐私安全的第一道防线。

## 一、六大平台覆盖矩阵可视化

本资料库收录的 28 款主流客户端并非只覆盖单一桌面系统，而是横跨 **Windows**（10 款）、**macOS**（11 款）、**Android**（8 款）、**iOS / iPadOS**（11 款）、**Linux**（10 款）与 **OpenWrt / ImmortalWrt 软路由**（4 款）六大运行环境（其中部分跨平台软件如 [Hiddify](/clients/hiddify/)、[Karing](/clients/karing/) 与 [Clash Mi](/clients/clash-mi/) 同时覆盖五个主流终端系统）。下方矩阵图直观展示了各平台的生态密度分布：

<ObservatoryCharts chart="client-platform-matrix" />

## 二、交互式 28 款客户端按平台筛选

你可以直接通过下方的交互式目录按目标操作系统、内核系别或关键词筛选客户端，并点击进入对应的独立技术档案页查看官方入口核查记录、配置要点与专属常见问题：

<ClientDirectory />

## 三、客户端、内核、协议与订阅格式四层解耦架构

绝大多数“导入订阅直接报错”、“节点全红超时”或“电脑正常但路由器无法启动”的故障，归根结底都是把以下四个独立技术层混为一谈所致。在排障与选型前，建议先在脑中建立清晰的四层解耦模型：

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ 第 1 层：GUI 客户端交互壳（面向用户）                                     │
│ 职责：拉取远程订阅、展示节点延迟与策略组、切换系统代理/TUN、渲染连接日志      │
│ 示例：Clash Verge Rev / FlClash / v2rayN / Shadowrocket / OpenClash     │
├─────────────────────────────────────────────────────────────────────────┤
│ 第 2 层：网络内核引擎（真正执行转发与路由的核心二进制）                     │
│ 职责：解析配置文件、执行 DNS 劫持/Fake-IP、匹配规则集、完成加密握手与转发    │
│ 示例：Mihomo (Clash.Meta) / sing-box / Xray-core / Surge / Quantumult X │
├─────────────────────────────────────────────────────────────────────────┤
│ 第 3 层：传输协议与安全混淆层（客户端与落地节点的通信语言）                  │
│ 职责：定义数据包封装、TLS 指纹、多路复用与抗干扰握手参数                     │
│ 示例：Shadowsocks / VMess / VLESS(+REALITY) / Trojan / Hysteria 2 / AnyTLS│
├─────────────────────────────────────────────────────────────────────────┤
│ 第 4 层：订阅与配置格式层（下发节点与分流规则的文本载体）                    │
│ 职责：把节点参数、DNS 策略与国内外分流规则序列化为内核可读文本               │
│ 示例：Clash YAML / sing-box JSON / Base64 URI 列表 / Stash / Surge 配置  │
└─────────────────────────────────────────────────────────────────────────┘
```

### 1. 四层之间的依赖边界与常见断链点

- **同内核、多外壳**：同一个 **Mihomo** 内核，在桌面端被 [Clash Verge Rev](/clients/clash-verge-rev/)、[Clash Party](/clients/clash-party/)、[Clash Nyanpasu](/clients/clash-nyanpasu/) 和 [FlClash](/clients/flclash/) 共同封装，在软路由端则被 [OpenClash](/clients/openclash/) 与 [Nikki](/clients/nikki/) 调用。因此决定你能不能连上 `AnyTLS` 或 `VLESS-REALITY` 节点的，往往不是“界面长什么样”，而是设置页里当前运行的 **Mihomo 内核版本号**。
- **同外壳、多内核**：以 [v2rayN](/clients/v2rayn/)、[Hiddify](/clients/hiddify/) 和 [PassWall2](/clients/passwall2/) 为代表的多核心客户端，可以在后台按需调用 **Xray-core** 或 **sing-box**。这也是为什么同一条节点在 v2rayN 里切换核心后可能从“正常”变成“失败”——两个内核对部分实验性传输字段的解析细节并不完全等价。
- **订阅格式不等于节点协议**：同一批 VLESS 节点，机场后台可以通过不同 UA（User-Agent）或参数模板，分别吐出 `Clash YAML`（含策略组与规则）、`sing-box JSON` 或纯节点 `Base64 URI`。如果机场仅提供 Clash YAML，而你将其原样填入只认 JSON 的原生 sing-box 核心，必然发生语法报错。关于订阅格式与转换机制的深度拆解，可延伸阅读 [订阅格式差异与转换原理](/subscriptions/formats/)。

### 2. 最小可对照代码片段：Clash/Mihomo YAML vs sing-box JSON

为了直观理解第 4 层“订阅配置格式”的底层差异，下面给出两个实现**完全相同路由意图**（本地混合监听端口 + 国内外规则分流 + 1 条示例代理出站）的最小合法配置骨架对比。切勿直接填入无节点地址的示例运行，仅作结构对照学习：

```yaml
# 示例 A：Clash / Mihomo YAML 最小骨架（适用于 Clash Verge Rev / FlClash / Clash Mi / OpenClash）
mixed-port: 7897
allow-lan: false
mode: rule
log-level: info

dns:
  enable: true
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query

proxies:
  - name: "HK-Example-VLESS"
    type: vless
    server: example-node.invalid
    port: 443
    uuid: 00000000-0000-0000-0000-000000000000
    tls: true
    network: ws
    servername: example-node.invalid

proxy-groups:
  - name: "PROXY"
    type: select
    proxies:
      - "HK-Example-VLESS"
      - "DIRECT"

rules:
  - GEOIP,CN,DIRECT
  - MATCH,PROXY
```

```json
{
  "_comment": "示例 B：sing-box JSON 最小骨架（适用于 SFA / SFI / SFM / HomeProxy / Karing 原生核心）",
  "log": { "level": "info" },
  "dns": {
    "servers": [
      { "tag": "dns_local", "address": "https://dns.alidns.com/dns-query", "detour": "direct" },
      { "tag": "dns_remote", "address": "https://1.1.1.1/dns-query", "detour": "proxy" }
    ],
    "rules": [
      { "rule_set": "geosite-cn", "server": "dns_local" }
    ]
  },
  "inbounds": [
    { "type": "mixed", "tag": "mixed-in", "listen": "127.0.0.1", "listen_port": 7897 }
  ],
  "outbounds": [
    {
      "type": "vless",
      "tag": "proxy",
      "server": "example-node.invalid",
      "server_port": 443,
      "uuid": "00000000-0000-0000-0000-000000000000",
      "tls": { "enabled": true, "server_name": "example-node.invalid" },
      "transport": { "type": "ws" }
    },
    { "type": "direct", "tag": "direct" }
  ],
  "route": {
    "final": "proxy",
    "rules": [
      { "ip_is_private": true, "outbound": "direct" }
    ]
  }
}
```

对比两段骨架可以一眼看出：**Clash YAML** 原生内置 `proxy-groups` 交互式策略组语义，人类可读性极高且机场生态几乎全部标配；而 **sing-box JSON** 强调强类型结构体、清晰的入站/出站解耦与二进制规则集（SRS），在跨平台官方原生客户端（SFA/SFI/SFM）与现代路由插件（HomeProxy）中具备极高的结构一致性。更深入的 Fake-IP 与 DNS 防泄漏配置逻辑可参考 [TUN 模式与 DNS 防泄漏排查指南](/guides/tun-dns/)。

### 3. 系统代理、TUN 虚拟网卡与透明网关：三种流量接管机制对照

即便四层架构全部配置正确，许多桌面与移动用户依然会在“到底开系统代理还是开 TUN”这一步踩坑。操作系统接管网络流量本质上有三种完全不同的实现层级，它们的权限边界与冲突特征截然不同：

| 流量接管机制 | 工作网络层级 | 实际接管范围 | 权限与系统前置条件 | 常见冲突与排障要点 |
|---|---|---|---|---|
| **系统代理**（HTTP / SOCKS5） | 应用层 | 仅接管主动读取系统代理设置的浏览器及部分桌面软件；终端工具、游戏、Docker 与大量原生客户端默认绕过 | 无需管理员权限，普通用户态即可随时开关 | 客户端异常崩溃或强杀进程后，系统代理开关可能残留为“开启”，导致本地全部网页断网；需手动清零系统代理设置 |
| **TUN 虚拟网卡模式** | 网络层（三层/四层） | 创建虚拟网卡并接管本机几乎全部 TCP 与 UDP 数据包（含命令行、开发工具、IDE、游戏及不遵循系统代理的应用） | Windows 需管理员权限或安装系统服务模式；macOS 需授权提权辅助工具；Android/iOS 依赖系统 VPN API 接口 | 严禁同时开启两款代理客户端的 TUN 或叠加传统商业 VPN；在移动网络与 Wi-Fi 切换时，若发现部分国内网银或企业内网异常，需把对应网段加入路由绕过与 Fake-IP 过滤列表 |
| **软路由透明网关**（TPROXY / REDIRECT） | 网关防火墙层 | 接管局域网内全部终端设备（含电视盒子、游戏主机、智能音箱与无法安装代理软件的受限设备） | 需具备 OpenWrt/ImmortalWrt 或 Linux 网关主机，依赖 `nftables`（firewall4）或 `iptables` 与 `dnsmasq-full` | 切忌同时在软路由和手机/电脑端重复开启代理造成“套娃转发”与回环断网；固件升级前务必先备份规则集、内核文件与防火墙配置 |

对于日常只使用浏览器与常规办公软件的用户，优先以**系统代理模式**起步最稳妥、对系统网络栈侵入最小；只有当你明确遇到 Git 命令行超时、终端包管理器拉取失败、桌面 AI 客户端直连报错或联机游戏需要 UDP 转发时，再启用 **TUN 模式**并提前关闭其他虚拟网卡软件。关于代理分流与传统全局 VPN 的本质差异，可延伸阅读 [VPN 与规则代理架构区别解析](/guides/vpn-vs-proxy/)。

## 四、三大主流开源内核工程对比：Mihomo vs sing-box vs Xray-core

在 28 份客户端档案中，除 Apple 平台独有的商业闭源核心（Surge、Quantumult X）外，绝大多数开源与跨平台客户端都围绕 **Mihomo**、**sing-box** 与 **Xray-core** 三大核心构建。下表从工程落地角度梳理三者的真实边界（所有比较仅陈述架构与生态差异，不代表绝对性能排序）：

| 工程对比维度 | Mihomo（原 Clash.Meta） | sing-box | Xray-core（及 v2fly） |
|---|---|---|---|
| **原生配置格式** | Clash YAML（支持覆写与外部规则提供者） | sing-box JSON（严格 Schema 校验） | Xray JSON（客户端常由节点 URI 实时生成） |
| **机场通用订阅直连度** | **极高**：几乎所有开放第三方订阅的机场均默认提供 Clash YAML | **中高**：部分机场提供原生 sing-box 订阅，其余需经支持双向解析的 GUI 或转换器 | **高**（URI 节点池）：直接导入 Base64 节点列表，但通常不含现成复杂策略组 |
| **规则集与分流生态** | 成熟支持 MRS 二进制规则集、Rule-Providers、GeoSite/GeoIP 与多级策略组 | 强制推进高性能 SRS 二进制规则集，新版逐步淘汰臃肿旧 Geo 数据库 | 传统 GeoIP/GeoSite 路由路由表，偏向精细自定义路由规则 |
| **前沿协议覆盖特征** | 广泛兼容 SS、VMess、VLESS、Trojan、Hysteria 2、TUIC、AnyTLS 等主流机场协议 | 定位通用代理平台，多协议覆盖广，支持自研原生 Apple/Android 客户端体系 | VLESS 与 XTLS-REALITY 协议策源地，对 Xray 原生新特性跟进最快 |
| **TUN 与透明代理机制** | 原生支持系统 TUN、Fake-IP、Redir-Host 与 OpenWrt `nftables`（firewall4） | 原生支持 TUN、TPROXY、REDIRECT 与 Apple Network Extension 深度适配 | 侧重核心转发与 TPROXY，桌面端常配合 sing-box 或外层 GUI 实现 TUN |
| **典型硬件与内存画像** | 规则集开启全量匹配时需关注老旧小内存路由器 RAM 占用 | 二进制体积与内存控制紧凑，适合移动端原生扩展及现代 ARM64/AMD64 路由 | 核心精悍稳定，常用于桌面多核心切换、Linux 网关与成熟 OpenWrt 固件 |
| **本站收录代表客户端** | [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Party](/clients/clash-party/)、[Clash Mi](/clients/clash-mi/)、[CMFA](/clients/clash-meta-for-android/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) | [SFA](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/)、[SFM](/clients/sing-box-macos/)、[sing-box for Desktop](/clients/sing-box-desktop/)、[Karing](/clients/karing/)、[Hiddify](/clients/hiddify/)、[HomeProxy](/clients/homeproxy/) | [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[v2rayA](/clients/v2raya/)、[PassWall2](/clients/passwall2/) |

### 内核选型三句实战口诀

1. **普通机场用户优先选 Mihomo 系**：如果你的机场后台直接提供了“一键导入 Clash”按钮，且你需要现成的“香港自动选择 / 流媒体分流 / AI 专用组”策略面板，Mihomo 系客户端（桌面选 Clash Verge Rev 或 FlClash，路由选 OpenClash 或 Nikki）能够把配置折腾成本降到最低。
2. **重度跨端统一与原生 Apple 开源生态优先研究 sing-box 系**：如果你希望在 Windows、macOS、Linux、Android、iOS 甚至 ImmortalWrt 路由上统一底层引擎，或者需要同时混用 Clash 订阅与自建 sing-box JSON 节点，[Karing](/clients/karing/)、[Hiddify](/clients/hiddify/) 及官方 SFI/SFM/SFA 家族值得重点评估。
3. **偏好手动管理单条节点与 Xray 原生特性优先选 Xray-core 系**：如果你以自建 VLESS-REALITY 节点为主、或习惯把多来源单节点 URI 放在一个列表里手动测试并按需切换 Xray/sing-box 核心，桌面端 [v2rayN](/clients/v2rayn/) + 安卓端 [v2rayNG](/clients/v2rayng/) 依然是久经考验的经典组合。

## 五、六大操作系统平台选型与安全验真操作手册

选定内核方向后，真正决定使用安全与稳定性的关键一步，是**按操作系统严格区分官方分发渠道、CPU 架构与文件完整性校验**。以下逐一拆解六大平台的选型逻辑与可直接复制运行的终端验真命令。

### 1. Windows 平台（10 款独立档案）

Windows 桌面端覆盖 [Clash Verge Rev](/clients/clash-verge-rev/)、[v2rayN](/clients/v2rayn/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/)、[Clash Party](/clients/clash-party/)（原 Mihomo Party，项目已更名迁至 `mihomo-party-org/clash-party`）、[v2rayA](/clients/v2raya/) 与 [sing-box for Desktop](/clients/sing-box-desktop/)。

- **架构与权限要点**：主流 PC 选择 `x64`（AMD64）安装包，高通骁龙笔记本选择 `arm64`；若需在 Windows 上使用 TUN 虚拟网卡模式接管命令行或游戏流量，需以管理员身份安装服务模式（Service Mode），同时避免与其他 VPN 软件或旧版代理客户端同时开启 TUN 导致虚拟网卡路由表冲突。完整图文排障可延伸阅读 [Windows 设备选型与配置专题](/devices/windows/) 与 [Clash 快速上手配置教程](/guides/clash-setup/)。
- **PowerShell 安装包 SHA256 哈希验真命令**（下载官方 GitHub Release 后，与发布页公布的 `SHA256SUMS` 逐字符核对）：

```powershell
# 在 PowerShell 中计算下载安装包的 SHA256 值，并与官方 GitHub Release 校验文件比对
Get-FileHash -Path "$env:USERPROFILE\Downloads\Clash.Verge_x64-setup.exe" -Algorithm SHA256 | Format-List

# 检查当前系统代理是否被残留占用（排查关闭客户端后无法上网的问题）
Get-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings" |
  Select-Object ProxyEnable, ProxyServer, AutoConfigURL
```

### 2. macOS 平台（11 款独立档案）

macOS 端除了与 Windows 共用的 9 款跨平台桌面软件外，还额外包含 Apple 专属生态的 [Surge Mac](/clients/surge-mac/) 与 [SFM（sing-box for macOS）](/clients/sing-box-macos/)。

- **关键分发渠道提醒**：Apple Silicon（M1/M2/M3/M4）机型务必选择 `arm64` / `aarch64` 安装包，Intel Mac 选择 `x64` / `x86_64`。特别注意：**Surge Mac 官方购买说明明确指出 Mac 版并非通过 Mac App Store 分发**，需通过官方网站核验发布说明与独立授权。更多 Mac 端系统代理与网络调试技巧见 [macOS 设备代理指南](/devices/macos/)。
- **macOS 终端 SHA256 校验与代码签名核查命令**：

```bash
# 1. 校验下载的 DMG/PKG 文件 SHA256 摘要，与官方 Release 页核对
shasum -a 256 ~/Downloads/Clash.Verge_aarch64.dmg

# 2. 核查安装后应用程序的代码签名团队与完整性（识别异常篡改包）
codesign -dv --verbose=4 "/Applications/Clash Verge.app"

# 3. 排查 macOS 当前网卡系统代理开关状态（Wi-Fi 示例）
networksetup -getwebproxy "Wi-Fi"
networksetup -getsecurewebproxy "Wi-Fi"
networksetup -getsocksfirewallproxy "Wi-Fi"
```

### 3. Android 平台（8 款独立档案）

Android 端收录 [FlClash](/clients/flclash/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/)、[v2rayNG](/clients/v2rayng/)、[Clash Meta for Android（CMFA）](/clients/clash-meta-for-android/)、[SFA（sing-box for Android）](/clients/sing-box-android/) 以及已归档的 [NekoBox for Android](/clients/nekobox-android/)。

- **三条必须牢记的 Android 安全红线**：
  1. **警惕 NekoBox 同名伪冒风险**：根据 2026-12-09 档案核查，**NekoBox for Android 原项目已于 2026-11-21 正式归档**，且原资料明确记录其同名 Google Play 版本存在被第三方控制的严重安全警告！切勿在应用商店盲搜安装同名应用，旧用户建议尽快备份节点并迁移至 [FlClash](/clients/flclash/)、[CMFA](/clients/clash-meta-for-android/)、[v2rayNG](/clients/v2rayng/) 或 [SFA](/clients/sing-box-android/)。
  2. **核对仓库迁移与官方包名**：[FlClash](/clients/flclash/) 原仓库 `chen08209/FlClash` 已跳转至 `concord-net/FlClash`，切勿从旧教程里的陌生网盘下载历史包；[Clash Meta for Android](/clients/clash-meta-for-android/) 官方包名为 `com.github.metacubex.clash.meta`，安装更新前务必核验签名一致性。
  3. **勿混淆 v2rayNG 与 v2rayN**：`v2rayNG` 专指 Android 客户端（支持 Xray 与 v2fly 核心），而 `v2rayN` 是桌面客户端，两者配置导入与核心机制须分别按各自版本核对。另参考 [Android 设备代理配置专题](/devices/android/)。
- **Android APK 签名证书与本机 CPU 架构核验命令**（通过电脑端 Android SDK / ADB 执行）：

```bash
# 1. 查看已连接安卓手机的真实 CPU ABI（绝大多数现代手机为 arm64-v8a）
adb shell getprop ro.product.cpu.abi

# 2. 使用 apksigner 校验下载 APK 的签名证书 SHA-256 指纹（升级前对比与旧版是否一致）
apksigner verify --print-certs ~/Downloads/app-arm64-v8a-release.apk

# 3. 核查手机上已安装 CMFA 的包名与签名摘要是否匹配官方发行版
adb shell pm path com.github.metacubex.clash.meta
```

### 4. iOS / iPadOS 平台（11 款独立档案）

受 Apple iOS 沙盒与 Network Extension 机制约束，所有合规 iOS 代理客户端均通过官方 App Store 分发。本站收录的 11 款 iOS 档案可分为两大清晰阵营：

- **成熟商业付费客户端**：[Shadowrocket（小火箭）](/clients/shadowrocket/)、[Stash](/clients/stash/)（Clash 风格规则与覆写）、[Quantumult X（圈 X）](/clients/quantumult-x/)（高级重写与脚本）、[Surge 5](/clients/surge-ios/)（专业移动端网络诊断与内购授权）。四款软件均需在官方 App Store 自行付费购买，**软件本身纯粹是本地网络工具，不附送任何机场节点**。
- **开源或免费入口 / 订阅制客户端**：[SFI（sing-box）](/clients/sing-box-ios/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/)、[Streisand](/clients/streisand/)、[Potatso](/clients/potatso/)（商店资料称已兼容 Mihomo 并采用月/年订阅或一次性购买）、[OneClick](/clients/oneclick/)。注意：Apple 官方文档使用 `SFI / SFM / SFT` 命名 sing-box 苹果全家桶，其在 App Store 的上架名称与地区分发状态可能随政策变动，务必从官方 Apple 文档入口二次复核。
- **iOS 最高安全禁令**：**绝对禁止在设备系统设置与 iCloud 主账号位置登录陌生来源或电商平台购买的所谓**“**免费共享 Apple ID**”！一旦共享账号持有者在后台开启“查找我的 iPhone”并触发远程丢失模式，整台设备将被永久锁死勒索。合规获取方式、地区商店切换规范与防骗核查见 [iOS 与 iPadOS 安全配置指南](/devices/ios/)。

### 5. Linux 平台（10 款独立档案）

Linux 端涵盖 8 款主流桌面 GUI（[Clash Verge Rev](/clients/clash-verge-rev/)、[v2rayN](/clients/v2rayn/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/)、[Clash Party](/clients/clash-party/)），外加面向无头服务器与 Web 管理的 [v2rayA](/clients/v2raya/) 以及官方桌面端 [sing-box for Desktop](/clients/sing-box-desktop/)。桌面与服务器代理排障可同步查看 [Linux 设备配置专题](/devices/linux/)。

- **Linux 发行包校验、服务状态与代理环境变量诊断命令**：

```bash
# 1. 校验下载的 AppImage / deb / rpm 安装包 SHA256
sha256sum ~/Downloads/Clash.Verge_amd64.AppImage

# 2. 检查终端是否已注入 HTTP/HTTPS/ALL_PROXY 环境变量（解释为何浏览器能通但 curl 不通）
env | grep -iE 'http_proxy|https_proxy|all_proxy|no_proxy'

# 3. 检查本地代理监听端口与内核进程（以默认 7897 端口为例）
ss -lntp | grep -E '7897|10808|2017'
```

### 6. OpenWrt / ImmortalWrt 软路由平台（4 款独立档案）

软路由代理牵涉内核防火墙、透明转发与全家局域网设备，是配置容错率最低、前置依赖最严格的平台。本站收录的 4 款路由插件各有明确硬性前置门槛，切忌盲目刷入：

| 路由插件档案 | 底层核心 | 固件与系统前置硬门槛（以官方 README 为准） | 适用架构与定位 |
|---|---|---|---|
| [OpenClash](/clients/openclash/) | Mihomo / Clash | 依赖较多（`iptables` 或 `nftables`、dnsmasq-full、ruby 等），须按固件版本补齐依赖 | 功能最全的 OpenWrt Clash 规则与透明代理插件 |
| [PassWall2](/clients/passwall2/) | sing-box / Xray | 面向 OpenWrt LuCI 环境，需搭配对应架构的 Xray 或 sing-box 二进制包 | 偏好 Xray/sing-box 多核心、访问控制与灵活分流的用户 |
| [Nikki](/clients/nikki/) | Mihomo | **项目 README 明确要求：OpenWrt >= 24.10、Linux 内核 >= 5.13 且基于 `firewall4`** | 面向新版 OpenWrt 的原生 nftables 轻量 Mihomo 透明代理 |
| [HomeProxy](/clients/homeproxy/) | sing-box | **定位 ImmortalWrt 固件，官方明确 ARM64 / AMD64，不可描述为适配全部 OpenWrt 设备** | ImmortalWrt 原生轻量 sing-box 路由方案 |

- **安装任何软路由代理插件前的 SSH 前置环境诊断命令块**（先跑完这 6 条命令，再决定装哪款插件）：

```bash
# 1. 查看固件发行版与版本号（核对是否满足 OpenWrt >= 24.10 或 ImmortalWrt 要求）
cat /etc/openwrt_release

# 2. 查看 Linux 内核版本与 CPU 架构（确认是否为 >= 5.13 及 aarch64/x86_64）
uname -r && uname -m

# 3. 核查防火墙框架是否为 firewall4 (nftables)
which fw4 && nft --version

# 4. 核查可用 Overlay 闪存空间与剩余内存（避免空间不足导致安装中断或内核 OOM）
df -h /overlay && free -m

# 5. 检查是否已安装完整版 dnsmasq-full（多数透明代理依赖 ipset/nftset 分流）
opkg list-installed | grep -E 'dnsmasq|firewall|kmod-nft-tproxy|kmod-tun'
```

更详尽的旁路由拓扑规划与全家设备接入教程，请参阅 [软路由与 OpenWrt 家庭网络专题](/devices/router/)。

### 7. 客户端项目更名、停更迁移与配置备份标准流程

开源代理生态迭代极快，仓库迁移、项目改名与历史软件归档时有发生。依据 `2026-12-09` 官方入口核查记录，当前最容易引发迁移事故的三个典型变更及安全处置规范如下：

1. **Mihomo Party 更名为 Clash Party**：原项目已切换为 [Clash Party](/clients/clash-party/) 并通过 `mihomo-party-org/clash-party` 发布。切勿把旧版教程里的安装路径与新版覆写脚本混用；升级前先完整导出原配置目录下的订阅 URL、自定义覆写脚本（Override）以及自建规则集，全新安装新版后再逐项回填验证。
2. **FlClash 仓库跳转核验**：原地址 `chen08209/FlClash` 现已跳转至 `concord-net/FlClash`。老用户更新时务必从跳转后的官方 Releases 页面拉取对应架构安装包，并核对 SHA256 哈希，拒绝任何第三方博客留存的“网盘高速分流包”。
3. **NekoBox for Android 归档替换**：由于原项目已于 `2026-11-21` 归档且 Google Play 存在同名第三方控制风险，强烈建议仍在使用的安卓用户按“**备份原始订阅链接 → 卸载旧客户端 → 从 GitHub 官方仓库安装 FlClash / CMFA / v2rayNG / SFA → 重新拉取订阅并验证延迟**”的四步顺序平滑迁移，切忌从未知渠道直接覆盖安装所谓“魔改续更版”。

### 8. 六大平台高频连接故障逐层定位速查表

当你安装完客户端并导入订阅却无法正常访问目标站点时，不要盲目重装系统或反复更换机场。对照下表，把报错现象直接映射到四层架构中的具体故障点，通常三分钟内即可精准定位根因：

| 常见故障现象或报错日志 | 归属架构层级 | 根因诊断 | 标准化排查与修复动作 |
|---|---|---|---|
| 导入订阅报 `unsupported proxy type: anytls` 或字段解析失败 | **第 2 层**（内核版本） | 客户端内置内核过旧（如停更的旧版 Clash Premium 或陈旧版 Mihomo），无法识别机场新增的 AnyTLS / REALITY 参数 | 在客户端设置页检查并切换至官方最新稳定版 Mihomo 或 sing-box 内核，重新拉取订阅 |
| 所有节点测速全部超时，但本地手机流量直连正常 | **第 3 层**（系统时钟 / 传输握手） | 设备系统时间与标准 UTC 时间偏差超过 90 秒（VMess、TLS 与 REALITY 握手对时钟极其敏感），或本地网络阻断特定端口 | 开启操作系统“自动同步网络时间”；随后切到手机热点做对照测试，排除校园网/公司防火墙拦截 |
| 浏览器访问海外网站正常，但终端 `curl` / `git` / AI 桌面端全部报错 | **第 1 层**（接管机制） | 仅开启了应用层系统代理，命令行工具与原生桌面程序默认不读取系统代理 | 为终端显式注入 `http_proxy` / `https_proxy` 环境变量，或在客户端中启用 TUN 虚拟网卡模式 |
| 退出或关闭代理客户端后，国内网页也全部打不开 | **第 1 层**（系统代理残留） | 进程异常退出未触发清理钩子，导致操作系统仍把流量指向已关闭的 `127.0.0.1:7897` 端口 | Windows 进入“设置 → 网络和 Internet → 代理”关闭手动代理；macOS 用 `networksetup` 关闭残留代理开关 |
| 开启 TUN 后企业内网、校园教务系统或本地 NAS 域名无法解析 | **第 2 层**（DNS / Fake-IP 冲突） | 私有内网域名被错误归入 Fake-IP 虚拟段，或远程 DNS 无法解析局域网内部域名 | 将内网域名后缀与局域网网段加入 `fake-ip-filter` 与 `skip-proxy` 白名单，或临时切至 Redir-Host 验证 |
| 同一份订阅在桌面 Clash Verge Rev 正常，导入原生 SFI / HomeProxy 报错 | **第 4 层**（订阅格式不匹配） | 直接把 Clash YAML 文本填入了只认 sing-box JSON 的原生客户端 | 在机场后台切换获取原生 sing-box 订阅链接，或改用支持双格式规则解析的跨平台客户端（如 Karing） |

## 六、28 份客户端完整静态索引表

下表完整保留全站 28 份代理客户端独立档案的静态索引与 `2026-12-09` 核对的官方仓库 / 官方应用商店入口。点击左侧客户端名称可进入专属详细档案页：

| 客户端档案 | 支持平台范围 | 关联内核资料 | 核心研究方向 | 官方来源入口 |
|---|---|---|---|---|
| [Clash Verge Rev](/clients/clash-verge-rev/) | Windows、macOS、Linux | Mihomo / Clash | Mihomo、Clash YAML、系统代理与TUN | [官方入口](https://github.com/clash-verge-rev/clash-verge-rev) |
| [v2rayN](/clients/v2rayn/) | Windows、macOS、Linux | sing-box / Xray / V2Ray | 多核心、节点管理与配置格式 | [官方入口](https://github.com/2dust/v2rayN) |
| [FlClash](/clients/flclash/) | Windows、Android、macOS、Linux | Clash | 跨平台规则管理与Clash配置 | [官方入口](https://github.com/concord-net/FlClash) |
| [Clash Nyanpasu](/clients/clash-nyanpasu/) | Windows、macOS、Linux | Clash | 桌面配置增强、内核与迁移 | [官方入口](https://github.com/LibNyanpasu/clash-nyanpasu) |
| [Hiddify、Hiddify App](/clients/hiddify/) | Windows、Android、iOS/iPadOS、macOS、Linux | sing-box / Xray | 跨平台多协议及配置导入 | [官方入口](https://github.com/hiddify/hiddify-app) |
| [Karing](/clients/karing/) | Windows、Android、iOS/iPadOS、macOS、Linux | sing-box / Clash | 多订阅、路由规则与sing-box生态 | [官方入口](https://github.com/KaringX/karing) |
| [Clash Mi](/clients/clash-mi/) | Windows、Android、iOS/iPadOS、macOS、Linux | Mihomo / Clash | 跨平台Mihomo与YAML配置 | [官方入口](https://github.com/KaringX/clashmi) |
| [Mihomo Party、Clash Party](/clients/clash-party/) | Windows（原资料）；macOS、Linux安装包需按发行版核对 | Mihomo / Clash | 项目更名、配置迁移及覆写 | [官方入口](https://github.com/mihomo-party-org/clash-party) |
| [v2rayNG](/clients/v2rayng/) | Android | Xray / V2Ray | Android节点管理、Xray与v2fly | [官方入口](https://github.com/2dust/v2rayNG) |
| [Clash Meta for Android、CMFA](/clients/clash-meta-for-android/) | Android | Clash | Android规则配置、VPN权限及订阅 | [官方入口](https://github.com/MetaCubeX/ClashMetaForAndroid) |
| [NekoBox for Android、NekoBox](/clients/nekobox-android/) | Android | 以官方说明为准 | 历史客户端、维护归档及迁移 | [官方入口](https://github.com/MatsuriDayo/NekoBoxForAndroid) |
| [SFA、sing-box for Android](/clients/sing-box-android/) | Android | sing-box | 官方图形客户端与原生配置 | [官方入口](https://sing-box.sagernet.org/clients/) |
| [Shadowrocket、小火箭](/clients/shadowrocket/) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | 以官方说明为准 | Apple设备规则代理、订阅及购买条件 | [官方入口](https://apps.apple.com/us/app/shadowrocket/id932747118) |
| [Stash](/clients/stash/) | iOS/iPadOS（原资料）；Apple TV等以商店为准 | Clash | Clash风格规则、策略组与覆写 | [官方入口](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349) |
| [Quantumult X、圈X、圈 X](/clients/quantumult-x/) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | Quantumult X | 规则、请求重写、脚本与DNS | [官方入口](https://apps.apple.com/us/app/quantumult-x/id1443988620) |
| [Surge 5、Surge iOS](/clients/surge-ios/) | iOS/iPadOS | Surge | 移动端网络诊断、规则与授权 | [官方入口](https://apps.apple.com/us/app/surge-5/id1442620678) |
| [SFI、sing-box（SFI）](/clients/sing-box-ios/) | iOS/iPadOS | sing-box | Apple官方客户端、配置及分发状态 | [官方入口](https://sing-box.sagernet.org/clients/apple/) |
| [Streisand](/clients/streisand/) | iOS/iPadOS | 以官方说明为准 | 多协议节点及Apple端版本条件 | [官方入口](https://apps.apple.com/us/app/streisand/id6450534064) |
| [Potatso](/clients/potatso/) | iOS/iPadOS（原资料） | Mihomo / Clash | 协议兼容、产品变化及软件付费 | [官方入口](https://apps.apple.com/us/app/potatso/id1239860606) |
| [OneClick](/clients/oneclick/) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | 以官方说明为准 | 轻量客户端与软件身份辨别 | [官方入口](https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197) |
| [Surge Mac](/clients/surge-mac/) | macOS | Surge | 桌面网络调试、授权及版本迁移 | [官方入口](https://nssurge.com/support/mac/release-notes/) |
| [SFM、sing-box for macOS](/clients/sing-box-macos/) | macOS | sing-box | Apple原生配置与独立安装包 | [官方入口](https://sing-box.sagernet.org/clients/apple/) |
| [v2rayA](/clients/v2raya/) | Linux、部分路由与网关（原资料）；项目亦列Windows、macOS | Xray / V2Ray | Web管理、Linux主机及透明代理 | [官方入口](https://github.com/v2rayA/v2rayA) |
| [sing-box for Desktop、SFW、SFL（名称按发行版核实）](/clients/sing-box-desktop/) | Linux（原资料）；官方目录另列Windows | sing-box | 官方桌面客户端与核心程序区分 | [官方入口](https://sing-box.sagernet.org/clients/) |
| [OpenClash](/clients/openclash/) | OpenWrt | Mihomo / Clash | 路由器规则代理与依赖核查 | [官方入口](https://github.com/vernesong/OpenClash) |
| [PassWall2、luci-app-passwall2](/clients/passwall2/) | OpenWrt | sing-box / Xray | LuCI、多核心及访问控制 | [官方入口](https://github.com/Openwrt-Passwall/openwrt-passwall2) |
| [Nikki、luci-app-nikki](/clients/nikki/) | OpenWrt | Mihomo | Mihomo透明代理与固件前置条件 | [官方入口](https://github.com/nikkinikki-org/OpenWrt-nikki) |
| [HomeProxy](/clients/homeproxy/) | OpenWrt/ImmortalWrt环境（具体固件需核实） | sing-box | sing-box路由代理、固件与架构 | [官方入口](https://github.com/immortalwrt/homeproxy) |

## 七、客户端与机场品牌的兼容性边界核查指南

理解了 28 款客户端本身的能力后，还必须把它们放回真实购买场景中——**机场套餐对客户端的开放政策，与客户端软件自身的技术能力，是两把完全独立的锁**。结合本站 `data/brands.json` 与 `data/conflicts.json` 收录的 34 家机场档案，市场上常见的订阅兼容边界清晰分为以下四类：

### 1. 34 家机场订阅开放模式的四大真实分类

| 订阅开放模式 | 数据底座代表品牌案例 | 客户端搭配策略与关键边界提醒 |
|---|---|---|
| **模式 A：自研客户端 + 第三方通用订阅双轨模式** | [光速云](/brands/guangsuyun/)（专项资料记载支持自研客户端及 Clash、Shadowrocket 通用订阅；同时需按账户实际档位核对协议版本，例如其 70 节点测试样本同时包含 VLESS 与 AnyTLS，导入第三方客户端须确保内核支持 AnyTLS） | **自由度最高**：新手可直接用自研客户端免配置上手；进阶用户与软路由玩家可直接导入 Clash Verge Rev、FlClash、Shadowrocket 或 OpenClash 进行精细规则分流 |
| **模式 B：仅限特定套餐开放第三方订阅的受限模式** | [快狸](/brands/kuaili/)（资料明确 Clash 与 Shadowrocket 仅限一次性订阅开放，常规月付与年付套餐受限，且当前缺失对应一次性价表） | **高发踩坑区**：切忌看到某品牌支持 Clash 就直接买最便宜的月付或年付档，下单前务必核对“目标档位本身”是否开放订阅 URL |
| **模式 C：专属客户端封闭模式**（明确不提供订阅链接） | [隐形人](/brands/invisible/)、[闪跃](/brands/flashleap/)、[全球云](/brands/globalcloud/)、[灵猫网络](/brands/civetnet/)、[SOGO云](/brands/sogoyun/)（均在原始资料中明确注明仅提供专属客户端、不提供第三方订阅链接） | **零配置但无第三方扩展性**：适合不愿折腾 YAML 的单机轻度用户；但**无法**导入 Clash Verge Rev、Shadowrocket 或常规 OpenClash 策略体系（注：SOGO云虽提及主流软路由但正文注明无订阅，具体实现待核实） |
| **模式 D：跨源冲突或兼容名单待核实模式** | [无忧链接](/brands/worryfree/)（旧汇总提第三方订阅但正文强调专属客户端，已归档冲突）、[Firefly](/brands/firefly/)（正文注明无订阅但其他宣传称不限客户端）、[飞猫云](/brands/flycat/)（主打专属客户端，第三方政策未明）、[暮光加速](/brands/twilight/)（列明五大系统但具体第三方订阅未确认） | **先确认再下单**：凡是跨源资料存在冲突或仅写“支持全平台”而未明写“提供 Clash/sing-box 订阅链接”的品牌，一律先向客服索要确认或先购最低月付验证，切忌直接年付 |

关于自研专属客户端与开源第三方客户端在隐私透明度、路由可控性及多机场聚合能力上的深度对比，可进一步阅读 [专属客户端与第三方订阅差异解析](/subscriptions/custom-vs-third-party/)；关于订阅链接安全保管与多设备更新防封策略，请参阅 [订阅链接安全与多端管理指南](/subscriptions/management/)。

### 2. 购买机场或商业客户端前的六项兼容自检清单

在决定购买任何机场年付套餐或 App Store 商业客户端前，建议逐条打勾确认以下 6 项硬指标：

1. **确认是否需要第三方通用订阅**：如果你使用 Linux、OpenWrt 软路由、或者需要在同一款客户端里同时管理两个以上机场做故障切换（主备冗余），务必只选择明确开放 Clash/sing-box 通用订阅的品牌。
2. **核对具体套餐档位的订阅权限**：确认目标套餐（尤其是入门月付或百元轻量年付）没有被排除在第三方订阅白名单之外。
3. **检查传输协议与客户端内核版本匹配**：核对机场当前主力节点是否已启用 `VLESS-REALITY`、`Hysteria 2` 或 `AnyTLS`（详见 [主流传输协议技术对比](/network/protocols/)），并提前把本地 Mihomo / sing-box / Xray 内核升级至官方最新稳定版。
4. **验证多设备同时在线上限与设备体系**：查看套餐对同时在线设备数的限制（例如 [Roxi](/brands/roxi/) 明确区分 VIP 3 台与 SVIP 5 台；[光速云](/brands/guangsuyun/) 专项资料记载不限设备，但仍应遵守合理个人使用条款，禁止公开共享订阅链接）。多设备协同配置技巧可参考 [多设备家庭与办公协同指南](/devices/multi-device/)。
5. **排查系统代理与 TUN 冲突**：安装新客户端前，先彻底卸载或停用旧版代理软件并清空残留系统代理配置；如果遇到连上节点却打不开网页，直接对照 [代理连接失败与常见故障排查手册](/guides/troubleshooting/) 逐层定位 DNS、系统时间偏差（VMess/TLS 对系统时钟极度敏感）与规则分流问题。
6. **严守官方入口与下载验真纪律**：永远只从本页第 6 节核对的官方 GitHub 仓库或官方 App Store 页面获取客户端，拒绝一切第三方打包器、破解版商业软件与陌生共享苹果账号。

## 八、代理客户端与内核常见问题（FAQ）

### 客户端软件支持 VLESS 或 Hysteria 2，是否就代表能用所有机场套餐？

不代表。能否正常连接同时取决于三个独立条件：机场目标套餐是否开放第三方通用订阅、订阅输出格式是否与客户端解析器匹配（如 Clash YAML 或 sing-box JSON），以及客户端内置内核版本是否完整支持该协议及传输参数。

### 为什么不建议从第三方网盘或聚合站下载代理客户端安装包？

代理客户端具备接管本地网络流量的高权限，来源不明的安装包、魔改 APK 或所谓“免费共享苹果账号”存在篡改配置、窃取订阅链接甚至植入恶意代码的安全风险。本站仅列出 2026-12-09 核对的官方项目仓库或官方应用商店入口。

### Clash Verge Rev、FlClash、v2rayN 和 Shadowrocket 应该如何按设备搭配？

Windows/macOS/Linux 桌面端可优先研究基于 Mihomo 内核的 Clash Verge Rev 或跨平台 FlClash，偏好 Xray/sing-box 多核心管理可选 v2rayN；Android 端可按架构核对 FlClash、v2rayNG 或 Hiddify；iPhone/iPad 需通过官方 App Store 获取 Shadowrocket、Stash 或 Surge 5；OpenWrt 软路由则对应 OpenClash、Nikki 或 HomeProxy。

### 系统代理模式和 TUN 虚拟网卡模式有什么区别，什么场景下必须开启 TUN？

系统代理仅在操作系统层面写入 HTTP/SOCKS5 代理地址，只能接管主动遵循系统代理设置的浏览器与部分应用；对于终端命令行工具、Docker、UWP 应用、部分桌面游戏或忽略系统代理的原生客户端，流量会直接绕过系统代理。TUN 模式则通过创建虚拟网卡在网络层接管全局数据包并按路由规则分流，通常需要管理员或系统服务权限。

### Mihomo、sing-box 和 Xray-core 三大内核应该如何选择？

如果你购买的机场默认下发 Clash YAML 订阅并依赖规则集与策略组切换，基于 Mihomo 内核的客户端（如 Clash Verge Rev、FlClash、Clash Party、OpenClash、Nikki）开箱体验最顺滑；如果你需要单二进制轻量多协议支持、跨 Apple/Android/Linux 统一原生配置或使用 ImmortalWrt 的 HomeProxy，可重点研究 sing-box 系生态；若偏向手动维护单节点 URI、自建 XTLS/REALITY 或多核心灵活切换，v2rayN 与 v2rayNG 搭配 Xray-core 更具掌控力。

### 为什么 Clash YAML 订阅链接不能直接粘贴到纯 sing-box 内核里运行？

因为两者属于完全不同的配置文件语法与架构体系。Clash YAML 使用 proxies、proxy-groups 与 rules 键定义规则策略，而 sing-box 原生采用严格强类型的 JSON 结构（inbounds、outbounds、dns、route）。除非客户端 GUI 内置了双向格式转换器（例如 Karing 资料说明同时支持 Clash 与 sing-box 路由规则），或使用可信订阅转换服务，否则直接导入必然报语法解析错误。

### 为什么机场节点列表里出现 AnyTLS 协议后，旧版 Clash 客户端会导入报错或无法测速？

协议解析能力完全取决于客户端底层内置内核的版本，而非 GUI 外壳名称。以光速云 70 节点测试样本为例，其中同时包含 VLESS 与 AnyTLS 节点；如果用户电脑上仍停留在早已停更的旧版 Clash Premium 内核或过旧版本 Mihomo，内核根本不认识 AnyTLS 字段，就会出现解析报错或整组超时，升级至新版 Mihomo 或对应支持该协议的内核版本即可定位解决。

### NekoBox for Android 和 Mihomo Party 现在还能直接按旧教程下载吗？

必须先核对项目最新状态。根据 2026-12-09 官方仓库核查记录，Mihomo Party 已更名为 Clash Party 并迁移至 mihomo-party-org/clash-party 继续发布；而 NekoBox for Android 原项目已于 2026-11-21 归档，且原资料明确记录其同名 Google Play 版本存在被第三方控制的警告，切勿在应用商店直接搜索下载同名包，建议迁移至维护活跃的 FlClash、Clash Meta for Android、v2rayNG 或 SFA。

### 购买支持自研专属客户端的机场后，是否还需要额外花钱买 Shadowrocket 或 Surge？

需先核清品牌政策与个人设备需求。隐形人、闪跃、全球云、灵猫网络与 SOGO云在原始资料中明确注明仅提供专属客户端、不提供第三方订阅链接，这类品牌买了 Shadowrocket 也无法导入；相反，若品牌同时提供 Clash/Shadowrocket 通用订阅（如光速云），且你希望在 iPhone 上用原生规则分流或管理多个机场备份节点，才需要评估是否通过官方 App Store 购买商业客户端。

### 客户端里的 Fake-IP 和 Redir-Host 两种 DNS 增强模式有什么区别，怎么选？

Fake-IP 会对域名查询立刻返回一个保留私网段内的虚拟 IP（如 198.18.0.0/16），大幅减少远程 DNS 解析等待并有效防止本地 DNS 泄漏，适合绝大多数日常浏览与跨国办公场景；但部分依赖真实目标 IP 进行校验的企业内网客户端、游戏加速器或局域网 NAS 服务可能与 Fake-IP 冲突。遇到此类兼容性问题时，可通过覆写规则将相关域名加入 Fake-IP 过滤白名单，或临时切换为 Redir-Host 模式排障。
