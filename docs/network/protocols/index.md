---
title: VLESS、Shadowsocks、Trojan、Hysteria 2与AnyTLS协议详解
seoTitle: 代理协议深度对比：VLESS、Shadowsocks、Trojan、Hysteria 2与AnyTLS区别及内核兼容｜clash订阅云
h1: 网络代理传输协议全景解析：VLESS、Shadowsocks、Trojan、Hysteria 2 与 AnyTLS
breadcrumbTitle: 网络协议解析
description: 系统对比 VLESS、Shadowsocks、Trojan、Hysteria 2 与 AnyTLS 五大代理协议的底层加密、传输层架构（TCP/TLS/QUIC）、路由器 CPU 性能开销与客户端内核要求，结合 34 家品牌协议分布与 24 张原始测试截图观测事实，附多协议配置示例与故障排查表。
schemaType: TechArticle
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faqItems:
  - q: VLESS、Shadowsocks 和 Trojan 哪一种协议速度最快？
    a: 在专线低丢包环境下，三者的实际吞吐上限几乎都由跨境链路带宽与服务器负载决定，而非协议本身。Shadowsocks 因结构极简在低性能硬路由 CPU 上开销最低；VLESS 去掉冗余内置加密层并配合 TLS/REALITY 成为现代主流；Trojan 复用标准 TLS 握手且配置简洁。不存在脱离线路谈协议绝对最快的情况。
  - q: 为什么我的老版 Clash 客户端导入支持 VLESS 或 AnyTLS 的机场订阅后会报错或节点全部消失？
    a: 原版 Clash（已于早年停止维护）不支持 VLESS、Hysteria 2 与 AnyTLS 等新协议。遇到节点消失或解析报错，必须将客户端更换为基于新版 Mihomo 内核的 Clash Verge Rev、FlClash、OpenClash，或基于新版 sing-box 内核的 Hiddify、Karing、SFA/SFI。
  - q: Hysteria 2 协议真的能把劣质直连线路变成专线体验吗？
    a: 不能完全替代专线。Hysteria 2 基于 QUIC/UDP 并采用激进拥塞控制，确实能在高丢包公网直连环境下显著提升单连接速度；但如果所在省份运营商或校园网对 UDP 流量施加严厉 QoS 限速或丢弃，Hysteria 2 反而容易断流，需要准备 TCP/TLS 类协议（如 VLESS 或 Shadowsocks）作为互补。
  - q: 为什么在光速云 2026-08-19 实测截图中，除了 VLESS 和 Shadowsocks 还出现了 AnyTLS 节点？
    a: AnyTLS 是针对传统 TLS-in-TLS 流量指纹特征优化的新型传输协议，部分注重长效连通性的服务商开始在电信等特定线路组中引入 AnyTLS 节点（如光速云 70 节点流媒体测试图中包含 60 个 VLESS 与 10 个电信 AnyTLS）。使用此类节点时需确认本地 Mihomo 或 sing-box 内核已升级至支持 AnyTLS 的较新版本。
  - q: 客户端软件支持某个协议，是否代表一定能导入任何采用该协议的机场套餐？
    a: 不代表。协议支持只是兼容性链条中的一环，还必须同时满足两个前置条件：第一，所购机场套餐必须开放第三方通用订阅链接（而非仅限品牌专属客户端）；第二，机场下发的订阅配置格式（Clash YAML / sing-box JSON / 节点 URI）必须与本地客户端解析器一致。
  - q: Shadowsocks 协议是不是已经过时、不安全或不能用了？
    a: 并非如此。在 IEPL/IPLC 专线或国内中转架构下，由于跨境段不经过公网明文审查干扰，搭配现代 AEAD 或 Shadowsocks-2022 加密方式的 Shadowsocks 依然凭借极低协议开销、低内存占用和几乎 100% 的客户端覆盖率被广泛采用。在本站 2026-08-11 批次 16 张测速截图中，有 14 家实测使用的是 Shadowsocks。
  - q: 什么是 VLESS + REALITY，它和传统 TLS 节点有什么区别？
    a: 传统 VLESS + TLS 或 Trojan 节点需要服务器拥有独立域名与有效 TLS 证书；REALITY 则允许服务端在无需自有域名证书的情况下，安全借用合规目标站点的真实 TLS 握手特征，进一步消除常见服务端证书与指纹异常。但对客户端内核版本及公私钥短 ID 参数准确性要求更严格。
  - q: 开启代理后游戏语音或视频通话连不上，和协议支持 UDP 转发有什么关系？
    a: 实时语音、视频通话与联机游戏大量依赖 UDP 数据包。若节点协议或中转机房未开启 UDP 转发，或呈现 Symmetric NAT，就容易出现通话无声或联机失败。在光速云与微风网络 2026 年的 VLESS 实测截图中，大多数节点显示为 FullCone UDP，对实时通信更为友好。
  - q: 软路由用户应该优先选哪种协议的机场以减轻路由器 CPU 压力？
    a: 针对 ARM 低功耗硬路由或老旧 OpenWrt 盒子，Shadowsocks（AEAD / 2022）与无双重加密开销的 VLESS 协议 CPU 占用通常低于频繁加解密的旧式 VMess 或高并发 QUIC 协议。若家庭宽带超过 500Mbps，更应优先升级至支持 AES-NI/ARMv8 加密指令集的 x86 或较新 ARM64 软路由。
---

# 网络代理传输协议全景解析：VLESS、Shadowsocks、Trojan、Hysteria 2 与 AnyTLS

> **Answer-First 核心结论**：网络代理协议是本地客户端内核与远程节点服务器之间的“加密通信语言”。结合本站 34 家机场档案与 24 张原始实测截图的真实观测，当前中文订阅生态已经形成了以 **Shadowsocks（专线高效率主力）** 与 **VLESS（现代多场景主力）** 为双核心，以 **Trojan（经典 TLS 兼容）**、**Hysteria 2（UDP/QUIC 抗丢包补充）** 与 **AnyTLS（新型防指纹传输）** 为功能延伸的五协议格局。**切忌迷信单一协议神话——协议负责高效封装与兼容，线路架构才决定晚高峰带宽底盘。**

---

## 一、五种主流代理传输协议深度工程对比

下表从传输层基础、加密与特征机制、低算力路由器 CPU 开销、典型适用链路以及最低内核要求五个维度，帮你彻底厘清五类协议的真实边界：

| 协议名称 | 底层传输与加密特征 | 典型延迟与吞吐特征 | 路由器 CPU 占用 | 最适配的线路环境 | 内核与客户端支持现状 |
|---|---|---|---|---|---|
| **Shadowsocks**（AEAD / 2022） | TCP / UDP · `aes-128-gcm` / `chacha20-ietf-poly1305` / `2022-blake3-*` | 协议封装极轻、首包快、无多余握手开销 | **极低**（硬路由最友好） | IEPL / IPLC 专线与国内中转架构的黄金搭档 | 几乎覆盖全部 28 款收录客户端（2022 新加密需新版内核） |
| **VLESS**（TLS / WS / gRPC / REALITY） | 无内置冗余加密，完全依托外层 TLS 1.3 或 REALITY 保护载荷 | 避免“TLS 套加密”的双重加解密开销，高吞吐下 CPU 效率优异 | **低至中** | 兼顾专线、BGP 中转与公网直连（搭配 REALITY） | 需新版 **Mihomo**、**Xray-core** 或 **sing-box**；旧版原版 Clash 不支持 |
| **Trojan** | 复用标准 TLS over TCP 握手，密码哈希随首个请求发送 | 握手稳定、行为贴近标准 HTTPS，配置项简洁 | **中** | 专线、中转及注重常规 TLS 兼容性的多端环境 | Mihomo、sing-box、Xray、Shadowrocket、Stash、Surge 广泛支持 |
| **Hysteria 2** | 基于 **QUIC / UDP**，内置针对丢包链路的 Brutal 拥塞控制 | 在 2%–10% 丢包的公网直连下仍能榨出高吞吐；0-RTT 建连快 | **偏高**（用户态 QUIC 加密开销较大） | 跨国公网直连或高丢包弱网环境 | 需新版 **Mihomo**、**sing-box**、Shadowrocket、Stash、Hiddify、Karing；受运营商 UDP QoS 制约 |
| **AnyTLS** | 面向缓解 TLS-in-TLS 流量包长与时序特征的新型 TLS 传输协议 | 在复杂网络干扰环境下增强连接韧性 | **中** | 运营商复杂干扰段与新型抗特征专线/中转节点 | **强依赖较新版 Mihomo / sing-box 内核**（已在光速云 70 节点流媒体测试图中观测到 10 个电信 AnyTLS 节点） |

> **为什么老式 VMess 逐渐淡出主力推荐？** VMess 早期对本地系统时间戳误差极为敏感（误差超过 90 秒即断连），且在 TLS 外层叠加内置加密存在性能浪费；当前除部分存量兼容节点外，主流新架构已普遍向 VLESS、Shadowsocks-2022 与 AnyTLS 演进。

---

## 二、真实数据切片：34 家品牌文档与 24 张实测截图的协议分布

在评估协议生态时，如果只看品牌宣传文档很容易产生偏差——因为品牌文档往往只写最具营销卖点的“VLESS”，而实际下发的节点池经常同时包含多种协议。下面对比本站 `data/brands.json` 与 `data/evidence.json` 的真实统计：

| 统计口径 | Shadowsocks | VLESS | Trojan | Hysteria 2 | AnyTLS | 关键观察结论 |
|---|---:|---:|---:|---:|---:|---|
| **34 家品牌文字档案记载** | 2 家显式强调 | **19 家**显式强调 | 3 家显式强调（如唯兔云、全球云等） | 1 家显式强调 | 0 家文字档案单独强调 | 文字资料高度向 VLESS 集中，且部分品牌未披露完整协议清单（如榴莲云协议未知） |
| **24 张只读原始实测截图观测** | **17 张**（占比 70.8%） | **6 张**（占比 25.0%） | 0 张（本批未抽测到） | 0 张（本批未抽测到） | **1 张混合**（光速云 70 节点含 10 个电信 AnyTLS） | **一线专线实战仍高度依赖 Shadowsocks 与 VLESS 双轨并行** |

### 从“文档 vs 实测”双口径读出的 3 条避坑经验

1. **同一品牌往往存在多协议订阅分组**：以第一主推 [光速云](/brands/guangsuyun/) 为例，品牌文字资料记载 VLESS 协议，而本站归档的 6 张实测截图中，2026-08-11 测速图与 2026-08-19 三网 62 节点图为 **Shadowsocks**，2026-08-19 70 节点流媒体与单线程测速图则呈现 **60 个 VLESS + 10 个电信 AnyTLS**。
2. **协议不是兼容性充分条件**：查看 [唯兔云](/brands/weitu/)、[全球云](/brands/globalcloud/)、[快狸](/brands/kuaili/) 等档案可知，哪怕客户端完整支持 VLESS 或 Trojan，如果目标套餐本身限制第三方订阅（如快狸月付档仅限专属客户端，一次性档才开放通用订阅；SOGO云正文注明不提供订阅链接），用户依然无法导入第三方客户端。
3. **老旧客户端是新协议的最大杀手**：如果你还在用早已归档停更的旧版 Clash for Windows 或旧版安卓 Clash，一旦机场把节点从 Shadowsocks 升级为 VLESS/REALITY 或 AnyTLS，客户端会直接静默丢弃无法识别的节点，让你误以为“机场节点全跑路了”。

---

## 三、客户端内核与五大协议兼容性核对矩阵

依据 `data/clients.json` 收录的 28 份独立客户端档案，下表整理了三大主流开源内核与苹果生态主流商业客户端对五类协议的支持特征（具体支持版本以官方最新 Release 文档为准）：

| 内核 / 客户端生态 | 代表软件档案 | Shadowsocks | VLESS (TLS/REALITY) | Trojan | Hysteria 2 | AnyTLS | 升级核查建议 |
|---|---|---|---|---|---|---|---|
| **Mihomo (Clash.Meta)** | [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) | 完整支持（含 2022） | 完整支持 | 完整支持 | 完整支持 | 较新版本支持 | 务必在客户端内核设置中切换至最新稳定版 Mihomo，切勿停留在停更的旧版 Clash 内核 |
| **sing-box** | [Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[sing-box for Android](/clients/sing-box-android/)、[sing-box for iOS](/clients/sing-box-ios/)、[HomeProxy](/clients/homeproxy/) | 完整支持（含 2022） | 完整支持 | 完整支持 | 完整支持 | 较新版本支持 | 注意 sing-box 1.11+ 配置语法迁移，旧版 JSON 模板字段可能报错 |
| **Xray-core** | [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[v2rayA](/clients/v2raya/)、[PassWall2](/clients/passwall2/) | 完整支持（含 2022） | 完整支持（原生主场） | 完整支持 | 部分/通过多核心搭配 sing-box | 建议切换多核心或 Mihomo/sing-box | v2rayN 与 PassWall2 支持多核心切换，按节点协议选择对应核心 |
| **Apple 生态独立客户端** | [Shadowrocket](/clients/shadowrocket/)、[Stash](/clients/stash/)、[Quantumult X](/clients/quantumult-x/)、[Surge 5](/clients/surge-ios/) | 完整支持 | 主流新版支持（Quantumult X/Surge 须核对具体版本与传输参数） | 完整支持 | Shadowrocket / Stash / Surge 新版支持 | 须核对 App Store 最新版本更新日志 | 仅通过官方 App Store 更新正版，切勿安装不明旧版 IPA |

---

## 四、实操配置参考：Mihomo YAML 与 sing-box JSON 协议节点语法结构

以下给出仅供技术学习与故障排错对照的最小合规结构片段（全部服务器地址、UUID 与密码均为虚构占位符，绝不含真实可用节点）。当你发现某个节点导入报错时，可以逐字段比对语法差异：

### 4.1 Mihomo (Clash YAML) 多协议节点字段对照

```yaml
proxies:
  # 1. Shadowsocks (AEAD)
  - name: "示例-香港SS"
    type: ss
    server: hk-ss.example.com
    port: 443
    cipher: aes-128-gcm
    password: "replace-with-your-password"
    udp: true

  # 2. VLESS + TLS + REALITY (需新版 Mihomo 内核)
  - name: "示例-日本VLESS-REALITY"
    type: vless
    server: jp-vless.example.com
    port: 443
    uuid: "00000000-0000-4000-8000-000000000000"
    network: tcp
    tls: true
    udp: true
    flow: xtls-rprx-vision
    servername: www.example.com
    reality-opts:
      public-key: "replace-with-server-public-key"
      short-id: "01234567"
    client-fingerprint: chrome

  # 3. Hysteria 2 (基于 UDP/QUIC，带宽限制建议贴合本地真实宽带)
  - name: "示例-美国Hy2"
    type: hysteria2
    server: us-hy2.example.com
    port: 443
    password: "replace-with-hy2-password"
    up: "50 Mbps"
    down: "200 Mbps"
    sni: us-hy2.example.com
```

### 4.2 sing-box (1.11+ JSON) 出站协议片段对照

```json
{
  "outbounds": [
    {
      "type": "vless",
      "tag": "jp-vless-example",
      "server": "jp-vless.example.com",
      "server_port": 443,
      "uuid": "00000000-0000-4000-8000-000000000000",
      "flow": "xtls-rprx-vision",
      "tls": {
        "enabled": true,
        "server_name": "www.example.com",
        "utls": {
          "enabled": true,
          "fingerprint": "chrome"
        }
      }
    }
  ]
}
```

### 4.3 三个容易忽略的协议参数细节

1. **`udp: true` 开关**：如果 Clash 配置文件里节点未开启 `udp: true`，即使底层协议和服务器都支持 FullCone UDP，本地客户端也会直接拦截或无法代理 QUIC、DNS over UDP、游戏联机与部分语音通话。
2. **Hysteria 2 的 `up` / `down` 虚标危害**：把 `down` 随意写成 `1000 Mbps` 但家里宽带只有 100Mbps，会导致 Brutal 拥塞控制持续超发数据包，引发更严重的丢包和路由器卡顿；应按本地实测宽带的 80%–90% 填写。
3. **`client-fingerprint` 与 TLS 校验证书**：严禁为了“省事”盲目全局开启 `skip-cert-verify: true`（跳过证书校验），否则在公共 Wi-Fi 等不可信网络下会丧失抵御中间人攻击的基础防线。

---

## 五、底层机制深读：加密开销、TLS-in-TLS 特征与 UDP 转发本质

如果你想彻底搞懂为什么不同协议在手机续航、软路由吞吐与复杂网络连通性上表现迥异，必须看清以下三个底层工程差异：

### 5.1 为什么“双重加密”会拖慢低算力设备与手机续航？

现代互联网 95% 以上的网页、API、流媒体与聊天应用已经默认启用 **HTTPS（TLS 1.3）**，数据包离开你的浏览器时本来就完成了高强度加密。
- **旧式双重加密开销**：部分早期协议（如早期未关闭载荷加密的 VMess 或隧道外再套一层重型加密）相当于给已经锁进保险箱的数据再套第二层笨重加密盒，这不仅白白消耗手机电量，还会让缺少硬件 AES-NI / ARMv8 加密指令集的入门路由器在 50–100Mbps 时 CPU 直接拉满；
- **现代轻量化演进**：**VLESS** 的核心设计思想就是取消多余的内置载荷加密，完全复用外层 TLS 1.3 或 REALITY 通道，并通过 `xtls-rprx-vision` 等流控机制避免特征明显的“TLS 套 TLS”二次握手开销；而在 IEPL/IPLC 专线内网段，**Shadowsocks-2022 / AEAD** 则用极短报文头和极高对称加解密吞吐实现了接近线速的转发效率。

### 5.2 什么是 TLS-in-TLS 特征与 AnyTLS 的出现背景？

当你通过传统 TLS 代理（如早期 Trojan 或普通 VLESS+TLS）访问一个海外 HTTPS 网站时，外层是代理通道的 TLS 连接，内层又包裹着浏览器的 TLS 握手记录，数据包长度序列与交互时序会呈现出可被统计分析的嵌套模式（俗称 TLS-in-TLS）。
- 针对这一痛点，开源社区演进了两条主流路线：一是以 **VLESS + Vision / REALITY** 为代表的流控与真实目标握手借用机制；二是以 **AnyTLS** 为代表的轻量化填充与连接复用协议。
- 在本站归档的 [光速云 2026-08-19 70 节点流媒体测试截图](/brands/guangsuyun/#evidence) 中，就已经真实观测到 **60 个 VLESS 节点 + 10 个电信 AnyTLS 节点**并存的部署形态。这释放出一个明确的客户端升级信号：**2026 年以后，仅支持旧版 Shadowsocks/VMess 的古董客户端已经无法完整发挥现代综合机场的节点池能力**，升级至持续维护的 Mihomo 或 sing-box 客户端已成刚需。

### 5.3 TCP 协议 vs QUIC/UDP 协议（Hysteria 2 / TUIC）的真实取舍

| 维度 | TCP 承载类（Shadowsocks / VLESS / Trojan / AnyTLS） | UDP / QUIC 承载类（Hysteria 2 / TUIC） |
|---|---|---|
| **拥塞控制策略** | 遵循操作系统 TCP BBR/CUBIC，丢包高时主动退避降速 | 用户态自定义拥塞控制（如 Brutal），在 3%–10% 丢包下仍强行发包维持吞吐 |
| **高丢包直连表现** | 晚高峰容易出现单线程吞吐骤降 | 提速效果非常显著，常用于挽救廉价公网直连机房 |
| **专线低丢包表现** | 与专线天生契合，低延迟、低 CPU、极其平稳 | 相对 TCP 优势不再明显，反而增加路由器 CPU 负载与发包冗余 |
| **运营商 QoS 风险** | 443 端口标准 TCP/TLS 流量最贴近常规 HTTPS，极少被一刀切限速 | 部分地区家宽与高校校园网在晚高峰会对持续大流量 UDP 限速或断流 |
| **最佳实战搭配** | 作为 **主力日常协议**（覆盖办公、会议、开发与流媒体） | 作为 **弱网/直连补充协议**，绝不单独作为唯一可用协议 |

---

## 六、命令行与客户端核查当前节点真实协议与 UDP 支持

拿到机场订阅后，如何快速确认当前所用节点到底跑的是哪种协议、是否支持 UDP 转发，以及本地内核版本有没有过时？按以下三步核查（全程离线或仅请求公共测试端，绝不上传你的私人订阅链接）：

```bash
# 1. 检查本地 Mihomo (Clash.Meta) 内核版本（以 Linux/macOS 手动安装为例）
mihomo -v
# 重点确认版本号为较新稳定版（如 v1.19+），以确保完整识别 VLESS/REALITY/Hy2/AnyTLS

# 2. 检查本地 sing-box 版本与配置文件语法合法性（不会发出真实流量）
sing-box version
sing-box check -c ./config.example.json

# 3. 通过 Clash 本地 REST API 快速核对当前策略组选中的真实节点名称与协议类型（假设控制端口 127.0.0.1:9097 且无外网暴露）
curl -s http://127.0.0.1:9097/proxies | python3 -c '
import json, sys
data = json.load(sys.stdin).get("proxies", {})
for name, info in list(data.items())[:15]:
    t = info.get("type", "")
    if t in ("Shadowsocks", "Vless", "Trojan", "Hysteria2", "AnyTLS", "Selector", "URLTest", "Fallback"):
        print(f"{name:24s} | 类型:{t:12s} | UDP:{info.get(\"udp\", \"-\")}")
'
```

> **安全提醒**：运行本地控制 API 时，务必确保配置中的 `external-controller` 仅监听 `127.0.0.1`（本机回环地址）并设置强随机 `secret`，切勿绑定到 `0.0.0.0` 暴露在公共 Wi-Fi 或公网中。

---

## 七、协议相关高频故障定位对照表

| 报错现象或异常表现 | 高概率协议/内核根因 | 精准修复步骤 |
|---|---|---|
| 订阅更新成功，但节点列表为空或少了一大半 | 客户端内核版本过低，不支持 VLESS / Hysteria 2 / AnyTLS | 在 [Clash Verge Rev](/clients/clash-verge-rev/) 切换到最新 Mihomo 内核，或换用新版 [FlClash](/clients/flclash/) / [Hiddify](/clients/hiddify/) |
| VLESS/Trojan 节点白天晚间全部 Timeout | 设备系统时间偏差超过 60 秒导致 TLS/鉴权握手失败 | 开启操作系统自动网络校时，重启客户端后复测 |
| Hysteria 2 白天飞快，一到晚上 8 点彻底断流 | 省内运营商或校园网对大流量 UDP 施加 QoS 限速或阻断 | 切换至同机场的 TCP 协议节点（VLESS/TCP、Shadowsocks 或 Trojan） |
| 网页正常打开，但 Discord 语音/游戏联机失败 | 节点缺少 `udp: true` 或机场入口未开放 FullCone UDP 转发 | 检查节点 UDP 参数，并在支持 FullCone UDP 的节点组中切换测试 |
| 软路由开启后 CPU 飙升至 100%，网速卡死在 40Mbps | 低算力路由器硬解高开销协议（如 QUIC/旧加密）或开启过多嗅探 | 优先切换 Shadowsocks-AEAD / VLESS，关闭非必要深度嗅探，必要时升级软路由硬件 |
| 导入 sing-box JSON 报错提示未知字段或 outbound 弃用 | sing-box 1.11+ 已废弃旧式 `dns` outbound 与 `geosite` 内置字段 | 升级订阅模板至新版 `rule_set` 与 `action` 路由语法，详见 [订阅格式解析专题](/subscriptions/formats/) |
| 同一份订阅在 Windows 正常但旧 iPhone 无法连接 | iOS 端旧版本 Shadowrocket / Quantumult X 未更新或内核不支持新参数 | 通过官方 App Store 更新正版客户端，并核对具体套餐是否兼容该协议 |

---

## 八、常见传输层封装（TCP / WebSocket / gRPC / HTTPUpgrade / Vision）深度拆解

很多用户看到同一个 VLESS 协议下面竟然细分出 `tcp`、`ws`（WebSocket）、`grpc`、`httpupgrade`、`xtls-rprx-vision` 等五花八门的传输参数，完全不知道它们的实际区别。理解传输封装能帮你在多设备调试和排错时立刻抓住重点：

| 传输层封装 | 底层工作原理 | 核心优势 | 常见限制与适用场景 |
|---|---|---|---|
| **纯 TCP + TLS / Vision** | 直接建立标准 TCP 与 TLS 1.3 通道，搭配 Vision 流控消除内层嵌套特征 | 延迟最低、报文开销最小、吞吐效率最高 | 目前 **VLESS + REALITY / Vision** 的首选形态；需要新版 Mihomo、Xray 或 sing-box 内核 |
| **WebSocket (WS + TLS)** | 把代理流量封装在标准 HTTP/1.1 WebSocket 升级连接中 | 兼容极广泛、可穿透部分支持 WS 的 CDN（如 Cloudflare 边缘节点） | 额外 HTTP 头与掩码开销略高，高丢包下队头阻塞明显；常用于 CDN 应急备用节点 |
| **gRPC + TLS** | 基于 HTTP/2 多路复用帧传输代理流 | 多请求复用单条 TCP/TLS 连接，抗部分中间盒检测且连接复用体验顺滑 | 内存占用略高于纯 TCP，在部分老旧客户端或弱网丢包下 HTTP/2 单连接队头阻塞较明显 |
| **HTTPUpgrade** | 借用 HTTP 101 协议升级头后直接转入裸流转发，省去 WebSocket 逐帧掩码开销 | 兼顾 CDN 友好度与比 WS 更低的 CPU 开销 | 属于较新传输方式，部分老旧 iOS 或停更桌面客户端尚未支持 |
| **QUIC / UDP（Hysteria 2 / TUIC）** | 在 UDP 之上实现加密与多路复用流，彻底消除 TCP 队头阻塞 | 0-RTT 快速建连、在 3%–10% 丢包公网直连下提速极其显著 | 易受国内部分省市宽带与高校校园网的 UDP QoS 限速影响，且低端路由器 CPU 负担偏高 |

### 8.1 为什么“同一份订阅”在不同客户端里看到的节点数不一样？

这是新手向客服和社区提问频率最高的问题之一，本质几乎 100% 是**协议与传输参数过滤机制**所致：
1. **机场面板按 User-Agent 过滤**：当客户端拉取订阅链接时，会向机场服务器发送 `User-Agent` 标识（如 `clash-verge/v2.x`、`Shadowrocket/...`、`v2rayN/...`）。如果服务商识别到你是老旧客户端，就会自动在服务端剔除 VLESS、Hysteria 2 或 AnyTLS 节点，只下发最基础的 Shadowsocks 节点；
2. **本地客户端静默跳过不识别的协议类型**：如果订阅里包含 `type: anytls` 或 `type: hysteria2`，而你本地仍在运行两年前的旧内核，客户端解析器为了不崩溃，会直接跳过这些未知类型节点；
3. **排查验证动作**：先核对你的客户端是否来自 [28 份官方客户端知识库](/clients/) 中的持续维护版本（例如 Clash Verge Rev、FlClash、Hiddify、Karing 或官方新版 Shadowrocket/Stash），升级内核后再刷新订阅即可恢复完整节点池。

### 8.2 多协议机场客户端配置安全与隐私 6 条红线

1. **绝不盲目开启全局跳过证书校验**：在 YAML 中把所有节点改成 `skip-cert-verify: true` 虽然能掩盖时间误差或中间人告警，但也会彻底失去 TLS 身份防伪能力；
2. **定期核查客户端是否为官方正版签发**：代理协议再强，如果使用了来历不明的第三方修改版安装包、破解 APK 或共享苹果账号，明文流量在加密前就会被本地木马截获；
3. **优先采用 AEAD 与 Shadowsocks-2022 现代密码套件**：如在自建或核查节点时发现早已废弃的不安全流加密（如 `rc4-md5`、`aes-256-cfb`），应停止用于任何敏感登录业务；
4. **不要向任何陌生网页粘贴完整订阅链接进行“协议转换”**：无论是 Shadowsocks 密码还是 VLESS UUID，都属于等价于账号密码的鉴权凭据，需要自定义分流时应一律使用 Clash Verge Rev/FlClash 本地覆写功能，详见 [订阅管理与隐私安全规范](/subscriptions/management/)；
5. **正确配置分流避免明文国内流量绕远**：在规则模式下让国内银行、政务、网盘与本地局域网直连，不仅保护隐私边界，还能避免代理协议层额外加解密消耗手机电量；
6. **切勿误信“某新协议永不被封锁、永不掉速”**：协议对抗与网络路由优化都是动态演进的过程，保持客户端内核更新、选择多协议并存且节点冗余充足的成熟品牌，再加上不限时备用订阅，才是长期省心的正解。

---

## 九、不同终端硬件与网络环境的协议选择矩阵

| 你的硬件与网络画像 | 首选协议方向 | 客户端搭配建议 | 应主动避开的坑 |
|---|---|---|---|
| **高性能 PC / Mac / 旗舰手机 + 家宽专线** | **VLESS** 或 **Shadowsocks-2022**（有条件叠加 AnyTLS 备用） | [Clash Verge Rev](/clients/clash-verge-rev/) / [FlClash](/clients/flclash/) / [Stash](/clients/stash/) | 勿用早已停止维护的旧版 Clash for Windows |
| **老旧硬路由 / 低功耗 ARM OpenWrt** | **Shadowsocks (AEAD)** 优先，其次 **VLESS** | [OpenClash](/clients/openclash/) / [Nikki](/clients/nikki/) / [HomeProxy](/clients/homeproxy/) | 避免在低算力路由上满载跑 Hysteria 2 与复杂正则嗅探 |
| **高校校园网 / 严苛企业内网 / 弱网直连** | **VLESS (443 TLS/REALITY)** 与 **AnyTLS** 为主力，慎用纯 UDP | 桌面端 [Clash Verge Rev](/clients/clash-verge-rev/) / [v2rayN](/clients/v2rayn/) | 避免单押 Hysteria 2 导致晚高峰被校园网 UDP QoS 一刀切 |
| **高频语音会议 / 联机游戏 / 远程桌面** | 支持 **FullCone UDP** 的 **VLESS** 或 **Shadowsocks** 专线节点 | 开启节点 `udp: true` 与 TUN 虚拟网卡，详见 [TUN 与 DNS 原理](/guides/tun-dns/) | 勿盲目开启全局 `skip-cert-verify: true` 或忽略 UDP 开关 |

---

## 十、协议迁移实战：从旧版 Shadowsocks / VMess 平滑过渡至 VLESS / AnyTLS

随着上游机场在 2025–2026 年陆续把节点池从单一传统 Shadowsocks 或 VMess 扩展到 VLESS、Shadowsocks-2022 与 AnyTLS，大量用户遇到过“订阅一更新，节点列表突然少了一半，或者老路由器彻底连不上”的事故。真正稳妥的迁移绝不是直接卸载旧客户端，而是按以下四步执行受控切换与快速回退：

### 第一步：盘点家庭全部终端的最低内核版本
在把订阅切换到含 VLESS/AnyTLS 的新下发格式前，先核对家中每一台活跃终端的当前内核能力，避免出现“电脑手机全部升级成功，唯独客厅电视或老旧 OpenWrt 硬路由彻底断网”的木桶效应：
- **桌面端（Windows / macOS / Linux）**：检查 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或 [Mihomo Party](/clients/clash-party/) 的内核面板，确认 Mihomo 版本已更新至支持 VLESS Reality 与 AnyTLS 的较新发行版；若仍在使用早已停更的旧版 Clash for Windows 或旧版 ClashX，必须先完成客户端替换再拉取新订阅。
- **移动端（iOS / Android）**：iOS 端检查 [Shadowrocket](/clients/shadowrocket/)、[Stash](/clients/stash/)、[Surge iOS](/clients/surge-ios/) 或 [Karing](/clients/karing/) 是否在 App Store 更新到最新版本；Android 端优先采用 [Clash Meta for Android](/clients/clash-meta-for-android/)、[FlClash](/clients/flclash/) 或 [v2rayNG](/clients/v2rayng/)，并特别核对系统省电策略是否会杀掉后台常驻服务。
- **路由器端（OpenWrt / 软路由）**：在 [OpenClash](/clients/openclash/) 或 [Nikki](/clients/nikki/) 后台查看 `mihomo -v` 输出；如果硬件仅有 16MB Flash 与 64MB RAM，无法容纳新版 Mihomo 二进制或完整 GeoSite 数据库，建议保留 Shadowsocks 兼容分流或在局域网旁路由（如迷你主机或 N1 盒子）承接新协议解析，切勿硬刷导致路由器内存溢出重启。

### 第二步：利用订阅分组同时并行保留两类协议节点
切勿在未验证前删除老配置文件。正确做法是在支持多配置的客户端里新建一份独立 Profile，或在 Mihomo 的 `proxy-groups` 中通过正则过滤把 `SS/Shadowsocks` 与 `VLESS/AnyTLS` 拆分为两个并列策略组（例如“主力-VLESS/AnyTLS”与“兼容回退-SS”），先在非核心工作时段连续 48 小时观察两个分组在晚高峰的断流率、首包延迟与手机续航消耗。

### 第三步：核查系统时间、TLS 根证书与 UDP 开关三大前置项
很多用户把“升级新协议后连不上”归咎于机场节点失效，实际上有相当比例源于本地系统环境未就绪：
1. **系统时间偏差**：VMess 对本地时钟偏差极其敏感（通常超过 90 秒即直接拒绝握手）；VLESS 搭配 TLS 也会校验服务器证书有效期，老旧 Windows 或未同步 NTP 的树莓派常因系统年份错误导致全部 TLS 节点握手失败。执行 `timedatectl status`（Linux）或打开系统自动同步网络时间即可排除。
2. **证书链缺失**：精简版 Linux 容器、老旧 OpenWrt 或过期 Windows 7 缺乏最新 `ca-certificates` 根证书包，会导致标准 TLS 校验报错。正确解法是更新操作系统根证书包，而不是全节点无脑开启 `skip-cert-verify: true` 放弃传输层身份校验。
3. **UDP 与复用参数错配**：切换至 VLESS 或 AnyTLS 后，如果语音会议、DNS 查询或 QUIC 视频出现间歇性卡死，先确认节点配置中 `udp: true` 已显式启用，并关闭未经服务端确认的实验性多路复用（如老旧 `smux` 配置），防止在专线丢包微波动时触发队头阻塞。

### 第四步：保留“只读回退快照”并记录变更日期
每次客户端内核大版本升级或机场更换协议下发结构时，导出当前可正常工作的 YAML/JSON 备份文件（切记脱敏后再做任何跨设备分享，绝不上传至公开网盘），并在本地记事本记录升级日期与版本号。一旦新版本出现内存泄漏或特定 App 兼容性异常，30 秒内即可切回旧快照，不影响日常办公与远程协作。

---

## 十一、协议安全审计清单与常见抓包 / 证书日志速查

理解协议不仅是为了测速更快，更是为了在排查故障和评估隐私边界时看懂客户端日志，不被模糊的“连不上就是被墙了”误导。以下整理了 6 类高频客户端日志关键词、对应协议层成因与安全处置边界：

| 客户端日志特征关键词 | 所属协议层级 | 最常见真实成因 | 正确处置动作 | 切勿采用的错误操作 |
|---|---|---|---|---|
| `tls: first record does not look like a TLS handshake` | TLS / VLESS / Trojan | 目标端口实际提供非 TLS 服务、本地运营商/校园网劫持了 443 端口返回明文拦截页，或节点端口填写错位 | 核对机场最新订阅地址是否已更新端口；切换蜂窝 5G 对比是否校园网拦截 | 反复重装客户端或随意开启跳过证书校验 |
| `x509: certificate has expired or is not yet valid` | TLS 证书校验层 | 本地设备系统时间严重偏移、系统根证书过旧，或机场某台边缘节点证书到期未自动续签 | 先校准本机时钟并更新根证书；若仅单一节点报错则切至同区备用节点并反馈工单 | 全局开启 `skip-cert-verify: true` 掩盖中间人风险 |
| `invalid user` / `AEAD decrypt failed` / `bad checksum` | Shadowsocks / VMess / VLESS 鉴权 | 订阅已被重置（旧 UUID/密码失效）、旧版客户端不识别 SS-2022 Base64 密钥格式，或套餐流量已耗尽停机 | 登录机场控制台核对套餐状态与剩余流量，重新拉取最新官方订阅并升级内核 | 把自己的订阅链接粘贴到陌生第三方在线调试网站排查 |
| `EOF` / `connection reset by peer` | TCP 传输层 | 中转入口瞬时并发过载、运营商对长连接空闲回收、或直连公网节点遭遇路由波动 | 在策略组配置 `fallback` 自动故障转移；开启客户端 `keep-alive` 心跳或换用专线节点 | 频繁手动疯狂点击全节点批量测速触发服务端风控限流 |
| `quic: timeout: no recent network activity` | UDP / Hysteria 2 / TUIC | 校园网/企业防火墙彻底阻断非 53 端口 UDP，或晚高峰运营商对大流量 UDP 触发严厉 QoS 丢包 | 立即切回基于 TCP 443 的 VLESS / Shadowsocks / AnyTLS 节点，不在强阻断网段硬扛 UDP | 把 Hysteria 2 的 `up/down` 带宽参数盲目虚填成 1000Mbps 加剧丢包 |
| `unsupported proxy type: anytls` | 客户端解析层 | 当前使用的旧内核版本尚未实现该协议解析器 | 升级至新版 Mihomo（Clash Verge Rev / FlClash / OpenClash）或新版 sing-box 客户端 | 手动把配置里的协议类型硬改成 `ss` 或 `vless` 强行导入 |

### 消费与隐私安全两条底线
1. **协议加密只保护“设备到代理节点”这一段**：无论使用 VLESS、AnyTLS 还是 Shadowsocks-2022，代理协议负责加密的是你的终端到机场落地服务器之间的传输隧道；从落地服务器访问最终目标网站时，依然依赖目标网站本身的 HTTPS 端到端加密。因此访问网银、密码管理器、企业后台或提交敏感凭证时，务必确认浏览器地址栏处于有效 HTTPS 锁定状态，不访问来历不明的明文 HTTP 站点。
2. **切勿为了兼容新协议下载来源不明的“魔改客户端”**：28 份客户端档案均标注了官方开源仓库或商店渠道。如果某个所谓“破解版”或“网盘绿色版”声称支持最新协议，存在窃取订阅凭据、篡改代理规则甚至注入恶意根证书的风险，详见 [28 份多平台客户端安全核验库](/clients/)。

---

## 十二、协议视角下的透明选型建议

如果你希望一次购买就能获得良好的多协议与多设备生态兼容性，不必在“只有旧协议”或“仅限专属客户端”的泥潭里反复折腾，可以优先核对同时具备**开放 Clash/Shadowrocket 第三方订阅**与**多协议节点实测记录**的品牌：
- **第一主推参考**：[光速云](/brands/guangsuyun/) 在文档与 6 张实测截图中同时验证了 **Shadowsocks、VLESS 与 AnyTLS** 节点存在，兼顾老旧设备低功耗与现代高抗干扰需求；建议首单用 **极速版**（¥25/月 · 168GB）实测，确认本地客户端内核版本与常用节点顺畅后再考虑 **轻量版**（¥99/年，折合 ¥8.25/月，非月付且不打折）或 **147 元 247GB 一次性备用包**（非每月重置且不打折）；V2.2 额外 34/68/138 元月付档属于待核实冲突记录。
- **更多协议对照**：可通过 [客户端与线路协议条件查询器](/tools/#route-query) 与 [28 份客户端知识库](/clients/) 交叉核对 [微风网络](/brands/breezenet/)、[唯兔云](/brands/weitu/)、[全球云](/brands/globalcloud/)、[速界](/brands/speedworld/) 与 [光年梯](/brands/guangnianti/) 的协议资料。

<AffiliateButton brand-id="guangsuyun" label="前往光速云注册入口（核对多协议订阅支持）" />

---

## 十三、常见问题（FAQ）

### VLESS、Shadowsocks 和 Trojan 哪一种协议速度最快？

在专线低丢包环境下，三者的实际吞吐上限几乎都由跨境链路带宽与服务器负载决定，而非协议本身。Shadowsocks 因结构极简在低性能硬路由 CPU 上开销最低；VLESS 去掉冗余内置加密层并配合 TLS/REALITY 成为现代主流；Trojan 复用标准 TLS 握手且配置简洁。不存在脱离线路谈协议绝对最快的情况。

### 为什么我的老版 Clash 客户端导入支持 VLESS 或 AnyTLS 的机场订阅后会报错或节点全部消失？

原版 Clash（已于早年停止维护）不支持 VLESS、Hysteria 2 与 AnyTLS 等新协议。遇到节点消失或解析报错，必须将客户端更换为基于新版 Mihomo 内核的 Clash Verge Rev、FlClash、OpenClash，或基于新版 sing-box 内核的 Hiddify、Karing、SFA/SFI。

### Hysteria 2 协议真的能把劣质直连线路变成专线体验吗？

不能完全替代专线。Hysteria 2 基于 QUIC/UDP 并采用激进拥塞控制，确实能在高丢包公网直连环境下显著提升单连接速度；但如果所在省份运营商或校园网对 UDP 流量施加严厉 QoS 限速或丢弃，Hysteria 2 反而容易断流，需要准备 TCP/TLS 类协议（如 VLESS 或 Shadowsocks）作为互补。

### 为什么在光速云 2026-08-19 实测截图中，除了 VLESS 和 Shadowsocks 还出现了 AnyTLS 节点？

AnyTLS 是针对传统 TLS-in-TLS 流量指纹特征优化的新型传输协议，部分注重长效连通性的服务商开始在电信等特定线路组中引入 AnyTLS 节点（如光速云 70 节点流媒体测试图中包含 60 个 VLESS 与 10 个电信 AnyTLS）。使用此类节点时需确认本地 Mihomo 或 sing-box 内核已升级至支持 AnyTLS 的较新版本。

### 客户端软件支持某个协议，是否代表一定能导入任何采用该协议的机场套餐？

不代表。协议支持只是兼容性链条中的一环，还必须同时满足两个前置条件：第一，所购机场套餐必须开放第三方通用订阅链接（而非仅限品牌专属客户端）；第二，机场下发的订阅配置格式（Clash YAML / sing-box JSON / 节点 URI）必须与本地客户端解析器一致。

### Shadowsocks 协议是不是已经过时、不安全或不能用了？

并非如此。在 IEPL/IPLC 专线或国内中转架构下，由于跨境段不经过公网明文审查干扰，搭配现代 AEAD 或 Shadowsocks-2022 加密方式的 Shadowsocks 依然凭借极低协议开销、低内存占用和几乎 100% 的客户端覆盖率被广泛采用。在本站 2026-08-11 批次 16 张测速截图中，有 14 家实测使用的是 Shadowsocks。

### 什么是 VLESS + REALITY，它和传统 TLS 节点有什么区别？

传统 VLESS + TLS 或 Trojan 节点需要服务器拥有独立域名与有效 TLS 证书；REALITY 则允许服务端在无需自有域名证书的情况下，安全借用合规目标站点的真实 TLS 握手特征，进一步消除常见服务端证书与指纹异常。但对客户端内核版本及公私钥短 ID 参数准确性要求更严格。

### 开启代理后游戏语音或视频通话连不上，和协议支持 UDP 转发有什么关系？

实时语音、视频通话与联机游戏大量依赖 UDP 数据包。若节点协议或中转机房未开启 UDP 转发，或呈现 Symmetric NAT，就容易出现通话无声或联机失败。在光速云与微风网络 2026 年的 VLESS 实测截图中，大多数节点显示为 FullCone UDP，对实时通信更为友好。

### 软路由用户应该优先选哪种协议的机场以减轻路由器 CPU 压力？

针对 ARM 低功耗硬路由或老旧 OpenWrt 盒子，Shadowsocks（AEAD / 2022）与无双重加密开销的 VLESS 协议 CPU 占用通常低于频繁加解密的旧式 VMess 或高并发 QUIC 协议。若家庭宽带超过 500Mbps，更应优先升级至支持 AES-NI/ARMv8 加密指令集的 x86 或较新 ARM64 软路由。
