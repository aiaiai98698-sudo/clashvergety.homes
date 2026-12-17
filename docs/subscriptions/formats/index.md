---
title: 订阅格式解析：Clash YAML、sing-box JSON与节点URI
seoTitle: 订阅格式详解：Clash YAML、sing-box JSON与Base64节点URI区别｜clash订阅云
h1: 网络订阅格式全解析：Clash YAML、sing-box JSON 与节点 URI 如何正确匹配客户端？
breadcrumbTitle: 订阅格式解析
description: 深度对比 Clash/Mihomo YAML、sing-box 1.11+ JSON、Base64 节点 URI、Surge INI 与 Quantumult X 配置格式的结构差异、字段映射、动态 User-Agent 下发原理与 12 类高频报错排障。
schemaType: TechArticle
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faqItems:
  - q: 为什么同一条机场订阅链接用浏览器打开是一串乱码，而用 Clash Verge Rev 导入却能识别出节点？
    a: 这是机场订阅面板的动态 User-Agent 识别机制在发挥作用。普通浏览器请求订阅链接时，服务端通常默认下发 Base64 编码的纯节点列表，肉眼看起来像一长串随机英文字母；而当 Clash Verge Rev、FlClash 或 Mihomo 发起请求时，服务端识别到对应的客户端请求头，就会动态渲染并返回带有策略组与规则的 Clash YAML 文件。
  - q: Clash YAML 和 sing-box JSON 最大的本质区别是什么？
    a: Clash YAML 面向 Mihomo 与 ClashMeta 内核，采用缩进式 YAML 语法，内置面向人类的策略组与高度成熟的规则集生态；sing-box JSON 面向新一代 sing-box 内核，采用强类型 JSON Schema，将入站、出站、路由动作与 DNS 模块彻底解耦，性能与跨平台统一性极强，但对大版本字段变更（例如 1.11 版本起废弃旧式 geosite 与 inbound sniff）极其敏感。
  - q: 为什么把 Base64 节点订阅直接导入 Clash Verge Rev 会提示格式错误？
    a: 标准 Mihomo / Clash 客户端原生期望接收包含 proxies、proxy-groups 与 rules 字段的完整 YAML 配置文件，部分老旧订阅接口在未识别到 Clash 请求头或未启用内置解析转换时，直接返回 Base64 编码的 vless:// 或 ss:// 节点行，导致 YAML 解析器报错。解决方法是在机场后台复制专门的 Clash 订阅链接、检查客户端 User-Agent 设置，或使用支持多格式原生解析的客户端。
  - q: sing-box 1.11 及以上版本为什么经常报旧模板字段已废弃错误？
    a: sing-box 从 1.11 版本起进行了较大幅度的路由与 DNS 语法重构，逐步移除了旧版内嵌 geosite、geoip 以及写在 inbound 里的 sniff 配置，改用外部二进制 rule_set 规则集与写在 route.rules 中的 sniff、hijack-dns 路由动作。如果机场面板下发的仍是旧版 sing-box JSON 模板，就需要在客户端核对内核版本或等待服务商升级下发模板。
  - q: 为什么明明机场标注支持 VLESS 或 Hysteria 2，导入客户端后却显示未知协议或直接连不上？
    a: 绝大多数情况下是因为本地安装的代理内核版本过旧。例如早期停止维护的经典 Clash 内核既不支持 VLESS Reality，也不支持 Hysteria 2 与 AnyTLS。必须升级至搭载最新 Mihomo 内核的 Clash Verge Rev、FlClash、Clash Mi、OpenClash，或搭载新版 sing-box 内核的 Karing、Hiddify、SFA、HomeProxy。
  - q: 能不能直接把机场给的 Base64 订阅链接贴到网上免费的在线订阅转换站转成 Clash YAML？
    a: 强烈不建议。你的订阅链接包含账户免密鉴权 Token，把它提交给陌生公网在线转换服务器，意味着对方可以直接在服务端日志里抓取完整节点与凭据，存在流量盗刷与隐私泄露风险。若确实需要转换，应优先向机场官方后台获取原生 Clash 链接、使用 Karing/Hiddify 等本地多格式客户端，或在可信本地环境运行开源转换程序。
  - q: 本站收录的 34 家机场品牌中，哪些传输协议出现频率最高？
    a: 依据本站 34 家品牌结构化档案统计，明确标注采用 VLESS 协议的品牌共有 19 家，占比最高；Trojan 明确标注于唯兔云、全球云与灵动云 3 家；Shadowsocks 明确标注于一翻云与全球云，且在光速云 2026-08-19 原始实测截图中同时观测到 Shadowsocks、VLESS 与 AnyTLS 三类协议；Hysteria 2 明确标注于一翻云。其余品牌如榴莲云等在原资料中未明确列出协议，须以购前核对为准。
  - q: 光速云的订阅格式适配哪些主流客户端，有哪些限制需要注意？
    a: 品牌资料记载光速云同时提供自研客户端与 Clash、Shadowrocket 等第三方通用订阅导入，且原始实测截图中观测到 Shadowsocks、VLESS 与 AnyTLS 协议节点，因此使用第三方客户端时强烈建议使用搭载最新 Mihomo 或现代多协议内核的版本。具体各套餐（如极速版 25 元/月、轻量版 99 元/年、147 元 247GB 一次性包或定制版 680 元/月）的订阅细节仍以实际账户后台为准。
  - q: 怎么在购买前判断某个机场套餐是不是真的开放 Clash YAML 订阅？
    a: 购买前应按三步核验：首先核对本站品牌档案与多设备兼容性查询工具，避开原文注明不提供订阅链接的品牌（如隐形人、灵猫网络、闪跃、全球云、SOGO云）；其次核对是否存在按套餐切割订阅权限的限制（如快狸记录 Clash 与 Shadowrocket 仅限一次性套餐）或资料冲突（如无忧链接）；最后优先选购月付或小额试用档，实际登录后台确认能复制出合法的 Clash 订阅链接再考虑长期续费。
---

# 网络订阅格式全解析：Clash YAML、sing-box JSON 与节点 URI 如何正确匹配客户端？

> **Answer-First 核心结论**：在实际使用中，超过 80% 的订阅导入失败并不是“机场跑路”或“宽带故障”，而是源于**订阅格式与客户端内核错配**或**内核版本落后于机场协议升级**。现代代理生态已经高度收敛为三大基础格式阵营：**Clash / Mihomo YAML**（服务 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Stash](/clients/stash/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/)）、**sing-box JSON**（服务 [SFA](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/)、[SFM](/clients/sing-box-macos/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[HomeProxy](/clients/homeproxy/)）以及 **Base64 节点 URI**（服务 [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[Shadowrocket](/clients/shadowrocket/)）。本文提供完整的双生态可复用结构模板、字段逐项映射表、`User-Agent` 动态调度排查命令与 12 类高频报错解码清单，帮助你从根源解决一切订阅解析问题。

---

## 一、六大主流网络订阅格式全景对照表

很多用户以为“订阅链接”只有一种固定文本，其实同一个机场账号背后，面板程序往往需要根据不同客户端的语法规范实时生成五到六种不同形态的配置文件。下表基于 clash订阅云 收录的 **28 款主流客户端档案**，系统梳理六种常见订阅格式的工程定位与边界：

| 订阅格式 | 语法载体与核心区块 | 是否内置分流规则与策略组 | 典型适配客户端（来自本站客户端库） | 核心优势与主要短板 |
|---|---|---|---|---|
| **Clash / Mihomo YAML** | 缩进式 YAML；含 `proxies`、`proxy-groups`、`rule-providers`、`rules`、`dns` | **完整内置**（支持 `select` / `url-test` / `fallback` / `load-balance` 与 MRS 规则集） | [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Party](/clients/clash-party/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Clash Mi](/clients/clash-mi/)、[CMFA](/clients/clash-meta-for-android/)、[Stash](/clients/stash/)、[Potatso](/clients/potatso/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) | 生态最成熟、本地覆写（Merge）最方便；短板是严格依赖缩进且旧版停止维护的 Clash 内核无法识别 VLESS/HY2/AnyTLS |
| **sing-box JSON** | 强类型 JSON Schema；含 `log`、`dns`、`inbounds`、`outbounds`、`route` | **完整内置**（支持 SRS 二进制规则集与动作式路由 `route.rules`） | [sing-box for Android](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/)、[SFM](/clients/sing-box-macos/)、[sing-box Desktop](/clients/sing-box-desktop/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[HomeProxy](/clients/homeproxy/)、[PassWall2](/clients/passwall2/) | 单核心跨全平台、内存控制优异、协议更新极快；短板是 1.11+/1.12+ 存在破坏性语法迁移，手工编写 JSON 容错率低 |
| **Base64 / 节点 URI 列表** | 多行 `vless://`、`trojan://`、`ss://`、`hysteria2://` 经 Base64 拼接 | **不包含规则与策略组**（仅传输裸节点参数，分流完全依赖客户端本地规则库） | [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[Shadowrocket](/clients/shadowrocket/)、[Streisand](/clients/streisand/)、[NekoBox](/clients/nekobox-android/)、[v2rayA](/clients/v2raya/)、[OneClick](/clients/oneclick/) | 体积最小、几乎所有单节点工具都能解析；短板是不同面板对扩展参数（如 Reality/Alpn/UDP）的 URL 参数命名偶有分歧 |
| **SIP008 / SIP002** | Shadowsocks 社区标准化 JSON（SIP008）与 URI（SIP002）规范 | 仅含 Shadowsocks 节点与插件参数，不含复杂路由规则 | Shadowrocket、部分支持 Shadowsocks 插件的客户端与路由器脚本 | 规范严谨，但仅限 Shadowsocks 协议族，无法承载当前主流的 VLESS / Trojan / Hysteria 2 |
| **Surge INI 配置** | 分段式 `[General]`、`[Proxy]`、`[Proxy Group]`、`[Rule]`、`[MITM]` | **高度可编程**（含规则模块、重写与 HTTP/HTTPS 调试能力） | [Surge 5 (iOS)](/clients/surge-ios/)、[Surge Mac](/clients/surge-mac/) | 苹果生态专业级网络调试体验；短板是软件价格较高、闭源且部分新协议跟进节奏不同于开源内核 |
| **Quantumult X 配置** | 独立分段式 `[server_remote]`、`[filter_remote]`、`[policy]`、`[rewrite_remote]` | 支持远程节点源与远程分流源解耦管理 | [Quantumult X](/clients/quantumult-x/) | 节点与分流天然分离、适合 iOS 脚本玩家；短板是仅限苹果平台且需机场提供对应节点格式或独立适配 |

> **关键识别技巧**：[Karing](/clients/karing/) 与 [Hiddify](/clients/hiddify/) 等新一代跨平台客户端内置了多格式前端解析器，在内部可以把机场下发的 Clash YAML 或 Base64 URI 转换后喂给底层 sing-box 内核运行。但“客户端支持导入 Clash 规则”绝不等于“所有复杂 Mihomo 高级语法都能 100% 无损转译”——涉及复杂 `proxy-providers`、自定义 `script` 或冷门传输参数时，仍须以原生内核对应格式为最高稳定标准。

---

## 二、Clash / Mihomo YAML 深度解剖（含可复用多协议结构模板）

Clash YAML 之所以能统治桌面与软路由生态，核心原因在于它把**节点接入**、**动态测速调度**与**精细流量分流**统一进了同一份人类可读的声明式文本中。要排查任何 Clash 订阅异常，必须吃透其六大顶层字段：

1. **基础运行参数层**（`mixed-port`、`mode`、`unified-delay`、`tcp-concurrent`、`geodata-mode`）：控制本地监听端口与全局行为。对于 Mihomo 内核，建议打开 `unified-delay: true`，这样测速结果反映的是完整 TLS/协议握手后的真实往返延迟，而非容易造假的单纯 TCP SYN 延迟。
2. **协议嗅探层**（`sniffer`）：当客户端通过 TUN 虚拟网卡或软路由透明代理接管纯 IP 流量（例如某些不走系统 DNS 的 App 或游戏）时，开启 `sniffer` 可以从 TLS ClientHello 的 SNI 字段里还原出原始域名，使 `DOMAIN-SUFFIX` 分流规则重新精准命中。
3. **DNS 分流防污染层**（`dns`）：决定国内域名走国内加密 DNS（避免百度/淘宝/微信被解析到海外 CDN 变慢），海外域名走远端加密 DNS（避免被本地运营商污染返回错误 IP）。
4. **节点定义层**（`proxies` 与 `proxy-providers`）：`proxies` 直接内联机场的所有节点；而更现代的写法是通过 `proxy-providers` 外部引用多个订阅源，并在本地叠加 `health-check` 与节点名称过滤正则（`filter` / `exclude-filter`）。
5. **策略调度层**（`proxy-groups`）：把几十个扁平节点组织成有业务含义的路由组，例如把日/新/美节点归入 `AI 专用`、把香港低延迟节点归入 `日常浏览`，把新加坡流媒体节点归入 `海外影音`。
6. **规则匹配层**（`rule-providers` 与 `rules`）：Mihomo 严格**自上而下**执行规则匹配，一旦命中第一条匹配项就立刻停止并转发，末尾必须以 `MATCH` 兜底。

以下是一份面向 **Mihomo v1.18+** 的多协议进阶结构参考（所有主机名、UUID、密钥与订阅地址均为 `example.com` 占位符，不含任何真实凭据）：

```yaml
# =====================================================================
# Mihomo (ClashMeta) 进阶配置骨架：多协议节点 + MRS 二进制规则集
# 注意：以下域名、UUID 与密钥均为示例占位符，请勿直接连接
# =====================================================================

mixed-port: 7897
allow-lan: false
mode: rule
log-level: warning
ipv6: false
unified-delay: true
tcp-concurrent: true
global-client-fingerprint: chrome

# 代理节点池（覆盖 VLESS Reality / Trojan / Shadowsocks 2022 / Hysteria 2）
proxies:
  - name: "HK-专线-VLESS-01"
    type: vless
    server: hk-iepl.example.com
    port: 443
    uuid: 11111111-2222-4333-8444-555555555555
    network: tcp
    tls: true
    udp: true
    flow: xtls-rprx-vision
    servername: www.example.com
    reality-opts:
      public-key: PLACEHOLDER_REALITY_PUBLIC_KEY_BASE64URL
      short-id: 6ba85179e30d4fc2
    client-fingerprint: chrome

  - name: "JP-AI优化-Trojan-01"
    type: trojan
    server: jp-ai.example.com
    port: 443
    password: PLACEHOLDER_TROJAN_SECRET
    sni: jp-ai.example.com
    alpn:
      - h2
      - http/1.1
    udp: true
    skip-cert-verify: false

  - name: "SG-轻量-SS-01"
    type: ss
    server: sg-edge.example.com
    port: 20443
    cipher: aes-128-gcm
    password: PLACEHOLDER_SS_PASSWORD
    udp: true

  - name: "US-弱网-HY2-01"
    type: hysteria2
    server: us-quic.example.com
    port: 8443
    password: PLACEHOLDER_HY2_AUTH
    up: "30 Mbps"
    down: "150 Mbps"
    sni: us-quic.example.com
    alpn:
      - h3
    skip-cert-verify: false

# 策略组设计：按场景隔离低延迟节点与高敏感 AI 节点
proxy-groups:
  - name: "主出口选择"
    type: select
    proxies:
      - "自动优选"
      - "故障转移"
      - "HK-专线-VLESS-01"
      - "JP-AI优化-Trojan-01"
      - "SG-轻量-SS-01"
      - "US-弱网-HY2-01"
      - DIRECT

  - name: "AI 服务分流"
    type: select
    proxies:
      - "JP-AI优化-Trojan-01"
      - "SG-轻量-SS-01"
      - "US-弱网-HY2-01"

  - name: "自动优选"
    type: url-test
    url: "https://www.gstatic.com/generate_204"
    interval: 300
    tolerance: 60
    proxies:
      - "HK-专线-VLESS-01"
      - "SG-轻量-SS-01"
      - "JP-AI优化-Trojan-01"

  - name: "故障转移"
    type: fallback
    url: "https://www.gstatic.com/generate_204"
    interval: 180
    proxies:
      - "HK-专线-VLESS-01"
      - "JP-AI优化-Trojan-01"
      - "US-弱网-HY2-01"

# 外部规则集（使用 MRS 二进制格式替代数万行纯文本规则，显著降内存）
rule-providers:
  private-domain:
    type: http
    behavior: domain
    format: mrs
    interval: 86400
    url: "https://rules.example.com/meta/geo/geosite/private.mrs"
    path: ./ruleset/private-domain.mrs

  cn-domain:
    type: http
    behavior: domain
    format: mrs
    interval: 86400
    url: "https://rules.example.com/meta/geo/geosite/cn.mrs"
    path: ./ruleset/cn-domain.mrs

  cn-ip:
    type: http
    behavior: ipcidr
    format: mrs
    interval: 86400
    url: "https://rules.example.com/meta/geo/geoip/cn.mrs"
    path: ./ruleset/cn-ip.mrs

rules:
  # 规则 1：内网域名与私有网段优先直连
  - RULE-SET,private-domain,DIRECT
  - IP-CIDR,192.168.0.0/16,DIRECT,no-resolve
  - IP-CIDR,10.0.0.0/8,DIRECT,no-resolve

  # 规则 2：AI 平台固定走非香港地区，减少风控弹窗
  - DOMAIN-SUFFIX,openai.com,AI 服务分流
  - DOMAIN-SUFFIX,chatgpt.com,AI 服务分流
  - DOMAIN-SUFFIX,claude.ai,AI 服务分流
  - DOMAIN-SUFFIX,gemini.google.com,AI 服务分流

  # 规则 3：中国大陆域名优先直连（不触发远端 IP 查表，速度最快）
  - RULE-SET,cn-domain,DIRECT

  # 规则 4：中国大陆 IP 直连（需放在域名规则之后，避免不必要 DNS 解析）
  - RULE-SET,cn-ip,DIRECT

  # 规则 5：其余未匹配海外流量走主出口
  - MATCH,主出口选择
```

### 避坑要点：为什么 `no-resolve` 标记如此关键？

观察上面 `IP-CIDR,192.168.0.0/16,DIRECT,no-resolve` 末尾的 `no-resolve`。如果在 `rules` 上半部分写了任何一条**不带 `no-resolve` 的 `IP-CIDR` 或 `GEOIP` 规则**，当浏览器请求一个海外域名（比如 `github.com`）时，内核为了判断该域名对应的 IP 是否命中那条 IP 规则，会被迫在规则匹配中途提前发起一次本地 DNS 解析！这不仅白白增加了延迟，还极易在本地运营商处触发 DNS 污染。**黄金法则**：所有位于规则前中段的私有 IP 规则务必加上 `no-resolve`，且 `GEOIP,CN` 永远放在全部域名规则之后、`MATCH` 之前。

---

## 三、sing-box 1.11+ JSON 深度解析与大版本语法迁移避坑

随着 [sing-box for Android](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/)、[SFM](/clients/sing-box-macos/)、[HomeProxy](/clients/homeproxy/)、[Hiddify](/clients/hiddify/) 与 [Karing](/clients/karing/) 在移动与软路由端迅速普及，**sing-box JSON** 已成为与 Clash YAML 分庭抗礼的第二大订阅标准。

与 Clash YAML 相比，sing-box 的设计哲学更加“模块化和显式化”——它没有任何隐式默认行为。尤其是从 **sing-box 1.11 / 1.12 版本**开始，官方对旧版语法进行了大刀阔斧的清理，这正是大量老机场下发的 sing-box 订阅直接报错的根本原因：

| 迁移维度 | 旧版 sing-box（1.8–1.10 已弃用写法） | 新版 sing-box（1.11+ 规范写法） | 未迁移时的典型症状 |
|---|---|---|---|
| **规则库引用** | 直接在路由中写 `"geosite": ["cn"]`、`geoip` 文件 | 全面改用 `route.rule_set` 引用 `.srs` 二进制规则集 | 启动时直接报 `geosite is deprecated / removed` 拒绝加载配置 |
| **流量嗅探** | 写在 `inbounds` 里的 `"sniff": true` | 迁移至 `route.rules` 中显式声明 `{"action": "sniff"}` | 控制台警告或 1.12+ 直接报未知入站字段错误 |
| **DNS 劫持** | 在 `route.rules` 里指向一个 `"outbound": "dns-out"` 特殊出站 | 改用动作式规则 `{"protocol": "dns", "action": "hijack-dns"}` | 旧配置里的 `type: "dns"` 出站被标记弃用或失效 |
| **直连与拦截** | 必须定义空 `block` 出站并在规则中引用 | 直接使用 `{"action": "reject"}` 动作，不再需要冗余 `block` 出站 | 配置文件臃肿且在严格校验模式下触发弃用警告 |

下面是一份符合 **sing-box 1.11+ 现代动作式路由规范**的精简 JSON 配置模板（全部域名与密钥均为 `example.com` 占位符）：

```json
{
  "log": {
    "level": "warn",
    "timestamp": true
  },
  "dns": {
    "servers": [
      {
        "tag": "dns_remote",
        "address": "https://1.1.1.1/dns-query",
        "detour": "proxy_select"
      },
      {
        "tag": "dns_local",
        "address": "https://223.5.5.5/dns-query",
        "detour": "direct"
      }
    ],
    "rules": [
      {
        "outbound": "any",
        "server": "dns_local"
      },
      {
        "rule_set": "geosite-cn",
        "server": "dns_local"
      }
    ],
    "final": "dns_remote",
    "strategy": "ipv4_only"
  },
  "inbounds": [
    {
      "type": "mixed",
      "tag": "mixed-in",
      "listen": "127.0.0.1",
      "listen_port": 7897
    }
  ],
  "outbounds": [
    {
      "type": "selector",
      "tag": "proxy_select",
      "outbounds": ["auto_urltest", "hk_vless_01", "us_hy2_01", "direct"],
      "default": "auto_urltest"
    },
    {
      "type": "urltest",
      "tag": "auto_urltest",
      "outbounds": ["hk_vless_01", "us_hy2_01"],
      "url": "https://www.gstatic.com/generate_204",
      "interval": "5m",
      "tolerance": 60
    },
    {
      "type": "vless",
      "tag": "hk_vless_01",
      "server": "hk-iepl.example.com",
      "server_port": 443,
      "uuid": "11111111-2222-4333-8444-555555555555",
      "flow": "xtls-rprx-vision",
      "tls": {
        "enabled": true,
        "server_name": "www.example.com",
        "utls": {
          "enabled": true,
          "fingerprint": "chrome"
        },
        "reality": {
          "enabled": true,
          "public_key": "PLACEHOLDER_REALITY_PUBLIC_KEY_BASE64URL",
          "short_id": "6ba85179e30d4fc2"
        }
      }
    },
    {
      "type": "hysteria2",
      "tag": "us_hy2_01",
      "server": "us-quic.example.com",
      "server_port": 8443,
      "up_mbps": 30,
      "down_mbps": 150,
      "password": "PLACEHOLDER_HY2_AUTH",
      "tls": {
        "enabled": true,
        "server_name": "us-quic.example.com",
        "alpn": ["h3"]
      }
    },
    {
      "type": "direct",
      "tag": "direct"
    }
  ],
  "route": {
    "auto_detect_interface": true,
    "final": "proxy_select",
    "rules": [
      {
        "action": "sniff"
      },
      {
        "protocol": "dns",
        "action": "hijack-dns"
      },
      {
        "ip_is_private": true,
        "outbound": "direct"
      },
      {
        "rule_set": ["geosite-cn", "geoip-cn"],
        "outbound": "direct"
      }
    ],
    "rule_set": [
      {
        "tag": "geosite-cn",
        "type": "remote",
        "format": "binary",
        "url": "https://rules.example.com/sing/geosite-cn.srs",
        "download_detour": "proxy_select"
      },
      {
        "tag": "geoip-cn",
        "type": "remote",
        "format": "binary",
        "url": "https://rules.example.com/sing/geoip-cn.srs",
        "download_detour": "proxy_select"
      }
    ]
  }
}
```

---

## 四、节点 URI 语法拆解与三大格式字段逐项对照

除了 YAML 与 JSON，你在 [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/) 与 [Shadowrocket](/clients/shadowrocket/) 中最常接触的就是单行**节点分享链接**（URI Scheme），机场把几十条 URI 用换行符拼接后整体做一次 Base64 编码，便构成了所谓的“通用/Base64 订阅”。以下是四种常见协议的标准化占位 URI 格式：

```text
# 1. VLESS + Reality + Vision 占位示例
vless://11111111-2222-4333-8444-555555555555@hk-iepl.example.com:443?encryption=none&flow=xtls-rprx-vision&security=reality&sni=www.example.com&fp=chrome&pbk=PLACEHOLDER_PUBKEY&sid=6ba85179e30d4fc2&type=tcp#HK-IEPL-01

# 2. Trojan + TLS 占位示例
trojan://PLACEHOLDER_SECRET@jp-ai.example.com:443?security=tls&sni=jp-ai.example.com&alpn=h2,http/1.1&type=tcp#JP-AI-01

# 3. Hysteria 2 占位示例
hysteria2://PLACEHOLDER_HY2_AUTH@us-quic.example.com:8443/?sni=us-quic.example.com&alpn=h3#US-HY2-01

# 4. Shadowsocks (SIP002) 占位示例（userinfo 为 method:password 的 Base64 编码）
ss://YWVzLTEyOC1nY206UExBQ0VIT0xERVI=@sg-edge.example.com:20443#SG-SS-01
```

当你手工比对跨客户端配置、或者定位“为什么 v2rayNG 能连但 Clash 连不上”时，下面这张**三格式核心字段映射表**能帮你在一分钟内找到参数错位点：

| 协议与技术参数 | Clash / Mihomo YAML 字段 | sing-box JSON 字段 | 节点 URI 查询参数 | 典型错配雷区 |
|---|---|---|---|---|
| **目标端口** | `port: 443` | `"server_port": 443` | `@host:443` | YAML 错写成字符串或 JSON 漏写数字类型 |
| **TLS 伪装域名** | `servername`（VLESS）或 `sni`（Trojan/HY2） | `tls.server_name` | `sni=www.example.com` | Clash 中 VLESS 用 `servername` 而 Trojan 用 `sni`，混写导致握手失败 |
| **XTLS 流控** | `flow: xtls-rprx-vision` | `"flow": "xtls-rprx-vision"` | `flow=xtls-rprx-vision` | 仅适用于 `network: tcp`；套在 `ws` 或 `grpc` 上会报错 |
| **Reality 公钥** | `reality-opts.public-key` | `tls.reality.public_key` | `pbk=...` | 漏掉末尾字符或把私钥误填进公钥栏 |
| **Reality ShortID** | `reality-opts.short-id` | `tls.reality.short_id` | `sid=...` | **YAML 经典陷阱**：全数字十六进制如 `01234567` 未加引号会被解析成八进制整数，必须加双引号 `"01234567"`！ |
| **uTLS 指纹** | `client-fingerprint: chrome` | `tls.utls.fingerprint` | `fp=chrome` | 未开启 uTLS 时 Reality 无法正常完成伪装握手 |
| **HY2 上下行带宽** | `up: "30 Mbps"` / `down: "150 Mbps"`（带单位字符串） | `up_mbps: 30` / `down_mbps: 150`（纯整数） | `upmbps=30&downmbps=150` | Clash 漏写单位或填得远超真实宽带导致 UDP 严重丢包断流 |
| **UDP 转发开关** | `udp: true` | 默认支持 UDP（可按需配 `udp_over_tcp`） | 客户端全局设置控制 | Clash 默认部分协议需显式开 `udp: true`，否则语音通话、QUIC 与 DNS 查询异常 |
| **证书校验跳过** | `skip-cert-verify: false` | `tls.insecure: false` | `allowInsecure=0` | 除明确自签测试外切勿长期置为 `true`，否则丧失 TLS 防中间人保护 |

---

## 五、苹果生态专属配置与规则集二进制演进：Surge / 圈 X / MRS / SRS 全拆解

很多跨平台用户（例如电脑用 Windows/macOS 跑 Clash Verge Rev，手机用 iPhone，家里挂着一台 OpenWrt 软路由）在实际落地时最头疼的两个问题，一是**苹果端五款主流付费客户端各自吃什么格式**，二是**同样是 Clash 订阅，为什么有的文件 30KB 秒加载，有的文件 4MB 却把老路由器卡死**。

### 5.1 苹果生态五款主流客户端订阅格式对照

在 iOS、iPadOS 与 macOS 商店里，不同客户端对同一家机场订阅的解析逻辑截然不同，切勿把 A 客户端的专用配置硬塞进 B 客户端：

| 苹果客户端 | 原生读取格式 | 节点与分流规则的耦合方式 | 适合哪类苹果用户 | 常见误操作提醒 |
|---|---|---|---|---|
| **[Stash](/clients/stash/)** | Clash / Mihomo YAML | 与桌面 Clash Verge Rev 高度同构，直接复用机场 Clash YAML 或通过本地覆写微调 | 电脑已用 Clash 生态、希望多端规则完全一致的同步型用户 | 注意核对 Stash 当前版本对最新 Mihomo 扩展字段（如新协议或新策略语法）的跟进节奏 |
| **[Shadowrocket](/clients/shadowrocket/)** | Base64 节点 URI（可解析部分 Clash 节点行） | **节点订阅**与**本地 `.conf` 分流配置**彻底解耦；导入机场链接通常只更新节点池 | 追求轻巧稳定、价格门槛低、希望快速上手的大多数 iPhone 用户 | 许多新手只导入了节点却忘了把全局路由切到“配置”，导致国内 App 全部绕道海外白白耗流量 |
| **[Quantumult X](/clients/quantumult-x/)** | Quantumult X 节点列表 + 独立远程分流/重写段 | 在 `[server_remote]` 拉取节点，在 `[filter_remote]` 拉取分流规则，彼此完全独立更新 | 熟悉正则重写、去广告规则与精细化策略图标管理的资深 iOS 玩家 | 直接把标准 Clash YAML 链接贴进圈 X 节点订阅框往往无法解析，必须确认机场支持圈 X 请求头或对应节点格式 |
| **[Surge 5](/clients/surge-ios/) / [Surge Mac](/clients/surge-mac/)** | Surge 专属 INI 分段配置与托管配置文件（Managed Profile） | 支持通过模块（`.sgmodule`）在不破坏托管订阅的前提下叠加本地规则、DNS 与抓包脚本 | 专业开发者、网络工程师与需要深度 HTTP/HTTPS 调试能力的苹果全家桶用户 | 托管配置在更新时会重置主文件改动，所有自定义规则必须封装在独立本地模块中挂载 |
| **[SFI](/clients/sing-box-ios/) / [Karing](/clients/karing/) / [Clash Mi](/clients/clash-mi/)** | sing-box JSON（SFI）或 Clash YAML / 多格式混合 | 与 Windows、Android、Linux 保持同一套开源底层内核行为，便于跨阵营统一排障 | 不想为多款闭源苹果软件重复学习语法、追求全平台开源透明的用户 | 使用 SFI 时务必先核对机场下发的 sing-box 模板版本号，避免 1.11+ 废弃字段导致启动失败 |

### 5.2 从数万行纯文本到二进制规则集：MRS 与 SRS 为什么能拯救低内存设备

在早期 Clash 时代，许多机场为了提供“开箱即用”的国内外分流体验，会把涵盖数万条域名与 IP 段的规则直接平铺写进单份订阅 YAML 中，导致单份配置文件体积膨胀到 2MB 至 5MB。每次重启客户端或执行定时更新，代理内核都必须把整份超大 YAML 重新词法分析、建树并驻留内存，在 128MB/256MB 内存的 OpenWrt 软路由或老旧安卓手机上极易引发启动卡顿、CPU 满载甚至内存溢出重启。

现代内核已经全面转向**预编译二进制规则集**，理解三代规则载体有助于你评估一份机场订阅的工程质量：

1. **第一代：内联纯文本规则**（Inline Rules）。全部规则写在 YAML 的 `rules:` 数组中。优点是无需二次网络拉取、离线也能立刻生效；缺点是体积巨大、无法单独更新国内 IP 库，且机场如果半年不维护模板，国内新分配的 IP 段就会持续误走海外代理。
2. **第二代：外部文本规则集与 `.dat` 数据库**（GeoSite / GeoIP DAT）。把规则拆分为外部文件按天同步。缺点是单份全量 `geosite.dat` 往往超过 10MB，即使你只需要其中十几个分类，内核仍需解析庞大的全量词典，内存开销依然偏高。
3. **第三代：按需加载的二进制规则集**（Mihomo `.mrs` 与 sing-box `.srs`）。只下载你实际用到的细分规则集合（例如仅拉取 `cn.mrs`、`private.mrs`、`openai.mrs`），采用高度压缩的前缀树与基数树二进制索引结构。实测工程表现中，二进制规则集的加载耗时往往只有纯文本 YAML 的几分之一，常驻内存占用大幅下降，是 OpenWrt 软路由与多开桌面环境的绝对首选。

---

## 六、动态 `User-Agent` 订阅下发机制与只读诊断命令

现代主流机场面板（如常见的 V2Board / Xboard / SSPanel 衍生架构）为了减少新手复制错链接的麻烦，普遍实现了一套**单链接多格式动态路由**机制：用户后台只显示一条通用的“一键订阅地址”，但服务端会根据 HTTP 请求里的 `User-Agent` 字符串动态决定吐出哪种文本：

| 客户端请求 `User-Agent` 关键词 | 机场面板常见下发格式 | 附带标准 HTTP 响应头说明 |
|---|---|---|
| `clash-verge` / `mihomo` / `ClashMeta` / `FlClash` / `Stash` | **Clash / Mihomo YAML** | `subscription-userinfo`（用量与到期时间戳）、`profile-update-interval`（建议更新小时数） |
| `sing-box` / `SFA` / `SFI` / `SFM` / `Hiddify` / `Karing` | **sing-box JSON**（若面板未适配，可能回退到 Clash 或 Base64） | 同上；部分面板需在 URL 后显式追加 `&flag=sing-box` 强制触发 |
| `Shadowrocket` / `v2rayN` / `v2rayNG` / `Quantumult` | **Base64 节点 URI** 或对应客户端专属格式 | `content-disposition` 中往往含 URL 编码后的订阅展示名称 |
| `Surge` / `SurgeMac` | **Surge INI 配置** | `profile-web-page-url` 指向面板首页方便续费跳转 |
| `Mozilla/5.0`（普通 Chrome/Safari 浏览器） | 默认回退为 **Base64 纯文本**，或拦截跳转提示页 | 防止新手直接用浏览器下载误把乱码文本导入 Clash |

### 工程排障技巧：用 `curl` 模拟不同 `User-Agent` 验证面板真实输出

当你怀疑“到底是客户端有 Bug，还是机场面板压根没下发合法 YAML”时，不要盲目重装软件，直接在终端里用一条只读 `curl` 命令模拟目标客户端请求头即可真相大白（**注意：下面仅示范占位域名 `sub.example.com` 与 `REDACTED_TOKEN`，切勿将真实输出截图发到公开群聊**）：

```bash
# 1. 仅查看 HTTP 响应头（核对状态码、剩余流量头与更新间隔，不打印节点明文）
curl -sS -I -A "clash-verge/v2.2.0" \
  "https://sub.example.com/api/v1/client/subscribe?token=REDACTED_TOKEN"

# 2. 模拟 Mihomo 内核拉取并检查首 20 行是否为合法 YAML（确认不是 403/502 HTML 页）
curl -sS -A "clash.meta/1.18" \
  "https://sub.example.com/api/v1/client/subscribe?token=REDACTED_TOKEN" \
  | head -n 20

# 3. 模拟 sing-box 1.11 拉取并验证返回内容是否为合法 JSON（需本机安装 jq）
curl -sS -A "sing-box 1.11.0" \
  "https://sub.example.com/api/v1/client/subscribe?token=REDACTED_TOKEN" \
  | jq -e '.outbounds | length'
```

在第一步的响应头中，你会看到一行极具价值的标准化字段：

```text
subscription-userinfo: upload=12884901888; download=45097156608; total=180388626432; expire=1798761600
profile-update-interval: 24
```

这四个数字分别代表：**已上传字节数**（`upload`）、**已下载字节数**（`download`）、**总流量字节数**（`total`，除以 $1024^3$ 即为 GB，如 `180388626432 / 1073741824 = 168 GB`）与 **到期 Unix 时间戳**（`expire`）。如果某天你发现客户端侧边栏突然不显示剩余流量条了，通常就是因为中间经过了某个在线转换站把 `subscription-userinfo` 响应头给丢弃了，或者服务商面板临时关闭了该头部下发。

---

## 七、34 家收录品牌的协议分布与订阅格式兼容实录

把协议语法放回真实消费市场中核对，才能避免纸上谈兵。根据 clash订阅云 结构化档案（`brands.json`、`compatibility.json` 与 `evidence.json`）截至 2026-12-17 的统计，34 家收录品牌的传输协议与订阅开放格局呈现三个鲜明特征：

1. **VLESS 已成绝对主流，旧版内核淘汰不可逆**：在 34 家品牌中，**19 家明确标注采用 VLESS 协议**（包括 [光速云](/brands/guangsuyun/)、[微风网络](/brands/breezenet/)、[大佬云](/brands/dalaoyun/)、[速界](/brands/speedworld/)、[光年梯](/brands/guangnianti/)、[快狸](/brands/kuaili/)、[二猫云](/brands/ermaoyun/)、[小明 Cloud](/brands/xiaoming-cloud/)、[Firefly](/brands/firefly/)、[一翻云](/brands/yifanyun/)、[SOGO云](/brands/sogoyun/)、[可信云](/brands/kexinyun/)、[闪电鼠](/brands/shandianshu/)、[云界线](/brands/yunjiexian/)、[神行加速](/brands/shenxing/)、[环球梯](/brands/huanqiuti/)、[梯子云](/brands/tiziyun/)，以及历史档案中的 [宇宙云](/brands/yuzoucloud/) 与 [灵动云](/brands/lingdongcloud/)）。这意味着你选择的客户端必须原生支持 VLESS。
2. **多协议混跑正在成为常态**：
   - **Trojan** 明确记录于 [唯兔云](/brands/weitu/)、[全球云](/brands/globalcloud/) 与历史档案 [灵动云](/brands/lingdongcloud/)；
   - **Shadowsocks** 明确记录于 [一翻云](/brands/yifanyun/) 与 [全球云](/brands/globalcloud/)；
   - **Hysteria 2** 明确记录于 [一翻云](/brands/yifanyun/)（同时列有 VLESS、Shadowsocks、Hysteria 2 三协议）；
   - 在本站第一商业主推品牌 [光速云](/brands/guangsuyun/) 归档的 6 张原始实测截图中，虽然品牌文字资料主标 VLESS，但 **2026-08-19 原始测速与脚本检测截图同时观测到了 Shadowsocks、VLESS 与 AnyTLS 三类协议节点**！其中 **AnyTLS** 属于较新的 TLS 承载形态，只有较新版本的 Mihomo 与现代多协议客户端才能顺畅握手，进一步印证了“客户端内核必须保持同步更新”的工程定律。
3. **协议未知、权限限制与资料冲突必须提前排雷**：
   - [榴莲云](/brands/liulianyun/) 明确标注为“协议未知（兼容待核实）”，且属于 7 家仅提供近似折算月价的低价年付品牌之一（其余 6 家为大佬云、闪电鼠、云界线、神行加速、环球梯、梯子云，均严禁反推年付实付总额）；
   - [快狸](/brands/kuaili/) 虽然记录 VLESS 与自研客户端，但明确限制 **Clash 与 Shadowrocket 第三方订阅仅限一次性套餐开放**；
   - [无忧链接](/brands/worryfree/) 存在详细正文（专属客户端）与旧汇总（提及第三方订阅）的口径冲突，本站严格维持“资料冲突（待核实）”，不默认其支持 Clash YAML；
   - [隐形人](/brands/invisible/)、[灵猫网络](/brands/civetnet/)、[闪跃](/brands/flashleap/)、[全球云](/brands/globalcloud/) 与 [SOGO云](/brands/sogoyun/) 均在原文注明**不提供订阅链接**，无论采用何种协议都无法导出 YAML/JSON 供第三方客户端使用。

| 协议组合特征 | 典型现行品牌样例 | 推荐本地客户端内核 | 购前与导入核查重点 |
|---|---|---|---|
| **VLESS + Shadowsocks + AnyTLS**（双支持观测） | [光速云](/brands/guangsuyun/)（4 档确认在售：极速版 ¥25/月、定制版 ¥680/月、轻量版 ¥99/年不打折、147 元 247GB 一次性不打折；V2.2 34/68/138 元档为待核实冲突记录） | Mihomo 最新稳定版（Clash Verge Rev / FlClash / Stash / OpenClash）或 Shadowrocket 最新版 | 确保客户端内置 Mihomo 内核升级至支持 AnyTLS 与 VLESS 的近期版本，核对所购档位订阅权限 |
| **VLESS + Shadowsocks + Hysteria 2 多协议** | [一翻云](/brands/yifanyun/) | Mihomo 最新版或 sing-box 1.11+（Karing / Hiddify / HomeProxy） | 核对 Hysteria 2 的 UDP 端口在本地运营商是否存在 QoS 限速，并核对客户端具体名单 |
| **Trojan 为主** | [唯兔云](/brands/weitu/) | Mihomo / sing-box / Xray / Shadowrocket 均广泛兼容 | 核对证书校验与 SNI 字段，避免开启 `skip-cert-verify: true` |
| **未明确协议或仅专属客户端** | [榴莲云](/brands/liulianyun/)、[隐形人](/brands/invisible/)、[灵猫网络](/brands/civetnet/)、[闪跃](/brands/flashleap/)、[无忧链接](/brands/worryfree/) | 专属品牌仅能使用官方 App；协议未知品牌须先查后台确认 | **切勿凭经验盲买年付**；凡有 OpenWrt 或 Clash 规则需求者，务必先确认支持导出原生订阅链接 |

### 7.1 多设备续费前的五步订阅格式实操验收流程

如果你正准备把一套月付试用的机场订阅转为年付，或者打算把它从单台笔记本拓展到手机与家庭软路由，建议严格走完以下五步实操验收流程，避免续费后才暴露出格式兼容缺陷：

1. **检查原始订阅头与更新稳定性**：使用第五/六节中的只读 `curl -I` 命令，分别模拟 `clash-verge`、`sing-box` 与 `Shadowrocket` 三种请求头测试后台返回结果。确认目标格式确实返回 `HTTP 200` 且包含准确的 `subscription-userinfo` 流量与到期时间戳，而不是强行回退到错误页面或空节点列表。
2. **核查节点协议与本地所有终端的最低内核版本**：打开导出后的 YAML 或 JSON 节点区，盘点其中包含的全部 `type` 协议类型（例如是否同时混杂了 `vless`、`trojan`、`ss`、`hysteria2` 或 `anytls`）。对照你手头最老旧的那台设备（尤其是长期未升级的 OpenWrt 固件或老款 iOS 设备），确认其内核能否全部识别，防止出现“电脑端 60 个节点全亮、软路由端只剩 10 个节点”的静默丢弃现象。
3. **验证分流规则与本地 DNS 协作状态**：在规则模式下分别访问国内视频、电商、网银以及海外常用 AI 与开发平台，观察客户端实时连接日志。重点检查国内高清视频和网盘下载是否全部命中 `DIRECT` 直连、有无因 IPv6 或 DNS 泄露导致的海外平台风控提示，以及机场自带规则是否把你常用的开发镜像源误判为代理。
4. **测试订阅拉取容错与本地覆写兼容性**：在 Clash Verge Rev 或 FlClash 中挂入一份只改动单一策略组名称的本地 Merge 覆写文件，手动执行两次“更新订阅”。确认拉取新配置后你的自定义规则依然稳固生效，既不会被覆盖清空，也不会因为机场更改节点前缀命名规则而导致正则过滤全部失效。
5. **留存离线应急配置与重置机制验证**：确认机场官网后台是否提供独立的“重置订阅链接”按钮，以及主订阅域名外是否提供备用发布页或客服工单入口。同时把当前的有效脱敏配置结构备份在本地加密库中，确保即便某天主面板临时维护，现有节点在有效期内依然能够持续工作。

---

## 八、12 类高频订阅导入与解析报错速查修复表

当你导入订阅或在日志里看到红色报错时，可以直接对照下表按图索骥，快速区分是**格式错配**、**语法缩进错误**、**内核过旧**还是**网络阻断**：

| 序号 | 典型报错关键词 / 异常现象 | 底层根因定位 | 精准工程修复方案 |
|---:|---|---|---|
| **01** | `yaml: line X: could not find expected ':'` 或 `mapping values are not allowed` | 订阅接口返回了 HTML 拦截页（如 Cloudflare 质询/403/502），或者手工编辑 YAML 时混用了 Tab 缩进与非法冒号 | 用 `curl -A "clash-verge"` 检查真实返回内容；若为网页拦截，改用备用代理或手机热点拉取；编辑 YAML 统一用 2 空格缩进 |
| **02** | `unsupported proxy type: vless / hysteria2 / anytls` | 客户端内置了早已停更的旧版 Clash 内核，或 Mihomo 版本过于陈旧 | 卸载旧版 Clash for Windows，迁移至 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或在设置中升级至最新 Mihomo 内核 |
| **03** | `short-id` 校验失败或 Reality 节点全部超时 | YAML 解析器把未加引号的纯数字 `short-id` 当成整数/八进制数解析，改变了原始十六进制字符串 | 在本地覆写或修正配置中给 `short-id` 加上英文双引号，例如 `short-id: "01234567"` |
| **04** | `failed to parse config: geosite is deprecated` | 在 sing-box 1.11+/1.12+ 客户端中导入了旧版机场下发的 sing-box 1.8/1.9 模板 | 向服务商申请新版 SRS 规则集模板，或暂时使用支持自动转译规则的 Karing / Hiddify 客户端 |
| **05** | `inbound sniff is deprecated` 或 `dns outbound not found` | sing-box 新版移除了入站 `sniff` 字段与旧式 `dns` 出站类型 | 按本文第三节模板，把嗅探与 DNS 劫持迁移至 `route.rules` 的 `action: sniff` 与 `action: hijack-dns` |
| **06** | 导入成功但节点列表为空（`proxies is empty`） | 机场套餐已到期/流量耗尽，或 `User-Agent` 错配导致面板返回了 Base64 文本而非 YAML | 登录机场官网确认流量余额与有效期；检查客户端拉取时的 User-Agent 设置，或换用官网标注的专用 Clash 订阅地址 |
| **07** | `tls: failed to verify certificate: x509: certificate has expired` | 节点证书过期、本机系统日期时间错误，或本地网络存在中间人劫持 | 首先同步本机 NTP 系统时间；若确认时间无误，联系机场客服更换证书，不要盲目全局跳过证书校验 |
| **08** | 节点测速全部显示 `Timeout`，但直连网页正常 | 系统时钟偏差超过 60 秒、本地开了双层代理软件冲突，或运营商临时阻断节点入口域名 | 核对系统时间误差；关闭其他 VPN/游戏加速器/浏览器代理插件；切换 DNS 并尝试更新一次订阅获取新入口 IP |
| **09** | `rule-provider download failed` 或规则集一直加载中 | 规则集托管在 GitHub Raw 等海外地址，首次拉取时因本地直连超时导致整份配置启动卡死 | 先切到可用代理或使用客户端“通过代理更新”机制完成首次下载，或改用机场自带的国内镜像/内置规则 |
| **10** | iOS 小火箭导入后全部节点走代理，打开微信/国内 App 极慢 | Base64 节点 URI 不包含分流规则，且客户端全局路由误设成了“代理”而非“配置” | 在 [Shadowrocket](/clients/shadowrocket/) 的“全局路由”中选择“配置”，并加载可信的精简分流配置文件 |
| **11** | OpenWrt 软路由导入后系统死机或频繁重启 | 订阅 YAML 内嵌数万条纯文本规则，加上全量 GeoSite 文件撑爆低配路由器内存（如 128MB/256MB RAM） | 切换到支持 MRS 二进制规则集的 [Nikki](/clients/nikki/) 或精简 [OpenClash](/clients/openclash/) 规则集，关闭非必要日志与全量嗅探 |
| **12** | 订阅拉取报 `HTTP 429 Too Many Requests` 或 `403 Forbidden` | 自动更新间隔设得过短（如每 5 分钟刷新）或多台设备高频并发拉取触发机场面板 WAF 限流 | 把所有设备的自动更新间隔调回 **12–24 小时**，等待冷却窗口解除后再单次手动刷新 |

---

## 九、跨格式转换的正确姿势：为什么绝不能用陌生公网转换站

当你手头只有一条 Base64 订阅链接却想在 Clash Verge Rev 里做精细分流，或者只有 Clash YAML 却想导入 HomeProxy 时，搜索引擎往往会把你引导到大量免费的“公网在线订阅转换网站”。**从信息安全角度看，这是整个代理生态中最危险的习惯之一**。

当你把 `https://sub.example.com/subscribe?token=你的真实Token` 贴进陌生公网转换器并点击“生成订阅”时，发生了什么？
1. 转换器后端服务器会直接用你的真实 Token 去请求机场，并把完整明文节点密码、UUID、剩余流量和你的出口 IP 全部经过第三方内存与日志；
2. 哪怕转换站本身不作恶，一旦其日志被误暴露在公网或遭入侵，你的免密订阅凭据就会被批量打包泄露到黑产频道；
3. 许多低质量公网转换器长期不升级后端 `subconverter` 内核，会直接把现代的 **VLESS Reality、Hysteria 2、AnyTLS 节点全部静默丢弃**，导致你导入后发现节点少了一大半。

### 安全替代路线（按推荐优先级排序）

1. **首选：直接使用机场原生对应格式链接**。绝大多数规范运营的机场后台都会按 `User-Agent` 自动适配 Clash YAML、sing-box JSON 与 Shadowrocket；购前优先选择像 [光速云](/brands/guangsuyun/) 这类明确支持 Clash 与 Shadowrocket 通用订阅的品牌。
2. **次选：使用客户端本地覆写（Merge / Script）改规则，完全不经过外部服务器**。如果你只是不满意机场默认下发的分流规则（例如想把 ChatGPT 单独切到日本、把公司内网切直连），Clash Verge Rev、FlClash 与 Clash Party 原生支持本地规则覆写，零外部数据泄露风险，详见 [订阅链接管理与隐私安全规范](/subscriptions/management/)。
3. **进阶：使用支持多格式的本地客户端或自托管开源转换器**。若确有跨格式需求，可在本地使用内置转换引擎的 [Karing](/clients/karing/) / [Hiddify](/clients/hiddify/)，或在完全由你自己掌控的本地 Docker 容器 / 私有局域网主机中运行开源转换组件，做到**私人 Token 永不离开自有设备**。

---

## 十、订阅格式解析常见问题（FAQ）

### 为什么同一条机场订阅链接用浏览器打开是一串乱码，而用 Clash Verge Rev 导入却能识别出节点？

这是机场订阅面板的动态 User-Agent 识别机制在发挥作用。普通浏览器请求订阅链接时，服务端通常默认下发 Base64 编码的纯节点列表，肉眼看起来像一长串随机英文字母；而当 Clash Verge Rev、FlClash 或 Mihomo 发起请求时，服务端识别到对应的客户端请求头，就会动态渲染并返回带有策略组与规则的 Clash YAML 文件。

### Clash YAML 和 sing-box JSON 最大的本质区别是什么？

Clash YAML 面向 Mihomo 与 ClashMeta 内核，采用缩进式 YAML 语法，内置面向人类的策略组与高度成熟的规则集生态；sing-box JSON 面向新一代 sing-box 内核，采用强类型 JSON Schema，将入站、出站、路由动作与 DNS 模块彻底解耦，性能与跨平台统一性极强，但对大版本字段变更（例如 1.11 版本起废弃旧式 geosite 与 inbound sniff）极其敏感。

### 为什么把 Base64 节点订阅直接导入 Clash Verge Rev 会提示格式错误？

标准 Mihomo / Clash 客户端原生期望接收包含 proxies、proxy-groups 与 rules 字段的完整 YAML 配置文件，部分老旧订阅接口在未识别到 Clash 请求头或未启用内置解析转换时，直接返回 Base64 编码的 vless:// 或 ss:// 节点行，导致 YAML 解析器报错。解决方法是在机场后台复制专门的 Clash 订阅链接、检查客户端 User-Agent 设置，或使用支持多格式原生解析的客户端。

### sing-box 1.11 及以上版本为什么经常报旧模板字段已废弃错误？

sing-box 从 1.11 版本起进行了较大幅度的路由与 DNS 语法重构，逐步移除了旧版内嵌 geosite、geoip 以及写在 inbound 里的 sniff 配置，改用外部二进制 rule_set 规则集与写在 route.rules 中的 sniff、hijack-dns 路由动作。如果机场面板下发的仍是旧版 sing-box JSON 模板，就需要在客户端核对内核版本或等待服务商升级下发模板。

### 为什么明明机场标注支持 VLESS 或 Hysteria 2，导入客户端后却显示未知协议或直接连不上？

绝大多数情况下是因为本地安装的代理内核版本过旧。例如早期停止维护的经典 Clash 内核既不支持 VLESS Reality，也不支持 Hysteria 2 与 AnyTLS。必须升级至搭载最新 Mihomo 内核的 Clash Verge Rev、FlClash、Clash Mi、OpenClash，或搭载新版 sing-box 内核的 Karing、Hiddify、SFA、HomeProxy。

### 能不能直接把机场给的 Base64 订阅链接贴到网上免费的在线订阅转换站转成 Clash YAML？

强烈不建议。你的订阅链接包含账户免密鉴权 Token，把它提交给陌生公网在线转换服务器，意味着对方可以直接在服务端日志里抓取完整节点与凭据，存在流量盗刷与隐私泄露风险。若确实需要转换，应优先向机场官方后台获取原生 Clash 链接、使用 Karing/Hiddify 等本地多格式客户端，或在可信本地环境运行开源转换程序。

### 本站收录的 34 家机场品牌中，哪些传输协议出现频率最高？

依据本站 34 家品牌结构化档案统计，明确标注采用 VLESS 协议的品牌共有 19 家，占比最高；Trojan 明确标注于唯兔云、全球云与灵动云 3 家；Shadowsocks 明确标注于一翻云与全球云，且在光速云 2026-08-19 原始实测截图中同时观测到 Shadowsocks、VLESS 与 AnyTLS 三类协议；Hysteria 2 明确标注于一翻云。其余品牌如榴莲云等在原资料中未明确列出协议，须以购前核对为准。

### 光速云的订阅格式适配哪些主流客户端，有哪些限制需要注意？

品牌资料记载光速云同时提供自研客户端与 Clash、Shadowrocket 等第三方通用订阅导入，且原始实测截图中观测到 Shadowsocks、VLESS 与 AnyTLS 协议节点，因此使用第三方客户端时强烈建议使用搭载最新 Mihomo 或现代多协议内核的版本。具体各套餐（如极速版 25 元/月、轻量版 99 元/年、147 元 247GB 一次性包或定制版 680 元/月）的订阅细节仍以实际账户后台为准。

### 怎么在购买前判断某个机场套餐是不是真的开放 Clash YAML 订阅？

购买前应按三步核验：首先核对本站品牌档案与多设备兼容性查询工具，避开原文注明不提供订阅链接的品牌（如隐形人、灵猫网络、闪跃、全球云、SOGO云）；其次核对是否存在按套餐切割订阅权限的限制（如快狸记录 Clash 与 Shadowrocket 仅限一次性套餐）或资料冲突（如无忧链接）；最后优先选购月付或小额试用档，实际登录后台确认能复制出合法的 Clash 订阅链接再考虑长期续费。
