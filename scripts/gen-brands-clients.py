#!/usr/bin/env python3
"""
Generate:
1. docs/brands/index.md (34-brand database hub)
2. docs/brands/<slug>/index.md for the 33 non-Guangsuyun brands (preserving handcrafted guangsuyun/index.md)
3. docs/clients/index.md (28-client database pillar)
4. docs/clients/<slug>/index.md for all 28 clients
All dates formatted YYYY-MM-DD, zero unparsed **, zero duplicate H2, verbatim FAQPage sync.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
BUILD_DATE = "2026-12-17"


def yaml_escape(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def sanitize_prose(text: str) -> str:
    # Remove accidental markdown bold inside extracted strings to prevent unparsed ** near CJK punctuation
    t = text.replace("**", "")
    # Never leave bare URLs next to CJK punctuation
    t = re.sub(
        r"(https?://[^\s\)）\]】》>,，。；;、]+)",
        lambda m: f"`{m.group(1)}`",
        t,
    )
    return t.strip()


def write_doc(rel_path: str, content: str):
    p = DOCS / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def build_brands_hub(brands, stats):
    rows = []
    for b in brands:
        ev_str = f"原始截图 {len(b['evidenceIds'])} 张" if b["hasMeasuredScreenshot"] else "尚未实测"
        clash_str = "第三方受限" if b["thirdPartyRestricted"] else ("支持通用订阅" if b["supportsClash"] else "专属客户端为主")
        st_str = "历史留档" if b["isHistorical"] else b["tierLabel"]
        m_price = f"¥{b['minMonthlyPrice']:g}/月" if b["minMonthlyPrice"] else "见档案"
        y_price = f"¥{b['minYearlyPrice']:g}/年" if b["minYearlyPrice"] else "—"
        rows.append(
            f"| {b['order']:02d} | [{b['name']}]({b['canonicalUrl']}) | {st_str} | {m_price} | {y_price} | {clash_str} | {ev_str} |"
        )
    table_md = "\n".join(rows)

    md = f"""---
title: 全部34家机场品牌数据库
seoTitle: 机场品牌数据库（全部34家收录）：套餐价格、Clash兼容与实测证据｜clash订阅云
h1: 机场品牌数据库：34 家收录品牌档案、套餐口径与原始实测状态总览
breadcrumbTitle: 品牌数据库
description: 完整收录 {stats['brandCount']} 家机场品牌档案（含 1 家第一主推、14 家重点商业推荐与 19 家其他收录），清晰区分商业展示顺序、公开口径价格排序与 {stats['brandsWithScreenshotCount']} 家含原始实测截图品牌。
schemaType: CollectionPage
datePublished: "{BUILD_DATE}"
dateModified: "{BUILD_DATE}"
faqItems:
  - q: 本站 34 家机场品牌的默认排列顺序是速度排名吗？
    a: 不是。默认顺序为本站明确声明的商业展示顺序（第 01 位为第一主推光速云，第 02 至 15 位为重点商业推荐，第 16 至 34 位为其他收录）。你可以通过上方筛选控件主动按月付起价、年付起价或已归档实测截图数量重新排序。
  - q: 为什么有 4 家品牌标注为历史留档且不参与现行价格排序？
    a: 宇宙云、灵动云、浪网、边缘节点 4 家品牌在原始 V2.2 资料中明确属于历史记录，当前在售状态与现行报价尚未核验，因此本站完整保留其历史资料供研究，但将其排除在现行价格对比之外。
---

# 机场品牌数据库：34 家收录品牌档案、套餐口径与原始实测状态总览

> **Answer-First 说明**：本数据库完整收录 **{stats['brandCount']} 家机场品牌**与 **{stats['structuredPlanCount']} 条结构化套餐记录**（对应 V2.2 原始资料 231 条含价格符号表格行），其中 **{stats['brandsWithScreenshotCount']} 家品牌归档了原始测速或流媒体检测截图（共 {stats['evidenceScreenshotCount']} 张）**，其余品牌明确标注“尚未实测”。默认排序为透明商业展示顺序，与客观价格排序、实测证据检索严格分离。

## 一、交互式品牌筛选与商业展示目录

<BrandDirectory :limit="34" :show-filters="true" />

## 二、全部 34 家品牌静态事实总表（搜索引擎与无脚本可读）

| 序号 | 品牌档案 | 分类与状态 | 实付月付起价 | 实付年付起价 | Clash 兼容资料 | 实测证据状态 |
|---:|---|---|---:|---:|---|---|
{table_md}

## 三、全站证据完整度与月付入门价可视化

<ObservatoryCharts chart="evidence-coverage" />
<ObservatoryCharts chart="monthly-pricing" />

## 四、常见问题

### 本站 34 家机场品牌的默认排列顺序是速度排名吗？

不是。默认顺序为本站明确声明的商业展示顺序（第 01 位为第一主推光速云，第 02 至 15 位为重点商业推荐，第 16 至 34 位为其他收录）。你可以通过上方筛选控件主动按月付起价、年付起价或已归档实测截图数量重新排序。

### 为什么有 4 家品牌标注为历史留档且不参与现行价格排序？

宇宙云、灵动云、浪网、边缘节点 4 家品牌在原始 V2.2 资料中明确属于历史记录，当前在售状态与现行报价尚未核验，因此本站完整保留其历史资料供研究，但将其排除在现行价格对比之外。
"""
    write_doc("brands/index.md", md)


def build_brand_page(b, all_plans, all_evidence, all_brands):
    slug = b["slug"]
    if slug == "guangsuyun":
        return  # Keep handcrafted 10,000+ char flagship review

    b_plans = [p for p in all_plans if p["brandId"] == slug]
    b_ev = [e for e in all_evidence if e["brandId"] == slug]

    # Build plans table
    plan_rows = []
    for p in b_plans:
        cgb = f"¥{p['costPerGB']:.3f}/GB" if p["costPerGB"] is not None else "待核实"
        meq = f"¥{p['monthlyEquivalent']:g}/月" if p["monthlyEquivalent"] is not None else "—"
        st_map = {
            "confirmed_primary": "专项确认",
            "vendor_reported_unverified": "资料记载（在售待核）",
            "vendor_reported_partial": "基础资料（总价待核）",
            "limited_promo_unverified": "限量/活动档（待核）",
            "historical": "历史留档",
            "conflict_unverified": "冲突待核实",
        }
        st_lbl = st_map.get(p["saleStatus"], "资料记载")
        plan_rows.append(
            f"| {sanitize_prose(p['name'])} | {p['billingCycleLabel']} | {sanitize_prose(p['priceDisplay'])} | {meq} | {sanitize_prose(p['trafficDisplay'])} | {cgb} | {st_lbl} |"
        )
    plans_table = "\n".join(plan_rows)

    # Tailored angle based on brand traits (avoiding mechanical boilerplate!)
    special_notes = []
    if b["isHistorical"]:
        special_notes.append(
            f"**历史档案重点警示**：{b['name']} 在当前资料库中归类为**历史档案品牌**，所列套餐与价格均为历史节点留存信息，当前是否继续运营、官网入口是否变更以及现行报价均未执行独立核验。本站已将其排除在现行价格排行榜之外，切勿直接按历史价格下单。"
        )
    if slug == "kuaili":
        special_notes.append(
            "**第三方订阅强限制核查**：快狸原始档案明确记录其第三方通用订阅仅限一次性套餐，常规月付档以专属客户端为主；此外年付 30GB 的流量重置周期未在原资料中写明，Clash 与 OpenWrt 软路由用户务必先核清该限制。"
        )
    if slug == "worryfree":
        special_notes.append(
            "**客户端资料冲突提示**：无忧链接的旧汇总资料曾提及第三方订阅，但正文介绍强调专属客户端为主，两者存在冲突，本站暂不将其标注为确认兼容 Clash。同时本站额外归档了 2026-07-18 的 VLESS 测速与御三家流媒体原始截图供核查。"
        )
    if slug == "xiaoming-cloud":
        special_notes.append(
            "**全年总流量口径提醒**：小明 Cloud 的 365 天 600GB 与 2000GB 属于全年一次性共享总流量，而非每月重置 600GB/2000GB，折算月均消耗时切勿按每月重置口径误读。"
        )
    if slug == "roxi":
        special_notes.append(
            "**资料矛盾与免费档核验**：Roxi 原资料开头提供注册地址、2026 运营记载及用户反馈邀请码 `leon`，但末尾缺失列表曾标注未获取；免费档每日限额、年付原价折扣与 Clash 兼容条件仍须登录官网实时核对。"
        )
    if slug == "weitu":
        special_notes.append(
            "**常规档与节假日限量档分离**：唯兔云资料中的 14.9 元与 79.90 元档位属于节假日或限量款式，不能视为长期稳定在售常规报价，日常比较应优先以 19.9 元常规月付档为基准。"
        )
    if slug == "kexinyun":
        special_notes.append(
            "**测速日期置信度标注**：可信云 2026-08-11 批次原始测速图底部清晰显示时刻 15:32:35 CST，但完整日历日期未完整呈现，已按批次暂记并标记复核备注；同时原资料坦诚缺少统一 AI 与流媒体实测数据，本站保持中性陈述。"
        )
    if slug in {"dalaoyun", "shandianshu", "yunjiexian", "liulianyun", "huanqiuti", "shenxing", "tiziyun"}:
        special_notes.append(
            "**低价年付折算口径边界**：该品牌原始资料仅提供近似年付折算月价（如约 5.6 元/月、7.4 元/月或 14 元/月），并未给出完整结算年付总价表。依据本站严谨计算口径，绝不反向推算实际付款总额，下单前务必核对官网实际一次支付金额与续费条款。"
        )
    if slug == "breezenet":
        special_notes.append(
            "**新旧价表优先级与 7 月实测图**：微风网络优先采纳详细价表中的清风年付 137 元/年（100GB/月）与 27 元/月（200GB）记录；同时本站补充归档了 2026-07-19 珠海联通 9Gbps 32 线程 VLESS 50 节点原始测速图，完整保留台湾 02 的 0.00B 与日本 05 的低速条目。"
        )

    special_md = "\n\n".join(f"> {n}" for n in special_notes)

    # Evidence section
    if b_ev:
        ev_section = f"""## 四、本站归档原始实测截图证据（共 {len(b_ev)} 张）

{b['name']} 是本站 34 家收录品牌中**具备真实原始测试截图归档**的 {18} 家品牌之一。以下截图保留原始测试时间、协议、后端带宽及低速/0B 异常条目，仅证明截图当次环境结果，不构成长期稳定性或平台解锁保证。

<ObservatoryCharts chart="brand-evidence-gallery" brand-id="{slug}" />
"""
    else:
        hist_perf = sanitize_prose(b["historicalPerfSummary"]) if b["historicalPerfSummary"] else "原始资料未提供独立测速截图或受控测量数据。"
        ev_section = f"""## 四、实测证据状态：尚未独立实测（透明披露）

截至 {BUILD_DATE}，本站**尚未归档 {b['name']} 的原始节点测速或流媒体解锁截图**。严禁为填补页面空白而伪造延迟、丢包率或解锁矩阵。

- **原始文字记录归档**：{hist_perf}
- **消费决策建议**：在缺乏独立截图证据的情况下，若你打算评估 {b['name']}，建议优先选择最低门槛的月付套餐小额验证本地宽带（电信/联通/移动）晚高峰体验，避免首次下单即支付长周期年付费用。
"""

    # Peer links
    peer_links = ["[光速云旗舰评测（第一主推）](/brands/guangsuyun/)"]
    for other in all_brands:
        if other["slug"] != slug and other["name"] in (b["compareTargets"] or ""):
            peer_links.append(f"[{other['name']}品牌档案]({other['canonicalUrl']})")
    if len(peer_links) < 3:
        nxt = all_brands[b["order"] % len(all_brands)]
        if nxt["slug"] != slug:
            peer_links.append(f"[{nxt['name']}品牌档案]({nxt['canonicalUrl']})")

    # Build verbatim-synced FAQs (up to 6 from brand data, deduplicated)
    faqs = b["faqs"][:6]
    faq_fm_lines = []
    faq_body_blocks = []
    for fq in faqs:
        q_clean = sanitize_prose(fq["question"])
        a_clean = sanitize_prose(fq["answer"])
        faq_fm_lines.append(f"  - q: {yaml_escape(q_clean)}\n    a: {yaml_escape(a_clean)}")
        faq_body_blocks.append(f"### {q_clean}\n\n{a_clean}")
    faq_fm = "\n".join(faq_fm_lines)
    faq_body = "\n\n".join(faq_body_blocks)

    routes_str = "、".join(b["routes"]) if b["routes"] else "见原始资料（待核实）"
    protos_str = "、".join(b["protocols"]) if b["protocols"] else "待核实"
    regions_str = "、".join(b["regions"]) if b["regions"] else "见官网节点列表"
    founded_str = f"{b['foundedYear']} 年（资料记载）" if b["foundedYear"] else "原始资料未明确记载"
    coupon_str = "、".join(f"`{c}`" for c in b["couponCodes"]) if b["couponCodes"] else "资料未记录固定优惠码"

    clash_guidance = (
        f"资料记载 {b['name']} 存在第三方订阅限制或冲突，具体套餐是否开放标准 Clash YAML 订阅须在下单前向官网核实，不建议 OpenWrt 软路由或 Linux 用户盲买。"
        if b["thirdPartyRestricted"] or slug == "worryfree"
        else (
            f"品牌资料记载 {b['name']} 支持第三方通用订阅导入（具体格式以套餐说明为准），Windows / macOS / Linux 可重点研究 [Clash Verge Rev](/clients/clash-verge-rev/) 与 [FlClash](/clients/flclash/)，iOS 端可核对 [Shadowrocket](/clients/shadowrocket/) 与 [Stash](/clients/stash/)。"
            if b["supportsClash"]
            else f"品牌资料显示 {b['name']} 以专属客户端为主，跨平台与第三方 Clash 订阅兼容情况待核实，多设备重度用户下单前应确认目标操作系统安装包是否完备。"
        )
    )

    md = f"""---
title: {yaml_escape(b['name'] + '机场评测与套餐档案')}
seoTitle: {yaml_escape(b['seoTitle'])}
h1: {yaml_escape(b['h1'])}
breadcrumbTitle: {yaml_escape(b['name'])}
description: {yaml_escape(sanitize_prose(b['metaDescription']))}
schemaType: Article
datePublished: "{BUILD_DATE}"
dateModified: "{BUILD_DATE}"
faqItems:
{faq_fm}
---

# {b['h1']}

> **Answer-First 核心摘要**：{sanitize_prose(b['summary'])} {sanitize_prose(b['cautionNote'])}

{special_md}

<AffiliateButton brand-id="{slug}" label="前往 {b['name']} 注册入口" />

---

## 一、品牌基础档案与关键参数核查

按照 clash订阅云“设备 → 客户端 → 订阅格式 → 协议 → 线路节点 → 品牌套餐 → 证据”八阶研究框架，以下汇总 {b['name']} 当前可追溯的结构化资料（所有未核实字段均如实标注，绝不跨品牌补齐）：

| 核查字段 | 资料记载值与范围 | 来源与核验状态 |
|---|---|---|
| 品牌名称与商业展示位 | {b['name']}（第 {b['order']:02d} 位 · {'历史档案' if b['isHistorical'] else b['tierLabel']}） | 商业顺序与性能排名严格分离 |
| 资料记载运营年份 | {founded_str} | 品牌原始资料（未独立审计） |
| 线路架构资料 | {routes_str} | 品牌资料记载（非实测拓扑） |
| 传输协议资料 | {protos_str} | 品牌资料 / 截图观测 |
| 地区覆盖资料 | {regions_str} | 品牌资料记载（非实时在线数） |
| 客户端与订阅说明 | {sanitize_prose(b['clientSummary'])} | 以具体在售套餐条款为准 |
| 优惠码与活动线索 | {coupon_str} | 适用范围与时效以结算页为准 |
| 原始实测截图档案 | {'已归档 ' + str(len(b_ev)) + ' 张原始截图' if b_ev else '尚未实测（无原始截图）'} | 原始证据只读留档 |
| 核心关注与限制 | {sanitize_prose(b['limitsSummary'])} | 购前务必逐项核对 |

---

## 二、套餐价格表与真实支付口径拆解 {{#pricing}}

下表直接读取本站统一数据底座中的 {b['name']} 套餐记录，按“月付 → 季付/半年付 → 年付 → 一次性”周期顺序排列。实际月付与年付折算月价严格区分，缺失总额时绝不反向推算。

| 套餐名称 | 计费周期 | 资料价格 | 折合月均 | 流量额度与周期 | 名义每 GB 成本 | 数据状态 |
|---|---|---:|---:|---|---:|---|
{plans_table}

### 消费口径与预算提示

- **名义每 GB 成本不等于实际使用成本**：上述每 GB 数值仅按名义流量额度计算，未扣除高倍率节点消耗或月底未用完清零部分；你可以通过 [多设备共享流量估算器](/tools/#traffic-estimator) 先测算全家或个人多终端真实月用量，再对照合适档位。
- **区分实付总额与折算月价**：任何标注“折合 X 元/月”的年付方案均需一次性支付整年费用；如首次评估 {b['name']}，优先选择短期低门槛月付档验证本地宽带兼容性。

---

## 三、多设备兼容性、客户端与网络条件研究 {{#compatibility}}

### 客户端与订阅导入分析

{clash_guidance}

### 线路、协议与 AI / 流媒体使用条件 {{#network}}

- **线路与节点资料**：{sanitize_prose(b['networkSummary'])}。请区分“品牌宣传线路类型”与“晚高峰实际低延迟吞吐”，两者不能自动画等号。
- **AI 与流媒体资料边界**：{sanitize_prose(b['availabilitySummary']) or '原资料未提供统一的逐项 AI/流媒体检测记录，须保持待核实状态。'} 平台访问资格同时受账户注册政策、IP 风险分与服务条款约束，不应将节点连通理解为永久解锁承诺。
- **适用研究场景**：{sanitize_prose(b['scenarioSummary'])}。

---

{ev_section}

---

## 五、同类品牌横向对照与购买前核查 {{#conditions}}

针对 {b['name']} 的产品结构，建议在决策前与以下同类品牌按同一付款周期、流量额度、客户端政策及证据完整度并排核对（[打开多品牌并排比较器](/tools/#brand-compare)）：

- **横向参考对象**：{sanitize_prose(b['compareTargets'])}
- **推荐对照阅读**：{' · '.join(peer_links)}

### 下单前 4 项快速自检

1. 登录目标注册页核对当前在售套餐价格、流量重置日与节假日优惠是否有效；
2. 确认目标套餐支持你手头所有设备（Windows/macOS/Android/iOS/路由器）所需的订阅格式或客户端；
3. 阅读服务条款中的流量倍率、同时在线设备规则与退款限制；
4. 若你希望对比具备 6 张三网原始实测截图且套餐分层清晰的主推标杆，可先阅读 [光速云万字旗舰评测](/brands/guangsuyun/)。

---

## 六、常见问题（FAQ） {{#faq}}

{faq_body}

---

## 七、资料来源、更新记录与推广入口 {{#registration}}

- **档案来源**：《推广机场品牌清单 V2.2》（{sanitize_prose(b['rawArchiveRef'])}）{' 及 原始实测截图资料包' if b_ev else ''}。
- **最近更新日期**：{BUILD_DATE} · 如发现价格或运营状态变化，欢迎通过 Telegram [@XXFF555333](https://t.me/XXFF555333) 提交纠错。

<AffiliateButton brand-id="{slug}" label="前往 {b['name']} 注册入口" />
"""
    write_doc(f"brands/{slug}/index.md", md)


def build_clients_hub(clients):
    rows = []
    for c in clients:
        rows.append(
            f"| [{c['name']}]({c['canonicalUrl']}) | {c['platformsRaw']} | {' / '.join(c['cores'])} | {c['researchFocus']} | [官方入口]({c['officialUrl']}) |"
        )
    table_md = "\n".join(rows)

    md = f"""---
title: 28份代理客户端与内核协议关系指南
seoTitle: 机场代理客户端大全（28款）：Clash Verge Rev、FlClash、Shadowrocket与六大平台兼容指南｜clash订阅云
h1: 机场代理客户端、网络内核、传输协议与订阅格式关系全指南（28 份独立档案）
breadcrumbTitle: 客户端知识库
description: 完整收录 28 份主流代理客户端档案，覆盖 Windows、macOS、Android、iOS/iPadOS、Linux 与 OpenWrt 六大平台，厘清 GUI 客户端、Mihomo/sing-box/Xray 内核、协议及订阅格式之间的严格边界。
schemaType: CollectionPage
datePublished: "{BUILD_DATE}"
dateModified: "{BUILD_DATE}"
faqItems:
  - q: 客户端软件支持 VLESS 或 Hysteria 2，是否就代表能用所有机场套餐？
    a: 不代表。能否正常连接同时取决于三个独立条件：机场目标套餐是否开放第三方通用订阅、订阅输出格式是否与客户端解析器匹配（如 Clash YAML 或 sing-box JSON），以及客户端内置内核版本是否完整支持该协议及传输参数。
  - q: 为什么不建议从第三方网盘或聚合站下载代理客户端安装包？
    a: 代理客户端具备接管本地网络流量的高权限，来源不明的安装包、魔改 APK 或所谓“免费共享苹果账号”存在篡改配置、窃取订阅链接甚至植入恶意代码的安全风险。本站仅列出 2026-12-09 核对的官方项目仓库或官方应用商店入口。
  - q: Clash Verge Rev、FlClash、v2rayN 和 Shadowrocket 应该如何按设备搭配？
    a: Windows/macOS/Linux 桌面端可优先研究基于 Mihomo 内核的 Clash Verge Rev 或跨平台 FlClash，偏好 Xray/sing-box 多核心管理可选 v2rayN；Android 端可按架构核对 FlClash、v2rayNG 或 Hiddify；iPhone/iPad 需通过官方 App Store 获取 Shadowrocket、Stash 或 Surge 5；OpenWrt 软路由则对应 OpenClash、Nikki 或 HomeProxy。
---

# 机场代理客户端、网络内核、传输协议与订阅格式关系全指南（28 份独立档案）

> **Answer-First 核心结论**：代理客户端（如 Clash Verge Rev、v2rayN、Shadowrocket）、网络内核（Mihomo、sing-box、Xray）、传输协议（VLESS、Shadowsocks、Trojan、Hysteria 2、AnyTLS）与订阅格式（Clash YAML、sing-box JSON、节点 URI）属于**四个相互独立的技术实体**。客户端软件本身不自带任何机场订阅节点；机场购买也不必然包含商业客户端授权。

## 一、六大平台覆盖矩阵可视化

<ObservatoryCharts chart="client-platform-matrix" />

## 二、交互式 28 款客户端按平台筛选

<ClientDirectory />

## 三、客户端、内核、协议与订阅格式四层关系解析

很多新手在配置多设备订阅时经常遇到“订阅导入报错”“节点全部超时”或“手机能用但电脑打不开”，根源在于混淆了以下四个层级：

1. **GUI 客户端层（面向用户交互）**：负责订阅拉取、策略组切换、系统代理开关、TUN 虚拟网卡管理与日志展示。同一内核在不同平台往往有多个不同开发者维护的 GUI（例如 Mihomo 内核对应 Clash Verge Rev、FlClash、Clash Nyanpasu、OpenClash）。
2. **网络内核层（负责加密转发与路由分流）**：目前主流三大开源内核为 **Mihomo (Clash.Meta)**、**sing-box** 与 **Xray-core**。内核版本直接决定能否识别新协议（例如 AnyTLS 或新式 REALITY 参数）。
3. **传输协议层（客户端与落地节点的通信语言）**：常见包括 Shadowsocks、VLESS、Trojan、VMess、Hysteria 2 与 AnyTLS。不同机场、甚至同一机场的不同节点组（例如光速云 70 节点测试中同时存在 VLESS 与 AnyTLS）可能混用多种协议。
4. **订阅配置格式层（下发节点与规则的文本载体）**：
   - **Clash YAML**：面向 Mihomo/Clash 系客户端，自带代理组与分流规则；
   - **sing-box JSON**：面向 sing-box 系客户端，结构严格，不可直接导入老版 Clash；
   - **Base64 / 节点 URI**：由单条节点链接聚合而成，适合 v2rayN、v2rayNG、Shadowrocket。

## 四、28 份客户端完整静态索引表

| 客户端档案 | 支持平台范围 | 关联内核资料 | 核心研究方向 | 官方来源入口 |
|---|---|---|---|---|
{table_md}

## 五、常见问题

### 客户端软件支持 VLESS 或 Hysteria 2，是否就代表能用所有机场套餐？

不代表。能否正常连接同时取决于三个独立条件：机场目标套餐是否开放第三方通用订阅、订阅输出格式是否与客户端解析器匹配（如 Clash YAML 或 sing-box JSON），以及客户端内置内核版本是否完整支持该协议及传输参数。

### 为什么不建议从第三方网盘或聚合站下载代理客户端安装包？

代理客户端具备接管本地网络流量的高权限，来源不明的安装包、魔改 APK 或所谓“免费共享苹果账号”存在篡改配置、窃取订阅链接甚至植入恶意代码的安全风险。本站仅列出 2026-12-09 核对的官方项目仓库或官方应用商店入口。

### Clash Verge Rev、FlClash、v2rayN 和 Shadowrocket 应该如何按设备搭配？

Windows/macOS/Linux 桌面端可优先研究基于 Mihomo 内核的 Clash Verge Rev 或跨平台 FlClash，偏好 Xray/sing-box 多核心管理可选 v2rayN；Android 端可按架构核对 FlClash、v2rayNG 或 Hiddify；iPhone/iPad 需通过官方 App Store 获取 Shadowrocket、Stash 或 Surge 5；OpenWrt 软路由则对应 OpenClash、Nikki 或 HomeProxy。
"""
    write_doc("clients/index.md", md)


def build_client_page(c):
    faqs = c["faqs"]
    faq_fm = "\n".join(
        f"  - q: {yaml_escape(sanitize_prose(q['question']))}\n    a: {yaml_escape(sanitize_prose(q['answer']))}"
        for q in faqs
    )
    faq_body = "\n\n".join(
        f"### {sanitize_prose(q['question'])}\n\n{sanitize_prose(q['answer'])}"
        for q in faqs
    )

    plat_links = []
    for p in c["platforms"]:
        url_map = {
            "windows": ("Windows 电脑订阅专题", "/devices/windows/"),
            "macos": ("macOS 电脑订阅专题", "/devices/macos/"),
            "android": ("Android 手机订阅专题", "/devices/android/"),
            "ios": ("iPhone 与 iPad 订阅专题", "/devices/ios/"),
            "linux": ("Linux 桌面与终端专题", "/devices/linux/"),
            "openwrt": ("OpenWrt 路由器专题", "/devices/router/"),
        }
        if p in url_map:
            lbl, href = url_map[p]
            plat_links.append(f"[{lbl}]({href})")

    md = f"""---
title: {yaml_escape(c['name'] + '客户端知识档案')}
seoTitle: {yaml_escape(c['seoTitle'])}
h1: {yaml_escape(c['h1'])}
breadcrumbTitle: {yaml_escape(c['name'])}
description: {yaml_escape(sanitize_prose(c['metaDescription']))}
schemaType: TechArticle
datePublished: "{BUILD_DATE}"
dateModified: "{BUILD_DATE}"
faqItems:
{faq_fm}
---

# {c['h1']}

> **Answer-First 核心说明**：{sanitize_prose(c['intro'])}

## 一、客户端实体档案与官方来源核查

| 实体属性 | 资料记载值 | 说明与核验边界 |
|---|---|---|
| 客户端名称与 ID | {c['name']}（`{c['clientId']}`） | 软件实体，不自带机场节点服务 |
| 支持操作系统平台 | {c['platformsRaw']} | 下载前核对 CPU 架构与最低系统要求 |
| 关联内核资料 | {'、'.join(c['cores'])} | 协议支持取决于实际内置内核版本 |
| 常见配置格式 | {'、'.join(c['configFormats'])} | 须与机场提供的订阅导出格式一致 |
| 收费与授权线索 | {c['pricingModel']} | 以官方仓库许可或应用商店当期页面为准 |
| 核心研究方向 | {c['researchFocus']} | 本站独立技术分析重点 |
| 官方项目/产品入口 | [访问官方页面]({c['officialUrl']}) | 核对日期：{c['checkedAt']}（仅链接官方来源） |

## 二、核心特性、安装前核查与安全边界

- **功能事实记录**：{sanitize_prose(c['facts'])}
- **安装前必查 4 项**：
  1. **核对发布者与校验信息**：仅通过 [官方项目或商店入口]({c['officialUrl']}) 下载，切勿安装来历不明的修改版、镜像包或使用共享付费账号；
  2. **确认系统架构匹配**：桌面端区分 Windows `x64`/`ARM64` 与 macOS `arm64`(Apple Silicon)/`x86_64`(Intel)，Android 区分 `arm64-v8a` 与 `armeabi-v7a`，OpenWrt 需核对固件版本与 `firewall4`；
  3. **核对目标机场套餐订阅格式**：不要由软件支持某协议直接推定任意机场套餐可用，先确认套餐开放第三方通用订阅（例如 [光速云支持 Clash 与 Shadowrocket 第三方订阅](/brands/guangsuyun/)，而 [快狸仅一次性套餐开放第三方订阅](/brands/kuaili/)）；
  4. **排查本地代理与权限冲突**：开启系统代理或 TUN 虚拟网卡前，先关闭其他冲突 VPN、游戏加速器或浏览器独立代理插件。

## 三、关联设备专题与实体关系

- **关联设备专题**：{' · '.join(plat_links) if plat_links else '[多设备场景总览](/devices/)'}
- **GEO 实体语义关系**：{sanitize_prose(c['geoRelations'])}
- **相关站内工具**：[多设备兼容性查询](/tools/#compat-query) · [网络订阅实体云图](/tools/#cloud-graph) · [故障排查诊断助手](/tools/#troubleshooter)

## 四、常见问题（FAQ） {{#faq}}

{faq_body}

---

- **资料来源**：《通用机场代理客户端大全与 SEO/GEO/AEO 知识库 V2.0》（入口核对日期：{c['checkedAt']}，未逐项下载安装或执行商业商店实时价格抓取）。
- **页面更新时间**：{BUILD_DATE}
"""
    write_doc(f"clients/{c['clientId']}/index.md", md)


def main():
    brands = json.loads((DATA / "brands.json").read_text(encoding="utf-8"))
    plans = json.loads((DATA / "plans.json").read_text(encoding="utf-8"))
    evidence = json.loads((DATA / "evidence.json").read_text(encoding="utf-8"))
    clients = json.loads((DATA / "clients.json").read_text(encoding="utf-8"))
    stats = json.loads((DATA / "site-stats.json").read_text(encoding="utf-8"))

    build_brands_hub(brands, stats)
    for b in brands:
        build_brand_page(b, plans, evidence, brands)
    build_clients_hub(clients)
    for c in clients:
        build_client_page(c)

    print(f"Generated brands hub + 33 brand pages + clients hub + {len(clients)} client pages.")


if __name__ == "__main__":
    main()
