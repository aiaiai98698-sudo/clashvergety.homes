#!/usr/bin/env python3
"""
Generate Part 2 of thematic pillars & utility pages (37 rich pages):
- /plans/ (6 pages)
- /network/ (6 pages, including full 24-screenshot Evidence Vault)
- /guides/ (6 pages)
- /risk/ (4 pages, including 10-conflict ledger)
- /tools/ (12-in-1 consumer decision tools hub)
- /ai/ (4 pages: AI tools 45, AI short drama 40, workflow, cost-and-rights)
- /resources/ (48 free resources hub)
- /search/, /sitemap/, /about/* (5 pages), /404.md
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
D = "2026-12-17"


def w(rel: str, text: str):
    p = DOCS / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.strip() + "\n", encoding="utf-8")


def main():
    brands = json.loads((DATA / "brands.json").read_text(encoding="utf-8"))
    plans = json.loads((DATA / "plans.json").read_text(encoding="utf-8"))
    clients = json.loads((DATA / "clients.json").read_text(encoding="utf-8"))
    evidence = json.loads((DATA / "evidence.json").read_text(encoding="utf-8"))
    conflicts = json.loads((DATA / "conflicts.json").read_text(encoding="utf-8"))
    sources = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
    update_log = json.loads((DATA / "content-update-log.json").read_text(encoding="utf-8"))
    ai_tools = json.loads((DATA / "ai-tools.json").read_text(encoding="utf-8"))
    free_res = json.loads((DATA / "free-resources.json").read_text(encoding="utf-8"))
    sd_tools = json.loads((DATA / "short-drama-tools.json").read_text(encoding="utf-8"))
    stats = json.loads((DATA / "site-stats.json").read_text(encoding="utf-8"))

    # =========================================================================
    # PLANS CLUSTER (6 PAGES)
    # =========================================================================
    w("plans/index.md", f"""---
title: 月付、年付与不限时流量套餐消费研究
seoTitle: 机场套餐价格对比与消费研究：月付、年付、不限时流量与每GB成本｜clash订阅云
h1: 月付、年付与不限时流量套餐消费研究：看懂真实付款口径与单位流量成本
breadcrumbTitle: 套餐研究总览
description: 基于 34 家机场 228 条结构化套餐（溯源 231 条 V2.2 原始记录），系统拆解月付、年付、一次性不限时与年度总流量的计费逻辑，严格分离实际支付价与年付折算价。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: 99 元年付套餐折合 8.25 元/月，能直接和 18 元月付套餐按月价排在一起比吗？
    a: 不应该混排。99 元年付要求下单时一次性支付全年 99 元且承担 12 个月预付风险，而 18 元月付只需承担单月 18 元现金敞口。clash订阅云的所有排序工具均强制按付款周期隔离比较。
  - q: 每月重置的套餐没用完的流量会结转到下个月吗？
    a: 在绝大多数机场套餐规则中，按月重置流量到期自动清零，不会跨月累计结转。只有明确标注“一次性总量/不限时”的套餐才按剩余总量扣减。
---

# 月付、年付与不限时流量套餐消费研究：看懂真实付款口径与单位流量成本

> **Answer-First 核心结论**：机场套餐计费表面看似简单，实际上存在 **五种容易混淆的口径**：实付月付、实付年付（每月重置）、年度总流量（365 天共享总量，如 [小明 Cloud](/brands/xiaoming-cloud/)）、一次性不限时总量（如 [光速云 147 元 247GB](/brands/guangsuyun/)）以及仅给折算参考价的近似年付。先选对计费周期，再比较单位 GB 成本，才不会买贵或踩预付坑。

## 一、月付入门价与名义每 GB 成本可视化对照

<ObservatoryCharts chart="monthly-pricing" />
<ObservatoryCharts chart="cost-per-gb" />

## 二、五大套餐细分研究专题

1. **[低预算与年付折算陷阱研究](/plans/budget/)**：拆解 79–137 元实付年付与 7 家近似折算价品牌的口径差异。
2. **[不限时一次性流量套餐专题](/plans/one-time/)**：精算 147 元 247GB 等一次性流量包的盈亏平衡月数。
3. **[大流量与多端高并发套餐研究](/plans/large-traffic/)**：对比 500GB–1500GB 月付档与定制版独立资源边界。
4. **[单位流量成本（每 GB）透明计算口径](/plans/cost-per-gb/)**：公开所有折算与倍率公式，解释名义成本与实际成本的差距。
5. **[历史价格快照与优惠码核查记录](/plans/price-history/)**：保留真实采集日期快照，不捏造历史涨跌曲线。

## 三、交互式同周期套餐排序工具

<DecisionToolsSuite only="plan-sorter" />

## 四、常见问题

### 99 元年付套餐折合 8.25 元/月，能直接和 18 元月付套餐按月价排在一起比吗？

不应该混排。99 元年付要求下单时一次性支付全年 99 元且承担 12 个月预付风险，而 18 元月付只需承担单月 18 元现金敞口。clash订阅云的所有排序工具均强制按付款周期隔离比较。

### 每月重置的套餐没用完的流量会结转到下个月吗？

在绝大多数机场套餐规则中，按月重置流量到期自动清零，不会跨月累计结转。只有明确标注“一次性总量/不限时”的套餐才按剩余总量扣减。
""")

    w("plans/budget/index.md", f"""---
title: 低预算与年付折算陷阱研究
seoTitle: 年付机场与低预算套餐研究：识别折合月价与实付总额差异｜clash订阅云
h1: 低预算与年付折算陷阱研究：为什么不能只看“低至几元/月”？
breadcrumbTitle: 低预算与年付研究
description: 详细拆解实付年付总价与近似年付折算月价的区别，梳理光速云 99 元轻量版、飞猫云 84 元学生版等透明年付，并提示不反推未知年总价的数据原则。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 低预算与年付折算陷阱研究：为什么不能只看“低至几元/月”？

> **Answer-First 核心结论**：选购低预算年付套餐必须牢记两条铁律：**第一，看一次性实际掏出的总金额（如 ¥79、¥84、¥85、¥99），不把折合月价当月付；第二，检查优惠码是否排除了特价年付档（例如光速云 99 元轻量版明确不打折）**。

## 一、透明实付年付档位参考（已排除历史档案）

| 品牌档案 | 年付套餐名称 | 一次实付年总价 | 折合月均参考 | 流量与重置规则 | 备注与限制 |
|---|---|---:|---:|---|---|
| [光速云](/brands/guangsuyun/) | 轻量版 | ¥99 / 年 | ¥8.25 / 月 | 69GB / 月（全年名义 828GB） | 专项资料确认；不打折；原生稳定节点 |
| [无忧链接](/brands/worryfree/) | MINI 年付 | ¥79 / 年 | ¥6.58 / 月 | 见品牌档案详情 | 客户端兼容性存在资料冲突，购前须核实 |
| [飞猫云](/brands/flycat/) | 学生版年付 | ¥84 / 年 | ¥7.00 / 月 | 见品牌档案详情 | 突出专属客户端体验 |
| [灵猫网络](/brands/civetnet/) | 入门年付 | ¥85 / 年 | ¥7.08 / 月 | 见品牌档案详情 | 专属客户端为主，已归档 2026-08-11 测速图 |
| [二猫云](/brands/ermaoyun/) | 年付方案 | ¥89 / 年 | ¥7.42 / 月 | 见品牌档案详情 | 定制客户端，已归档 2026-08-11 测速图 |
| [Firefly](/brands/firefly/) | 年付方案 | ¥96 / 年 | ¥8.00 / 月 | 见品牌档案详情 | 修正原括号按月描述冲突，按真实年付口径 |
| [SOGO云](/brands/sogoyun/) | 年付方案 | ¥98 / 年 | ¥8.17 / 月 | 见品牌档案详情 | 已归档 2026-08-11 测速图 |
| [微风网络](/brands/breezenet/) | 清风年付 | ¥137 / 年 | ¥11.42 / 月 | 100GB / 月 | 已归档 2026-07-19 VLESS 测速图 |

## 二、延伸预算测算

使用 [软件与订阅总费用计算器](/tools/#subscription-cost) 计算不同年付/月付叠加 iOS 客户端买断后的首年总支出。
""")

    w("plans/one-time/index.md", f"""---
title: 不限时一次性流量套餐研究
seoTitle: 不限时机场与永久流量套餐研究：适用场景、周期测算与运营边界｜clash订阅云
h1: 不限时一次性流量套餐研究：何时比月付/年付更划算？
breadcrumbTitle: 不限时流量研究
description: 系统研究光速云 147 元 247GB 永久套餐、暮光加速不限时档及快狸一次性订阅档的消费口径，明确“不限时”不等于“无限流量”或“永久运营承诺”。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 不限时一次性流量套餐研究：何时比月付/年付更划算？

> **Answer-First 核心结论**：一次性不限时流量包的核心价值在于“**低频使用不浪费、作为第二条应急备用订阅随时待命**”。当你每月实际使用量低于 **15–20GB**，或者仅在主力机场维护时临时切换，不限时套餐最具性价比；一旦月用量超过 50GB，买一次性流量包会显著贵于常规月付或年付。

## 一、一次性流量使用周期交互计算器

<DecisionToolsSuite only="onetime-calc" />

## 二、代表性一次性/不限时产品核对

- **[光速云·致敬斯诺克147永久套餐](/brands/guangsuyun/)**：¥147 一次性买断 **247GB 总量**（名义 ¥0.595/GB），资料标注原生稳定节点、单节点最高 2.5Gbps 标称、不限设备、不打折。247GB 是总量而非每月重置。
- **[暮光加速不限时方案](/brands/twilight/)**：9 档产品线中包含不限时流量选项，适合与光速云横向比较流量总额与有效规则。
- **[快狸一次性订阅档](/brands/kuaili/)**：需特别注意快狸资料记载“第三方通用订阅仅限一次性套餐”，Clash 用户选购前须核清此条件。
- **区分“365 天年度总流量”**：例如 [小明 Cloud](/brands/xiaoming-cloud/) 的 365 天 600GB/2000GB 虽然不是每月重置，但带有 365 天有效期上限，与不限时无过期不同。
""")

    w("plans/large-traffic/index.md", f"""---
title: 大流量与多端团队套餐研究
seoTitle: 大流量机场推荐与500GB以上高额度套餐研究：多设备与定制IP边界｜clash订阅云
h1: 大流量与多端高并发套餐研究：月耗 300GB–1500GB 如何控制单位成本？
breadcrumbTitle: 大流量套餐研究
description: 面向家庭多终端、4K 流媒体与重度跨境办公用户，对比大流量月付方案与专属原生 IP 定制方案的核心区别，附多设备流量估算工具。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 大流量与多端高并发套餐研究：月耗 300GB–1500GB 如何控制单位成本？

> **Answer-First 核心结论**：月度实际流量超过 250GB 时，单纯追求低起步价已没有意义，决策核心应转向**流量倍率是否为 ×1**、**单 GB 实际成本**以及**是否需要独立带宽/专属 IP 隔离**。

## 一、三类高消耗用户的套餐分层

1. **主流多端高性价比层（150GB–200GB/月）**：以 [光速云极速版（¥25/月·168GB·全节点×1）](/brands/guangsuyun/)、[微风网络（¥27/月·200GB）](/brands/breezenet/) 为代表，满足多数个人电脑+手机+平板日常视频与办公。
2. **重度大流量月付层（500GB–1500GB/月）**：可横向研究 [U1S1 1500GB 大流量档](/brands/u1s1/)、[星岛梦 9 档产品线](/brands/xingdaomeng/)、[暮光加速高额度档](/brands/twilight/)，以及登录 [光速云官网面板](/brands/guangsuyun/) 核实 V2.2 历史记录中的量子版/无界版当前在售情况。
3. **企业与专属 IP 定制层**：如 [光速云定制版（¥680/月·500GB，按需独立部署全 IPLC 与专属原生 IP/独立带宽）](/brands/guangsuyun/)，定价核心在于物理/IP 隔离而非每 GB 单价，务必线下确认业务场景与交付清单。

<DecisionToolsSuite only="traffic-estimator" />
""")

    w("plans/cost-per-gb/index.md", f"""---
title: 单位流量成本（每GB）透明计算口径
seoTitle: 机场每GB流量成本怎么算？名义成本、流量倍率与实际消耗差异解析｜clash订阅云
h1: 单位流量成本（每 GB）公开计算口径：如何避免被“低单价”误导？
breadcrumbTitle: 每 GB 成本口径
description: 公开 clash订阅云 全站统一使用的月付、年付、年度总量与一次性套餐每 GB 成本计算公式，解析高倍率节点与未用完重置对真实单价的影响。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# 单位流量成本（每 GB）公开计算口径：如何避免被“低单价”误导？

> **Answer-First 核心结论**：本站所有页面与工具展示的“名义每 GB 成本”均严格按公开公式计算，且**在缺少实际总价或流量周期时拒绝输出伪造数字**。名义成本仅用于同周期横向参考，实际使用成本还受节点倍率与流量利用率共同影响。

## 一、四类公开复算公式

| 套餐计费类型 | 名义每 GB 成本公式 | 计算示例（源自统一数据底座） |
|---|---|---|
| **月付（每月重置）** | `月付实付价格 ÷ 月度名义流量(GB)` | 光速云极速版：`¥25 ÷ 168GB ≈ ¥0.149/GB` |
| **年付（每月重置）** | `年付实付总价 ÷ (12 × 月度名义流量)` | 光速云轻量版：`¥99 ÷ (12 × 69GB) ≈ ¥0.120/GB` |
| **年度总流量（365天共享）** | `年付实付总价 ÷ 全年总流量(GB)` | 不可再乘 12，严格按全年总额作分母 |
| **一次性不限时流量包** | `一次性实付价格 ÷ 一次性总流量(GB)` | 光速云 147 永久套餐：`¥147 ÷ 247GB ≈ ¥0.595/GB` |

## 二、为什么名义单价低不代表实际花钱少？

1. **高倍率节点隐性翻倍**：若某品牌虽然标称 500GB/月，但主力晚高峰专线节点设为 `×2` 或 `×3` 倍率，则实际可用流量仅为名义额度的 1/2 到 1/3；这也是关注“全节点 ×1”说明的重要原因。
2. **按月重置的利用率损耗**：买 200GB/月但每月只用 40GB，实际有效单价会暴涨至名义单价的 5 倍。
""")

    w("plans/price-history/index.md", f"""---
title: 历史价格快照与优惠码核查记录
seoTitle: 机场历史价格快照与优惠码核查：真实采集日期与活动条件限制｜clash订阅云
h1: 历史价格快照与优惠码核查记录：坚持单点真实快照，绝不虚构涨跌曲线
breadcrumbTitle: 历史价格与优惠
description: 公开 clash订阅云 228 条套餐价格快照的真实采集日期（2026-12-09 与 2026-12-11），汇总品牌资料记载的优惠码及不参与折扣条款。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 历史价格快照与优惠码核查记录：坚持单点真实快照，绝不虚构涨跌曲线

> **Answer-First 核心结论**：依据《图表与数据可视化规范 V2.0》，**只有在拥有两个或以上真实可比时间点快照时才可计算价格涨跌幅**。目前全站 34 家品牌处于首版基准快照归档阶段（采集于 `2026-12-09` V2.2 清单与 `2026-12-11` 光速云专项资料），因此本站仅呈现真实单点快照与冲突记录，绝不生成虚假历史趋势折线图。

## 一、部分重点品牌优惠码与活动限制汇总（资料记载，以结算页为准）

| 品牌档案 | 资料记载优惠码 | 已知活动与限制说明 |
|---|---|---|
| [光速云](/brands/guangsuyun/) | `AMM` | 新人优惠码；极速版/定制版支持半年 9 折至三年 7 折；**轻量版与 147 元永久套餐明确不打折** |
| [大佬云](/brands/dalaoyun/) | `dly888` | 资料记载季付及以上 7 折，年付总价待核实 |
| [极连云](/brands/jilianyun/) | `ji8888` | 适用周期与折扣率以结算页为准 |
| [速界](/brands/speedworld/) | `sss1111` | 适用周期与折扣率以结算页为准 |
| [光年梯](/brands/guangnianti/) | `gnt6666` | 适用周期与折扣率以结算页为准 |
| [可信云](/brands/kexinyun/) | `kkk333` | 适用周期与折扣率以结算页为准 |
| [神行加速](/brands/shenxing/) | `xs0077` | 资料记载新用户 7 折，完整价表待核实 |
| [Roxi](/brands/roxi/) | `leon` | 用户反馈邀请码，当前归属与折扣条件待核实 |

> 如你在结算时发现上述优惠码失效或品牌调整了常规价格，欢迎通过 Telegram [@XXFF555333](https://t.me/XXFF555333) 提供截图线索，本站核实后将归档第二时间点价格快照并保留历史记录。
""")

    # =========================================================================
    # NETWORK OBSERVATORY CLUSTER (6 PAGES)
    # =========================================================================
    w("network/index.md", f"""---
title: 网络观测与性能证据研究总览
seoTitle: 网络观测中心：IEPL/IPLC线路、网络协议、全球节点地区与24张实测截图｜clash订阅云
h1: 网络观测中心：线路原理、传输协议、节点地区与 24 张原始实测截图证据库
breadcrumbTitle: 网络观测总览
description: clash订阅云网络观测核心枢纽：系统解析 IEPL/IPLC/BGP/直连线路架构、VLESS/Shadowsocks/Trojan/Hysteria 2/AnyTLS 协议、地区 IP 特征及 18 家品牌 24 张真实测速与解锁截图。
schemaType: CollectionPage
datePublished: "{D}"
dateModified: "{D}"
---

# 网络观测中心：线路原理、传输协议、节点地区与 24 张原始实测截图证据库

> **Answer-First 核心结论**：网络观测的目标是帮用户**看懂技术概念与真实证据的边界**——区分“通用原理示意”“品牌宣传资料”和“原始截图快照”。本站绝不制作虚假的实时在线监控动画或无证据性能排行榜，所有图表均基于可核查的统一数据底座生成。

## 一、全站证据覆盖度与地区资料分布

<ObservatoryCharts chart="evidence-coverage" />
<ObservatoryCharts chart="region-coverage" />

## 二、网络观测五大深度专题

1. **[IEPL / IPLC / BGP / 直连线路完整研究](/network/routes/)**：看懂专线、多线中转与公网直连的架构差异及晚高峰波动机制。
2. **[网络传输协议详解（VLESS / SS / Trojan / Hysteria 2 / AnyTLS）](/network/protocols/)**：拆解不同协议在加密握手、UDP/QUIC 抗丢包与客户端内核要求上的区别。
3. **[全球节点地区与原生 IP / 商宽 IP 研究](/network/regions/)**：解释香港、台湾、日本、新加坡、美国与欧洲节点为何在延迟和 AI/流媒体体验上截然不同。
4. **[延迟 RTT、抖动、丢包率与 2.5Gbps 标称带宽解析](/network/metrics/)**：教你正确读懂测试图里的 TLS RTT、HTTPS 延迟、MB/s 与 Mbps 单位换算。
5. **[24 张原始实测截图证据库（覆盖 18 家品牌）](/network/evidence/)**：查阅 2026-08-11 测速批次、7 月补充批次及光速云 2026-08-19 三网解锁原图。
""")

    w("network/routes/index.md", f"""---
title: IEPL、IPLC、BGP与直连线路完整研究
seoTitle: IEPL与IPLC专线有什么区别？BGP中转、公网直连与网络性能研究｜clash订阅云
h1: IEPL、IPLC、BGP 中转与公网直连完整研究：跨境网络传输架构深度拆解
breadcrumbTitle: 线路架构研究
description: 系统对比 IEPL、IPLC、BGP 多线中转与公网直连的技术原理、延迟抖动特征与成本差异，附通用网络路径原理示意图与资料核查方法。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: IEPL 和 IPLC 最大的技术区别是什么？
    a: IPLC（国际私有租用电路）是传统点对点国际专线电路概念，而 IEPL（国际以太网专线）基于以太网封装实现端到端二层点对点跨境传输，通常在带宽弹性扩展与多点组网上更灵活。对于普通终端订阅用户而言，两者在宣传中均代表绕开公网国际拥塞出口的专线思路，但实际体验完全取决于服务商购买的真实带宽冗余与入口调度质量。
  - q: 为什么同样标注 IEPL 的机场，在不同地区电信/联通/移动宽带下延迟差很多？
    a: 因为专线只覆盖“国内入口机房到海外落地机房”这一跨境段，而“用户家庭宽带到国内入口机房”的境内接入段仍受物理距离与三网跨网互联影响。例如华南用户连广深入口往往仅 20–30ms，而华北用户访问同一广深入口加上往返物理光速延迟通常在 55–100ms 左右。
---

# IEPL、IPLC、BGP 中转与公网直连完整研究：跨境网络传输架构深度拆解

> **Answer-First 核心结论**：跨境代理速度与稳定性由三段链路共同决定：**本地宽带 → 国内入口（境内段）**、**国内入口 → 海外落地（跨境段）**、**海外落地 → 目标网站（出口段）**。IEPL / IPLC 解决的是中间“跨境段”在晚高峰的公网国际出口丢包拥塞问题；BGP 解决的是境内电信、联通、移动三网接入入口的跨网互通效率；而 AI 与流媒体可用性则主要取决于最后“海外落地出口 IP”的归属属性。

## 一、通用跨境传输架构原理示意

<ObservatoryCharts chart="network-path-concept" />

## 二、四种常见线路架构特征对照

| 线路架构 | 跨境传输方式 | 晚高峰抗波动能力（理论） | 典型成本区间 | 核心核查要点 |
|---|---|---|---|---|
| **IEPL 国际以太网专线** | 二层以太网点对点跨境通道 | 较高（视入口带宽冗余） | 中高 | 核查是否全套餐均为专线及是否限速/高倍率 |
| **IPLC 国际专线电路** | 点对点私有国际电路 | 较高（视入口带宽冗余） | 中高 | 核查单节点冗余数，防止单入口维护全挂 |
| **BGP 多线中转** | 国内多线 BGP 入口经公网优化或混合链路中转 | 中等（依赖跨境中转段质量） | 中低 | 关注跨运营商（电信/联通/移动）互联优化表现 |
| **公网直连线路** | 本地宽带经公网直接连接海外服务器 | 较弱（晚高峰国际出口易丢包） | 低 | 适合极低预算非晚高峰轻度使用，慎用于实时会议 |

## 三、按线路与协议查询站内品牌

<DecisionToolsSuite only="client-route-query" />

## 四、常见问题

### IEPL 和 IPLC 最大的技术区别是什么？

IPLC（国际私有租用电路）是传统点对点国际专线电路概念，而 IEPL（国际以太网专线）基于以太网封装实现端到端二层点对点跨境传输，通常在带宽弹性扩展与多点组网上更灵活。对于普通终端订阅用户而言，两者在宣传中均代表绕开公网国际拥塞出口的专线思路，但实际体验完全取决于服务商购买的真实带宽冗余与入口调度质量。

### 为什么同样标注 IEPL 的机场，在不同地区电信/联通/移动宽带下延迟差很多？

因为专线只覆盖“国内入口机房到海外落地机房”这一跨境段，而“用户家庭宽带到国内入口机房”的境内接入段仍受物理距离与三网跨网互联影响。例如华南用户连广深入口往往仅 20–30ms，而华北用户访问同一广深入口加上往返物理光速延迟通常在 55–100ms 左右。
""")

    w("network/protocols/index.md", f"""---
title: VLESS、Shadowsocks、Trojan、Hysteria 2与AnyTLS协议详解
seoTitle: 代理协议对比：VLESS、Shadowsocks、Trojan、Hysteria 2与AnyTLS区别｜clash订阅云
h1: 网络代理传输协议全景解析：VLESS、Shadowsocks、Trojan、Hysteria 2 与 AnyTLS
breadcrumbTitle: 网络协议解析
description: 对比主流代理传输协议的底层传输机制（TCP/TLS/UDP QUIC）、客户端内核兼容要求及在不同网络环境下的适用条件。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# 网络代理传输协议全景解析：VLESS、Shadowsocks、Trojan、Hysteria 2 与 AnyTLS

> **Answer-First 核心结论**：协议决定了数据如何在你的客户端内核与远程节点之间加密封装传输。在 34 家收录品牌及 24 张原始测试截图中，**Shadowsocks 与 VLESS 是当前覆盖率最高的两种协议**，Trojan、Hysteria 2 与 AnyTLS 则分别承担特定 TLS 伪装、高丢包 UDP 加速或防指纹传输角色。**没有“唯一最好”的协议，且必须先确认你的本地客户端内核支持该协议。**

## 一、五大主流协议特性矩阵

| 协议名称 | 传输层基础 | 核心特点与优势 | 客户端内核要求与限制 |
|---|---|---|---|
| **VLESS** | TCP / WS / gRPC / XTLS | 轻量无冗余内置加密，常搭配 TLS 或 REALITY，性能开销低 | 需新版 Mihomo、Xray 或 sing-box 内核，老旧原版 Clash 不支持 |
| **Shadowsocks** | TCP / UDP (AEAD / 2022) | 生态最成熟、路由器低算力 CPU 吞吐效率极高 | 2026-08-11 批次 16 张测速图中 14 家使用该协议测试；需核对加密方式 |
| **Trojan** | TLS over TCP | 复用标准 HTTPS/TLS 握手特征，配置结构简洁 | 依赖标准 TLS 证书校验，对本地系统时间准确性敏感 |
| **Hysteria 2** | QUIC / UDP | 针对高丢包公网链路设计拥塞控制，单连接提速明显 | 强依赖 UDP 通道，在部分运营商对 UDP 严厉 QoS 限速地区易断流 |
| **AnyTLS** | TLS | 面向缓解 TLS 流量特征识别的新兴协议（光速云 70 节点流媒体测试图已观测到 10 个电信 AnyTLS 节点） | 必须升级至支持 AnyTLS 的较新版 Mihomo / sing-box 客户端内核 |
""")

    w("network/regions/index.md", f"""---
title: 全球节点地区与原生IP、独享IP研究
seoTitle: 机场节点地区怎么选？香港、日本、新加坡、美国节点与原生IP解析｜clash订阅云
h1: 全球节点地区与 IP 属性研究：香港、台湾、日本、新加坡、美国节点如何按场景分工？
breadcrumbTitle: 节点地区与 IP
description: 结合 34 家品牌地区覆盖资料与真实测试截图，解析各地区物理延迟特征、机房 IP 与商宽/原生/独享 IP 的区别，以及 AI 与流媒体的区域适配规律。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 全球节点地区与 IP 属性研究：香港、台湾、日本、新加坡、美国节点如何按场景分工？

> **Answer-First 核心结论**：选节点不是永远点延迟最低的那个。**香港节点**延迟最低但对 ChatGPT 网页版与 Gemini 普遍存在地区政策限制；**新加坡与日本节点**延迟适中且在实测中对 AI 工具与流媒体覆盖更均衡；**美国节点**延迟较高（常见 140–250ms+）但对北美应用与美区流媒体不可或缺。

<ObservatoryCharts chart="region-coverage" />

## 一、五大高频地区节点实战分工

| 节点地区 | 典型延迟特征（视运营商而定） | 典型优势场景 | 需核查的常见限制 |
|---|---|---|---|
| **香港（HK）** | 最低（华南常见 16–35ms） | 日常网页浏览、GitHub、实时低延迟办公、港台流媒体 | OpenAI / Gemini 存在平台地区限制（光速云三网截图显示 OpenAI 仅 APP(HK)、Gemini 失败） |
| **新加坡（SG）** | 中低（常见 50–80ms） | AI 办公（ChatGPT/Claude/Gemini）、东南亚跨境、流媒体 | 部分节点在特定时间可能出现 YouTube 送中或 IP 风险升高 |
| **日本（JP）** | 中低（华东/华北表现优异） | AI 编程开发、日区流媒体、亚太云服务访问 | 部分机房 IP 对 Gemini 或日本本土服务（如 Abema）存在分化 |
| **台湾（TW）** | 低至中低 | 繁中流媒体（巴哈姆特动画疯等）、日常低延迟备用 | 部分节点 Disney+ 或 YouTube 归属识别会动态波动 |
| **美国（US）** | 较高（跨太平洋物理延迟） | 美区 AI 服务、美区 Netflix/HBO/Hulu、北美电商 | 物理 RTT 偏高，不适合对即时交互延迟极度敏感的场景 |

## 二、理清四个容易被营销混用的 IP 概念

- **机房 IP（IDC / Hosting IP）**：成本最低、带宽充裕，但部分强风控金融或 AI 平台风险分较高；
- **商宽 / 原生 IP（Native IP）**：指 IP 注册归属地与物理机房所在地一致，对区域内容识别更友好，但**并不等于永久解锁一切平台**；
- **住宅 IP（Residential IP）**：归属海外宽带运营商住宅段，价格昂贵且共享滥用后同样会被拉黑；
- **独享专属 IP（如 [光速云定制版](/brands/guangsuyun/)）**：单一客户独立使用，避免“邻居滥用牵连封号”，适合跨境电商店铺与社媒投放。
""")

    w("network/metrics/index.md", f"""---
title: 延迟、抖动、丢包率与标称带宽指标解析
seoTitle: 机场测速怎么看？延迟RTT、HTTPS延迟、抖动、丢包与2.5Gbps标称带宽解析｜clash订阅云
h1: 看懂网络性能测试指标：TLS RTT、HTTPS 延迟、MB/s 与 Mbps 换算及标称带宽真相
breadcrumbTitle: 网络性能指标
description: 详细解读机场测速截图中的各项指标含义（ICMP/TLS RTT、HTTP 延迟、平均/最高速度、UDP NAT 类型），说明 1 MB/s = 8 Mbps 换算规则与标称带宽边界。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# 看懂网络性能测试指标：TLS RTT、HTTPS 延迟、MB/s 与 Mbps 换算及标称带宽真相

> **Answer-First 核心结论**：读懂一张原始测速图，必须同时看六个要素：**1. 测量方法（TLS RTT vs HTTPS 延迟）；2. 速率单位（MB/s 还是 Mbps，十进制下 1 MB/s = 8 Mbps）；3. 测试后端带宽与并发线程数（如 5Gbps 32 线程 vs 9Gbps 单线程）；4. 测试具体时刻（凌晨 01:00 与晚高峰 21:00 不可直接混比）；5. 是否完整保留 0B 与超时失败节点；6. UDP NAT 类型（FullCone / RestrictedCone / Unknown）**。

## 一、核心网络指标逐项拆解

| 指标名称 | 真实物理含义 | 常见误区提醒 |
|---|---|---|
| **RTT / TLS RTT（ms）** | 客户端与节点完成一次往返或 TLS 握手的耗时 | 数值低仅代表传输链路近，不代表网页打开必然快或流媒体能解锁 |
| **HTTP / HTTPS 延迟（ms）** | 通过代理向海外目标网站发起一次真实 HTTP/HTTPS 请求的总耗时 | 通常显著高于纯 Ping/RTT，更接近用户真实首包体感延迟 |
| **平均速度 / 最高速度** | 规定窗口内的吞吐表现（部分截图显示 `MB` 实为每秒兆字节 `MB/s` 口径，需以工具定义为准） | 5Gbps/9Gbps 机房 32 线程测出的数值远高于家用千兆宽带单线程实际下载速度 |
| **标称带宽（如 2.5Gbps）** | 服务商声明的单节点服务器端口上限规格 | **不是单个用户的保底带宽**，晚高峰由所有在线用户共享节点总出口 |
| **UDP NAT 类型** | FullCone、RestrictedCone、PortRestrictedCone 或 Unknown | 语音通话、视频会议与部分游戏联机更青睐 FullCone；Unknown 不一定等于完全禁用 UDP，也可能未开启检测 |
""")

    ev_table_rows = "\n".join(
        f"| [{e['brandName']}](/brands/{e['brandId']}/#evidence) | {e['typeLabel']} | {e['observedAt']} | {e['protocolDisplayed']} | {e['backendEnv']} | [查看原图]({e['publicPath']}) |"
        for e in evidence
    )

    w("network/evidence/index.md", f"""---
title: 24张原始实测截图证据库
seoTitle: 机场节点测速与AI解锁原始实测截图证据库（18家品牌共24张）｜clash订阅云
h1: 原始实测截图证据库：18 家机场品牌共 24 张只读归档测速与流媒体检测图
breadcrumbTitle: 实测截图证据库
description: 完整归档 2026-08-11 批次 16 家机场测速图、2026-07 微风网络与无忧链接补充测速/流媒体图及光速云 2026-08-19 三网 62/70 节点测速解锁原图，保留全部测试时间、协议、环境与局限说明。
schemaType: CollectionPage
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: 为什么不根据这 24 张测速截图直接排出一个“最快机场排行榜”？
    a: 因为这批截图分别采集于 2026-07-18、2026-07-19、2026-08-11（涵盖凌晨、午后与晚间）以及 2026-08-19，且使用了不同测试后端（珠海联通 5Gbps/9Gbps、长沙电信/广西移动/河北联通 2Gbps）、不同并发线程（1/6/32 线程）和不同协议（Shadowsocks/VLESS/AnyTLS）。在未控制变量前硬排速度名次属于不严谨做法。
  - q: 截图里出现的 0B、KB 级低速或解锁失败节点为什么没有裁掉？
    a: 依据 clash订阅云 的证据治理规范，所有原始实测图片保持只读归档，绝不为美化商业推荐而删除、涂改或裁切任何 0B 节点、高延迟条目或解锁失败记录。
---

# 原始实测截图证据库：18 家机场品牌共 24 张只读归档测速与流媒体检测图

> **Answer-First 证据声明**：本证据库共归档 **24 张用户提供的只读原始实测截图**，覆盖 34 家收录品牌中的 **18 家**（含 [光速云 6 张](/brands/guangsuyun/#evidence)、[无忧链接 2 张](/brands/worryfree/#evidence) 以及其余 16 家各 1 张）。其余 16 家无截图品牌均明确标注“尚未实测”。所有截图仅证明**截图所示时间点与测试后端的当次观察结果**，不能单独证明长期稳定、全天晚高峰体验或未来解锁状态。

## 一、全部 24 张原始实测截图台账索引

| 所属品牌 | 证据类别 | 采集时间 | 协议显示 | 测试后端与环境 | 原始高清图 |
|---|---|---|---|---|---|
{ev_table_rows}

## 二、全部 24 张原始实测截图大图浏览

<ObservatoryCharts chart="brand-evidence-gallery" />

## 三、常见问题

### 为什么不根据这 24 张测速截图直接排出一个“最快机场排行榜”？

因为这批截图分别采集于 2026-07-18、2026-07-19、2026-08-11（涵盖凌晨、午后与晚间）以及 2026-08-19，且使用了不同测试后端（珠海联通 5Gbps/9Gbps、长沙电信/广西移动/河北联通 2Gbps）、不同并发线程（1/6/32 线程）和不同协议（Shadowsocks/VLESS/AnyTLS）。在未控制变量前硬排速度名次属于不严谨做法。

### 截图里出现的 0B、KB 级低速或解锁失败节点为什么没有裁掉？

依据 clash订阅云 的证据治理规范，所有原始实测图片保持只读归档，绝不为美化商业推荐而删除、涂改或裁切任何 0B 节点、高延迟条目或解锁失败记录。
""")

    # =========================================================================
    # GUIDES CLUSTER (6 PAGES)
    # =========================================================================
    w("guides/index.md", f"""---
title: Clash订阅教程百科与故障排查总览
seoTitle: 机场订阅使用教程、Clash配置知识与网络故障排查指南｜clash订阅云
h1: Clash 订阅教程百科与网络故障排查总览
breadcrumbTitle: 教程百科总览
description: 覆盖 Clash Verge Rev/FlClash 订阅导入、订阅更新失败与节点超时排查、系统代理与 TUN/DNS 原理、AI 办公网络条件及 VPN 与机场代理区别。
schemaType: CollectionPage
datePublished: "{D}"
dateModified: "{D}"
---

# Clash 订阅教程百科与网络故障排查总览

> **Answer-First 说明**：本栏目聚焦解决真实高频问题，所有教程均以合法开源/正版官方客户端为基础，不涉及违规绕过或不明安装包。

## 一、五大核心教程与问题排查入口

1. **[Clash 订阅导入与基础配置指南](/guides/clash-setup/)**：零基础三步完成订阅导入、规则模式选择与策略组分流。
2. **[订阅更新失败、节点超时与连接异常分步排查](/guides/troubleshooting/)**：按“账户流量 → 本地时间 → 订阅格式 → 内核协议 → 代理冲突”五步定位故障。
3. **[系统代理、TUN 虚拟网卡与 DNS 分流原理解析](/guides/tun-dns/)**：彻底搞懂为什么浏览器能通但命令行/客户端连不上，以及如何防止 DNS 泄露。
4. **[AI 办公（ChatGPT / Claude / Gemini）与流媒体网络条件研究](/guides/ai-office-network/)**：区分网络节点可达、IP 地区识别与官方账号资格三大独立条件。
5. **[VPN、游戏加速器与机场代理服务的本质区别](/guides/vpn-vs-proxy/)**：理清三种常见网络工具的协议架构、适用场景与消费逻辑差异。

## 二、在线交互式故障诊断助手

<DecisionToolsSuite only="troubleshooter" />
""")

    w("guides/clash-setup/index.md", f"""---
title: Clash订阅导入与基础配置教程
seoTitle: Clash Verge Rev与FlClash使用教程：订阅导入、规则分流与节点测速｜clash订阅云
h1: Clash 订阅导入与基础配置教程：从安装正版客户端到安全开启规则分流
breadcrumbTitle: Clash 基础配置
description: 手把手拆解在 Windows、macOS、Android 与 iOS 上导入 Clash 订阅链接、切换规则模式、设置自动更新与配置 AI/日常双策略组的标准步骤。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# Clash 订阅导入与基础配置教程：从安装正版客户端到安全开启规则分流

> **Answer-First 核心结论**：完成一次标准的 Clash 多设备配置只需四步：**1. 从官方入口安装匹配系统架构的客户端；2. 从已购机场后台复制标准 Clash 订阅链接；3. 导入配置并核实节点列表正常解析；4. 选择“规则模式（Rule）”并开启系统代理（必要时开启 TUN）**。

## 一、四步标准上手流程

1. **选择并核验官方客户端**：Windows/macOS/Linux 建议优先了解 [Clash Verge Rev](/clients/clash-verge-rev/) 或 [FlClash](/clients/flclash/)；Android 可选 [FlClash](/clients/flclash/) 或 [v2rayNG](/clients/v2rayng/)；iOS 端在官方 App Store 获取 [Shadowrocket](/clients/shadowrocket/) 或 [Stash](/clients/stash/)。
2. **获取兼容订阅链接**：登录已购服务商面板（例如支持 Clash 第三方订阅的 [光速云](/brands/guangsuyun/)），点击复制 Clash 专用订阅链接，切勿泄露给他人。
3. **导入配置并设置更新周期**：在客户端“订阅 / Profiles”页面粘贴链接导入，将自动更新间隔设为 12–24 小时。若初次拉取超时，先关闭其他代理或核对本地系统时间。
4. **启用规则模式并测试连通性**：日常使用保持**规则模式（Rule）**，国内网站直连不扣流量，海外网站走所选节点；切勿长期开启全局模式（Global）造成国内网盘与高清视频大量偷跑流量。
""")

    w("guides/troubleshooting/index.md", f"""---
title: 订阅更新失败、节点超时与客户端异常排查
seoTitle: Clash订阅更新失败与节点超时怎么办？五步网络故障排查手册｜clash订阅云
h1: 订阅更新失败、节点超时与客户端连接异常分步排查手册
breadcrumbTitle: 故障排查手册
description: 针对 Clash 订阅拉取报错、全部节点 Timeout 超时、部分节点失联及更新后配置失效等常见故障，提供无需上传私人配置的本地五步排查流程。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# 订阅更新失败、节点超时与客户端连接异常分步排查手册

> **Answer-First 核心结论**：遇到节点全部超时或订阅拉取失败时，切忌立刻重置系统或重装软件。按 **流量与到期核查 → 本地系统时钟核对 → 本地软件冲突排查 → 内核协议版本核对 → 切换手机热点交叉验证** 五步顺序排查，90% 以上的问题可在 5 分钟内定位根因。

<DecisionToolsSuite only="troubleshooter" />

## 一、五步系统化排错清单

1. **第一步：登录机场面板核查流量与套餐状态**：确认月度流量未耗尽、套餐未过期，且未因异常并发触发风控暂停。
2. **第二步：校对设备系统时间与时区**：TLS、VLESS、Trojan、VMess 等现代协议对时间戳极为敏感，本地时钟误差超过 60–90 秒即会导致大面积握手失败（Timeout）。
3. **第三步：排查本地多软件端口与路由冲突**：检查是否同时开启了游戏加速器、企业 VPN、浏览器代理插件（如 SwitchyOmega）或第二款代理客户端，务必先关闭其他网络接管软件再重启当前客户端。
4. **第四步：核查内核版本与订阅格式**：如果机场新上线了 VLESS/REALITY、Hysteria 2 或 AnyTLS 节点，而本地仍在使用老旧停更客户端，会出现部分节点直接跳过或连接报错，请从 [客户端知识库](/clients/) 核对官方最新版本。
5. **第五步：切换手机 5G 热点定位宽带/DNS 问题**：若手机热点正常而家庭宽带超时，多为家庭路由器 DNS 缓存异常、IPv6 优先回退阻塞或局部运营商 UDP 限速，可尝试关闭客户端 IPv6 或调整本地 DNS。
""")

    w("guides/tun-dns/index.md", f"""---
title: 系统代理、TUN虚拟网卡与DNS配置原理
seoTitle: Clash系统代理与TUN模式有什么区别？Fake-IP与DNS分流原理解析｜clash订阅云
h1: 系统代理、TUN 虚拟网卡与 DNS 分流原理：彻底解决“浏览器能用但终端不通”
breadcrumbTitle: 系统代理与 TUN/DNS
description: 深入解释系统 HTTP/SOCKS 代理与 TUN 虚拟网卡在网络协议栈层面的区别，说明 Fake-IP 与 Redir-Host DNS 分流逻辑及浏览器 DoH 冲突排查。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# 系统代理、TUN 虚拟网卡与 DNS 分流原理：彻底解决“浏览器能用但终端不通”

> **Answer-First 核心结论**：**系统代理**（System Proxy）仅向操作系统写入 HTTP/SOCKS 代理地址，是否遵守完全取决于应用程序自身（浏览器通常遵守，而命令行工具、部分桌面应用与游戏往往忽略）；**TUN 模式**则在操作系统网络层创建一块虚拟网卡接管三层/四层流量，覆盖范围更广，但需要更高的系统权限（Windows 服务模式或 macOS 网络扩展）。

## 一、系统代理 vs TUN 模式核心对比

| 特性维度 | 系统代理（System Proxy） | TUN 虚拟网卡模式 |
|---|---|---|
| 接管层级 | 应用层（依赖程序主动读取系统代理设置） | 系统网络层（全局路由表接管 TCP/UDP 流量） |
| 权限需求 | 普通用户权限即可开启 | Windows 需管理员/服务模式；macOS 需网络扩展授权 |
| 典型适用场景 | 常规 Chrome/Edge/Safari 网页浏览、支持代理设置的客户端 | Git/npm/Docker 终端、WSL2、不支持系统代理的桌面软件 |
| 常见冲突点 | 浏览器自带独立代理扩展覆盖系统代理 | 与企业 VPN、部分网银控件或游戏反作弊驱动路由冲突 |

## 二、DNS 分流与浏览器 DoH 排查要点

- **理解 Fake-IP 与 Redir-Host**：Mihomo / sing-box 默认常采用 `Fake-IP` 模式减少本地 DNS 解析往返，大幅降低首次打开海外网页延迟；若发现部分内网域名无法解析，可将内网域名加入 `fake-ip-filter` 白名单。
- **关闭浏览器冲突的独立安全 DNS**：如果 Chrome/Firefox 开启了指向海外公共 DoH 的独立加密 DNS，可能会绕过 Clash 本地域名规则分流，导致国内网站误走海外节点或规则失效。
""")

    w("guides/ai-office-network/index.md", f"""---
title: AI办公（ChatGPT/Claude/Gemini）与流媒体网络条件研究
seoTitle: ChatGPT、Claude、Gemini与Netflix网络使用条件研究：节点地区与IP核查｜clash订阅云
h1: AI 办公与流媒体网络使用条件研究：为什么“节点能连”不等于“平台可用”？
breadcrumbTitle: AI 与流媒体网络条件
description: 结合光速云等真实 62/70 节点脚本检测证据，系统拆解使用 ChatGPT、Claude、Gemini、Netflix、YouTube、Disney+ 与 TikTok 所需的节点地区、IP 风险与官方账户合规边界。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# AI 办公与流媒体网络使用条件研究：为什么“节点能连”不等于“平台可用”？

> **Answer-First 核心结论**：访问海外 AI 与流媒体服务能否成功，由 **四个相互独立的条件** 共同决定：**1. 网络节点连通与延迟；2. 出口 IP 所属国家/地区是否位于平台支持名单；3. 出口 IP 的风险评分与纯净度；4. 用户自身的合规平台账号、年龄、付费资格与服务条款**。购买任何机场订阅均不等于获得了 AI 平台账号资格或永久解锁保证。

## 一、从真实测试截图中观察到的平台地区分化规律

以本站归档的 [光速云 2026-08-19 三网 62 节点及 70 节点原始测试截图](/brands/guangsuyun/#evidence) 为例，可以看到非常真实的节点分化：
- **OpenAI / ChatGPT**：日本、新加坡、美国节点在快照中普遍显示解锁，而香港专线 20 个节点全部显示 `仅APP(HK)`，网页访问受地区政策制约；
- **Google Gemini**：在 62 节点三网截图中，新加坡、马来西亚、土耳其节点显示解锁，而大部分港、日、美、台节点当次显示失败；
- **YouTube / Netflix / Disney+**：主流亚太与美区节点覆盖度较高，但个别节点仍会在特定日期出现 `YouTube 送中(CN)` 或 `Disney+ 失败`；
- **TikTok 与日本本土平台（Abema）**：对 IP 归属与风控极为敏感，同一品牌内也会出现部分解锁、部分失败的常态分化。

## 二、理性配置建议与合规声明

1. 在 Clash Verge Rev / FlClash 中建立独立的 **AI 专用策略组**，将不同 AI 平台分流至实测支持对应地区的节点，避免默认走延迟最低的香港节点；
2. 对跨境电商、社媒投放或强风控多账号团队业务，评估独立 IP 隔离方案（如 [光速云定制版](/brands/guangsuyun/)）；
3. 本站不提供、不指导任何绕过官方账号注册、地区资格、年龄核验或付费限制的违规操作；相关 AI 工具本身的官方条件与限制请查阅 [45 份 AI 工具知识库](/ai/)。
""")

    w("guides/vpn-vs-proxy/index.md", f"""---
title: VPN、游戏加速器与机场代理服务的本质区别
seoTitle: VPN与机场代理、游戏加速器有什么区别？原理、协议与场景全对比｜clash订阅云
h1: VPN、游戏加速器与机场代理服务的本质区别：按真实需求选择合适工具
breadcrumbTitle: VPN vs 代理 vs 加速器
description: 从网络层级、分流精度、客户端生态、价格模式与合规定位五个维度，客观比较传统商业 VPN、游戏加速器与 Clash 机场订阅服务的核心差异。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# VPN、游戏加速器与机场代理服务的本质区别：按真实需求选择合适工具

> **Answer-First 核心结论**：三者虽然都涉及跨网流量转发，但设计目标截然不同——**商业 VPN** 面向全局加密隧道与隐私合规（如 [免费资源库中收录的 Proton VPN Free / Windscribe Free](/resources/)）；**游戏加速器** 专攻极少数海外游戏服务器端口的 UDP 低抖动加速，不提供通用网页浏览；**机场代理订阅（Clash/Mihomo/sing-box）** 则擅长结合规则引擎实现精细化国内外分流、多地区节点自由切换与高并发多设备日常访问。

## 一、三类网络服务核心对比表

| 比较维度 | 传统商业 VPN | 游戏加速器 | 机场代理订阅（Clash 生态） |
|---|---|---|---|
| 核心架构 | 全局加密隧道（WireGuard / OpenVPN / IKEv2） | 特定游戏进程/端口定向加速节点 | 规则驱动代理（VLESS / SS / Trojan / Hysteria 2） |
| 国内外分流精度 | 多数偏粗粒度全局或简单拆分隧道 | 仅接管白名单游戏进程 | 极精细：按域名、GeoIP、进程、应用自由分流 |
| 多地区节点切换 | 按国家固定服务器切换 | 按游戏区服锁定 | 可在同一客户端按不同网站/AI 平台并发分流多国节点 |
| 典型适用场景 | 公共 Wi-Fi 加密、海外常规隐私保护、企业内网接入 | 海外联机游戏降低丢包与跳 ping | 多设备跨网办公、学术资料检索、AI 工具、海外流媒体 |
| 消费与风控关注 | 国际信用卡/外币订阅、部分协议在复杂网络下易受阻 | 按游戏会员包月，不可用于常规浏览器访问 | 须重点核查品牌运营稳定性、年付预付风险与第三方订阅兼容 |
""")

    # =========================================================================
    # RISK CLUSTER (4 PAGES)
    # =========================================================================
    conflict_rows = "\n".join(
        f"| `{c['conflictId']}` | {c['brandName']} | {c['field']} | {c['resolution']} | {'待核实' if 'open' in c['status'] else '已记录处理'} |"
        for c in conflicts
    )

    w("risk/index.md", f"""---
title: 机场风险档案、跑路避坑与证据治理
seoTitle: 机场避坑指南与风险档案：预付风险、虚假测速识别与数据冲突台账｜clash订阅云
h1: 风险档案与消费避坑指南：识别机场预付风险、虚假测速与资料冲突
breadcrumbTitle: 风险档案总览
description: 系统剖析机场订阅消费中的四大高发风险（年付跑路、虚假满速测速图、客户端锁定、历史过时档案），公开全站 10 条数据冲突台账与理性避坑原则。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 风险档案与消费避坑指南：识别机场预付风险、虚假测速与资料冲突

> **Answer-First 核心结论**：任何网络订阅服务都存在**运营变动、线路降级、规则调整与不可退款**的客观商业风险。真正保护消费者的不是“盲目相信某站背书”，而是掌握四条底线：**小额月付试错、不迷信单一标称速度、核实第三方订阅权限、重要工作流保留第二条备用订阅**。

## 一、全站四大高关注消费风险清单

1. **[长期年付/多年付预付款风险与免费机场警示](/risk/prepay-and-free/)**：网络订阅普遍缺少法定第三方资金托管，切勿因低折合月价在首单即大额锁死多年；远离不明来源免费订阅节点与破解客户端。
2. **[全站 10 条原始资料冲突与待核实台账](/risk/conflicts/)**：完整公开光速云 4 档 vs 7 档记录、快狸重复 HTTPS 与订阅限制、无忧链接冲突、可信云截图日期置信度等全部冲突项。
3. **[4 家历史留档品牌（宇宙云/灵动云/浪网/边缘节点）与替代研究](/risk/historical-alternatives/)**：说明为何将 4 家历史档案移出现行价格榜，并提供按条件透明核查的活跃替代方向。
4. **单次测速截图与标称速率误导风险**：区分“5Gbps/9Gbps 机房 32 线程测速”与“家庭宽带晚高峰单线程体感”，不把 2.5Gbps 端口标称理解为个人保底速率。

## 二、本站纠错与异常反馈通道

如发现本站收录的 34 家品牌中任意一家出现官网无法访问、套餐下架、大幅涨价、客户端变更或疑似停运证据，欢迎通过 Telegram [@XXFF555333](https://t.me/XXFF555333) 提供客观截图线索。本站遵循“单次无法访问不等于立即定性跑路、负面定性须有可复核证据”的编辑原则，核实后第一时间更新风险记录。
""")

    w("risk/prepay-and-free/index.md", f"""---
title: 年付预付风险与免费机场安全警示
seoTitle: 机场跑路预警与免费机场风险：为什么首单应先月付小额试错？｜clash订阅云
h1: 长期订阅预付风险与免费机场安全警示：理性控制资金与隐私敞口
breadcrumbTitle: 预付风险与免费警示
description: 分析机场长期年付/多年付的资金不可逆风险、退款政策盲区以及来历不明免费机场订阅的流量劫持、凭据泄露与 IP 污染风险。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 长期订阅预付风险与免费机场安全警示：理性控制资金与隐私敞口

> **Answer-First 核心结论**：在缺乏第三方资金托管的网络订阅行业中，**单次付款周期越长，用户承担的沉没成本风险越高**；而完全免费、无明确商业模式支撑的来历不明订阅节点，则把风险从“金钱损失”转移到了**隐私泄露、中间人劫持与账号风控封禁**。

## 一、控制预付风险的 4 条操作守则

1. **新品牌首单坚持月付验证**：无论优惠折扣多诱人（包括年付 8 折或低至 8 元/月折算价），首月花 ¥18–¥25 实地跑通晚高峰与多设备兼容，是最具性价比的风险保费；
2. **明确退款条款未知即按“不可退款”做心理预期**：在未看到清晰书面退款细则前，切勿假设付款后不满意可原路全额退回；
3. **警惕“永久不限时无限流量”类违背带宽经济学常识的宣传**：正规一次性套餐均明确标注总量上限（如光速云 147 元明确为 247GB 总量而非无限流量）；
4. **免费替代应选择透明合规公共服务而非野鸡免费节点**：若仅需偶发轻量加密测试，可了解 [免费资源库](/resources/) 中明确公开条款与流量额度的正规免费计划（如 Proton VPN Free / Windscribe Free），严禁在不明免费节点上登录网银、交易所或核心主力邮箱。
""")

    w("risk/conflicts/index.md", f"""---
title: 数据冲突与待核实记录台账
seoTitle: 全站数据冲突与待核实台账（10项透明登记）｜clash订阅云
h1: 数据冲突与待核实记录台账：绝不静默覆盖，完整保留原始来源差异
breadcrumbTitle: 数据冲突台账
description: 公开 clash订阅云 在审计 9 份原始资料与 2 份实测截图包过程中识别出的全部 10 条数据冲突、来源对比及当前工程治理处理方式。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 数据冲突与待核实记录台账：绝不静默覆盖，完整保留原始来源差异

> **Answer-First 说明**：当不同版本资料、专项文档与综合清单之间出现字段不一致时，clash订阅云 严禁静默覆盖或擅自编造结论，而是将所有冲突统一登记在 `data/conflicts.json` 并在本页向读者完全公开。

## 一、当前登记的 {len(conflicts)} 条数据冲突与治理结论

| 冲突 ID | 涉及品牌/范围 | 冲突字段 | 当前处理规则 | 状态 |
|---|---|---|---|---|
{conflict_rows}

## 二、查阅原始证据与全部来源

你可以在 [事实证据与冲突查阅器](/tools/#evidence-viewer) 中按品牌交叉核验 24 张原始截图，或前往 [更新记录页](/about/changelog/) 查看最新修订。
""")

    hist_brands = [b for b in brands if b["isHistorical"]]
    hist_rows = "\n".join(
        f"| [{b['name']}]({b['canonicalUrl']}) | {b['plansSummary']} | {'有 1 张 2026-08-11 截图' if b['hasMeasuredScreenshot'] else '无原始截图'} | 已排除出现行价格榜，当前运营与报价待核验 |"
        for b in hist_brands
    )

    w("risk/historical-alternatives/index.md", f"""---
title: 历史档案品牌与活跃替代研究
seoTitle: 宇宙云、灵动云、浪网、边缘节点历史档案说明与替代方案研究｜clash订阅云
h1: 历史档案品牌说明与活跃替代选择研究
breadcrumbTitle: 历史档案与替代
description: 说明宇宙云、灵动云、浪网、边缘节点 4 家历史留档品牌的资料边界，并提供按预算、Clash 兼容性与实测证据筛选活跃品牌的客观替代路径。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 历史档案品牌说明与活跃替代选择研究

> **Answer-First 核心结论**：在 34 家收录品牌中，**宇宙云、灵动云、浪网、边缘节点** 4 家在原始 V2.2 档案中明确标记为历史记录（且灵动云、浪网原表存在个别缺失流量行）。在未获得当前在售核验前，本站将其完整保留供历史检索，但**全部排除在现行价格榜与主推筛选之外**。

## 一、4 家历史留档品牌清单

| 品牌档案 | 历史摘要记录 | 原始截图归档 | 当前处理状态 |
|---|---|---|---|
{hist_rows}

## 二、按实际条件评估活跃替代方案

如果你原本关注这 4 家品牌的某类规格，可按以下明确条件转向核查活跃品牌：
- **原关注 96 元级年付或综合多周期**：横向对比 [光速云轻量版（¥99/年·69GB/月）与极速版（¥25/月·168GB）](/brands/guangsuyun/)、[Firefly（¥96/年）](/brands/firefly/) 或 [SOGO云（¥98/年）](/brands/sogoyun/)；
- **原关注多周期与大流量梯度**：通过 [设备场景筛选器](/tools/#scenario-filter) 与 [多品牌并排比较器](/tools/#brand-compare) 直接筛选符合你预算与 Clash 兼容条件的活跃品牌。
""")

    # =========================================================================
    # TOOLS HUB (12-IN-1)
    # =========================================================================
    w("tools/index.md", f"""---
title: 12款原创消费决策与网络研究工具
seoTitle: 实用工具中心：网络订阅云图、多设备流量估算、套餐排序与品牌比较器｜clash订阅云
h1: 实用工具中心：12 款本地运行的网络订阅与消费决策工具
breadcrumbTitle: 实用工具中心
description: 全部 12 款原创交互工具全部在浏览器本地运行，不收集任何订阅 URL、密码或私人网络配置：包含 107 实体网络云图、多设备兼容性查询、场景筛选、流量估算、同周期排序、4 品牌并排比较、一次性周期与总费用计算、故障诊断、证据查阅与 AI 短剧成本计算器。
schemaType: WebApplication
datePublished: "{D}"
dateModified: "{D}"
---

# 实用工具中心：12 款本地运行的网络订阅与消费决策工具

> **隐私与计算声明**：以下 **12 款原创工具** 全部在你的本地浏览器中离线计算，直接读取本站公开结构化 JSON 数据底座，**绝不要求、也绝不收集你的私人订阅链接、账号密码或代理配置文件**。所有筛选与计算公式完全透明，不生成无法解释的黑箱推荐分数。

<DecisionToolsSuite only="all" />
""")

    # =========================================================================
    # EXTENDED KNOWLEDGE: AI TOOLS (45), SHORT DRAMA (40 + 2 subpages), RESOURCES (48)
    # =========================================================================
    ai_table = "\n".join(
        f"| {t['code']} | {t['name']} | {t['category']} | {t['provider']} | [官方入口]({t['officialUrl']}) |"
        for t in ai_tools
    )
    w("ai/index.md", f"""---
title: AI工具知识库（45份独立档案）
seoTitle: AI工具大全与知识库（45份）：对话、编程、办公、图像视频与本地AI｜clash订阅云
h1: AI 工具知识库（45 份独立档案）：分类索引、官方入口与使用条件核查
breadcrumbTitle: AI 工具知识库
description: 完整导入 45 份 AI 工具档案（覆盖对话助手、办公翻译、编程开发、搜索研究、图像设计、视频制作、语音音乐与本地自动化 8 大分类），明确区分官方资料与未实测状态，不强制绑定机场购买。
schemaType: CollectionPage
datePublished: "{D}"
dateModified: "{D}"
---

# AI 工具知识库（45 份独立档案）：分类索引、官方入口与使用条件核查

> **Answer-First 说明**：本知识库完整收录 **45 份主流 AI 工具与平台档案**（含历史档案如 Sora），按 8 大应用场景分类。所有条目均标明官方研究入口与使用限制，明确区分“官方资料支持”与“未执行账户/付费实测”，且**AI 工具使用资格与机场订阅购买相互独立**，如需核查海外 AI 平台的网络访问条件可参考 [AI 办公网络条件专题](/guides/ai-office-network/)。
>
> 垂直制作专题延伸：[进入 AI 短剧与 AI 漫剧制作大全（40 份工具 + 九步工作流 + 成本计算器）](/ai/short-drama/) · [进入免费资源分享库（48 份）](/resources/)。

## 一、交互式 AI 工具分类检索（45 份）

<ExtendedKnowledgeHub dataset="ai" />

## 二、45 份 AI 工具完整静态索引表

| 编号 | 工具名称 | 分类 | 提供方 | 官方研究入口 |
|---|---|---|---|---|
{ai_table}
""")

    sd_table = "\n".join(
        f"| {s['code']} | {s['name']} | {s['category']} | {s['productType']} | {'复用主实体 (' + s['canonicalUrl'] + ')' if s['reusedFrom'] else '短剧独立档案'} | [来源入口]({s['officialUrl']}) |"
        for s in sd_tools
    )
    w("ai/short-drama/index.md", f"""---
title: AI短剧与AI漫剧制作大全（40份工具档案）
seoTitle: AI短剧与AI漫剧制作大全：40款工具、九步工作流、成本预算与版权指南｜clash订阅云
h1: AI 短剧与 AI 漫剧制作大全：6 大类 40 份工具档案、工作流与成本版权治理
breadcrumbTitle: AI 短剧与漫剧制作
description: 完整收录 40 份 AI 短剧与 AI 漫剧相关工具档案（跨库复用 17 个主 AI/免费资源实体），覆盖剧本策划、角色分镜、视频生成、创作工作室、配音音频与剪辑交付 6 大环节，配套九步工作流与制作成本计算器。
schemaType: CollectionPage
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: 免费 AI 视频生成工具生成的短剧素材可以直接用于商业发行和变现吗？
    a: 不能直接假定可以。免费额度、去水印权限与商业使用权属于三个相互独立的授权维度，许多平台免费档明确限制商用或要求保留水印，同时还需核查小说原著改编权、人物肖像、声音克隆与背景音乐版权，并遵守发行平台的 AI 生成内容标识要求。
  - q: 为什么即梦 AI 短剧工作室与 Seedance、Google Flow 与 Veo 在本库中被分开登记？
    a: 因为产品平台、底层视频生成模型、工作室工作流与 API 计费体系属于不同实体，不能因名称相近而错误合并。本库仅对同一产品（共 17 项，如 ChatGPT、Claude、Runway、ElevenLabs、Audacity 等）执行跨库实体 ID 复用，不同模型与工作室保持独立档案。
---

# AI 短剧与 AI 漫剧制作大全：6 大类 40 份工具档案、工作流与成本版权治理

> **Answer-First 核心结论**：本专题属于 clash订阅云 的垂直扩展知识体系，完整导入 **40 份 AI 短剧与 AI 漫剧制作工具档案**（覆盖 6 大制作环节，跨库复用 17 个已存在 AI/免费工具主实体，避免重复造页）。全部工具均明确标注“资料状态与未执行付费生成实测”，绝不虚构出片率、收益承诺或商用权保证。

## 一、两大深度配套指南与预算工具

- **[AI 短剧九步制作工作流与角色一致性指南](/ai/short-drama/workflow/)**：拆解从故事策划、分集剧本、角色资产、分镜图像、视频生成、配音音效、剪辑交付到权利审核与数据复盘的完整任务链。
- **[AI 短剧制作成本模型、预算计算器与版权合规检查](/ai/short-drama/cost-and-rights/)**：提供本地实时预算计算器，梳理小说改编、肖像声音、音乐素材与 AI 内容标识核查清单。

## 二、6 大制作环节 40 份工具交互检索

<ExtendedKnowledgeHub dataset="short-drama" />

## 三、40 份 AI 短剧工具完整静态与跨库映射表

| 编号 | 工具/模型名称 | 制作环节分类 | 产品类型 | 跨库去重归属 | 官方/候选入口 |
|---|---|---|---|---|---|
{sd_table}

## 四、常见问题

### 免费 AI 视频生成工具生成的短剧素材可以直接用于商业发行和变现吗？

不能直接假定可以。免费额度、去水印权限与商业使用权属于三个相互独立的授权维度，许多平台免费档明确限制商用或要求保留水印，同时还需核查小说原著改编权、人物肖像、声音克隆与背景音乐版权，并遵守发行平台的 AI 生成内容标识要求。

### 为什么即梦 AI 短剧工作室与 Seedance、Google Flow 与 Veo 在本库中被分开登记？

因为产品平台、底层视频生成模型、工作室工作流与 API 计费体系属于不同实体，不能因名称相近而错误合并。本库仅对同一产品（共 17 项，如 ChatGPT、Claude、Runway、ElevenLabs、Audacity 等）执行跨库实体 ID 复用，不同模型与工作室保持独立档案。
""")

    w("ai/short-drama/workflow/index.md", f"""---
title: AI短剧九步制作工作流与角色一致性指南
seoTitle: AI短剧怎么做？从剧本分镜到角色一致性与成片交付的九步工作流｜clash订阅云
h1: AI 短剧与 AI 漫剧九步制作工作流：角色资产管理、分镜控制与常见故障处理
breadcrumbTitle: 九步制作工作流
description: 拆解 AI 短剧从故事策划、分集剧本、角色三视图、静态分镜、参考生视频、配音配乐、剪辑字幕到权利审核与复盘的九步标准任务链。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# AI 短剧与 AI 漫剧九步制作工作流：角色资产管理、分镜控制与常见故障处理

> **Answer-First 核心结论**：AI 短剧与 AI 漫剧成片质量的最大瓶颈不是单一视频模型参数，而是**跨镜头角色脸部/服装漂移、音画口型错位与高返工率失控**。通过“先锁定角色资产卡与静态分镜、再小批量验证参考生视频、最后统一音频与剪辑交付”的九步任务链，可以显著压缩无效抽卡成本。

## 一、九步标准化生产任务链

| 步骤 | 环节名称 | 核心输出物 | 人工审核与风控要点 | 代表工具类别 |
|---:|---|---|---|---|
| 01 | 故事策划与定位 | 题材大纲、集数与单集时长规划 | 确认原著版权归属，避免搬运受保护作品 | 剧本策划（ChatGPT / Claude / DeepSeek） |
| 02 | 分集剧本与钩子 | 分集对白表、场景冲突与结尾悬念 | 人工复核人物动机与节奏，去除 AI 套话 | 剧本策划（Kimi / 豆包 / Gemini） |
| 03 | 角色资产定稿 | 角色正面/侧面/服装设定图与提示词卡 | 固定核心发色、服饰与光线词，建立统一参考图 | 角色图像（Midjourney / FLUX / ComfyUI） |
| 04 | 静态分镜图制作 | 按镜头编号的 9:16 或 16:9 静态关键帧 | 先在静态图阶段淘汰构图与透视错误，成本远低于直接抽视频 | 图像工具（Adobe Firefly / Canva / ChatGPT Image） |
| 05 | 视频生成与运镜 | 首尾帧/参考图驱动的 5–10 秒动态镜头 | 记录提示词、模型版本、返工次数与有效镜头比例 | 视频生成（可灵 / Seedance / Vidu / 海螺 / Runway / Flow） |
| 06 | 配音、音效与配乐 | 分角色对白音轨、环境音效与 BGM | 禁止未经授权克隆真人声音；核查音乐商用授权 | 音频工具（ElevenLabs / MiniMax Audio / Suno / Audacity） |
| 07 | 剪辑、字幕与画质修复 | 粗剪、对口型/字幕对齐、分辨率统一成片 | 检查帧率统一、字幕错别字与高光闪烁瑕疵 | 剪辑交付（剪映 / CapCut / DaVinci Resolve / Whisper / Topaz） |
| 08 | 权利审核与 AI 标识 | 版权自检表与合规发行成片 | 按发行平台规范添加 AI 生成内容声明 | 内部版权检查流程 |
| 09 | 真实数据复盘 | 完播率、单集实际账单与返工日志 | 基于真实账单迭代下批预算模型，不虚构收益数据 | 成本账本复盘 |
""")

    w("ai/short-drama/cost-and-rights/index.md", f"""---
title: AI短剧制作成本模型、预算计算器与版权合规
seoTitle: AI短剧制作成本怎么算？本地预算计算器与商用版权核查清单｜clash订阅云
h1: AI 短剧制作成本模型、交互式预算计算器与版权发行前核查清单
breadcrumbTitle: 成本模型与版权合规
description: 公开 AI 短剧视频生成秒数与返工系数预算公式，提供本地交互式成本估算工具，并逐项列出剧本、肖像、声音、音乐、商用权与 AI 标识核查要点。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# AI 短剧制作成本模型、交互式预算计算器与版权发行前核查清单

> **Answer-First 核心结论**：估算一部 AI 短剧的真实预算，绝不能只拿“成片总秒数 × 模型单价”粗算——真实生产中由于角色漂移、物理穿帮和运镜废片，**实际计费生成秒数往往是成片时长的 2.5 倍至 6 倍（返工系数）**，再叠加会员分摊、配音/音乐授权与人工剪辑成本，才是接近现实的总预算。

## 一、AI 短剧制作预算交互计算器

<DecisionToolsSuite only="short-drama-cost" />

## 二、发行前版权与合规 6 项必查清单（不构成正式法律意见）

1. **小说与剧本原著权**：确认故事为完全原创或已取得合法书面改编授权，不搬运他人连载作品；
2. **人物肖像与声音授权**：严禁未经授权使用真人肖像作为参考图或克隆特定演员、配音员及公众人物声线；
3. **工具套餐商用权核对**：逐一核查所用图像、视频、配音、音乐工具当前付费档是否包含**可商用、免水印与再分发授权**，不要把免费额度等同于商用许可；
4. **字体与配乐许可**：剪辑成片中的中文字体、音效包与背景音乐须具备合法商业授权或明确开源许可（如 CC0 / 商用免费字体）；
5. **AI 生成内容显著标识**：按照目标发行国家/地区法规及视频平台最新规则，在片头、简介或平台元数据中如实标注 AI 生成属性；
6. **区分预算估算与真实账单**：保留每期实际充值与 API 消耗流水，定期校准返工系数。
""")

    fr_table = "\n".join(
        f"| {r['code']} | {r['name']} | {r['category']} | {r['freeType']} | {r['platforms']} | [官方入口]({r['officialUrl']}) |"
        for r in free_res
    )
    w("resources/index.md", f"""---
title: 免费资源分享大全（48份独立档案）
seoTitle: 免费资源分享网站大全（48份）：网络检测、SEO工具、开源软件与免费AI｜clash订阅云
h1: 免费资源分享大全（48 份独立档案）：合法免费服务、开源软件与授权条件核查
breadcrumbTitle: 免费资源库
description: 完整导入 48 份免费资源档案，覆盖免费网络检测、SEO 站长工具、建站开发、设计素材、在线办公、开源桌面软件、学习文档与免费 AI 资源 8 大分类，严禁盗版破解并明确区分免费类型与商用边界。
schemaType: CollectionPage
datePublished: "{D}"
dateModified: "{D}"
---

# 免费资源分享大全（48 份独立档案）：合法免费服务、开源软件与授权条件核查

> **Answer-First 说明**：本资源库完整收录 **48 份合法免费公共服务、开源软件与免费基础计划**，覆盖 8 大常用效率与技术分类。本站严禁收录盗版软件、破解安装包、共享付费账号或来历不明的免费机场节点；所有条目均明确标明**免费类型**（开源软件 / 免费公共服务 / 免费基础计划 / 免费授权素材）及使用限制，不把“免费”等同于“无限制商用”或“永久免费”。

## 一、交互式 48 份免费资源分类浏览

<ExtendedKnowledgeHub dataset="resources" />

## 二、48 份免费资源完整静态索引表

| 编号 | 资源名称 | 所属分类 | 免费类型 | 访问平台 | 官方入口 |
|---|---|---|---|---|---|
{fr_table}
""")

    # =========================================================================
    # SEARCH, HTML SITEMAP, ABOUT/LEGAL/CHANGELOG, 404
    # =========================================================================
    w("search/index.md", f"""---
title: 站内全文搜索
seoTitle: 站内全文搜索｜clash订阅云
h1: 全站检索：搜索 34 家机场品牌、28 款客户端、网络协议、教程与扩展知识
breadcrumbTitle: 全站搜索
description: 基于 Pagefind 静态中文全文搜索索引，支持按机场品牌、客户端、设备订阅、网络套餐、教程风险与工具知识库分类检索。
noindex: true
schemaType: WebPage
datePublished: "{D}"
dateModified: "{D}"
---

# 全站检索：搜索 34 家机场品牌、28 款客户端、网络协议、教程与扩展知识

<PagefindSearch mode="inline" />
""")

    brand_links_md = " · ".join(f"[{b['name']}]({b['canonicalUrl']})" for b in brands)
    client_links_md = " · ".join(f"[{c['name']}]({c['canonicalUrl']})" for c in clients)

    w("sitemap/index.md", f"""---
title: HTML 网站地图
seoTitle: HTML 网站地图｜clash订阅云
h1: clash订阅云 HTML 网站地图（全站核心栏目与全部实体档案导航）
breadcrumbTitle: 网站地图
description: 完整列出 clash订阅云（clashvergety.homes）全部专题栏目、34 家机场品牌档案、28 份客户端档案、12 款工具及扩展知识库入口。
schemaType: CollectionPage
datePublished: "{D}"
dateModified: "{D}"
---

# clash订阅云 HTML 网站地图

- **XML 机器可读地图**：[sitemap.xml](/sitemap.xml) · **RSS 订阅源**：[rss.xml](/rss.xml) · **大模型辅助索引**：[llms.txt](/llms.txt)

## 核心专题栏目

- [首页](/) · [综合机场推荐](/airports/) · [IEPL/IPLC 专线研究](/airports/iepl-iplc/) · [高性价比与低预算](/airports/budget/) · [大流量与备用](/airports/high-traffic-backup/) · [横向比较合集](/airports/comparisons/) · [光速云同类横评](/airports/compare-guangsuyun-peers/) · [18 元档横评](/airports/compare-18yuan-tier/) · [25 元档横评](/airports/compare-25yuan-tier/)
- [Clash 订阅总览](/subscriptions/) · [订阅格式解析](/subscriptions/formats/) · [自研 vs 第三方订阅](/subscriptions/custom-vs-third-party/) · [订阅安全管理](/subscriptions/management/)
- [多设备场景总览](/devices/) · [多设备共用研究](/devices/multi-device/) · [Windows](/devices/windows/) · [macOS](/devices/macos/) · [Android](/devices/android/) · [iPhone/iPad](/devices/ios/) · [Linux](/devices/linux/) · [OpenWrt 路由器](/devices/router/) · [学生与轻度](/devices/student-light/) · [远程办公与重度](/devices/office-heavy/)
- [套餐研究总览](/plans/) · [低预算与年付](/plans/budget/) · [不限时流量](/plans/one-time/) · [大流量套餐](/plans/large-traffic/) · [每 GB 成本口径](/plans/cost-per-gb/) · [历史价格快照](/plans/price-history/)
- [网络观测总览](/network/) · [IEPL/IPLC/BGP 线路](/network/routes/) · [网络协议详解](/network/protocols/) · [全球节点地区](/network/regions/) · [性能指标解读](/network/metrics/) · [24 张原始实测截图证据库](/network/evidence/)
- [教程百科总览](/guides/) · [Clash 基础配置](/guides/clash-setup/) · [故障排查手册](/guides/troubleshooting/) · [系统代理与 TUN/DNS](/guides/tun-dns/) · [AI 办公网络条件](/guides/ai-office-network/) · [VPN 与代理区别](/guides/vpn-vs-proxy/)
- [风险档案总览](/risk/) · [预付风险与免费警示](/risk/prepay-and-free/) · [10 条数据冲突台账](/risk/conflicts/) · [历史档案与替代研究](/risk/historical-alternatives/)
- [12 款实用工具中心](/tools/) · [AI 工具库（45 份）](/ai/) · [AI 短剧制作大全（40 份）](/ai/short-drama/) · [短剧九步工作流](/ai/short-drama/workflow/) · [短剧成本与版权](/ai/short-drama/cost-and-rights/) · [免费资源库（48 份）](/resources/)
- [关于本站](/about/) · [隐私声明](/about/privacy/) · [使用条款](/about/terms/) · [免责声明与纠错](/about/disclaimer/) · [更新记录](/about/changelog/)

## 全部 34 家机场品牌独立档案

{brand_links_md}

## 全部 28 份代理客户端独立档案

{client_links_md}
""")

    w("about/index.md", f"""---
title: 关于 clash订阅云
seoTitle: 关于 clash订阅云（clashvergety.homes）：品牌定位、研究方法与联系方式｜clash订阅云
h1: 关于 clash订阅云：看懂网络订阅，连接每一种使用场景
breadcrumbTitle: 关于本站
description: 了解 clash订阅云（clashvergety.homes）的独立定位、八阶多设备研究模型、真实数据治理纪律、透明商业披露原则与官方联系渠道。
schemaType: WebPage
datePublished: "{D}"
dateModified: "{D}"
---

# 关于 clash订阅云：看懂网络订阅，连接每一种使用场景

clash订阅云（`https://clashvergety.homes/`）是一个以 **Clash 订阅服务、机场品牌研究、多设备客户端兼容、网络线路知识与透明消费决策** 为核心的独立中文技术内容平台。

## 我们的定位边界

- **非官方声明**：本站不是 Clash、Mihomo、sing-box 或任何代理客户端软件的官方项目，也不代表任何被收录或推广的机场服务商。
- **不提供代理服务**：本站不自建节点、不提供云网络/云存储或在线订阅托管服务，也不提供任何盗版软件或共享账号。
- **真实数据与透明商业**：本站通过原创研究与透明推广入口维持运营；商业展示顺序（以 [光速云](/brands/guangsuyun/) 为第一主推）、公开口径价格排序与原始实测截图证据三者严格分离。

## 当前收录资产规模（{D} 统计）

- 机场品牌独立档案：**{stats['brandCount']} 家**（结构化套餐 **{stats['structuredPlanCount']} 条**）
- 原始实测截图证据：**{stats['evidenceScreenshotCount']} 张**（覆盖 **{stats['brandsWithScreenshotCount']} 家**品牌，其余明确标未实测）
- 多设备代理客户端档案：**{stats['clientCount']} 份**（覆盖 6 大操作系统平台）
- 扩展知识库：**{stats['aiToolCount']} 份** AI 工具、**{stats['freeResourceCount']} 份**免费资源、**{stats['shortDramaToolCount']} 份** AI 短剧制作工具
- 网络实体云图：**{stats['graphNodeCount']} 个实体**、**{stats['graphEdgeCount']} 条可追溯关系**

## 联系方式（纠错、资料更新与合作）

- **Telegram**：[@XXFF555333](https://t.me/XXFF555333)（仅用于本站纠错、资料反馈或站务合作，不提供任何机场品牌的订单客服或售后退款处理）。
""")

    w("about/privacy/index.md", f"""---
title: 隐私声明
seoTitle: 隐私声明｜clash订阅云
h1: clash订阅云 隐私保护声明
breadcrumbTitle: 隐私声明
description: 说明 clash订阅云 纯静态架构的隐私保护原则：不要求注册账号，不收集用户私人订阅链接、Token、代理配置或支付信息。
schemaType: WebPage
datePublished: "{D}"
dateModified: "{D}"
---

# clash订阅云 隐私保护声明

1. **纯静态浏览，零私密数据收集**：clash订阅云 为静态生成的知识与消费研究网站，不设立站内用户账户系统，不收集姓名、手机号、支付凭据或私人网络浏览历史。
2. **本地工具离线运算**：本站 [实用工具中心](/tools/) 中的全部 12 款计算器、筛选器、比较器与故障诊断助手均在你的本地浏览器内存运行，**绝不要求、也绝不上传任何私人订阅 URL、密码、Token 或 YAML/JSON 配置文件**。
3. **第三方外链独立隐私政策**：点击本站指向开源项目仓库、官方应用商店或第三方服务商的外部链接后，你的访问与注册行为受目标站点各自的隐私政策管辖。
""")

    w("about/terms/index.md", f"""---
title: 使用条款与商业推广披露
seoTitle: 使用条款与商业推广披露｜clash订阅云
h1: 使用条款与商业推广关系透明披露
breadcrumbTitle: 使用条款与披露
description: 明确 clash订阅云 的推广联盟佣金披露规范、数据口径边界、知识产权声明及合法合规使用前提。
schemaType: WebPage
datePublished: "{D}"
dateModified: "{D}"
---

# 使用条款与商业推广关系透明披露

1. **透明推广披露**：本站页面中包含指向第三方网络服务商的推广注册链接，均统一标注 `rel="nofollow sponsored noopener"` 并在紧邻位置提示“含推广链接，通过链接注册可能为本站带来佣金”。佣金收益不会增加你的实际付款价格，亦不会驱使本站伪造实测速度或隐藏已知冲突与限制。
2. **数据仅供研究参考**：本站展示的套餐价格、优惠码、节点地区与原始截图均注明采集或整理日期，服务商可能随时调整现行条款，实际购买请以目标官网结算页与服务协议为准。
3. **合法合规前提**：请自觉遵守所在国家与地区的适用法律法规以及所访问第三方平台的服务条款。
""")

    w("about/disclaimer/index.md", f"""---
title: 免责声明与纠错渠道
seoTitle: 免责声明与资料纠错渠道｜clash订阅云
h1: 免责声明与资料纠错机制
breadcrumbTitle: 免责声明与纠错
description: 声明本站对第三方网络服务运营稳定性、退款条款、AI/流媒体可用性不作担保，并公布 Telegram @XXFF555333 纠错反馈流程。
schemaType: WebPage
datePublished: "{D}"
dateModified: "{D}"
---

# 免责声明与资料纠错机制

1. **非服务担保声明**：clash订阅云 不对任何第三方机场服务商的持续运营周期、实际晚高峰速度、AI/流媒体长期解锁状态、退款履约或账户安全承担担保责任。
2. **实测快照局限**：本站归档的 24 张原始测速与脚本检测截图仅反映截图所示测试时刻与特定机房后端的观察结果，不代表普通宽带长期稳定表现。
3. **纠错与更新通道**：若你发现任一品牌价格变更、套餐下架、官网入口失效、客户端官方链接迁移或文章事实错误，请通过 Telegram [@XXFF555333](https://t.me/XXFF555333) 提交可核验线索，本站将在核对后更新数据底座并在 [全站更新记录](/about/changelog/) 透明公示。
""")

    log_rows = "\n".join(
        f"| {item['date']} | {item['type']} | {item['summary']} | {item['affectedScope']} |"
        for item in update_log
    )
    src_rows = "\n".join(
        f"| `{s['sourceId']}` | {s['fileName']} | {s['version']} | {s['docDate']} | {s['scope']} |"
        for s in sources
    )
    w("about/changelog/index.md", f"""---
title: 全站数据来源与更新记录
seoTitle: 数据来源登记与全站内容更新记录｜clash订阅云
h1: 全站数据来源登记与内容更新记录
breadcrumbTitle: 更新记录
description: 公开 clash订阅云 的真实内容更新日志及 9 份基础文档 + 2 份原始截图证据包完整来源索引。
schemaType: WebPage
datePublished: "{D}"
dateModified: "{D}"
---

# 全站数据来源登记与内容更新记录

## 一、全站真实更新日志

| 日期 | 变更类别 | 更新内容摘要 | 影响范围 |
|---|---|---|---|
{log_rows}

## 二、原始只读资料来源登记（共 {len(sources)} 项）

| 来源 ID | 资料名称 | 版本 | 资料日期 | 覆盖范围 |
|---|---|---|---|---|
{src_rows}
""")

    w("404.md", f"""---
title: 页面未找到（404）
seoTitle: 页面未找到（404）｜clash订阅云
h1: 404｜未找到你访问的页面
description: 你访问的链接可能已迁移或不存在，请返回 clash订阅云 首页或使用站内搜索查找目标品牌与客户端资料。
noindex: true
schemaType: WebPage
datePublished: "{D}"
dateModified: "{D}"
---

# 404｜未找到你访问的页面

你访问的页面地址可能存在拼写错误或已经调整。你可以通过以下入口快速返回：

- [返回 clash订阅云 首页](/)
- [浏览全部 34 家机场品牌数据库](/brands/)
- [查阅光速云万字旗舰评测](/brands/guangsuyun/)
- [使用 Pagefind 全站搜索](/search/)
- [打开 HTML 网站地图](/sitemap/)
""")

    print("Part 2 generated: 37 pages (plans + network + guides + risk + tools + ai + resources + utility).")


if __name__ == "__main__":
    main()
