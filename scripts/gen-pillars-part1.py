#!/usr/bin/env python3
"""
Generate Part 1 of thematic pillars (22 rich pages):
- /airports/ (8 pages: hub, iepl-iplc, budget, high-traffic-backup, comparisons, compare-guangsuyun-peers, compare-18yuan-tier, compare-25yuan-tier)
- /subscriptions/ (4 pages: hub, formats, custom-vs-third-party, management)
- /devices/ (10 pages: hub, multi-device, windows, macos, android, ios, linux, router, student-light, office-heavy)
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

    # =========================================================================
    # AIRPORTS CLUSTER (8 PAGES)
    # =========================================================================
    iepl_brands = [b for b in brands if any(r in b["routes"] for r in ["IEPL", "IPLC"]) and not b["isHistorical"]]
    iepl_rows = "\n".join(
        f"| {b['order']:02d} | [{b['name']}]({b['canonicalUrl']}) | {' / '.join(b['routes'])} | {' / '.join(b['protocols']) or '待核实'} | {'已归档 ' + str(len(b['evidenceIds'])) + ' 张截图' if b['hasMeasuredScreenshot'] else '尚未实测'} |"
        for b in iepl_brands
    )

    w("airports/index.md", f"""---
title: Clash订阅与机场推荐全指南
seoTitle: 机场推荐与Clash机场选择指南：34家品牌研究与透明商业排序｜clash订阅云
h1: Clash 订阅与机场推荐全指南：按设备、预算与实测证据选对网络订阅
breadcrumbTitle: 综合机场推荐
description: clash订阅云综合机场推荐支柱页：解析 34 家收录机场品牌的商业展示顺序、光速云主推方案、IEPL/IPLC 专线资料、低预算与大流量选型方法及 18 家含原始实测截图品牌。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: 机场推荐榜单中的“第一主推”是否等于独立实测第一名？
    a: 不等于。clash订阅云将“商业主推展示顺序”“公开口径价格排序”与“原始实测截图证据”严格分离。光速云是本站第一商业主推品牌，并归档了 6 张三网原始实测图，但不同地区宽带、晚高峰负载与预算偏好因人而异，任何单一品牌都不应被宣称为绝对第一。
  - q: 新手第一次购买机场订阅应该直接买年付还是先买月付？
    a: 强烈建议先买一个月低门槛月付套餐（例如 18–25 元档）实测本地运营商晚高峰延迟、目标设备客户端兼容以及常用服务表现，确认稳定可用后再评估年付或一次性备用包，以控制预付费沉没成本风险。
  - q: 怎么快速判断一家机场是否适合多设备 Clash 订阅？
    a: 按三步核查：第一步看品牌是否对所购套餐开放第三方 Clash YAML 通用订阅（警惕仅限专属客户端或仅一次性档开放通用订阅的限制）；第二步看设备同时在线政策与流量总量；第三步核对本地客户端内核是否支持节点协议。
---

# Clash 订阅与机场推荐全指南：按设备、预算与实测证据选对网络订阅

> **Answer-First 核心结论**：挑选一家可靠的 Clash 机场订阅，不能只看宣传文案里的“无限速”“全解锁”或低至几元的年付折算价，而应沿着 **设备平台 → 客户端与订阅格式 → 传输协议与线路资料 → 真实支付周期与流量口径 → 原始证据与风险控制** 五步逐一核对。本站完整收录 **34 家机场品牌档案**，以 [光速云（2020 年运营、4 档确认套餐、6 张三网原始实测图）](/brands/guangsuyun/) 为第一商业主推，同时提供 14 家重点商业推荐与 19 家其他收录档案供透明横向对比。

## 一、三套严格分离的选型视角

为了杜绝传统推荐站把“佣金排序”伪装成“实测第一”的做法，本站把筛选决策明确拆分为三种视角：

1. **商业展示顺序（透明标注）**：第 01 位第一主推 [光速云](/brands/guangsuyun/)，第 02–15 位重点推荐（[暮光加速](/brands/twilight/)、[飞猫云](/brands/flycat/)、[微风网络](/brands/breezenet/)、[大佬云](/brands/dalaoyun/)、[星岛梦](/brands/xingdaomeng/)、[极连云](/brands/jilianyun/)、[速界](/brands/speedworld/)、[隐形人](/brands/invisible/)、[U1S1](/brands/u1s1/)、[唯兔云](/brands/weitu/)、[光年梯](/brands/guangnianti/)、[快狸](/brands/kuaili/)、[二猫云](/brands/ermaoyun/)、[Roxi](/brands/roxi/)），第 16–34 位其他收录。
2. **公开口径价格排序（排除历史档案）**：使用 [套餐价格排序工具](/tools/#plan-sorter) 严格区分实际月付、实际年付与一次性总量，绝不把年付折算月价混充真实月付。
3. **原始证据浏览（只读留档）**：通过 [24 张原始实测截图证据库](/network/evidence/) 直接核查 18 家含截图品牌的测试时间、协议、后端与 0B/低速异常条目。

## 二、按核心需求进入细分机场专题

| 你的真实需求 | 对应细分专题 | 核心关注指标 |
|---|---|---|
| 优先了解综合型第一主推与三网实测图 | [光速云万字深度评测](/brands/guangsuyun/) | 25 元 168GB 极速版、99 元年付、147 元 247GB 不限时、6 张原始实测截图 |
| 重视 IEPL / IPLC 专线与晚高峰波动控制 | [IEPL / IPLC 专线机场研究](/airports/iepl-iplc/) | 区分专线宣传与实际三网测试条件、多节点冗余度 |
| 学生或轻度办公、控制年度现金支出 | [高性价比与低预算机场研究](/airports/budget/) | 警惕近似年付折算价、核对实付总价与 60–110GB 档位 |
| 多端重度消耗或需要第二条应急备用线路 | [大流量与备用机场研究](/airports/high-traffic-backup/) | 500GB–1500GB 大流量档与 147 元等一次性不限时包 |
| 直接在同一价位横向对比多家品牌 | [品牌横向比较合集](/airports/comparisons/) | 18 元档、25 元档及主推同类 4 品牌实证横评 |

## 三、全站 34 家机场品牌交互筛选目录

<BrandDirectory :limit="15" :show-filters="true" />

查看全部 34 家完整列表（含第 16–34 位其他收录与 4 家历史留档）：[进入完整机场品牌数据库](/brands/)。

## 四、常见问题

### 机场推荐榜单中的“第一主推”是否等于独立实测第一名？

不等于。clash订阅云将“商业主推展示顺序”“公开口径价格排序”与“原始实测截图证据”严格分离。光速云是本站第一商业主推品牌，并归档了 6 张三网原始实测图，但不同地区宽带、晚高峰负载与预算偏好因人而异，任何单一品牌都不应被宣称为绝对第一。

### 新手第一次购买机场订阅应该直接买年付还是先买月付？

强烈建议先买一个月低门槛月付套餐（例如 18–25 元档）实测本地运营商晚高峰延迟、目标设备客户端兼容以及常用服务表现，确认稳定可用后再评估年付或一次性备用包，以控制预付费沉没成本风险。

### 怎么快速判断一家机场是否适合多设备 Clash 订阅？

按三步核查：第一步看品牌是否对所购套餐开放第三方 Clash YAML 通用订阅（警惕仅限专属客户端或仅一次性档开放通用订阅的限制）；第二步看设备同时在线政策与流量总量；第三步核对本地客户端内核是否支持节点协议。
""")

    w("airports/iepl-iplc/index.md", f"""---
title: IEPL与IPLC专线机场研究
seoTitle: IEPL机场与IPLC专线机场研究：线路资料核对与实测证据边界｜clash订阅云
h1: IEPL 与 IPLC 专线机场研究：哪些品牌资料标注专线，如何识别真实体验？
breadcrumbTitle: 专线机场研究
description: 梳理全站 34 家品牌中资料标注 IEPL 或 IPLC 专线的活跃品牌名单，解析专线技术原理、入口带宽与标称 2.5Gbps 口径差异，并关联已有原始实测截图。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: 只要品牌资料写了 IEPL 或 IPLC 专线，晚高峰就一定不会丢包或降速吗？
    a: 不一定。IEPL 与 IPLC 仅代表跨境段理论传输架构，实际晚高峰表现仍取决于入口机房带宽是否超售、本地宽带到国内入口的互联路由以及落地节点负载。因此仍需结合原始测试记录与月付实测验证。
  - q: 同一品牌的所有套餐都共享相同的专线节点吗？
    a: 并非必然。例如光速云专项资料中，极速版与定制版明确标注全球 IPLC，而轻量版与 147 元套餐标注为原生稳定节点；不同价位档位在节点池、流量倍率与带宽规格上可能存在差异，选购前须逐档核对。
---

# IEPL 与 IPLC 专线机场研究：哪些品牌资料标注专线，如何识别真实体验？

> **Answer-First 核心结论**：在网络代理领域，IEPL（国际以太网专线）与 IPLC（国际私有租用电路）旨在减少公网国际出口晚高峰拥塞，但“**资料标注专线**”属于品牌声明，不等于已独立验证全程物理专线或永不拥塞。下表汇总本站非历史档案中资料明确提及 IEPL 或 IPLC 的品牌及其原始截图归档状态。

## 一、专线与公网直连传输原理对照

<ObservatoryCharts chart="network-path-concept" />

## 二、资料记载含 IEPL / IPLC 架构的品牌汇总（{len(iepl_brands)} 家活跃档案）

| 商业序 | 品牌档案 | 资料记载线路 | 资料记载协议 | 原始截图证据 |
|---:|---|---|---|---|
{iepl_rows}

## 三、选购专线机场的 4 条实用核查原则

1. **优先核对同档位权益而非品牌总宣传**：例如查看 [光速云极速版（¥25/月，全球 IPLC，全节点 ×1）](/brands/guangsuyun/) 与轻量版在节点池与倍率上的各自说明，不跨套餐套用参数。
2. **结合本地运营商查看三网延迟差异**：华南用户离广深入口近、华东华北用户则对 BGP 入口与跨省互联更敏感；参考 [光速云 2026-08-19 电信/移动/联通三网测试对比](/brands/guangsuyun/#evidence) 可以直观看到地理距离带来的 RTT 差异。
3. **关注节点冗余数与自动故障转移**：哪怕是专线服务也会出现单节点临时 0B 维护，单地区拥有 5–20 个冗余节点并配合 Clash `fallback` 策略组更稳妥。
4. **延伸阅读**：[IEPL / IPLC / BGP 线路原理深度解析](/network/routes/) · [24 张原始实测截图证据库](/network/evidence/)。

## 四、常见问题

### 只要品牌资料写了 IEPL 或 IPLC 专线，晚高峰就一定不会丢包或降速吗？

不一定。IEPL 与 IPLC 仅代表跨境段理论传输架构，实际晚高峰表现仍取决于入口机房带宽是否超售、本地宽带到国内入口的互联路由以及落地节点负载。因此仍需结合原始测试记录与月付实测验证。

### 同一品牌的所有套餐都共享相同的专线节点吗？

并非必然。例如光速云专项资料中，极速版与定制版明确标注全球 IPLC，而轻量版与 147 元套餐标注为原生稳定节点；不同价位档位在节点池、流量倍率与带宽规格上可能存在差异，选购前须逐档核对。
""")

    w("airports/budget/index.md", f"""---
title: 高性价比与低预算机场研究
seoTitle: 便宜机场与高性价比机场研究：区分真实月付、年付折算与预付风险｜clash订阅云
h1: 高性价比与低预算机场研究：如何避开“低价折算陷阱”选到透明套餐？
breadcrumbTitle: 高性价比与低预算
description: 深入解析便宜机场、低价年付（99元/年、84元/年、85元/年等）与 15–20 元月付档的真实支付口径，明确区分近似年付折算价与实际月付价，并提示一元/免费机场风险。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: 为什么市场上大量标注“5.6 元/月”“8 元/月”的便宜机场实际下单要付七八十甚至近百元？
    a: 因为这些数字是“年付总价除以 12”的折算参考价，并非真正的按月支付价格。例如光速云轻量版实际支付 99 元/年（折合 8.25 元/月）；而大佬云、闪电鼠等 7 家低价年付品牌原始资料仅给近似折算价，下单前必须核清实付年总价。
  - q: 所谓“一元机场”“一分机场”或完全免费机场值得长期当主力吗？
    a: 不建议作为主力服务。超低价或免费节点普遍面临带宽严重超售、晚高峰大面积超时、IP 风控极高甚至隐私与流量劫持风险。若仅作临时应急，也切勿在无加密或来源不明的节点上传输敏感账密。
---

# 高性价比与低预算机场研究：如何避开“低价折算陷阱”选到透明套餐？

> **Answer-First 核心结论**：真正的“高性价比”不是首页数字最小，而是**实际支付金额、流量重置周期、客户端兼容性与运营风险四者的平衡**。如果你希望控制单次试错支出，优先看 15–25 元真实月付档；如果你月流量稳定在 50–100GB 且接受按年付费，可重点比较实付年总价透明的 79–137 元/年方案（如 [光速云轻量版 99 元/年](/brands/guangsuyun/)、[飞猫云 84 元学生版](/brands/flycat/)、[灵猫网络 85 元年付](/brands/civetnet/)、[微风网络 137 元清风年付](/brands/breezenet/)）。

## 一、月付名义每 GB 成本透明对照图

<ObservatoryCharts chart="cost-per-gb" />

## 二、低预算用户三类代表套餐格局

| 预算路径 | 代表品牌与档案 | 真实支付特征 | 核心避坑点 |
|---|---|---|---|
| **实付月付低门槛（¥15–¥20/月）** | [快狸（¥15起）](/brands/kuaili/)、[极连云（¥18/100GB）](/brands/jilianyun/)、[光年梯（¥18/110GB）](/brands/guangnianti/)、[唯兔云（¥19.9）](/brands/weitu/)、[二猫云（¥20/130GB）](/brands/ermaoyun/)、[U1S1（¥20/120GB）](/brands/u1s1/) | 单月试错资金敞口小 | 注意快狸月付限专属客户端；唯兔云节假日限量档非常态价 |
| **透明实付年付（¥79–¥137/年）** | [光速云轻量版（¥99/年·69GB/月）](/brands/guangsuyun/)、[无忧链接 MINI（¥79/年）](/brands/worryfree/)、[飞猫云学生版（¥84/年）](/brands/flycat/)、[灵猫网络（¥85/年）](/brands/civetnet/)、[二猫云（¥89/年）](/brands/ermaoyun/)、[Firefly（¥96/年）](/brands/firefly/)、[SOGO云（¥98/年）](/brands/sogoyun/)、[微风网络（¥137/年·100GB/月）](/brands/breezenet/) | 一次付清全年，折合 ¥6.6–¥11.4/月 | 明确不可按月退费；检查每月 60–100GB 是否够手机+电脑共用 |
| **近似折算参考类（年总价待核实）** | [大佬云](/brands/dalaoyun/)、[闪电鼠](/brands/shandianshu/)、[云界线](/brands/yunjiexian/)、[榴莲云](/brands/liulianyun/)、[环球梯](/brands/huanqiuti/)、[梯子云](/brands/tiziyun/)、[神行加速](/brands/shenxing/) | 原资料仅给约 ¥5.6–¥14/月折算值 | 本站拒绝反推年总价，务必在官网结算页核实真实付款额 |

> **全年总流量特别提醒**：[小明 Cloud](/brands/xiaoming-cloud/) 资料中的 365 天 600GB/2000GB 属于**全年总流量**而非每月重置流量，对比时请单独按一次性/年度总流量口径评估。

## 三、交互式同周期价格排序

<DecisionToolsSuite only="plan-sorter" />

## 四、常见问题

### 为什么市场上大量标注“5.6 元/月”“8 元/月”的便宜机场实际下单要付七八十甚至近百元？

因为这些数字是“年付总价除以 12”的折算参考价，并非真正的按月支付价格。例如光速云轻量版实际支付 99 元/年（折合 8.25 元/月）；而大佬云、闪电鼠等 7 家低价年付品牌原始资料仅给近似折算价，下单前必须核清实付年总价。

### 所谓“一元机场”“一分机场”或完全免费机场值得长期当主力吗？

不建议作为主力服务。超低价或免费节点普遍面临带宽严重超售、晚高峰大面积超时、IP 风控极高甚至隐私与流量劫持风险。若仅作临时应急，也切勿在无加密或来源不明的节点上传输敏感账密。
""")

    w("airports/high-traffic-backup/index.md", f"""---
title: 大流量机场与不限时备用机场研究
seoTitle: 大流量机场与备用机场推荐：多端高消耗与不限时流量包搭配策略｜clash订阅云
h1: 大流量机场与不限时备用机场研究：重度视频办公与应急防断连组合方案
breadcrumbTitle: 大流量与备用机场
description: 面向多设备重度流量用户与高可用办公群体，解析 500GB–1500GB 大流量月付档及 147 元等一次性不限时流量包的组合策略，附使用周期计算工具。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: 为什么远程办公或跨境业务用户建议配置“主用月付 + 不限时备用”双订阅？
    a: 任何单一机场都可能遭遇上游线路维护、入口波动或突发故障。在 Clash Verge Rev、FlClash 或 Shadowrocket 中同时导入一份主力月付订阅和一份不限时一次性流量包，平时不消耗备用流量，主线路波动时几秒内即可切换保障业务不中断。
  - q: 一次性不限时流量包适合拿来长期看 4K 视频吗？
    a: 不适合。以光速云 147 元 247GB 为例，名义每 GB 成本约 0.595 元，显著高于极速版月付的 0.149 元/GB。高频大流量用户应选用大流量月付档，一次性流量包只适合低频备用。
---

# 大流量机场与不限时备用机场研究：重度视频办公与应急防断连组合方案

> **Answer-First 核心结论**：如果你每月全设备总流量超过 **300GB–1000GB**，应重点考察单 GB 成本低、全节点 1 倍率或高额度月付方案（例如 [光速云极速版/定制版](/brands/guangsuyun/)、[U1S1 1500GB 大流量档](/brands/u1s1/)、[星岛梦 9 档产品线](/brands/xingdaomeng/)、[暮光加速 9 档套餐](/brands/twilight/)）；如果你担心主力机场突发维护影响开会或开发，最稳妥的做法是叠加一份**一次性不限时备用流量包**（例如 [光速云致敬斯诺克 147 永久套餐 247GB](/brands/guangsuyun/)）。

## 一、先测算你的多设备真实月流量

<DecisionToolsSuite only="traffic-estimator" />

## 二、大流量主力 + 一次性备用的典型组合架构

1. **高强度个人/家庭主机组合**：主力使用月付 150GB–500GB 级别专线套餐（如 [光速云极速版 25 元 168GB](/brands/guangsuyun/) 或 [U1S1 大流量档](/brands/u1s1/)），承担日常 4K 视频、AI 编程与云盘同步；
2. **应急不限时备胎**：在同一个 Clash 客户端里保留一份一次性总流量订阅（如 [光速云 147 元 247GB](/brands/guangsuyun/) 或 [暮光加速不限时方案](/brands/twilight/)），仅在主线路维护或特定地区节点波动时手动切入；
3. **独立 IP 商业定制**：若业务明确要求专属原生 IP 与独立带宽隔离，直接联系 [光速云定制版（¥680/月·500GB）](/brands/guangsuyun/) 线下核对部署细节，切勿用普通共享节点承载强风控账号。

## 三、估算你的备用流量包能用几个月

<DecisionToolsSuite only="onetime-calc" />

## 四、常见问题

### 为什么远程办公或跨境业务用户建议配置“主用月付 + 不限时备用”双订阅？

任何单一机场都可能遭遇上游线路维护、入口波动或突发故障。在 Clash Verge Rev、FlClash 或 Shadowrocket 中同时导入一份主力月付订阅和一份不限时一次性流量包，平时不消耗备用流量，主线路波动时几秒内即可切换保障业务不中断。

### 一次性不限时流量包适合拿来长期看 4K 视频吗？

不适合。以光速云 147 元 247GB 为例，名义每 GB 成本约 0.595 元，显著高于极速版月付的 0.149 元/GB。高频大流量用户应选用大流量月付档，一次性流量包只适合低频备用。
""")

    w("airports/comparisons/index.md", f"""---
title: 机场品牌原创横向比较合集
seoTitle: 机场横向对比专题：同价位套餐、Clash兼容与证据完整度并排研究｜clash订阅云
h1: 机场品牌原创横向比较合集：在同一口径下拆解核心差异
breadcrumbTitle: 品牌横向比较
description: 汇总 clash订阅云 原创多品牌横向比较专题，涵盖光速云与同梯队品牌对照、18 元月付档双强对比、25 元主力档四家横评，以及 4 品牌自由并排比较器。
schemaType: CollectionPage
datePublished: "{D}"
dateModified: "{D}"
---

# 机场品牌原创横向比较合集：在同一口径下拆解核心差异

> **Answer-First 说明**：本站所有横向比较坚持**同周期、同口径、未知不扣分、不虚构速度排名**四项原则。所有数据直接源自统一 JSON 底座，支持在下方交互式比较器中自由切换任意 4 家品牌并排核查。

## 一、精选横向比较专题文章

1. **[光速云 vs 暮光加速 vs 星岛梦 vs Roxi](/airports/compare-guangsuyun-peers/)**：围绕主推综合梯队，拆解付款周期丰富度、设备权益、Clash 兼容与实测证据差异。
2. **[18 元月付档横评：极连云（100GB） vs 光年梯（110GB）](/airports/compare-18yuan-tier/)**：同为 18 元 IEPL 档位，深度核对流量差额、协议披露度与 2026-08-11 原始测速图特征。
3. **[25 元主力档横评：光速云 vs 速界 vs 可信云 vs SOGO云](/airports/compare-25yuan-tier/)**：同为 25 元主流月付价位，逐项对比流量额度（168GB vs 150GB）、客户端自由度与 AI/流媒体证据完整度。

## 二、自由多品牌并排比较器（最多 4 家）

<DecisionToolsSuite only="brand-compare" />
""")

    w("airports/compare-guangsuyun-peers/index.md", f"""---
title: 光速云 vs 暮光加速 / 星岛梦 / Roxi 横向研究
seoTitle: 光速云对比暮光加速、星岛梦、Roxi：套餐结构、客户端与实测证据对比｜clash订阅云
h1: 光速云 vs 暮光加速 vs 星岛梦 vs Roxi：综合型机场付款周期与设备权益横向研究
breadcrumbTitle: 光速云同类横评
description: 在统一透明口径下对比光速云、暮光加速、星岛梦与 Roxi 四家重点品牌，拆解月付、年付、不限时流量、Clash 通用订阅兼容性及原始截图证据完整度。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 光速云 vs 暮光加速 vs 星岛梦 vs Roxi：综合型机场付款周期与设备权益横向研究

> **Answer-First 核心结论**：这四家品牌均位于本站前 15 家商业重点名单中，但产品结构各有侧重——[光速云](/brands/guangsuyun/) 以“4 档清晰分层 + 6 张三网原始实测图 + 自研/Clash 双支持”证据最完整；[暮光加速](/brands/twilight/) 拥有 9 档产品及不限时方案；[星岛梦](/brands/xingdaomeng/) 主打 9 档产品、1 倍流量与多设备并具备 1 张 2026-08-11 测速图；[Roxi](/brands/roxi/) 则以 VIP/SVIP 等级与免费档为特色但多项折扣与兼容性字段仍待官网核实。

## 一、四品牌核心参数并排对照

| 核对维度 | [光速云](/brands/guangsuyun/)（主推） | [暮光加速](/brands/twilight/) | [星岛梦](/brands/xingdaomeng/) | [Roxi](/brands/roxi/) |
|---|---|---|---|---|
| 档案商业位次 | 第 01 位（第一主推） | 第 02 位（重点推荐） | 第 06 位（重点推荐） | 第 15 位（重点推荐） |
| 资料记载产品结构 | 4 档确认（25/680 月付、99 年付、147 一次性）+ 3 档 V2.2 冲突待核 | 9 档套餐（含月付/不限时等） | 9 档套餐（1 倍流量资料） | VIP/SVIP + 免费档（6 档记录） |
| 线路与协议资料 | IEPL / IPLC / VLESS / SS / AnyTLS | BGP 调度等 | IEPL / 多设备资料 | 详见品牌档案 |
| 原始实测截图 | **6 张**（含 2026-08-11 及 2026-08-19 三网测速解锁） | 尚未实测（0 张） | **1 张**（2026-08-11 测速） | 尚未实测（0 张） |
| 核心选购注意 | 轻量版与 147 元不打折；2.5Gbps 属端口标称 | 无截图证据，建议小额月付试错 | 2026-08-11 测试时刻为凌晨 01:48，非晚高峰 | 资料首尾存在字段矛盾，年付折扣与免费日限额待核 |

## 二、按实际场景如何四选一？

- **想要同时兼顾 99 元轻量年付、25 元主力月付与 147 元备用包，且优先参考三网实测图**：直接从 [光速云极速版 25 元月付](/brands/guangsuyun/) 开始验证；
- **重点关注 BGP 多线调度与细分不限时档位**：对比 [暮光加速套餐表](/brands/twilight/#pricing)；
- **需要 9 档细粒度流量梯度且重视全节点 1 倍率**：对比 [星岛梦品牌档案](/brands/xingdaomeng/)；
- **想先研究带免费档与 VIP/SVIP 权益分级的服务**：先阅读 [Roxi 品牌档案与冲突提醒](/brands/roxi/)，核实免费日限额与退款条款后再决定。
""")

    w("airports/compare-18yuan-tier/index.md", f"""---
title: 18元月付档横评：极连云 vs 光年梯
seoTitle: 极连云对比光年梯：同为18元IEPL月付档的流量、协议与测速图研究｜clash订阅云
h1: 18 元月付档深度横评：极连云（100GB） vs 光年梯（110GB）
breadcrumbTitle: 18元档横评
description: 同属 18 元月付 IEPL 梯队的极连云与光年梯透明对比：核对 100GB 与 110GB 流量差、VLESS 协议披露、客户端双支持及 2026-08-11 原始测速截图细节。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 18 元月付档深度横评：极连云（100GB） vs 光年梯（110GB）

> **Answer-First 核心结论**：[极连云](/brands/jilianyun/) 与 [光年梯](/brands/guangnianti/) 均定价 **18 元/月**、均资料标注 **IEPL 专线** 与 **自研客户端 + 第三方订阅双支持**，且均归档了 **2026-08-11 原始测速截图**。两者在公开资料中的主要差异在于：光年梯月流量多 10GB（110GB vs 100GB，名义每 GB ¥0.164 vs ¥0.180）并明确写出 VLESS 协议；极连云则于 2026-08-11 22:46 晚高峰时段完成测试截图，而光年梯截图时间位于 14:38 日间。两者测试时段不同，不可据此直接排出速度先后。

## 一、核心参数对照表

| 比较维度 | [极连云](/brands/jilianyun/) | [光年梯](/brands/guangnianti/) |
|---|---|---|
| 入门月付价格与流量 | ¥18 / 月 · 100GB / 月 | ¥18 / 月 · 110GB / 月 |
| 名义每 GB 成本 | ¥0.180 / GB | ¥0.164 / GB |
| 资料记载运营年份 | 2024 年 | 2025 年 |
| 线路与协议资料 | IEPL 专线（协议待核实，测速图见 Shadowsocks） | IEPL 专线 · VLESS（测速图见 Shadowsocks） |
| 优惠码资料 | `ji8888`（适用条件待核） | `gnt6666`（适用条件待核） |
| 2026-08-11 测速时间 | 22:46:50 CST（晚间时段） | 14:38:04 CST（午后时段） |
| 共同局限 | 均未提供完整多档套餐表与独立 AI/流媒体解锁实测截图 | 均未提供完整多档套餐表与独立 AI/流媒体解锁实测截图 |

## 二、消费决策建议

- 若你预算严格卡在 18 元/月，两家都具备较低的月付试错门槛；
- 若你更看重多 10GB 月流量和明确 VLESS 协议资料，可先看 [光年梯档案](/brands/guangnianti/)；
- 若你更看重在 22:46 晚间批次有截图留档，可对比 [极连云档案](/brands/jilianyun/)；
- 若预算可上浮 7 元至 **25 元/月**，则可直接对比流量跃升至 **168GB/月** 且拥有 6 张三网测速解锁图的 [光速云极速版](/brands/guangsuyun/)（名义每 GB 降至 ¥0.149）。
""")

    w("airports/compare-25yuan-tier/index.md", f"""---
title: 25元月付档横评：光速云 vs 速界 vs 可信云 vs SOGO云
seoTitle: 25元机场对比：光速云、速界、可信云、SOGO云流量与实测证据横评｜clash订阅云
h1: 25 元主流月付档横评：光速云（168GB） vs 速界 / 可信云 / SOGO云（150GB）
breadcrumbTitle: 25元档横评
description: 聚焦 25 元/月最热门主流消费档位，横向对比光速云、速界、可信云与 SOGO云的流量额度、客户端支持、AI/流媒体证据状态及 2026-08-11 原始测速图。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 25 元主流月付档横评：光速云（168GB） vs 速界 / 可信云 / SOGO云（150GB）

> **Answer-First 核心结论**：在 25 元/月这一黄金主力价位，[光速云极速版](/brands/guangsuyun/)、 [速界](/brands/speedworld/)、 [可信云](/brands/kexinyun/) 与 [SOGO云](/brands/sogoyun/) 均标注了 IEPL/IPLC 专线资料且均归档了原始测速截图。按公开可复算数据，光速云在月流量额度（**168GB vs 150GB**，名义每 GB **¥0.149 vs ¥0.167**）、运营年限资料（2020 年）以及原始实测截图丰富度（**6 张含三网测速与 AI/流媒体解锁图** vs 单张测速图）上信息透明度更高。

## 一、四家 25 元主力档并排核查

| 对比项 | [光速云·极速版](/brands/guangsuyun/) | [速界](/brands/speedworld/) | [可信云](/brands/kexinyun/) | [SOGO云](/brands/sogoyun/) |
|---|---|---|---|---|
| 实付月价与流量 | ¥25 / 月 · **168GB** | ¥25 / 月 · 150GB | ¥25 / 月 · 150GB | ¥25 / 月 · 150GB（另有 98 元年付等 9 档） |
| 名义每 GB 成本 | **¥0.149 / GB** | ¥0.167 / GB | ¥0.167 / GB | ¥0.167 / GB |
| 线路与协议资料 | 全球 IPLC / IEPL · VLESS / SS / AnyTLS | IEPL · VLESS | IEPL · VLESS | IEPL / 多档套餐 |
| 客户端策略 | 自研 + Clash / Shadowrocket | 自研 + 第三方订阅 | 支持第三方客户端 | 专属客户端 + 通用订阅核对 |
| 原始实测截图 | **6 张**（2026-08-11 + 2026-08-19 三网与解锁） | 1 张（2026-08-11 15:39） | 1 张（15:32，日历日期待复核） | 1 张（2026-08-11 18:57） |
| AI/流媒体证据 | 已有 62/70 节点原始解锁截图（保留失败条目） | 资料强调 AI 场景，无独立解锁截图 | 资料明确缺乏统一 AI/流媒体实测 | 无独立解锁截图 |

## 二、横向结论与透明披露

以上四家均为本站收录并保留透明推广入口的品牌，且均非“独立长期性能排行榜”。如果你希望在 25 元价位获得更多月度流量冗余并同时参考三网实测及 AI 解锁原始截图，可优先核验 [光速云极速版](/brands/guangsuyun/)；若希望在同价位增加备用线路或横向比较 9 档产品线，可一并查阅 [速界](/brands/speedworld/)、[可信云](/brands/kexinyun/) 与 [SOGO云](/brands/sogoyun/)。
""")

    # =========================================================================
    # SUBSCRIPTIONS CLUSTER (4 PAGES)
    # =========================================================================
    w("subscriptions/index.md", f"""---
title: Clash订阅全指南与服务选择
seoTitle: Clash订阅是什么？Clash订阅推荐、订阅格式与多端管理全指南｜clash订阅云
h1: Clash 订阅全指南：从订阅原理、格式兼容到安全选择机场订阅服务
breadcrumbTitle: Clash 订阅全指南
description: 系统解释 Clash 订阅与机场服务的关系、Clash Verge Rev 与 Mihomo 内核演进、YAML/JSON/URI 订阅格式差异、自研客户端对比及订阅安全管理规范。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: Clash 客户端下载后为什么没有节点，Clash 自带订阅吗？
    a: 不自带。Clash 系列软件（包括 Clash Verge Rev、FlClash、Mihomo、OpenClash 等）纯粹是本地代理与规则分流工具，不包含任何服务器节点；用户需从合法渠道获取并导入兼容的订阅链接才能联网。
  - q: 机场提供的 Clash 订阅链接可以随意发给别人或贴到在线转换网站吗？
    a: 绝对不可以。订阅链接本质上包含你的账户鉴权 Token，泄露给他人会导致流量被盗刷甚至账号被风控封禁；同时切勿把私人订阅 URL 粘贴到来源不明的在线订阅转换站，避免凭据被日志记录。
---

# Clash 订阅全指南：从订阅原理、格式兼容到安全选择机场订阅服务

> **Answer-First 核心结论**：所谓 **Clash 订阅（Clash Subscription）**，是一条由机场服务商生成、按标准 YAML 语法下发节点参数与分流规则的 HTTPS 配置链接。客户端（如 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Stash](/clients/stash/)、[OpenClash](/clients/openclash/)）只需定时拉取该链接，即可自动同步最新节点 IP、端口与路由策略，无需手工逐条录入服务器。

## 一、Clash 订阅与机场服务的关系图谱

很多刚接触多设备代理的用户容易把“下载 Clash”误认为“买好了网络服务”。在 clash订阅云 的八阶模型中，两者的分工非常明确：
- **Clash 生态软件（客户端 + Mihomo 内核）**：相当于“浏览器或播放器”，开源免费（iOS 商店第三方付费软件除外），负责本地流量接管、规则匹配与加密握手；
- **机场订阅服务（如 [光速云](/brands/guangsuyun/) 等 34 家品牌）**：相当于“内容与链路提供方”，按月付、年付或一次性流量包提供跨境中转/专线节点与订阅配置下发接口。

## 二、深入阅读 Clash 订阅三大核心专题

1. **[订阅格式深度解析（Clash YAML / sing-box JSON / 节点 URI）](/subscriptions/formats/)**：彻底搞懂为什么不同客户端导入同一链接会报错，以及如何核对内核版本与协议字段。
2. **[自研客户端 vs 第三方 Clash 通用订阅对比](/subscriptions/custom-vs-third-party/)**：帮你判断什么场景用品牌专属 App 更省心，什么场景必须坚持开放标准 Clash 订阅。
3. **[订阅链接管理、更新频率与隐私安全规范](/subscriptions/management/)**：防止订阅 Token 泄露、排查定时更新失败及多机场策略组合并方法。

## 三、交互式查看订阅格式与客户端、品牌关系

<NetworkCloudGraph :compact="true" />

## 四、常见问题

### Clash 客户端下载后为什么没有节点，Clash 自带订阅吗？

不自带。Clash 系列软件（包括 Clash Verge Rev、FlClash、Mihomo、OpenClash 等）纯粹是本地代理与规则分流工具，不包含任何服务器节点；用户需从合法渠道获取并导入兼容的订阅链接才能联网。

### 机场提供的 Clash 订阅链接可以随意发给别人或贴到在线转换网站吗？

绝对不可以。订阅链接本质上包含你的账户鉴权 Token，泄露给他人会导致流量被盗刷甚至账号被风控封禁；同时切勿把私人订阅 URL 粘贴到来源不明的在线订阅转换站，避免凭据被日志记录。
""")

    w("subscriptions/formats/index.md", f"""---
title: 订阅格式解析：Clash YAML、sing-box JSON与节点URI
seoTitle: 订阅格式详解：Clash YAML、sing-box JSON与Base64节点URI区别｜clash订阅云
h1: 网络订阅格式全解析：Clash YAML、sing-box JSON 与节点 URI 如何正确匹配客户端？
breadcrumbTitle: 订阅格式解析
description: 对比 Clash YAML、sing-box JSON、Base64 节点 URI、Surge 与 Quantumult X 配置格式的结构差异，解决导入报错与协议不识别问题。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# 网络订阅格式全解析：Clash YAML、sing-box JSON 与节点 URI 如何正确匹配客户端？

> **Answer-First 核心结论**：订阅导入报错 80% 源于**格式错配**或**内核版本过旧**。Clash 系客户端（Clash Verge Rev、FlClash、OpenClash）读取 **Clash YAML**；sing-box 系客户端（SFA/SFI、Hiddify、Karing、HomeProxy）读取 **sing-box JSON** 或自带转换；v2rayN、v2rayNG、Shadowrocket 则广泛兼容 **Base64 节点 URI**。

## 一、主流订阅格式对照表

| 订阅格式 | 核心结构特点 | 典型适配客户端 | 常见报错原因 |
|---|---|---|---|
| **Clash YAML** | 同时包含 `proxies` 节点、`proxy-groups` 策略组与 `rules` 分流规则 | [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Stash](/clients/stash/)、[OpenClash](/clients/openclash/) | 使用旧版停止维护内核导致无法解析 VLESS/Hysteria 2/AnyTLS 字段 |
| **sing-box JSON** | 严格 JSON Schema，定义 `inbounds`、`outbounds`、`route` 与 `dns` | [sing-box for Android](/clients/sing-box-android/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[HomeProxy](/clients/homeproxy/) | sing-box 1.11+ 版本语法迁移导致旧模板字段弃用 |
| **Base64 / 节点 URI** | 由 `ss://`、`vless://`、`trojan://` 单行链接经 Base64 编码组成 | [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[Shadowrocket](/clients/shadowrocket/) | 仅含节点列表不含高级分流规则，需依赖客户端本地内置规则库 |
| **Surge / Quantumult X 专用配置** | 苹果生态高级网络调试工具专属 INI 风格配置段 | [Surge 5](/clients/surge-ios/)、[Surge Mac](/clients/surge-mac/)、[Quantumult X](/clients/quantumult-x/) | 需服务商提供对应 User-Agent 识别或本地编写合规模块 |

## 二、如何判断机场套餐是否提供兼容格式？

- 下单前查阅本站 [多设备兼容性查询工具](/tools/#compat-query) 与目标品牌档案；
- 注意部分品牌会按浏览器或客户端 `User-Agent` 动态下发不同格式（例如同一条订阅 URL 用 Clash Verge Rev 请求返回 YAML，用 Shadowrocket 请求返回 Base64）；
- 若原资料标注“专属客户端为主”或“仅一次性档开放第三方订阅”（如 [快狸](/brands/kuaili/)），则不要指望月付档直接导出 Clash YAML。
""")

    w("subscriptions/custom-vs-third-party/index.md", f"""---
title: 自研客户端 vs 第三方Clash通用订阅对比
seoTitle: 机场自研客户端与Clash第三方通用订阅有什么区别？优缺点全对比｜clash订阅云
h1: 自研客户端 vs 第三方通用订阅：新手省心与多设备掌控如何取舍？
breadcrumbTitle: 自研 vs 通用订阅
description: 深度比较机场品牌专属自研客户端与 Clash Verge Rev、Shadowrocket 等开源/通用第三方客户端在安全性、分流自由度、多机场切换及软路由支持上的核心差异。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 自研客户端 vs 第三方通用订阅：新手省心与多设备掌控如何取舍？

> **Answer-First 核心结论**：**自研客户端**胜在“登录即连、无需折腾 YAML”，适合零基础单设备用户；**第三方通用订阅**（Clash / sing-box / Shadowrocket）胜在“开源透明、可自定义 AI/国内分流、支持多机场备用切换且全面覆盖 Linux 与 OpenWrt 软路由”。最理想的选择是像 [光速云](/brands/guangsuyun/)、[速界](/brands/speedworld/)、[极连云](/brands/jilianyun/) 这样同时提供两者的双支持品牌。

## 一、核心维度逐项对照

| 评估维度 | 品牌自研专属客户端 | 第三方通用客户端（Clash Verge Rev / FlClash / Shadowrocket） |
|---|---|---|
| 新手上手门槛 | 极低：输入邮箱密码即可一键连接 | 中等：需复制订阅链接并理解规则模式/系统代理 |
| 代码透明度与安全审计 | 多数闭源，依赖对服务商本身的信任 | 主流内核（Mihomo、sing-box、Xray）与桌面客户端开源可核查 |
| 精细分流能力 | 通常仅提供“智能/全局”两档开关 | 可把 ChatGPT/Gemini 精准指向日/新/美节点，香港负责日常低延迟 |
| 多机场防断连备用 | 无法导入其他品牌节点 | 可在同一界面同时管理主用月付 + 不限时备用两家订阅 |
| Linux / OpenWrt 支持 | 极少覆盖软路由或无头服务器 | 完整支持 OpenClash、Nikki、HomeProxy、v2rayA |

## 二、常见“客户端锁定”避坑提醒

在 34 家收录品牌中，[飞猫云](/brands/flycat/)、[隐形人](/brands/invisible/)、[灵猫网络](/brands/civetnet/)、[无忧链接](/brands/worryfree/) 等品牌均突出自研/专属客户端体验，而 [快狸](/brands/kuaili/) 明确记录第三方订阅仅限一次性套餐。如果你名下有 OpenWrt 路由器、Linux 开发机，或习惯使用 Surge / Stash / Clash Verge Rev，务必优先核对目标套餐的第三方通用订阅权限。
""")

    w("subscriptions/management/index.md", f"""---
title: 订阅链接管理与隐私安全规范
seoTitle: Clash订阅链接安全管理指南：防泄露、防拉取失败与多机场合并｜clash订阅云
h1: Clash 订阅链接管理与隐私安全规范：保护账户 Token 与稳定更新策略
breadcrumbTitle: 订阅管理与安全
description: 讲解 Clash 订阅链接的鉴权本质、本地安全备份、定时更新间隔设置、防止在线订阅转换泄露凭据以及主用+备用多配置管理规范。
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# Clash 订阅链接管理与隐私安全规范：保护账户 Token 与稳定更新策略

> **Answer-First 核心结论**：一条 Clash 订阅 URL 相当于你的**免密网络通行证**。安全管理的四条底线是：**不外传订阅链接、不粘贴至来源不明的公开在线订阅转换站、定期在官网重置泄露 Token、优先使用客户端原生直连或可信本地规则覆写**。

## 一、订阅日常维护的 5 个关键习惯

1. **合理设置自动更新间隔**：建议设为 12–24 小时自动更新，既能及时同步服务商更换的新节点入口，又避免过于频繁拉取触发面板速率限制；
2. **使用客户端内置“覆写（Merge / Script）”替代第三方在线转换**：Clash Verge Rev 与 FlClash 均支持本地规则覆写，完全无需把私有订阅链接发送给陌生公网服务器；
3. **保存一份离线节点或备用订阅**：若主力订阅域名遭遇临时 DNS 干扰导致无法更新，可切换至备用订阅（如 [光速云 147 元不限时流量包](/brands/guangsuyun/)）或开启“通过代理更新订阅”拉取最新配置；
4. **切勿公开截图包含完整订阅地址与端口密码的面板画面**：本站所有对外展示的测试截图均遵循脱敏规范，严禁泄露私人凭据；
5. **异常流量暴增立即重置订阅链接**：一旦发现面板流量在非使用时段异常扣除，第一时间在官网后台点击“重置订阅链接”并重新导入全部设备。
""")

    # =========================================================================
    # DEVICES CLUSTER (10 PAGES)
    # =========================================================================
    w("devices/index.md", f"""---
title: 多设备网络订阅场景总览
seoTitle: 多设备机场订阅与客户端场景指南：Windows、Mac、Android、iOS、Linux与路由器｜clash订阅云
h1: 多设备网络订阅场景总览：为你的每一台终端匹配客户端与套餐
breadcrumbTitle: 设备场景总览
description: 以“先看设备，再选客户端，后核套餐”为主线，系统覆盖 Windows、macOS、Android、iPhone/iPad、Linux、OpenWrt 路由器、多设备共用、学生轻量与重度办公场景。
schemaType: CollectionPage
datePublished: "{D}"
dateModified: "{D}"
---

# 多设备网络订阅场景总览：为你的每一台终端匹配客户端与套餐

> **Answer-First 核心结论**：90% 的代理使用挫败感并非源于网速慢，而是**没有按设备生态提前规划客户端与订阅格式**。例如 iPhone 用户需要正版 App Store 客户端、macOS 区分 Apple Silicon 与 Intel、OpenWrt 软路由必须要求标准第三方订阅。从下方选择你的主力设备即可进入对应深度指南。

## 一、六大操作系统与四大使用场景入口

| 场景类别 | 专题入口 | 核心关注重点 |
|---|---|---|
| **多端协同核心研究（S 级）** | [手机+电脑+平板多设备共用研究](/devices/multi-device/) | 同时在线策略、多端流量叠加测算、统一订阅管理 |
| **Windows 电脑** | [Windows 电脑订阅专题](/devices/windows/) | Clash Verge Rev / v2rayN、系统代理与 TUN 虚拟网卡 |
| **macOS 电脑** | [macOS 电脑订阅专题](/devices/macos/) | Apple Silicon / Intel 架构、网络扩展授权与终端代理 |
| **Android 手机与平板** | [Android 手机订阅专题](/devices/android/) | FlClash / v2rayNG、CPU ABI 匹配、按应用分流与保活 |
| **iPhone 与 iPad** | [iPhone 与 iPad 订阅专题](/devices/ios/) | Shadowrocket / Stash / Surge 正版获取与内存上限 |
| **Linux 桌面与终端** | [Linux 桌面与终端专题](/devices/linux/) | DEB/RPM/AppImage、v2rayA、systemd 托管与环境变量 |
| **路由器与家庭网络** | [OpenWrt 路由器与家庭网络专题](/devices/router/) | OpenClash / Nikki / HomeProxy、firewall4 与闪存核查 |
| **学生与轻度用户** | [学生与低预算轻度使用专题](/devices/student-light/) | 60–100GB 流量边界、年付预付风险控制 |
| **远程办公与重度流量** | [远程办公与重度流量专题](/devices/office-heavy/) | 多端大流量、AI 工具分流与主备双订阅架构 |

## 二、快速核查目标设备与品牌兼容状态

<DecisionToolsSuite only="compatibility" />
""")

    w("devices/multi-device/index.md", f"""---
title: 多设备网络订阅选择研究
seoTitle: 手机电脑共用机场推荐与多设备Clash订阅选择研究｜clash订阅云
h1: 多设备网络订阅选择研究：手机、电脑、平板与路由器共用一份套餐的完整方法论
breadcrumbTitle: 多设备共用研究
description: 深度研究单账户在 Windows、macOS、Android、iPhone 与路由器多端共用时的设备数规则、真实流量叠加模型、跨平台客户端组合及总拥有成本（TCO）核算。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
faqItems:
  - q: 机场套餐写着“不限设备”是不是就可以和十几个朋友合租一个账号？
    a: 不可以。“不限设备”在行业通行服务条款中通常指允许单个用户本人名下的多台手机、电脑、平板自由切换或同时登录，绝不等于允许跨地区多人合租或公开分享订阅链接。触发多地高频并发 IP 风控极易导致账号限速或封停。
  - q: 手机和电脑同时连接同一份订阅，流量是分开算还是合在一起扣？
    a: 全部设备共享同一个账户的总流量池。此外，电脑端系统更新、网盘同步与高清视频消耗远高于手机，多设备共用时的月度总消耗往往比单设备预估高出 50%–100%，建议用流量估算器逐台核算。
  - q: 跨 Windows、Mac、iOS、Android 四端最省心的客户端组合是什么？
    a: 希望统一使用 Clash YAML 订阅格式时，Windows/macOS/Linux 可选 Clash Verge Rev 或 FlClash，Android 可选 FlClash 或 Clash Meta for Android，iOS 端在官方 App Store 购买 Stash 或 Shadowrocket 即可共享同一套标准订阅生态。
---

# 多设备网络订阅选择研究：手机、电脑、平板与路由器共用一份套餐的完整方法论

> **Answer-First 核心结论**：现代个人用户通常同时持有 **1 台主力电脑 + 1–2 部手机 + 1 台平板或家用软路由**。要让所有设备顺畅共用同一份机场套餐，必须同时满足四项硬条件：**1. 套餐支持多终端在线（如 [光速云四档均资料标注不限设备](/brands/guangsuyun/)）**；**2. 开放标准第三方通用订阅（Clash YAML / 通用 URI）**；**3. 流量池足以覆盖全部设备叠加消耗**；**4. 跨平台客户端保持较新内核以统一识别 VLESS/SS/AnyTLS 等节点协议**。

## 一、多设备共用最常踩的 4 个隐形坑

1. **只买到“限专属客户端”的套餐**：某些低价档位只允许登录品牌自家 App，导致 iPad、Linux 开发机或 OpenWrt 软路由彻底无法接入。购前务必查阅 [客户端兼容性查询工具](/tools/#compat-query)。
2. **低估多端叠加流量**：手机每天看 1 小时 1080p 视频大约消耗 45GB/月，电脑办公+AI+高清视频再消耗 80–120GB/月，叠加平板或电视盒子，60GB 轻量年付套餐往往在月中就会见底。
3. **不同端内核版本不一致导致部分节点“失踪”**：例如电脑端升级了新版 Mihomo 能连 AnyTLS 与 Hysteria 2，但旧手机上的老版 Clash Meta 无法解析新节点，误以为机场大面积宕机。
4. **把“软件买断费”漏算进总预算**：Windows/Android 开源客户端通常免费，但 iPhone 端 [Shadowrocket](/clients/shadowrocket/)、[Stash](/clients/stash/)、[Surge 5](/clients/surge-ios/) 属于官方 App Store 商业付费软件，计算首年支出时应把一次性软件费用与订阅月费分开列出。

## 二、按设备数量估算全家/个人月流量

<DecisionToolsSuite only="traffic-estimator" />

## 三、三套高兼容跨平台客户端搭配方案

| 组合定位 | Windows / macOS / Linux | Android 手机/平板 | iPhone / iPad | OpenWrt 软路由 | 共同订阅格式 |
|---|---|---|---|---|---|
| **Mihomo / Clash 统一流（推荐）** | [Clash Verge Rev](/clients/clash-verge-rev/) / [FlClash](/clients/flclash/) | [FlClash](/clients/flclash/) | [Stash](/clients/stash/) / [Shadowrocket](/clients/shadowrocket/) | [OpenClash](/clients/openclash/) / [Nikki](/clients/nikki/) | Clash YAML |
| **sing-box 现代化统一流** | [Hiddify](/clients/hiddify/) / [Karing](/clients/karing/) / [sing-box macOS](/clients/sing-box-macos/) | [sing-box for Android](/clients/sing-box-android/) / [Hiddify](/clients/hiddify/) | [sing-box for iOS](/clients/sing-box-ios/) / [Karing](/clients/karing/) | [HomeProxy](/clients/homeproxy/) | sing-box JSON / 通用订阅 |
| **轻量节点直连流** | [v2rayN](/clients/v2rayn/) | [v2rayNG](/clients/v2rayng/) | [Shadowrocket](/clients/shadowrocket/) | [PassWall2](/clients/passwall2/) | Base64 节点 URI |

## 四、核算你的多设备年度总拥有成本（软件 + 订阅）

<DecisionToolsSuite only="subscription-cost" />

## 五、常见问题

### 机场套餐写着“不限设备”是不是就可以和十几个朋友合租一个账号？

不可以。“不限设备”在行业通行服务条款中通常指允许单个用户本人名下的多台手机、电脑、平板自由切换或同时登录，绝不等于允许跨地区多人合租或公开分享订阅链接。触发多地高频并发 IP 风控极易导致账号限速或封停。

### 手机和电脑同时连接同一份订阅，流量是分开算还是合在一起扣？

全部设备共享同一个账户的总流量池。此外，电脑端系统更新、网盘同步与高清视频消耗远高于手机，多设备共用时的月度总消耗往往比单设备预估高出 50%–100%，建议用流量估算器逐台核算。

### 跨 Windows、Mac、iOS、Android 四端最省心的客户端组合是什么？

希望统一使用 Clash YAML 订阅格式时，Windows/macOS/Linux 可选 Clash Verge Rev 或 FlClash，Android 可选 FlClash 或 Clash Meta for Android，iOS 端在官方 App Store 购买 Stash 或 Shadowrocket 即可共享同一套标准订阅生态。
""")

    device_specs = [
        ("windows", "Windows 电脑订阅与客户端专题", "Windows电脑机场订阅与Clash客户端指南：系统代理、TUN模式与架构核对｜clash订阅云", "Windows 电脑代理订阅与客户端实战指南", "Windows 10/11 是桌面办公与开发的主力平台。安装前务必核对 x64 与 ARM64 架构，避免下载早已停止维护的旧版 Clash for Windows，优先选用官方开源的 Clash Verge Rev、FlClash 或 v2rayN。", ["clash-verge-rev", "flclash", "v2rayn", "clash-nyanpasu", "hiddify", "karing", "clash-mi", "clash-party"], "1. 浏览器访问优先开启规则模式与系统代理；2. Git、WSL2、Docker 与 UWP 应用不走传统系统 HTTP 代理，需在 Clash Verge Rev 中安装服务模式并开启 TUN 虚拟网卡；3. 排查 Windows Defender 误报与同时运行的杀软/加速器路由冲突。"),
        ("macos", "macOS 电脑订阅与客户端专题", "Mac机场订阅与macOS客户端指南：Apple Silicon适配与网络扩展权限｜clash订阅云", "macOS 电脑代理订阅与客户端配置指南", "macOS 设备选购与配置客户端时，首要核查芯片架构（Apple Silicon arm64 与 Intel x86_64 不可混装，通用包标记 Universal），并在启用 TUN 或增强模式前了解 macOS 系统网络扩展授权机制。", ["clash-verge-rev", "flclash", "clash-nyanpasu", "surge-mac", "sing-box-macos", "hiddify", "karing"], "1. 优先从官方 GitHub Releases 或官方正版渠道安装对应芯片架构 DMG/PKG；2. 终端开发用户可在 `.zshrc` 中配置快速代理别名，或启用 TUN 模式统一接管命令行与 Homebrew；3. 保持 macOS Gatekeeper 系统保护开启，不运行来路不明的未签名脚本。"),
        ("android", "Android 手机与平板订阅专题", "Android安卓机场订阅与客户端指南：APK架构、VPN权限与按应用分流｜clash订阅云", "Android 手机与平板代理订阅完整指南", "Android 生态客户端选择丰富，核心关注三点：核对 CPU ABI（现代主流手机基本为 arm64-v8a）、仅从官方 GitHub 或正规商店核验开发者签名下载、合理配置按应用分流与后台电池白名单。", ["flclash", "v2rayng", "clash-meta-for-android", "nekobox-android", "sing-box-android", "hiddify", "karing", "clash-mi"], "1. Android 系统只允许同时激活一个 VPNService 应用，启用代理客户端时切勿与系统自带或第三方 VPN 同时开启；2. 在应用分流白名单/黑名单中将国内银行、地图、外卖与高德/微信设为直连，避免定位漂移与风控提示；3. 将客户端加入电池优化白名单防止锁屏断连。"),
        ("ios", "iPhone 与 iPad 订阅专题", "iPhone与iPad机场订阅指南：Shadowrocket、Stash正版获取与配置要点｜clash订阅云", "iPhone 与 iPad 代理订阅合规指南", "iOS / iPadOS 平台严格受 App Store 沙盒与商店地区政策约束。本站严禁提供共享付费账号、破解 IPA 或不明企业证书，仅引导用户通过合法官方商店获取 Shadowrocket、Stash、Quantumult X 或 Surge 5 等正版软件。", ["shadowrocket", "stash", "quantumult-x", "surge-ios", "sing-box-ios", "streisand", "potatso", "oneclick"], "1. 不同地区 App Store 上架状态与售价存在差异，请以官方商店页面当期信息为准；2. iOS 的 NetworkExtension 进程有严格内存限额，订阅规则过于庞大容易导致后台被系统查杀，建议精简规则集；3. 一次性买断软件费用与机场月费分开核算，可借助本站费用计算器评估全年支出。"),
        ("linux", "Linux 桌面与终端订阅专题", "Linux代理客户端与机场订阅指南：Ubuntu、Debian、AppImage与v2rayA｜clash订阅云", "Linux 桌面与终端代理订阅配置指南", "Linux 用户需先区分“图形桌面环境（Ubuntu/Fedora/Arch）”与“无头服务器/容器终端”。不同发行版包格式（DEB、RPM、AppImage、AUR）与权限管理差异极大，切忌套用未经核实的远程一键安装脚本。", ["clash-verge-rev", "v2rayn", "flclash", "v2raya", "sing-box-desktop", "hiddify"], "1. 桌面用户优先从官方仓库下载对应架构（amd64/arm64）的 DEB/RPM 或 AppImage；2. 服务器与远程终端优先通过 systemd 托管内核服务，按需设置 `HTTP_PROXY` / `HTTPS_PROXY` 环境变量；3. 透明代理配置须先核对内核是否使用 `nftables` 或 `iptables` 并留好本地回滚入口。"),
        ("router", "OpenWrt 路由器与家庭网络专题", "OpenWrt软路由机场订阅指南：OpenClash、Nikki与HomeProxy兼容性研究｜clash订阅云", "OpenWrt 路由器与家庭局域网代理订阅指南", "在家庭网关层部署代理可以让电视盒子、游戏机、智能音箱与全家手机电脑自动获得分流网络，但软路由折腾门槛最高：必须先确认目标机场套餐开放标准 Clash YAML 或 sing-box 通用订阅（如光速云支持 Clash 通用订阅，而快狸月付档受限）。", ["openclash", "passwall2", "nikki", "homeproxy"], "1. 部署前核对路由器 CPU 架构（x86_64、aarch64、mipsel）、可用内存与剩余闪存空间；2. 确认 OpenWrt 固件使用的是 `firewall4` (nftables) 还是旧版 `firewall3` (iptables)；3. 修改网络防火墙前务必备份配置，切勿关闭路由器基础安全防护或盲目运行不明脚本。"),
    ]

    for slug, title, seo, h1, lead, cl_ids, steps_txt in device_specs:
        matched_cls = [c for c in clients if c["clientId"] in cl_ids]
        cl_rows = "\n".join(
            f"| [{c['name']}]({c['canonicalUrl']}) | {' / '.join(c['cores'])} | {c['researchFocus']} | [官方入口]({c['officialUrl']}) |"
            for c in matched_cls
        )
        w(f"devices/{slug}/index.md", f"""---
title: {title}
seoTitle: {seo}
h1: {h1}
breadcrumbTitle: {title.split('订阅')[0]}
description: {lead}
schemaType: TechArticle
datePublished: "{D}"
dateModified: "{D}"
---

# {h1}

> **Answer-First 核心结论**：{lead}

## 一、本平台已收录客户端档案（{len(matched_cls)} 款）

| 客户端名称 | 关联内核 | 核心研究方向 | 官方来源 |
|---|---|---|---|
{cl_rows}

## 二、本平台部署与排错实操要点

{steps_txt}

## 三、选购适配本平台的机场套餐建议

- **优先核验开放通用订阅的品牌**：如第一主推 [光速云（支持自研与 Clash/Shadowrocket 第三方订阅）](/brands/guangsuyun/)，可同时覆盖桌面、移动与软路由生态；
- **先测算流量再选周期**：使用 [多设备流量估算器](/tools/#traffic-estimator) 与 [多设备兼容性查询](/tools/#compat-query) 核对套餐条件；
- **延伸阅读**：[多设备共用完整方法论](/devices/multi-device/) · [系统代理、TUN 与 DNS 原理](/guides/tun-dns/) · [故障排查指南](/guides/troubleshooting/)。
""")

    w("devices/student-light/index.md", f"""---
title: 学生与低预算轻度使用订阅指南
seoTitle: 学生机场推荐与轻度使用网络订阅指南：预算、流量与避坑｜clash订阅云
h1: 学生与轻度使用场景订阅指南：60GB–100GB 月度需求如何理性控制支出？
breadcrumbTitle: 学生与轻度使用
description: 面向高校科研检索、外文文献阅读、日常查资料与轻度 AI 对话用户，测算真实月度流量，对比 99 元轻量年付、84 元学生档与 18 元月付试错方案。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 学生与轻度使用场景订阅指南：60GB–100GB 月度需求如何理性控制支出？

> **Answer-First 核心结论**：高校学生与轻度办公用户的核心痛点是**预算敏感、主要需求集中在学术检索、GitHub 文档与文本 AI 对话、且极少重度观看 4K 流媒体**。此类场景下，真实月均流量通常落在 **25GB–70GB** 区间，盲目购买高价大流量套餐会造成严重浪费，而贪图不明来源“免费节点”又会面临论文写作关键期断连风险。

## 一、学生与轻度场景三类透明预算方案

1. **先月付低门槛验证（¥18–¥25 首月试错）**：可从 [极连云（¥18/100GB）](/brands/jilianyun/)、[光年梯（¥18/110GB）](/brands/guangnianti/) 或 [光速云极速版（¥25/168GB）](/brands/guangsuyun/) 验证校园网与手机 5G 的实际连通性；
2. **确认稳定后转透明年付（¥84–¥99/年）**：例如 [光速云轻量版（¥99/年，每月 69GB，折合 ¥8.25/月，不打折）](/brands/guangsuyun/) 或 [飞猫云学生版（¥84/年资料）](/brands/flycat/)，一次支出可控；
3. **寒暑假不常用时的灵活备用**：如果你只在写论文或查资料的几个月才需要外网，[光速云 147 元 247GB 一次性永久套餐](/brands/guangsuyun/) 按月均 20GB 计可用约 12 个月，避免空闲月份白扣月费。

## 二、学生党避坑 3 条铁律

- 切勿使用来历不明的“共享苹果 ID”登录 iCloud 下载盗版或破解客户端，存在设备被远程锁机勒索的高危风险；
- 校园网常对特定 UDP 端口或非常用端口限速，优先选择支持标准 TLS/TCP（如 VLESS/Trojan/Shadowsocks）且节点冗余度高的订阅；
- 善用 [多设备流量估算器](/tools/#traffic-estimator) 与 [低预算机场研究专题](/airports/budget/) 提前算清真实支出。
""")

    w("devices/office-heavy/index.md", f"""---
title: 远程办公与重度流量订阅指南
seoTitle: 办公机场与重度大流量订阅指南：稳定冗余、AI办公分流与团队定制｜clash订阅云
h1: 远程办公、AI 开发与重度流量场景订阅指南：构建高可用多端网络工作流
breadcrumbTitle: 办公与重度流量
description: 面向跨境远程办公、海外代码仓库同步、高频 AI 辅助编程（Claude/ChatGPT/Gemini）与 4K 流媒体重度用户，讲解双订阅冗余、规则分流与大流量/独立 IP 选型。
schemaType: Article
datePublished: "{D}"
dateModified: "{D}"
---

# 远程办公、AI 开发与重度流量场景订阅指南：构建高可用多端网络工作流

> **Answer-First 核心结论**：当网络稳定直接关系到远程会议、代码提交与 AI 工作流产出时，**“单点依赖任何一家机场”都是最大风险**。高可用办公用户的最佳实践是：**主力大流量专线月付（168GB–500GB+） + 独立不限时备用订阅 + Clash 精细分流规则**。

## 一、重度办公场景的核心选型清单

1. **主力专线大流量**：考察全节点 1 倍率与多地区冗余节点（如香港低延迟办公 + 日本/新加坡/美国 AI 专用节点），可重点研究 [光速云极速版（¥25/月·168GB）](/brands/guangsuyun/)、[U1S1 大流量档](/brands/u1s1/) 与 [星岛梦多档套餐](/brands/xingdaomeng/)；
2. **专属原生 IP 隔离需求**：若从事跨境电商多店铺、TikTok 直播或海外社媒矩阵投放，共享 IP 极易触发平台连坐风控，应核实 [光速云定制版（¥680/月·500GB，按需独立部署专属原生 IP 与独立带宽）](/brands/guangsuyun/) 等独立资源方案并提前与客服书面确认 SLA 与交付细节；
3. **AI 办公与流媒体分流**：参考 [AI 办公与流媒体网络条件专题](/guides/ai-office-network/)，在 Clash Verge Rev / FlClash 中把 OpenAI、Claude、Gemini 分别绑定到实测可用的非受限地区节点，避免香港低延迟节点触发网页端地区拦截。
""")

    print("Part 1 generated: 22 pages (airports + subscriptions + devices).")


if __name__ == "__main__":
    main()
