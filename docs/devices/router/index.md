---
title: OpenWrt 路由器与家庭网络专题
seoTitle: OpenWrt软路由机场订阅指南：OpenClash、PassWall2、Nikki与HomeProxy工程实战｜clash订阅云
h1: OpenWrt 路由器与家庭局域网代理订阅指南
breadcrumbTitle: OpenWrt 路由器与家庭网络专题
description: 面向家庭网关与软路由用户，系统拆解 OpenClash、PassWall2、Nikki、HomeProxy 四大 OpenWrt 插件的内核与防火墙门槛，提供 opkg/apk 与 firewall4 预检命令、主旁路由拓扑权衡、第三方通用订阅品牌筛选清单及游戏机与电视 Fake-IP 绕过 YAML 配置。
schemaType: TechArticle
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faqItems:
  - q: OpenWrt 路由器可以直接安装机场的专属客户端吗？
    a: 通常不能。绝大多数机场提供的专属客户端仅面向 Windows、macOS、Android 或 iOS 桌面与移动系统，无法在 OpenWrt 路由器上运行。软路由部署 OpenClash、PassWall2、Nikki 或 HomeProxy 时，必须提前确认目标机场及具体套餐开放标准 Clash YAML 或 sing-box/通用订阅链接。
  - q: OpenClash、PassWall2、Nikki 和 HomeProxy 应该优先选哪一款？
    a: 选型核心取决于固件版本、CPU 架构与订阅格式。传统 OpenWrt 23.05 及 Clash YAML 用户通常优先考虑 OpenClash；运行 OpenWrt 24.10 及以上且具备 Linux 5.13+ 内核与 firewall4 的用户可评估原生 Mihomo 透明代理插件 Nikki；ImmortalWrt 的 ARM64/AMD64 设备偏好 sing-box 原生生态可选 HomeProxy；需要多核心切换与直观局域网访问控制则可考察 PassWall2。
  - q: 为什么 SOGO云 宣传提及主流软路由，本站仍提示不要当作标准 Clash 订阅购买？
    a: 根据本资料库收录原文，SOGO云 虽在产品介绍中提及四大系统及主流软路由，但正文同时明确注明不提供订阅链接，且路由器具体适配方式未给出完整技术细节。在未获得官方明确部署文档前，切勿将其视为可直接导入 OpenClash 或 Nikki 的标准通用订阅。
  - q: 快狸的月付套餐能导入 OpenClash 或 HomeProxy 吗？
    a: 不能。根据本资料库核对记录，快狸的 Clash 与 Shadowrocket 第三方订阅支持仅限一次性套餐，常规月付档位仅限自研客户端使用，且当前资料库尚未收录其对应一次性套餐的完整价格表，因此不建议以月付档作为软路由主力订阅。
  - q: OpenWrt 23.05 固件可以直接安装最新版 Nikki 吗？
    a: 不能直接保证兼容。本次核对的 Nikki 官方仓库 README 明确列出前置条件为 OpenWrt 不低于 24.10、Linux 内核不低于 5.13 且基于 firewall4 防火墙架构。若设备仍停留在 OpenWrt 23.05 或旧版 iptables 防火墙，应先升级固件或改用适配当前固件版本的插件，并提前备份配置。
  - q: 家庭网络部署代理应该选主路由一体方案还是旁路由方案？
    a: 若你拥有性能充裕的 x86_64 或高性能 ARM64 路由器，且具备故障恢复能力，主路由一体模式最简洁且不存在非对称路由问题；若你不希望软路由重启或折腾导致全家断网、或者需要保留原厂主路由无线覆盖，则建议采用旁路由架构，并仅将需要分流的设备手动或通过独立 DHCP 指向旁路由网关。
  - q: 为什么路由器开启 Fake-IP 模式后，任天堂 Switch 或 PS5 联机变成严格 NAT 甚至掉线？
    a: Fake-IP 会将域名解析结果替换为 198.18.0.0/15 保留段的虚拟 IP，部分游戏主机的 P2P 打洞、STUN 探测与内网主机发现机制依赖真实 IP 返回结果；同时部分中转节点未完整支持 FullCone UDP 转发。解决方法是在配置文件的 fake-ip-filter 中放行游戏联机与 STUN 域名，并通过源 IP 规则让游戏机直连或单独绑定经实测支持 FullCone UDP 的专线节点。
  - q: 家里 16MB 闪存的旧款硬路由适合安装 OpenClash 或 sing-box 插件吗？
    a: 强烈不建议。OpenClash 依赖 Ruby、Mihomo 内核、GeoIP 与 GeoSite 数据库以及防火墙配套组件，sing-box 二进制体积与规则集同样占用可观的闪存与运行内存。16MB 闪存设备往往连内核与规则库都无法完整写入，极易导致 Overlay 分区写满后配置无法保存甚至系统崩溃，建议至少选用 128MB 以上可用存储与 512MB 以上内存的设备。
  - q: 家庭路由器开启全屋代理后，为什么国内部分视频或银行应用反而变慢或异常？
    a: 常见原因包括 IPv6 流量绕过透明代理直出导致 DNS 与路由不一致、路由器未关闭上游光猫或主路由的冗余 IPv6 RA 广播、或者 GeoIP 规则库过期导致国内 CDN 域名被错误分流到境外节点。排查时应核对规则库更新时间戳，将局域网与国内常用服务写入直连与 Fake-IP 豁免清单，并检查是否存在 DNS 泄露。
---

# OpenWrt 路由器与家庭局域网代理订阅指南

> **Answer-First 核心结论**：在家庭网关层部署代理可以让电视盒子、游戏主机、智能音箱与全家电脑手机实现零客户端自动分流，但软路由也是所有设备形态中工程门槛与试错成本最高的一类。动手前必须守住三条硬原则：第一，**先用 SSH 命令核对 CPU 架构、可用内存、剩余闪存与 `firewall4` 状态**，杜绝在小闪存硬路由上硬装重型内核；第二，**先确认目标机场与具体套餐真正开放标准 Clash YAML 或 sing-box 通用订阅**（如第一商业主推的 [光速云](/brands/guangsuyun/) 明确支持 Clash 与 Shadowrocket 第三方订阅，而 [隐形人](/brands/invisible/)、[SOGO云](/brands/sogoyun/)、[全球云](/brands/globalcloud/) 等正文注明不提供订阅链接，[快狸](/brands/kuaili/) 则仅限一次性套餐提供第三方订阅）；第三，**务必在家庭网关配置完善的 `fake-ip-filter` 与游戏机/IoT 豁免规则**，避免一处配置失误波及全家联网。

---

## 一、为什么要在家庭网关层部署代理？收益、隐性代价与决策边界

很多刚接触多设备代理的用户，在手机和电脑上分别折腾完客户端后，往往会产生一个极具吸引力的念头：“能不能在路由器里装一个插件，让家里所有连上 Wi-Fi 的设备自动分流？”这个思路在工程上被称为**网关级透明代理**（Transparent Proxy）。它确实能解决单端代理无法覆盖的痛点，但同时也引入了家庭基础设施级别的运维责任。

在决定是否购买软路由或刷写 OpenWrt 固件之前，建议先客观衡量以下收益与代价：

| 评估维度 | 网关层透明代理（OpenWrt 路由器） | 终端独立客户端（手机/电脑各自运行） | 工程决策建议 |
|---|---|---|---|
| **无客户端设备覆盖** | 原生覆盖 Apple TV、PS5、Xbox、Switch、智能电视、HomePod、NAS 与局域网 IoT 设备 | 无法直接安装客户端，需依赖电脑开热点或共享局域网代理端口 | 客厅影音与主机游戏刚需用户，网关层优势不可替代 |
| **多端维护成本** | 订阅链接与分流规则集中在路由器一处维护，新手机/访客连 Wi-Fi 即可按策略分流 | 每台设备需单独安装软件、更新内核并同步覆写规则 | 家庭设备超过 6 台时，网关集中治理长期更省心 |
| **硬件加解密瓶颈** | 路由器 CPU 算力远弱于桌面电脑，高并发 TLS/VLESS/Shadowsocks 加密易打满单核 | 现代手机与 PC 具备 AES-NI 或 ARMv8 加密指令集，千兆跑满毫无压力 | 跑 300Mbps 以上家庭宽带，需核查路由器 CPU 硬件加密能力 |
| **故障爆炸半径** | **极高**：一旦防火墙规则冲突、DNS 死循环或闪存写满，可能导致全家断网 | **极低**：单台设备退出客户端即可秒级恢复直连 | 家庭成员对断网零容忍时，优先采用旁路由隔离而非激进改主路由 |
| **出差与移动网络** | 离开家庭 Wi-Fi 后即失去代理能力，外出仍需手机端独立客户端配合 | 随身携带，4G/5G 蜂窝网络与公共 Wi-Fi 无缝切换 | 家庭软路由不能替代移动客户端，需搭配不限设备数且开放通用订阅的套餐 |
| **机场订阅准入门槛** | **严格受限**：仅支持开放 Clash YAML / sing-box / 通用节点订阅的机场 | 既可用开源通用客户端，也可用机场自研专属客户端 | 选购前必须核实第三方订阅权限，避开专属客户端锁定品牌 |

简而言之，如果你只是个人租房、日常只有 1 台笔记本和 1 部手机，直接在电脑安装 [Clash Verge Rev](/clients/clash-verge-rev/) 或 [FlClash](/clients/flclash/)、在手机安装对应移动客户端，往往比维护一台 OpenWrt 软路由更稳定且延迟更低。只有当你明确存在**客厅 Apple TV 流媒体、游戏机商店与更新加速、NAS 海外元数据刮削、或全家多终端零感知分流**需求时，才值得投入时间构建 OpenWrt 网关。

---

## 二、OpenWrt 四大代理插件工程矩阵（OpenClash / PassWall2 / Nikki / HomeProxy）

目前 OpenWrt 生态中的代理插件分支繁杂，网络上大量过时教程仍把数年前基于旧版 Clash 内核和 `iptables`（`firewall3`）的方案混为一谈。clash订阅云客户端知识库目前严格核对并收录了 4 款主流 OpenWrt 开源网关项目（官方入口最近核对日期：2026-12-09），其基础档案如下：

| 客户端名称 | 关联内核 | 核心配置格式 | 固件与架构核心约束 | 官方开源入口 |
|---|---|---|---|---|
| [OpenClash](/clients/openclash/) | Mihomo / Clash | Clash YAML | OpenWrt 通用（需核对依赖包、CPU 架构与防火墙版本） | [GitHub 官方仓库](https://github.com/vernesong/OpenClash) |
| [PassWall2（luci-app-passwall2）](/clients/passwall2/) | sing-box / Xray | sing-box JSON / 节点订阅 | OpenWrt LuCI 应用（切勿与旧版 PassWall 混装或混用包名） | [GitHub 官方仓库](https://github.com/Openwrt-Passwall/openwrt-passwall2) |
| [Nikki（luci-app-nikki）](/clients/nikki/) | Mihomo | Mihomo / Clash YAML（以版本文档为准） | **README 明确要求 OpenWrt >= 24.10、Linux 内核 >= 5.13、firewall4** | [GitHub 官方仓库](https://github.com/nikkinikki-org/OpenWrt-nikki) |
| [HomeProxy](/clients/homeproxy/) | sing-box | sing-box JSON | **定位 ImmortalWrt 且明确 ARM64 / AMD64，不可视为适配全部 OpenWrt** | [GitHub 官方仓库](https://github.com/immortalwrt/homeproxy) |

### 四大插件深度工程能力对比

除了表面上的“支持什么内核”，真正决定你在家里能不能长期稳定运行不折腾的，是**防火墙接管方式、规则配置心智、依赖体积和固件升级韧性**。下表从 8 个运维维度展开对照：

| 对比维度 | OpenClash | PassWall2 | Nikki | HomeProxy |
|---|---|---|---|---|
| **核心引擎生态** | Mihomo（原 Clash.Meta） | Xray 与 sing-box 双引擎可选 | 纯粹 Mihomo 现代内核 | 纯粹 sing-box 原生内核 |
| **透明代理模式** | Redir-Host / Fake-IP（支持 TProxy 与 TUN 混合） | TProxy / Redirect（按内核与防火墙自动编排） | 原生 nftables TProxy / TUN（面向 firewall4 深度优化） | 原生 nftables TProxy / TUN（紧跟 sing-box 主线） |
| **防火墙底座依赖** | 兼容 fw3（iptables）与 fw4（nftables），但切换依赖易踩坑 | 兼容 fw3 与 fw4，需对应安装 nft 或 ipt 扩展模块 | **强制 firewall4（nftables）**，彻底抛弃历史 iptables 包袱 | **强制 firewall4（nftables）**，依托现代内核转发 |
| **机场订阅直接兼容度** | **最高**：绝大多数提供第三方订阅的机场默认下发 Clash YAML | **中高**：可解析常见 Base64/通用节点订阅并按规则重组 | **高**：直接消费标准 Mihomo / Clash YAML 配置文件 | **中等**：原生偏重 sing-box 规则集，部分机场 Clash 订阅需转换或按节点导入 |
| **规则与覆写能力** | 极强：支持覆写脚本、GeoSite/GeoIP、Fake-IP 细粒度豁免 | 强：界面化局域网 MAC/IP 访问控制极易上手 | 极强：完整保留 Mihomo 配置文件语义，无冗余黑盒改写 | 强：直接对接 sing-box `rule-set` 二进制 `.srs` 规则集，内存占用低 |
| **依赖体积与内存消耗** | **偏重**：依赖 Ruby 等运行时，完整规则库对小内存路由器压力大 | **中等**：Xray/sing-box 核心体积适中，规则按需精简 | **轻中**：无 Ruby 重依赖，基于现代 LuCI 与 nftables，启动更干脆 | **轻量高效**：sing-box 内存回收优秀，适合现代 ARM64/x86_64 |
| **典型排错痛点** | 覆写配置被插件二次修改、旧内核残留、`dnsmasq` 端口抢占 | 与旧版 PassWall 残留规则冲突、分流节点组漏配默认出站 | 强行在 OpenWrt 23.05 或旧内核固件安装导致服务无法拉起 | 在非 ImmortalWrt 或 MIPS 旧硬路由强行编译安装导致缺失内核模块 |
| **最适合的家庭场景** | 已有成熟 Clash 覆写规则、需要完整生态与可视化面板的老玩家 | 家里有多台游戏机/机顶盒，希望通过界面一键勾选哪些设备走代理 | 已升级至 OpenWrt 24.10+ 的现代软路由，追求简洁原生 Mihomo 透明代理 | 刷写 ImmortalWrt 的 ARM64（如 MT798x/RK3568）或 x86_64 软路由极客 |

### 逐项工程拆解与避坑提醒

1. **OpenClash 的真实定位**：作为生态最庞大的 OpenWrt Clash 客户端，OpenClash 最大的优势在于社区文档极多、几乎所有开放 Clash 订阅的机场都能直接导入。但它的“历史包袱”也最重：它需要 Ruby 解释器来执行部分配置拼接逻辑，且插件界面中存在大量自动覆写开关（如“自定义上游 DNS”、“覆写 DNS 设置”）。新手最容易踩的坑是**同时在机场原 YAML 和 OpenClash 界面里改了两套冲突的 DNS 参数**，最终导致解析超时。
2. **PassWall2 的真实定位**：不要将 PassWall2 与早期 PassWall 混为同一个安装包。PassWall2 在架构上更强调以 `Xray` 或 `sing-box` 承担分流逻辑，把繁琐的规则拆分成直观的 LuCI 分流节点与**局域网访问控制列表**（ACL）。如果你的核心诉求是“只让客厅 Apple TV 和书房 Mac 走代理，其余全屋手机电脑完全直连”，PassWall2 的可视化设备绑定体验非常顺手。
3. **Nikki 的真实定位**：Nikki（`luci-app-nikki`）代表了面向 OpenWrt 24.10 新时代的轻量化 Mihomo 方案。根据官方仓库 README 核对事实，它明确要求 **OpenWrt >= 24.10、Linux 内核 >= 5.13 与 `firewall4`**。如果你还在使用 OpenWrt 21.02、22.03 或 23.05，不要轻信第三方魔改包“一键通用”的说法，应先评估固件升级可行性再切换。
4. **HomeProxy 的真实定位**：由 ImmortalWrt 团队维护的 sing-box 路由代理，代码洁净度极高、原生拥抱二进制规则集（`.srs`）与 `nftables`。但官方明确其定位为 **ImmortalWrt 环境下的 ARM64 与 AMD64 架构**，不要把它当成适配所有百元级 MIPS 路由器的通用插件。

---

## 三、部署前必做工程预检：OpenWrt 命令清单（`opkg`/`apk`、`firewall4`、内存与闪存）

在 OpenWrt 上安装代理插件，90% 的“装完上不了网”甚至“路由器变砖”都发生在**没有检查硬件与固件前置条件就盲目复制网上一键脚本**的阶段。尤其需要注意，OpenWrt 24.10 及之后的主线与开发快照已逐步引入 `apk` 包管理器替代传统 `opkg`，旧教程里的包管理命令在较新固件上可能直接报错。

请先通过 SSH 登录你的 OpenWrt 路由器（例如 `ssh root@192.168.1.1`），按顺序执行以下**纯只读预检命令**，把输出结果记录下来再决定安装哪款插件：

```sh
# 1. 核对固件发行版、版本号与 Linux 内核版本（判断 Nikki / HomeProxy 前置条件）
cat /etc/openwrt_release
uname -a

# 2. 核对 CPU 架构（x86_64 / aarch64_cortex-a53 / mipsel_24kc 等，下载对应内核二进制的唯一依据）
uname -m
if command -v apk >/dev/null 2>&1; then
  echo "包管理器: apk"
  apk --print-arch
elif command -v opkg >/dev/null 2>&1; then
  echo "包管理器: opkg"
  opkg print-architecture
fi

# 3. 核对可用内存与 Overlay 剩余闪存（严防小闪存写满变砖）
free -m
df -h / /overlay /tmp

# 4. 核对防火墙底座（firewall4/nftables vs firewall3/iptables）
if command -v fw4 >/dev/null 2>&1; then
  echo "防火墙栈: firewall4 (nftables)"
  nft --version
elif command -v fw3 >/dev/null 2>&1; then
  echo "防火墙栈: firewall3 (iptables)"
  iptables --version
fi

# 5. 检查透明代理关键内核模块（TProxy / TUN / Socket）是否就绪
lsmod | grep -E "nft_tproxy|xt_TPROXY|tun|nf_tproxy" || echo "未检测到已加载的 TProxy/TUN 模块，安装前需补齐 kmod"

# 6. 检查系统时间与时区（路由器无硬件电池时，时间漂移超过 90 秒会导致 VLESS/Trojan/TLS 握手全部失败）
date
ntpd --help >/dev/null 2>&1 && echo "ntpd 可用"
```

### 硬件规格与插件承载能力红线表

拿到上述 `free -m`、`df -h /overlay` 与架构输出后，可对照下表直接判断你的路由器属于哪一档承载能力，避免强行“小马拉大车”：

| 路由器硬件档位 | 典型代表设备形态 | 可用 RAM / Overlay 剩余空间 | 推荐插件策略 | 风险与限制说明 |
|---|---|---|---|---|
| **高危红线档（不建议跑代理）** | 16MB 闪存 / 64MB–128MB 内存老旧 MIPS 硬路由 | RAM <= 128MB，Overlay < 10MB | **不建议在路由端部署任何代理** | 仅 Mihomo/sing-box 内核与基础规则库就可能耗尽空间，极易写满 Overlay 导致配置丢失 |
| **轻载可用档（需精简规则）** | 256MB RAM / 128MB NAND 闪存入门 ARMv7/ARM64 硬路由 | RAM 256MB，Overlay >= 30MB | 精简规则下的 PassWall2 或轻量 sing-box 方案 | 务必关闭无用的全量 GeoSite 内存常驻、限制连接跟踪表大小，避免 OOM 杀进程 |
| **主力均衡档（家庭推荐基线）** | 512MB–1GB RAM 现代 ARM64 硬路由（如 MT7981 / MT7986 / RK3568） | RAM >= 512MB，Overlay >= 64MB | **Nikki（OpenWrt 24.10+）**、**HomeProxy（ImmortalWrt）** 或标准 OpenClash | 日常千兆内网转发与家庭百兆到数百兆代理吞吐均衡，建议开启硬件加密加速检查 |
| **高冗余软路由档（全功能无忧）** | x86_64 工控机 / 迷你主机（J4125 / N5105 / N100 等，2GB–8GB RAM） | RAM >= 2GB，存储 >= 16GB | **四款插件均可无压力运行**，可开启完整规则集与双订阅高可用故障转移 | 具备 AES-NI 硬件指令集，高并发加解密余量充足，但需注意散热、功耗与单点宕机备份 |

### 变更防火墙与网络配置前的“救命备份”命令

在点击安装任何代理插件或修改 `/etc/config/network`、`/etc/config/firewall` 之前，务必先把当前可正常上网的配置打包下载到本地电脑。如果后续配置错误导致断网，可通过本地恢复直接回退：

```sh
# 生成完整配置文件备份（不含大体积插件包，仅含 /etc/config 等核心配置）
sysupgrade -b /tmp/openwrt-backup-$(date +%Y%m%d).tar.gz
ls -lh /tmp/openwrt-backup-*.tar.gz

# 在你自己的 Mac / Linux / Windows PowerShell 终端里将备份拉回本地电脑保存：
# scp root@192.168.1.1:/tmp/openwrt-backup-20261217.tar.gz ~/Desktop/
```

同时，**切勿盲目关闭 OpenWrt 默认的 WAN 口入站拒绝（Reject/Drop）防护规则**，更不要在公网 IP 环境下把 LuCI 管理界面（80/443）或代理控制面板（如 Mihomo 9090 端口、SOCKS5/HTTP 7890 端口）直接暴露在 WAN 侧，以免路由器沦为公网开放代理或遭受未授权接管。

---

## 四、主路由 vs 旁路由（单臂透明网关）拓扑架构权衡

决定好插件和硬件后，第二个最常引发家庭网络玄学故障的决策，就是**网络拓扑摆法**。很多用户在网上照搬“旁路由关闭主路由 DHCP、全屋流量经旁路由再折回主路由”的教程后，发现虽然能出国，却出现国内微信图片加载慢、NAS 局域网传输掉速、或者旁路由一死机全家彻底断网的尴尬局面。

下面从数据包实际走向出发，把四种主流家庭拓扑摆放在同一张工程表里拆解清楚：

| 拓扑架构模式 | 物理接线与网关逻辑 | 优点 | 隐藏工程缺陷 | 适合家庭类型 |
|---|---|---|---|---|
| **方案 A：OpenWrt 主路由 + 无线 AP** | 光猫桥接 → OpenWrt 拨号并负责全部 NAT/DHCP/透明代理 → 硬路由设 AP 模式仅发射 Wi-Fi | **数据包路径最短、零非对称路由、IPv6 与防火墙规则最干净** | 软路由一旦升级失败或死机，全家有线无线同时断网 | 使用稳定 x86_64 或高性能 ARM64 路由器，且具备应急替换路由器方案的家庭 |
| **方案 B：主路由不变 + 旁路由（仅手动指定终端）** | 光猫/原厂主路由照常拨号并开启 DHCP；旁路由接主路由 LAN 口并关闭自身 DHCP；仅把 Apple TV / 游戏机 / 工作电脑网关手动设为旁路由 IP | **爆炸半径几乎为零**：旁路由关机或重装完全不影响家人手机与智能家电上网 | 每台需要代理的设备需手动填一次静态 IP、网关与 DNS | **最推荐新手与对断网零容忍的多口之家采用** |
| **方案 C：主路由不变 + 旁路由（主路由 DHCP 下发旁路由为默认网关）** | 物理接线同上，但把主路由 DHCP 分配的默认网关和 DNS 指向旁路由 IP | 新接入设备自动获得分流，无需逐台设置 | **存在非对称路由风险**（出站走旁路由，部分回程直接由主路由发给终端），且旁路由宕机即全家断网 | 仅适合明确理解 Masquerade（动态伪装）配置且能快速切回主路由 DHCP 的进阶用户 |
| **方案 D：旁路由双网卡串联（主路由前置或中置）** | 光猫 → 透明网桥/二级路由 OpenWrt → 原厂无线路由（AP） | 避免单臂同网段折返，等价于准主路由结构 | 若无线路由未切 AP 模式会形成双重 NAT，影响联机游戏与端口映射 | 习惯将无线覆盖与路由转发物理分离的用户 |

### 旁路由三大高发“隐形坑”治理指南

如果你选择方案 B 或方案 C（单臂旁路由），下面三条底层网络规律必须提前处理好：

1. **治理非对称路由（Asymmetric Routing）与 TCP 断流**：
   当终端（例如 `192.168.1.50`）把流量发给旁路由（`192.168.1.2`），旁路由转发给主路由（`192.168.1.1`）发往互联网后，如果旁路由没有对转发出的直连流量做 SNAT（源地址伪装 / Masquerade），主路由收到外网回包后会看到目标地址是 `192.168.1.50`，直接通过同网段二层交换发回终端，**完全绕过了旁路由的连接跟踪表**。后果是旁路由防火墙把后续 TCP 报文当成无效状态（Invalid）丢弃，表现为国内网站偶尔卡死、SSH 频繁断连或大文件下载中断。
   - **治理方式**：在单臂旁路由的 LAN 接口开启适当的动态伪装（或在旁路由防火墙正确放行同网段转发状态），并在测试阶段分别用 `ping` 和国内长连接下载验证是否存在丢包。
2. **治理 IPv6 绕过与分流失效**：
   如今国内三大运营商光猫与家用主路由普遍默认开启 IPv6。当你把设备 IPv4 网关指向旁路由，但主路由仍在局域网里持续广播 **IPv6 RA（路由通告）和 DHCPv6 DNS** 时，手机和电脑访问双栈海外网站（如 YouTube、Google）会优先走主路由的 IPv6 直连出去，瞬间绕过旁路由的透明代理！结果就是浏览器先花 5 秒等 IPv6 超时，再回退 IPv4 走代理，或者直接发生 DNS 泄露。
   - **治理方式**：若你不需要在代理链路上部署复杂的 IPv6 透明代理，在旁路由实验初期建议**明确规划 IPv6 开关**——要么在受控终端上关闭主路由的 IPv6 通告由旁路由统一接管，要么在 Mihomo/sing-box 中开启 IPv6 解析过滤，避免半双栈状态造成长延迟。
3. **准备“30 秒全家恢复上网”灾备流程**：
   在采用方案 C（全屋走旁路由）时，把原厂主路由的后台登录地址和密码写在路由器背面贴纸上。万一你在外地出差、家里旁路由突然挂了，只需让家人拔掉旁路由网线（或把主路由 DHCP 网关改回留空默认），全家手机重新连一下 Wi-Fi 即可恢复国内正常上网，绝不至于陷入全屋瘫痪。

---

## 五、软路由机场订阅严格筛选：避开“专属客户端”与“套餐受限”雷区

路由器端部署最昂贵的“学费”，往往不是买错硬件，而是**买完年付或大流量套餐后，进后台找了半天，发现根本没有 Clash YAML 或 sing-box 订阅链接**。

与桌面端和手机端不同，OpenWrt 路由器运行的是高度精简的 Linux 嵌入式系统，开源插件（OpenClash / PassWall2 / Nikki / HomeProxy）**只能消费标准协议订阅链接或标准配置文件**。某些主打“一键傻瓜登录”的机场出于防审计、防共享或客户端绑定的商业策略，彻底关闭了通用订阅导出功能。

基于 clash订阅云资料库对 **30 家现行活跃品牌**的逐条核对（严格排除 `宇宙云`、`灵动云`、`浪网`、`边缘节点` 这 4 家已归档且不参与现行排行的历史品牌），我们按**路由器通用订阅适配透明度**整理出以下四级筛选清单：

### 软路由第三方通用订阅适配分层审计表

| 适配层级 | 品牌名称与档案 | 第三方订阅与客户端政策核实记录 | 原始实测证据状态 | 软路由选购结论 |
|---|---|---|---|---|
| **第一梯队：已核实支持通用订阅 + 完整多维实测证据** | [光速云](/brands/guangsuyun/)（第一商业主推） | **明确记录支持自研客户端及 Clash、Shadowrocket 第三方订阅**（实际账户权限以购买页为准）；覆盖极速版 ¥25/月（168GB/月）、轻量版 ¥99/年（69GB/月，折合 ¥8.25/月，非月付，不打折）、致敬斯诺克 147 ¥147 一次性（247GB 总量，非每月重置，不打折）、定制版 ¥680/月（500GB/月） | **6 张原始实测截图**（含 2026-08-11 测速与 2026-08-19 电信/移动/联通三网 62 节点、VLESS/AnyTLS 70 节点检测） | **软路由场景优先核验对象**：标准 Clash 订阅可直通 OpenClash / Nikki，且套餐结构清晰覆盖轻量家庭与大流量灾备 |
| **第二梯队：资料列支持第三方订阅，具体软件名单需下单前再核对** | [光年梯](/brands/guangnianti/)、[极连云](/brands/jilianyun/)、[速界](/brands/speedworld/)、[可信云](/brands/kexinyun/) | 资料均记录支持第三方客户端/第三方订阅（光年梯 ¥18/月 110GB；极连云 ¥18/月 100GB；速界 ¥25/月 150GB；可信云 ¥25/月 150GB），但具体适配软件清单（如是否提供独立 sing-box 格式或仅 Clash/通用链接）未完整列明 | 各有 **1 张** 2026-08-11 原始测速截图 | 适合先买 1 个月低门槛验证 OpenWrt 导入与协议解析兼容性，确认无误再续费 |
| **第三梯队：专属客户端无订阅或按套餐受限（软路由高危避坑区）** | [SOGO云](/brands/sogoyun/)、[隐形人](/brands/invisible/)、[快狸](/brands/kuaili/)、[灵猫网络](/brands/civetnet/)、[闪跃](/brands/flashleap/)、[全球云](/brands/globalcloud/) | **SOGO云**正文注明不提供订阅链接；**隐形人**明确专属客户端无订阅；**快狸**明确 Clash/Shadowrocket 仅限一次性订阅且当前无一次性价表，月付受限；**灵猫网络 / 闪跃 / 全球云**均注明专属客户端登录、不提供订阅链接 | 隐形人、闪跃**尚未实测**；其余 4 家各有 1 张 2026-08-11 测速截图 | **OpenClash / Nikki / HomeProxy 用户请直接避开**，切勿因价格或“支持软路由”笼统宣传误买 |
| **第四梯队：政策冲突或订阅清单未明确（严禁盲买年付）** | [无忧链接](/brands/worryfree/)、[Firefly](/brands/firefly/)、[飞猫云](/brands/flycat/)、[二猫云](/brands/ermaoyun/)、[星岛梦](/brands/xingdaomeng/)、[U1S1](/brands/u1s1/)、[微风网络](/brands/breezenet/)、[一翻云](/brands/yifanyun/)、[唯兔云](/brands/weitu/)、[暮光加速](/brands/twilight/) | 无忧链接与 Firefly 存在“专属客户端 vs 第三方订阅”的**前后冲突待核实**；飞猫云/二猫云偏专属或定制客户端；星岛梦/U1S1/微风网络/一翻云/唯兔云/暮光加速原清单未统一明确第三方订阅格式与客户端名单 | 暮光加速、Firefly **尚未实测**；无忧链接有 2 张截图；其余各有 1 张测速截图 | 若计划用于软路由，**必须先联系客服书面确认是否提供 Clash YAML / sing-box 订阅链接**并小额月付试错 |

> **关于 7 家低价年付品牌与冲突档位的透明披露**：
> 1. 资料库中的 [大佬云](/brands/dalaoyun/)、[闪电鼠](/brands/shandianshu/)、[云界线](/brands/yunjiexian/)、[榴莲云](/brands/liulianyun/)、[环球梯](/brands/huanqiuti/)、[神行加速](/brands/shenxing/)、[梯子云](/brands/tiziyun/) 虽在基础资料中提及第三方订阅，但均**仅有近似折算月价而无实付年付总价，且全部尚未实测、具体兼容软件未知**，不建议在未核实实付总额与真实订阅格式前用于家庭网关长期部署。
> 2. 针对 [光速云](/brands/guangsuyun/)，本站明确以专项资料确认的 **4 档套餐**（¥25/月极速版、¥680/月定制版、¥99/年轻量版、¥147 一次性 247GB）为准；早期 V2.2 清单中出现的 ¥34/¥68/¥138 月付档属于**待核实冲突记录**，不作为已确认在售档位推荐。此外，其单节点 2.5Gbps 为品牌标称端口规格，不代表家用宽带必然跑满该速率。

### 深度剖析三个最具迷惑性的软路由“踩坑案例”

- **反面案例一：看到“支持主流软路由”就下单 [SOGO云](/brands/sogoyun/)**。许多用户扫一眼宣传页里的“覆盖四大系统及主流软路由”，便以为可以直接把订阅粘贴进 OpenClash。但仔细核对档案正文就会发现，它明确写着“**不提供订阅**”。在没有标准订阅链接的前提下，你根本无法确认其所谓“软路由支持”究竟是需要刷入特定定制插件、还是仅能通过桌面客户端开局域网共享转发。这类口径不透明的方案，极易导致买完后与 OpenWrt 插件彻底脱节。
- **反面案例二：买 [快狸](/brands/kuaili/) ¥15/月或 ¥22/月低价档试水 OpenClash**。快狸的策略是“自研客户端为主，Clash 与 Shadowrocket 第三方订阅**仅限一次性套餐**”。如果你抱着“先花 15 元买一个月试试路由器兼容”的心态下单，进后台后会发现月付档根本无法导出 Clash 订阅，白白浪费试错成本；同时其 ¥120 年付 30GB 档原文亦未明确重置周期。
- **反面案例三：在存在订阅冲突的 [无忧链接](/brands/worryfree/) 或 [Firefly](/brands/firefly/) 上直接购入年付**。当一家服务商在旧汇总与详细正文里对“是否开放第三方订阅”存在矛盾描述时，在软路由场景下的正确做法永远是**将其归入待核实状态**，除非官方工单明确确认当前在售档位提供标准订阅 URL，否则优先选用订阅政策清晰透明的品牌。

如果你需要一家既能通过 Clash 通用订阅直接接入 OpenWrt（OpenClash / Nikki），又能在外出时用自研客户端或 Shadowrocket 覆盖手机与笔记本的基准参考，可以先核验本站第一商业主推品牌的最新在售条款与套餐细则：

<AffiliateButton brand-id="guangsuyun" label="前往光速云官方入口核验 Clash 通用订阅套餐" />

---

## 六、家庭局域网实战配置：电视、游戏机与 IoT 的 Fake-IP 绕过与分流 YAML

很多人在 OpenWrt 上装好 OpenClash 或 Nikki 并导入机场订阅后，第一天觉得“真香”，第二天却开始收到家人的各种吐槽：“微信视频老卡”、“米家扫地机器人离线了”、“任天堂 Switch 联机报错 NAT Type D”、“NAS 的局域网域名打不开了”。

这些问题的共同元凶，90% 都指向同一个机制：**激进的 Fake-IP 接管叠加缺少设备级豁免**。

当 Mihomo 开启 `enhanced-mode: fake-ip` 时，局域网设备发起的所有 DNS 查询都会被立即返回一个 `198.18.0.x` 假地址，真实域名与假 IP 的映射仅保存在路由器内存里。这虽然大幅降低了代理分流的 DNS 延迟，但会对以下四类家庭流量造成误伤：
1. **局域网本地服务与 mDNS/Bonjour 发现**：如 `*.lan`、`*.local`、打印机、HomeKit、AirPlay 投屏、NAS 内网访问。
2. **游戏主机 P2P 联机与 STUN 探测**：PlayStation、Xbox、Nintendo Switch 需要通过 STUN 获取公网真实映射端口，一旦域名返回 `198.18.0.x` 或走了不支持 FullCone UDP 的节点，联机就会降级为严格 NAT 甚至无法组队。
3. **智能家居与时间同步（NTP）**：部分 IoT 固件内置了简单校验逻辑，拿到 `198.18.0.x` 会误判断网而不断重启 Wi-Fi；NTP 服务器若解析错乱，还会反过来引发全屋证书校验失败。
4. **国内音视频通话与银行风控**：微信/QQ 音视频、国内网银与政务应用对出口 IP 一致性极度敏感，必须确保直连且返回真实国内 IP。

### 生产级 Mihomo（OpenClash / Nikki 通用）家庭网关覆写 YAML 模板

下面这份配置片段经过工程精简，可直接作为 **Nikki 覆写配置** 或 **OpenClash 开发者选项/自定义覆写** 的参考骨架。请将示例中的局域网 IP 替换为你的实际设备静态 DHCP 地址，并将策略组名称与你订阅里的真实组名对齐：

```yaml
# =====================================================================
# 家庭网关 OpenWrt (Mihomo: OpenClash / Nikki) 生产级覆写参考骨架
# 适用：DNS 防泄露 + 游戏机/IoT/投屏 Fake-IP 豁免 + 按源 IP 精细分流
# =====================================================================

ipv6: false # 旁路由或未完整配置 IPv6 透明代理时建议先关闭，避免双栈绕过泄露
unified-delay: true
tcp-concurrent: true
find-process-mode: off # 路由器网关层无法直接读取局域网其他终端的本地进程名，关闭以节省 CPU

# 域名嗅探：防止局域网设备直接发起 IP 连接时丢失域名信息，同时放行易受干扰的局域网协议
sniffer:
  enable: true
  force-dns-mapping: true
  parse-pure-ip: true
  override-destination: false
  sniff:
    HTTP:
      ports: [80, 8080-8880]
      override-destination: true
    TLS:
      ports: [443, 8443]
    QUIC:
      ports: [443, 8443]
  skip-domain:
    - "Mijia Cloud"
    - "+.push.apple.com"
    - "+.lan"
    - "+.local"

dns:
  enable: true
  ipv6: false
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  respect-rules: true
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
  # 关键：家庭局域网必备 Fake-IP 豁免清单（返回真实 IP，杜绝游戏机/IoT/投屏/NTP 失灵）
  fake-ip-filter:
    # 1. 局域网与本地服务发现
    - "*.lan"
    - "*.local"
    - "*.home.arpa"
    - "localhost.ptlogin2.qq.com"
    - "localhost.sec.qq.com"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
    - "captive.apple.com"
    - "connectivitycheck.gstatic.com"
    # 2. NTP 时间同步（严防证书时间漂移）
    - "time.*.com"
    - "time.*.gov"
    - "time.*.edu.cn"
    - "time.*.apple.com"
    - "ntp.*.com"
    - "+.pool.ntp.org"
    # 3. 游戏主机与联机 STUN（Switch / PlayStation / Xbox / Steam）
    - "+.srv.nintendo.net"
    - "*.n.n.srv.nintendo.net"
    - "+.stun.playstation.net"
    - "xbox.*.*.microsoft.com"
    - "*.*.xboxlive.com"
    - "stun.*.*"
    - "stun.*.*.*"
    - "+.battlenet.com.cn"
    - "+.wotgame.cn"
    # 4. 智能家居 IoT 与国内音视频/投屏服务
    - "Mijia Cloud"
    - "+.miwifi.com"
    - "+.market.xiaomi.com"
    - "+.tuyacn.com"
    - "+.weixin.qq.com"
    - "+.qq.com"
    - "+.tencent.com"
    - "music.163.com"
    - "*.music.163.com"
    - "y.qq.com"
    - "*.y.qq.com"

# 家庭设备精细分流规则（请先在 OpenWrt DHCP/DNS -> 静态地址分配中固定以下设备 IP）
rules:
  # 1. 局域网与多播/广播流量绝对直连
  - IP-CIDR,192.168.0.0/16,DIRECT,no-resolve
  - IP-CIDR,10.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,172.16.0.0/12,DIRECT,no-resolve
  - IP-CIDR,224.0.0.0/4,DIRECT,no-resolve

  # 2. 阻止海外 443/UDP QUIC（可选：若 YouTube/部分流媒体在电视盒子上偶发断流或绕过分流规则时启用）
  # - AND,((NETWORK,UDP),(DST-PORT,443),(NOT,((GEOIP,CN)))),REJECT

  # 3. IoT 与监控网段/设备强制直连，严禁消耗机场月度流量
  - SRC-IP-CIDR,192.168.1.200/32,DIRECT # 例如：扫地机器人 / 智能门锁网关
  - SRC-IP-CIDR,192.168.1.201/32,DIRECT # 例如：家庭摄像头 / 国内 NAS 备份

  # 4. 游戏主机策略：默认直连或绑定经实测支持 FullCone UDP 的低延迟专线分组
  # （例如：光速云 2026-08-19 实测快照中部分 VLESS 节点记录了 FullCone UDP，实际联机需以本地宽带为准）
  - AND,((SRC-IP-CIDR,192.168.1.120/32),(DOMAIN-SUFFIX,nintendo.net)),Game-UDP-Group
  - AND,((SRC-IP-CIDR,192.168.1.120/32),(DOMAIN-SUFFIX,nintendo.com)),Game-UDP-Group
  - SRC-IP-CIDR,192.168.1.121/32,DIRECT # 例如：仅玩国服游戏的 PS5/PC，全部直连防误封

  # 5. 客厅 Apple TV / 流媒体盒子：引导至独立流媒体策略组，与办公 AI 分组解耦
  - AND,((SRC-IP-CIDR,192.168.1.110/32),(DOMAIN-SUFFIX,netflix.com)),Streaming-Group
  - AND,((SRC-IP-CIDR,192.168.1.110/32),(DOMAIN-SUFFIX,nflxvideo.net)),Streaming-Group
  - AND,((SRC-IP-CIDR,192.168.1.110/32),(DOMAIN-SUFFIX,disneyplus.com)),Streaming-Group
  - AND,((SRC-IP-CIDR,192.168.1.110/32),(DOMAIN-SUFFIX,youtube.com)),Streaming-Group

  # 6. 书房工作电脑：AI 服务独立定向至非受限地区节点（如新加坡/日本/美国），避开香港网页端地区拦截
  - DOMAIN-SUFFIX,openai.com,AI-NonHK-Group
  - DOMAIN-SUFFIX,chatgpt.com,AI-NonHK-Group
  - DOMAIN-SUFFIX,anthropic.com,AI-NonHK-Group
  - DOMAIN-SUFFIX,claude.ai,AI-NonHK-Group
  - DOMAIN-SUFFIX,gemini.google.com,AI-NonHK-Group

  # 7. 兜底国内直连与海外分流
  - GEOIP,CN,DIRECT
  - MATCH,Proxy-Default
```

### 如果你使用的是 HomeProxy / PassWall2（sing-box 生态）如何实现同等治理？

虽然上述 YAML 面向 Mihomo 内核，但底层治理思想在 **HomeProxy** 与 **PassWall2** 的 `sing-box` 路由体系中完全一致，只需映射到对应的配置位置：
- **对应 `SRC-IP-CIDR` 设备白名单**：在 HomeProxy 的“访问控制（Access Control）”或 PassWall2 的“访问控制列表（ACL）”中，直接按 MAC 地址把智能家居、监控摄像头和国服游戏设备加入**全局直连**（Bypass / Direct）列表，连透明代理防火墙链都无需进入，既零损耗又不消耗一丝流量。
- **对应 `fake-ip-filter`**：在 HomeProxy 的 DNS 规则里，为 `geosite-cn`、`geosite-private` 以及自定义域名列表（`ntp`、`stun`、游戏联机域名）指定走国内直连 DNS 出站（返回真实 A 记录），而仅对海外代理域名启用 `fakeip` 服务器。
- **对应流媒体与 AI 独立分组**：利用 sing-box 轻量的 `.srs` 二进制规则集（Rule Set），在路由规则中将 `openai`、`anthropic`、`google-gemini` 与 `netflix` 分别指向指定出站节点组，减少内存常驻体积。

---

## 七、家庭网关运维排错清单：从断网急救到 DNS 泄露自检

软路由投入运行后，遇到问题切忌“重启大法”或乱改防火墙。下表总结了家庭 OpenWrt 网关最常见的 6 类高频故障及其标准化排查路径：

| 故障现象 | 首选排查命令 / 观测位置 | 常见真实根因 | 标准化修复动作 |
|---|---|---|---|
| **导入订阅报错或节点列表为空** | 查看插件运行日志，或 SSH 执行 `curl -Iv "你的订阅URL"` | 1. 买了无通用订阅的专属客户端机场；2. 订阅链接被本地 DNS 污染无法直连拉取；3. 路由器时间错误导致 HTTPS 证书校验失败 | 核对机场是否提供标准 Clash/sing-box 订阅；先执行 `date` 校准 NTP 时间；在插件中勾选“通过代理更新订阅”或更换订阅拉取域名 |
| **国内网站能开，所有海外网站超时** | 在路由器 SSH 测试 `curl -I --proxy http://127.0.0.1:7890 https://www.google.com` | 1. 核心未成功启动（CPU 架构下错或缺少执行权限）；2. `nftables` 透明代理表未写入成功；3. 订阅流量已用尽或节点全挂 | 先通过本机代理端口区分“内核不通”还是“透明转发不通”；执行 `nft list tables` 检查插件建表情况；核查机场后台剩余流量 |
| **刚开代理能用，几小时后全家断网且配置无法保存** | `df -h /overlay` 与 `free -m` | 日志级别设为 `debug` 写爆小闪存 Overlay 分区，或连接数过多触发内核 OOM 杀掉 `dnsmasq` / 核心进程 | 把日志级别降为 `warning` 或写入内存 `/tmp` 并限制体积；清理多余规则文件；如硬件 RAM <= 128MB 建议更换硬件 |
| **海外网站能开，但 ChatGPT / Gemini 提示地区不可用** | 查看 Mihomo 面板 `Connections` 中对应域名的实际命中规则与出口节点 | 1. 走了香港低延迟节点触发网页端地区拦截；2. 局域网设备通过主路由 IPv6 直连导致 DNS 泄露 | 按本文第六节配置 `AI-NonHK-Group` 独立分流至实测可用的新加坡/日本/美国节点，并排查局域网 IPv6 广播 |
| **家庭带宽 500M，但经路由器代理测速只有 40M–60M** | 测速同时在 SSH 运行 `top` 或 `htop` 观察 `mihomo` / `sing-box` 的 CPU 占用 | 路由器 CPU 单核已跑满 100%（缺少硬件 AES 加速或选用了高开销协议），成为本地加解密瓶颈 | 不要盲目怪机场限速！改用本机 PC 客户端直连同一节点做对照测速；若是路由 CPU 瓶颈，升级支持硬件加密的 ARM64 或 x86_64 硬件 |
| **游戏机 NAT 类型变严格、NAS 内网穿透或投屏失灵** | 检查设备获取到的 DNS IP 及插件 `Connections` 日志 | Fake-IP 接管了 STUN/联机域名或局域网域名，或游戏机走了不支持 FullCone UDP 的节点 | 按第六节补齐 `fake-ip-filter` 豁免名单，并在访问控制中将 NAS 与游戏机设为直连或绑定支持 FullCone UDP 的专用节点 |

### 站内配套工具与延伸学习路径

在最终拍板软路由预算与套餐组合前，建议结合以下站内交互工具与深度专题完成最后核验：
- **算清全家流量池**：使用 [多设备流量估算器](/tools/#traffic-estimator)，把客厅电视 4K 观影、书房办公与家人手机流量合并测算，避免低估导致月中限速或断流；
- **核对品牌跨端兼容性**：使用 [多设备兼容性查询](/tools/#compat-query) 与 [多品牌并排比较器](/tools/#brand-compare)，一键过滤支持第三方通用订阅的品牌；
- **补齐底层原理知识**：延伸阅读 [自研专属客户端 vs 第三方通用订阅深度对比](/subscriptions/custom-vs-third-party/)、[系统代理、TUN 与 DNS 原理解析](/guides/tun-dns/)、[多设备共用完整方法论](/devices/multi-device/) 以及 [跨平台故障排查总指南](/guides/troubleshooting/)。

---

## 八、OpenWrt 路由器与家庭局域网代理常见问题（FAQ） {#faq}

### OpenWrt 路由器可以直接安装机场的专属客户端吗？

通常不能。绝大多数机场提供的专属客户端仅面向 Windows、macOS、Android 或 iOS 桌面与移动系统，无法在 OpenWrt 路由器上运行。软路由部署 OpenClash、PassWall2、Nikki 或 HomeProxy 时，必须提前确认目标机场及具体套餐开放标准 Clash YAML 或 sing-box/通用订阅链接。

### OpenClash、PassWall2、Nikki 和 HomeProxy 应该优先选哪一款？

选型核心取决于固件版本、CPU 架构与订阅格式。传统 OpenWrt 23.05 及 Clash YAML 用户通常优先考虑 OpenClash；运行 OpenWrt 24.10 及以上且具备 Linux 5.13+ 内核与 firewall4 的用户可评估原生 Mihomo 透明代理插件 Nikki；ImmortalWrt 的 ARM64/AMD64 设备偏好 sing-box 原生生态可选 HomeProxy；需要多核心切换与直观局域网访问控制则可考察 PassWall2。

### 为什么 SOGO云 宣传提及主流软路由，本站仍提示不要当作标准 Clash 订阅购买？

根据本资料库收录原文，SOGO云 虽在产品介绍中提及四大系统及主流软路由，但正文同时明确注明不提供订阅链接，且路由器具体适配方式未给出完整技术细节。在未获得官方明确部署文档前，切勿将其视为可直接导入 OpenClash 或 Nikki 的标准通用订阅。

### 快狸的月付套餐能导入 OpenClash 或 HomeProxy 吗？

不能。根据本资料库核对记录，快狸的 Clash 与 Shadowrocket 第三方订阅支持仅限一次性套餐，常规月付档位仅限自研客户端使用，且当前资料库尚未收录其对应一次性套餐的完整价格表，因此不建议以月付档作为软路由主力订阅。

### OpenWrt 23.05 固件可以直接安装最新版 Nikki 吗？

不能直接保证兼容。本次核对的 Nikki 官方仓库 README 明确列出前置条件为 OpenWrt 不低于 24.10、Linux 内核不低于 5.13 且基于 firewall4 防火墙架构。若设备仍停留在 OpenWrt 23.05 或旧版 iptables 防火墙，应先升级固件或改用适配当前固件版本的插件，并提前备份配置。

### 家庭网络部署代理应该选主路由一体方案还是旁路由方案？

若你拥有性能充裕的 x86_64 或高性能 ARM64 路由器，且具备故障恢复能力，主路由一体模式最简洁且不存在非对称路由问题；若你不希望软路由重启或折腾导致全家断网、或者需要保留原厂主路由无线覆盖，则建议采用旁路由架构，并仅将需要分流的设备手动或通过独立 DHCP 指向旁路由网关。

### 为什么路由器开启 Fake-IP 模式后，任天堂 Switch 或 PS5 联机变成严格 NAT 甚至掉线？

Fake-IP 会将域名解析结果替换为 198.18.0.0/15 保留段的虚拟 IP，部分游戏主机的 P2P 打洞、STUN 探测与内网主机发现机制依赖真实 IP 返回结果；同时部分中转节点未完整支持 FullCone UDP 转发。解决方法是在配置文件的 fake-ip-filter 中放行游戏联机与 STUN 域名，并通过源 IP 规则让游戏机直连或单独绑定经实测支持 FullCone UDP 的专线节点。

### 家里 16MB 闪存的旧款硬路由适合安装 OpenClash 或 sing-box 插件吗？

强烈不建议。OpenClash 依赖 Ruby、Mihomo 内核、GeoIP 与 GeoSite 数据库以及防火墙配套组件，sing-box 二进制体积与规则集同样占用可观的闪存与运行内存。16MB 闪存设备往往连内核与规则库都无法完整写入，极易导致 Overlay 分区写满后配置无法保存甚至系统崩溃，建议至少选用 128MB 以上可用存储与 512MB 以上内存的设备。

### 家庭路由器开启全屋代理后，为什么国内部分视频或银行应用反而变慢或异常？

常见原因包括 IPv6 流量绕过透明代理直出导致 DNS 与路由不一致、路由器未关闭上游光猫或主路由的冗余 IPv6 RA 广播、或者 GeoIP 规则库过期导致国内 CDN 域名被错误分流到境外节点。排查时应核对规则库更新时间戳，将局域网与国内常用服务写入直连与 Fake-IP 豁免清单，并检查是否存在 DNS 泄露。
