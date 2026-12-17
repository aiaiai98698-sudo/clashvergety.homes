#!/usr/bin/env python3
"""
clash订阅云 (clashvergety.homes) - Phase 00 Unified Source Ingestion & Entity Graph Builder.
Reads all 9 read-only source documents + 2 authentic evidence image packs from repo-relative `source/`,
extracts structured JSON datasets into `data/`, copies evidence images to `docs/public/evidence/` with
exact pixel dimensions, and emits zero machine-local paths.
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE_DOCS = ROOT / "source" / "docs"
SOURCE_SPEEDTEST = ROOT / "source" / "speedtest-pack"
SOURCE_GSY_IMG = ROOT / "source" / "guangsuyun-evidence"
DATA_DIR = ROOT / "data"
PUBLIC_EVIDENCE = ROOT / "docs" / "public" / "evidence"

DATA_DIR.mkdir(parents=True, exist_ok=True)
PUBLIC_EVIDENCE.mkdir(parents=True, exist_ok=True)

BUILD_DATE = "2026-12-17"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def image_dims(path: Path):
    out = subprocess.check_output(
        ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(path)], text=True
    )
    w = int([l.split()[-1] for l in out.splitlines() if "pixelWidth" in l][0])
    h = int([l.split()[-1] for l in out.splitlines() if "pixelHeight" in l][0])
    return w, h


def clean_md(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip())


def parse_price_number(s: str):
    if not s:
        return None
    m = re.search(r"(\d+(?:\.\d+)?)", s.replace(",", ""))
    return float(m.group(1)) if m else None


def parse_gb_number(s: str):
    if not s:
        return None
    m = re.search(r"(\d+(?:\.\d+)?)\s*(TB|GB|G|MB)", s, re.I)
    if not m:
        return None
    val = float(m.group(1))
    unit = m.group(2).upper()
    if unit == "TB":
        return round(val * 1024, 2)
    if unit == "MB":
        return round(val / 1024, 4)
    return val


def normalize_cycle(raw: str) -> str:
    s = raw.strip()
    if "一次性" in s or "不限时" in s or "永久" in s or "流量包" in s:
        return "one_time"
    if "三年" in s or "3年" in s:
        return "triennial"
    if "两年" in s or "2年" in s:
        return "biennial"
    if "半年" in s:
        return "semiannual"
    if "年付" in s or "365" in s or "年度" in s or "包年" in s:
        return "yearly"
    if "季付" in s or "季度" in s:
        return "quarterly"
    if "月付" in s or "每月" in s:
        return "monthly"
    if "免费" in s:
        return "free"
    return "unknown"


# =============================================================================
# 1. PARSE 34 BRANDS (V2.2 + Guangsuyun Special)
# =============================================================================
BRAND_INDEX_MAP = [
    (1, "光速云", "guangsuyun", "primary", "第一主推"),
    (2, "暮光加速", "twilight", "featured", "重点推荐"),
    (3, "飞猫云", "flycat", "featured", "重点推荐"),
    (4, "微风网络", "breezenet", "featured", "重点推荐"),
    (5, "大佬云", "dalaoyun", "featured", "重点推荐"),
    (6, "星岛梦", "xingdaomeng", "featured", "重点推荐"),
    (7, "极连云", "jilianyun", "featured", "重点推荐"),
    (8, "速界", "speedworld", "featured", "重点推荐"),
    (9, "隐形人", "invisible", "featured", "重点推荐"),
    (10, "U1S1", "u1s1", "featured", "重点推荐"),
    (11, "唯兔云", "weitu", "featured", "重点推荐"),
    (12, "光年梯", "guangnianti", "featured", "重点推荐"),
    (13, "快狸", "kuaili", "featured", "重点推荐"),
    (14, "二猫云", "ermaoyun", "featured", "重点推荐"),
    (15, "Roxi", "roxi", "featured", "重点推荐"),
    (16, "小明 Cloud", "xiaoming-cloud", "listed", "其他收录"),
    (17, "无忧链接", "worryfree", "listed", "其他收录"),
    (18, "Firefly", "firefly", "listed", "其他收录"),
    (19, "宇宙云", "yuzoucloud", "listed", "其他收录"),
    (20, "灵猫网络", "civetnet", "listed", "其他收录"),
    (21, "一翻云", "yifanyun", "listed", "其他收录"),
    (22, "SOGO云", "sogoyun", "listed", "其他收录"),
    (23, "可信云", "kexinyun", "listed", "其他收录"),
    (24, "闪跃", "flashleap", "listed", "其他收录"),
    (25, "全球云", "globalcloud", "listed", "其他收录"),
    (26, "闪电鼠", "shandianshu", "listed", "其他收录"),
    (27, "云界线", "yunjiexian", "listed", "其他收录"),
    (28, "榴莲云", "liulianyun", "listed", "其他收录"),
    (29, "神行加速", "shenxing", "listed", "其他收录"),
    (30, "环球梯", "huanqiuti", "listed", "其他收录"),
    (31, "梯子云", "tiziyun", "listed", "其他收录"),
    (32, "灵动云", "lingdongcloud", "listed", "其他收录"),
    (33, "浪网", "wavenet", "listed", "其他收录"),
    (34, "边缘节点", "edgenova", "listed", "其他收录"),
]

HISTORICAL_SLUGS = {"yuzoucloud", "lingdongcloud", "wavenet", "edgenova"}

BRAND_ACCENT_COLORS = [
    "#2765BB", "#1D4ED8", "#0F766E", "#0284C7", "#4F46E5", "#2563EB", "#0D9488",
    "#0369A1", "#334155", "#1E40AF", "#0E7490", "#2B6CB0", "#3B82F6", "#155E75",
    "#4338CA", "#0284C7", "#0F766E", "#1D4ED8", "#475569", "#0D9488", "#2563EB",
    "#1E3A8A", "#0369A1", "#2765BB", "#0E7490", "#334155", "#1E40AF", "#0F766E",
    "#2563EB", "#0284C7", "#1D4ED8", "#475569", "#334155", "#475569"
]


def parse_brands():
    v22_path = SOURCE_DOCS / "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt"
    text = v22_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Count raw table rows containing ¥ across entire brand zone (before Appendix A)
    app_a_idx = next(i for i, l in enumerate(lines) if l.startswith("## 附录 A"))
    brand_zone_lines = lines[:app_a_idx]
    raw_yen_rows = [
        (i + 1, l)
        for i, l in enumerate(brand_zone_lines)
        if l.strip().startswith("|") and ("¥" in l or "￥" in l)
    ]

    # Split into 34 brand blocks by `## NN｜...`
    block_starts = []
    for i, l in enumerate(brand_zone_lines):
        m = re.match(r"^##\s+(\d{2})｜(.+?)\s*·\s*(.+)$", l.strip())
        if m:
            block_starts.append((i, int(m.group(1)), m.group(2).strip(), m.group(3).strip()))

    assert len(block_starts) == 34, f"Expected 34 brand blocks, found {len(block_starts)}"

    brands = []
    plans = []
    affiliate_links = []
    brand_questions = []
    brand_keywords = []
    historical_text_perf = []

    for idx, (start_line, order_num, raw_name, raw_tier) in enumerate(block_starts):
        end_line = block_starts[idx + 1][0] if idx + 1 < len(block_starts) else app_a_idx
        block_lines = brand_zone_lines[start_line:end_line]
        block = "\n".join(block_lines)

        exp_order, canon_name, slug, tier_code, tier_label = BRAND_INDEX_MAP[idx]
        assert order_num == exp_order, f"Order mismatch {order_num} vs {exp_order}"

        # Extract Entity ID & source line info
        m_meta = re.search(r"\*\*实体 ID：\*\*\s*`([^`]+)`.*?\|\s*\*\*档案状态：\*\*\s*([^|]+)\|\s*\*\*原始档案：\*\*\s*(.+)", block)
        entity_id = m_meta.group(1).strip() if m_meta else slug
        archive_status = m_meta.group(2).strip() if m_meta else "用户提供资料；未独立核验"
        raw_archive_ref = m_meta.group(3).strip() if m_meta else ""

        # Extract section A fields
        def get_bullet(label):
            m = re.search(rf"-\s*\*\*{re.escape(label)}：\*\*\s*(.+)", block)
            return m.group(1).strip() if m else ""

        seo_title = get_bullet("Title 候选").replace("{{SITE_NAME}}", "clash订阅云")
        seo_h1 = get_bullet("H1 候选")
        seo_desc = get_bullet("Meta Description 候选")
        search_intent = get_bullet("核心搜索意图")
        info_gain = get_bullet("信息增量")

        # Extract section B intro paragraphs
        m_b = re.search(r"### B\. Answer-First.*?\n(.*?)\n### C\.", block, re.S)
        intro_paras = [p.strip() for p in (m_b.group(1).strip().split("\n\n") if m_b else []) if p.strip()]
        summary = intro_paras[0] if intro_paras else ""
        caution_note = intro_paras[1] if len(intro_paras) > 1 else ""

        # Extract section C GEO facts table
        facts_map = {}
        m_c = re.search(r"### C\. GEO.*?\n(.*?)\n### D\.", block, re.S)
        if m_c:
            for row in m_c.group(1).splitlines():
                if row.strip().startswith("| `"):
                    cols = [c.strip() for c in row.strip().strip("|").split("|")]
                    if len(cols) >= 4:
                        fid = cols[0].strip("`")
                        key = fid.split("-", 1)[-1] if "-" in fid else fid
                        facts_map[key] = {
                            "factId": fid,
                            "relation": cols[1],
                            "value": cols[2],
                            "status": cols[3],
                        }

        # Extract section D keywords
        m_d = re.search(r"### D\. 关键词矩阵.*?\n(.*?)\n### E\.", block, re.S)
        kw_list = []
        if m_d:
            for row in m_d.group(1).splitlines():
                if row.strip().startswith("|") and not row.strip().startswith("| 搜索意图") and not row.strip().startswith("|---"):
                    cols = [c.strip() for c in row.strip().strip("|").split("|")]
                    if len(cols) >= 3:
                        intent_cat = cols[0]
                        anchor = cols[2].strip("`")
                        for kw in re.split(r"[、，,;；]", cols[1]):
                            kw = kw.strip()
                            if kw:
                                kw_list.append({
                                    "keyword": kw,
                                    "intent": intent_cat,
                                    "anchor": anchor,
                                    "brandId": slug,
                                    "canonicalUrl": f"/brands/{slug}/",
                                })
        brand_keywords.extend(kw_list)

        # Extract section F AEO Q&A
        m_f = re.search(r"### F\. AEO.*?\n(.*?)\n### G\.", block, re.S)
        faqs = []
        if m_f:
            q_blocks = re.findall(r"\*\*Q(\d+)\.\s*(.+?)\*\*\s*\n([^\n*][^\n]*(?:\n(?![*#]).+)*)", m_f.group(1))
            for qnum, qtext, atext in q_blocks:
                q_obj = {
                    "questionId": f"q-{slug}-{qnum}",
                    "entityIds": [slug],
                    "category": "品牌研究",
                    "question": clean_md(qtext),
                    "answer": clean_md(atext),
                    "canonicalUrl": f"/brands/{slug}/",
                    "sectionAnchor": "#faq",
                    "sourceId": "src-brands-v22",
                    "updatedAt": BUILD_DATE,
                }
                faqs.append(q_obj)
                brand_questions.append(q_obj)

        # Extract section H raw info: registration URL, coupon, features, plans tables, historical speedtest, AI/streaming
        m_h = re.search(r"### H\. 原始资料归档.*?\n(.*)$", block, re.S)
        h_text = m_h.group(1) if m_h else ""

        # Extract affiliate URL from facts_map["entry"] or H
        raw_entry_val = facts_map.get("entry", {}).get("value", "")
        # Special fix for kuaili (Appendix A specifies corrected URL)
        urls_in_entry = re.findall(r"https?://[^\s`\"'<>）)]+", raw_entry_val)
        primary_url = None
        alternate_urls = []
        if slug == "guangsuyun":
            primary_url = "https://sahude.gsyvipaff.com/#/?code=keqgvT5Y"
        elif slug == "kuaili":
            primary_url = "https://work.kuailicloud.cc/#/?code=AiqyM8oG"
            alternate_urls = [u for u in urls_in_entry if u != primary_url]
        else:
            valid_urls = [u for u in urls_in_entry if not u.startswith("https://https://")]
            if valid_urls:
                primary_url = valid_urls[0]
                alternate_urls = valid_urls[1:]
            else:
                m_reg = re.search(r"\*\*注册链接[：:]\*\*\s*`?([^`\s\n]+)`?", h_text)
                if m_reg and m_reg.group(1).startswith("http"):
                    primary_url = m_reg.group(1)

        # Extract coupon code if present
        offer_val = facts_map.get("offer", {}).get("value", "")
        coupon_codes = []
        for cm in re.finditer(r"(?:优惠码|折扣码|邀请码)[：:\s`]*([A-Za-z0-9_-]{2,20})", offer_val + "\n" + h_text):
            code = cm.group(1)
            if code.lower() not in {"none", "null", "unknown"} and code not in coupon_codes:
                coupon_codes.append(code)
        if slug == "guangsuyun" and "AMM" not in coupon_codes:
            coupon_codes.insert(0, "AMM")

        # Extract founded year if mentioned
        m_year = re.search(r"(20\d{2})\s*年(?:开始运营|运营|开业|成立)", offer_val + " " + h_text)
        founded_year = int(m_year.group(1)) if m_year else None

        # Extract network traits: routes, protocols, regions, client support
        net_str = (facts_map.get("network", {}).get("value", "") + " " + h_text)
        routes = []
        for rt in ["IEPL", "IPLC", "BGP", "中转", "直连", "CN2", "企业级内网专线", "专线"]:
            if re.search(re.escape(rt), net_str, re.I):
                routes.append(rt)
        protocols = []
        for proto in ["VLESS", "Shadowsocks", "Trojan", "VMess", "Hysteria 2", "Hysteria2", "AnyTLS", "TUIC"]:
            if re.search(re.escape(proto), net_str, re.I):
                norm_p = "Hysteria 2" if proto.lower().replace(" ", "") == "hysteria2" else proto
                if norm_p not in protocols:
                    protocols.append(norm_p)

        region_candidates = ["香港", "台湾", "日本", "新加坡", "美国", "韩国", "英国", "德国", "法国", "马来西亚", "土耳其", "泰国", "巴西", "印度", "加拿大", "澳大利亚", "荷兰", "俄罗斯"]
        regions = [r for r in region_candidates if r in net_str]

        client_str = facts_map.get("client", {}).get("value", "") + " " + h_text
        supports_clash = bool(re.search(r"Clash|通用订阅|第三方订阅|自研客户端.*Clash", client_str, re.I))
        has_custom_client = bool(re.search(r"自研客户端|专属客户端|定制客户端|官方客户端", client_str, re.I))
        third_party_restricted = bool(re.search(r"仅限一次性|仅支持专属|不提供第三方|专属客户端为主", client_str, re.I))
        if slug == "kuaili":
            third_party_restricted = True

        # Extract pricing tables in section H
        brand_plans = []
        if slug == "guangsuyun":
            # Special Guangsuyun handling: 4 confirmed tiers from 主推光速云品牌信息.txt + 3 conflict tiers from V2.2
            gsy_confirmed = [
                {
                    "planId": "guangsuyun-speed-monthly",
                    "brandId": "guangsuyun",
                    "brandName": "光速云",
                    "name": "极速版",
                    "billingCycle": "monthly",
                    "billingCycleLabel": "月付",
                    "price": 25.0,
                    "currency": "CNY",
                    "priceDisplay": "¥25/月",
                    "monthlyEquivalent": 25.0,
                    "trafficGB": 168.0,
                    "trafficCycle": "每月重置",
                    "trafficDisplay": "168GB/月",
                    "costPerGB": round(25.0 / 168.0, 4),
                    "multiplier": "全节点 ×1",
                    "routeTier": "全球 IPLC",
                    "claimedSpeed": "单节点最高 2.5Gbps（品牌标称规格）",
                    "deviceLimit": "不限设备（品牌资料记载）",
                    "discounts": "半年9折 / 年付8折 / 两年75折 / 三年7折",
                    "saleStatus": "confirmed_primary",
                    "showcaseOrder": 1,
                    "inFixedShowcase": True,
                    "sourceId": "src-guangsuyun-special",
                    "notes": "专项资料明确在售档；支持Clash与Shadowrocket第三方订阅及自研客户端（以实际账户为准）。",
                },
                {
                    "planId": "guangsuyun-custom-monthly",
                    "brandId": "guangsuyun",
                    "brandName": "光速云",
                    "name": "定制版",
                    "billingCycle": "monthly",
                    "billingCycleLabel": "月付",
                    "price": 680.0,
                    "currency": "CNY",
                    "priceDisplay": "¥680/月",
                    "monthlyEquivalent": 680.0,
                    "trafficGB": 500.0,
                    "trafficCycle": "每月重置",
                    "trafficDisplay": "500GB/月",
                    "costPerGB": round(680.0 / 500.0, 4),
                    "multiplier": "按业务场景单独开通部署",
                    "routeTier": "按需独立部署 / 全 IPLC 专线 / 专属原生 IP 与独立带宽",
                    "claimedSpeed": "单节点最高 2.5Gbps（品牌标称规格）",
                    "deviceLimit": "不限客户端数量（品牌资料记载）",
                    "discounts": "半年9折 / 年付8折 / 两年75折 / 三年7折",
                    "saleStatus": "confirmed_primary",
                    "showcaseOrder": 2,
                    "inFixedShowcase": True,
                    "sourceId": "src-guangsuyun-special",
                    "notes": "需线下联系客服一对一确认线路类型、覆盖地区与独立部署范围。",
                },
                {
                    "planId": "guangsuyun-lite-yearly",
                    "brandId": "guangsuyun",
                    "brandName": "光速云",
                    "name": "轻量版",
                    "billingCycle": "yearly",
                    "billingCycleLabel": "年付",
                    "price": 99.0,
                    "currency": "CNY",
                    "priceDisplay": "¥99/年（折合 ¥8.25/月）",
                    "monthlyEquivalent": 8.25,
                    "trafficGB": 69.0,
                    "trafficCycle": "每月重置",
                    "trafficDisplay": "69GB/月（全年名义 828GB）",
                    "costPerGB": round(99.0 / (69.0 * 12), 4),
                    "multiplier": "未单独注明",
                    "routeTier": "原生稳定节点",
                    "claimedSpeed": "未单独注明",
                    "deviceLimit": "不限设备（品牌资料记载）",
                    "discounts": "不打折",
                    "saleStatus": "confirmed_primary",
                    "showcaseOrder": 3,
                    "inFixedShowcase": True,
                    "sourceId": "src-guangsuyun-special",
                    "notes": "实际一次支付 99 元/年，折合 8.25 元/月，不是实际月付价格；专项资料注明不打折。",
                },
                {
                    "planId": "guangsuyun-snooker147-onetime",
                    "brandId": "guangsuyun",
                    "brandName": "光速云",
                    "name": "致敬斯诺克147永久套餐",
                    "billingCycle": "one_time",
                    "billingCycleLabel": "一次性",
                    "price": 147.0,
                    "currency": "CNY",
                    "priceDisplay": "¥147 一次性",
                    "monthlyEquivalent": None,
                    "trafficGB": 247.0,
                    "trafficCycle": "一次性总流量（原文：永久版无忧过期）",
                    "trafficDisplay": "247GB 总量（非每月重置）",
                    "costPerGB": round(147.0 / 247.0, 4),
                    "multiplier": "未单独注明",
                    "routeTier": "原生稳定节点",
                    "claimedSpeed": "单节点最高 2.5Gbps（品牌标称规格）",
                    "deviceLimit": "不限设备（品牌资料记载）",
                    "discounts": "不打折",
                    "saleStatus": "confirmed_primary",
                    "showcaseOrder": 4,
                    "inFixedShowcase": True,
                    "sourceId": "src-guangsuyun-special",
                    "notes": "247GB 为一次性总流量，并非每月 247GB；专项资料注明不打折，“永久版”不等于无限流量或永久运营保证。",
                },
            ]
            gsy_v22_conflict = [
                {
                    "planId": "guangsuyun-liuguang-monthly-v22",
                    "brandId": "guangsuyun",
                    "brandName": "光速云",
                    "name": "流光版（V2.2 历史记录·待核实）",
                    "billingCycle": "monthly",
                    "billingCycleLabel": "月付",
                    "price": 34.0,
                    "currency": "CNY",
                    "priceDisplay": "¥34/月（待核实）",
                    "monthlyEquivalent": 34.0,
                    "trafficGB": 268.0,
                    "trafficCycle": "每月重置",
                    "trafficDisplay": "268GB/月",
                    "costPerGB": round(34.0 / 268.0, 4),
                    "multiplier": None,
                    "routeTier": None,
                    "claimedSpeed": None,
                    "deviceLimit": None,
                    "discounts": None,
                    "saleStatus": "conflict_unverified",
                    "showcaseOrder": 91,
                    "inFixedShowcase": False,
                    "sourceId": "src-brands-v22",
                    "notes": "V2.2 综合清单保留记录，但专项资料未列出，暂不作为已确认在售产品推广，亦不擅自认定已下架。",
                },
                {
                    "planId": "guangsuyun-liangzi-monthly-v22",
                    "brandId": "guangsuyun",
                    "brandName": "光速云",
                    "name": "量子版（V2.2 历史记录·待核实）",
                    "billingCycle": "monthly",
                    "billingCycleLabel": "月付",
                    "price": 68.0,
                    "currency": "CNY",
                    "priceDisplay": "¥68/月（待核实）",
                    "monthlyEquivalent": 68.0,
                    "trafficGB": 568.0,
                    "trafficCycle": "每月重置",
                    "trafficDisplay": "568GB/月",
                    "costPerGB": round(68.0 / 568.0, 4),
                    "multiplier": None,
                    "routeTier": None,
                    "claimedSpeed": None,
                    "deviceLimit": None,
                    "discounts": None,
                    "saleStatus": "conflict_unverified",
                    "showcaseOrder": 92,
                    "inFixedShowcase": False,
                    "sourceId": "src-brands-v22",
                    "notes": "V2.2 综合清单保留记录，但专项资料未列出，暂不作为已确认在售产品推广，亦不擅自认定已下架。",
                },
                {
                    "planId": "guangsuyun-wujie-monthly-v22",
                    "brandId": "guangsuyun",
                    "brandName": "光速云",
                    "name": "无界版（V2.2 历史记录·待核实）",
                    "billingCycle": "monthly",
                    "billingCycleLabel": "月付",
                    "price": 138.0,
                    "currency": "CNY",
                    "priceDisplay": "¥138/月（待核实）",
                    "monthlyEquivalent": 138.0,
                    "trafficGB": 900.0,
                    "trafficCycle": "每月重置",
                    "trafficDisplay": "900GB/月",
                    "costPerGB": round(138.0 / 900.0, 4),
                    "multiplier": None,
                    "routeTier": None,
                    "claimedSpeed": None,
                    "deviceLimit": None,
                    "discounts": None,
                    "saleStatus": "conflict_unverified",
                    "showcaseOrder": 93,
                    "inFixedShowcase": False,
                    "sourceId": "src-brands-v22",
                    "notes": "V2.2 综合清单保留记录，但专项资料未列出，暂不作为已确认在售产品推广，亦不擅自认定已下架。",
                },
            ]
            brand_plans = gsy_confirmed + gsy_v22_conflict
        else:
            # Parse markdown price tables inside section H
            h_lines = h_text.splitlines()
            in_price_table = False
            headers = []
            plan_seq = 0
            for ln in h_lines:
                s = ln.strip()
                if s.startswith("|") and ("套餐" in s or "方案" in s or "档位" in s or "计费" in s or "价格" in s) and "---" not in s:
                    headers = [c.strip() for c in s.strip("|").split("|")]
                    in_price_table = True
                    continue
                if in_price_table and s.startswith("|---"):
                    continue
                if in_price_table and s.startswith("|"):
                    cols = [c.strip() for c in s.strip("|").split("|")]
                    if len(cols) < 2:
                        continue
                    row_joined = " ".join(cols)
                    if not ("¥" in row_joined or "￥" in row_joined or "免费" in row_joined or "元" in row_joined):
                        continue
                    plan_seq += 1
                    # Map columns by header names
                    row_dict = {}
                    for ci, col_val in enumerate(cols):
                        hname = headers[ci] if ci < len(headers) else f"col{ci}"
                        row_dict[hname] = col_val

                    pname = cols[0]
                    # Identify cycle, price, traffic, trafficCycle
                    cycle_raw = ""
                    price_raw = ""
                    traffic_raw = ""
                    tcycle_raw = ""
                    for hk, hv in row_dict.items():
                        if any(k in hk for k in ["计费", "周期", "付费"]) and "流量" not in hk:
                            cycle_raw = hv
                        elif any(k in hk for k in ["价格", "费用", "月付", "年付", "季付", "半年"]):
                            if not price_raw and ("¥" in hv or "￥" in hv or "免费" in hv or re.search(r"\d", hv)):
                                price_raw = hv
                        elif "流量周期" in hk:
                            tcycle_raw = hv
                        elif "流量" in hk:
                            traffic_raw = hv
                    # Fallback heuristics for non-standard multi-column tables
                    if not price_raw:
                        for hv in cols[1:]:
                            if "¥" in hv or "￥" in hv or "免费" in hv:
                                price_raw = hv
                                break
                    if not traffic_raw:
                        for hv in cols[1:]:
                            if re.search(r"\d+\s*(?:GB|TB|G|MB)", hv, re.I) and "¥" not in hv:
                                traffic_raw = hv
                                break
                    if not cycle_raw:
                        cycle_raw = pname + " " + price_raw + " " + tcycle_raw

                    bcycle = normalize_cycle(cycle_raw)
                    # Handle Xiaoming Cloud 365天 total traffic
                    if slug == "xiaoming-cloud" and ("365" in tcycle_raw or "365" in pname or "年" in cycle_raw):
                        tcycle_raw = tcycle_raw or "365天总流量（非每月）"
                    # Guard against missing traffic where "每月" slipped into traffic column (lingdongcloud / wavenet)
                    if traffic_raw in {"每月", "待核实", "未知", "-", "—"}:
                        traffic_raw = ""

                    price_num = 0.0 if ("免费" in price_raw or "免费" in pname) and parse_price_number(price_raw) is None else parse_price_number(price_raw)
                    gb_num = parse_gb_number(traffic_raw)
                    # Determine whether price is approximate monthly conversion from yearly (do NOT treat as real monthly!)
                    is_approx_yearly_conv = bool(
                        re.search(r"折合|约.*元/月|年付折算", price_raw + " " + cycle_raw + " " + pname)
                    )
                    if is_approx_yearly_conv and bcycle == "monthly":
                        bcycle = "yearly_converted_only"

                    cycle_labels = {
                        "monthly": "月付",
                        "quarterly": "季付",
                        "semiannual": "半年付",
                        "yearly": "年付",
                        "biennial": "两年付",
                        "triennial": "三年付",
                        "one_time": "一次性",
                        "free": "免费档",
                        "yearly_converted_only": "年付折算参考（总价待核实）",
                        "unknown": "周期见原表",
                    }
                    monthly_eq = None
                    cost_per_gb = None
                    if price_num is not None:
                        if bcycle == "monthly":
                            monthly_eq = round(price_num, 2)
                            if gb_num and gb_num > 0:
                                cost_per_gb = round(price_num / gb_num, 4)
                        elif bcycle == "quarterly":
                            monthly_eq = round(price_num / 3.0, 2)
                            if gb_num and gb_num > 0:
                                denom = gb_num * 3.0 if "每月" in tcycle_raw else gb_num
                                cost_per_gb = round(price_num / denom, 4)
                        elif bcycle == "semiannual":
                            monthly_eq = round(price_num / 6.0, 2)
                            if gb_num and gb_num > 0:
                                denom = gb_num * 6.0 if "每月" in tcycle_raw else gb_num
                                cost_per_gb = round(price_num / denom, 4)
                        elif bcycle == "yearly":
                            monthly_eq = round(price_num / 12.0, 2)
                            if gb_num and gb_num > 0:
                                is_total_year = ("全年" in tcycle_raw or "365" in tcycle_raw or "总" in tcycle_raw or "一次性" in tcycle_raw or slug == "xiaoming-cloud")
                                denom = gb_num if is_total_year else gb_num * 12.0
                                cost_per_gb = round(price_num / denom, 4)
                        elif bcycle == "one_time":
                            if gb_num and gb_num > 0:
                                cost_per_gb = round(price_num / gb_num, 4)

                    sale_st = "historical" if slug in HISTORICAL_SLUGS else "vendor_reported_unverified"
                    if slug == "weitu" and ("限量" in pname or "节假日" in pname or "14.9" in price_raw or "79.9" in price_raw):
                        sale_st = "limited_promo_unverified"

                    brand_plans.append({
                        "planId": f"{slug}-p{plan_seq}",
                        "brandId": slug,
                        "brandName": canon_name,
                        "name": pname,
                        "billingCycle": bcycle,
                        "billingCycleLabel": cycle_labels.get(bcycle, "未知"),
                        "price": price_num,
                        "currency": "CNY" if price_num is not None else None,
                        "priceDisplay": price_raw or "见原资料",
                        "monthlyEquivalent": monthly_eq,
                        "trafficGB": gb_num,
                        "trafficCycle": tcycle_raw or ("一次性总量" if bcycle == "one_time" else "见原资料"),
                        "trafficDisplay": f"{traffic_raw}（{tcycle_raw}）" if traffic_raw and tcycle_raw else (traffic_raw or "待核实"),
                        "costPerGB": cost_per_gb,
                        "multiplier": None,
                        "routeTier": None,
                        "claimedSpeed": None,
                        "deviceLimit": None,
                        "discounts": None,
                        "saleStatus": sale_st,
                        "showcaseOrder": plan_seq,
                        "inFixedShowcase": plan_seq <= 4,
                        "sourceId": "src-brands-v22",
                        "notes": "来源：V2.2 品牌清单原始记录；现行在售状态与最终结算价以官方结算页为准。",
                    })
                elif in_price_table and not s.startswith("|") and s != "":
                    in_price_table = False

        # Fallback: for brands without a markdown price table, parse exact entry spec from 基础数据 without extrapolating unknown annual totals
        if not brand_plans:
            m_bd = re.search(r"\*\*基础数据\*\*[：:]\s*(.+)", h_text)
            bd_text = (m_bd.group(1) if m_bd else "") + " " + facts_map.get("plans", {}).get("value", "")
            m_approx = re.search(r"年付(?:折合)?约\s*(\d+(?:\.\d+)?)\s*元/月\s*(\d+(?:\.\d+)?)\s*GB", bd_text)
            m_month = re.search(r"(\d+(?:\.\d+)?)\s*元/月\s*(\d+(?:\.\d+)?)\s*GB", bd_text)
            m_year = re.search(r"(\d+(?:\.\d+)?)\s*元/年", bd_text)
            if m_approx:
                eq_p = float(m_approx.group(1))
                gb_v = float(m_approx.group(2))
                brand_plans.append({
                    "planId": f"{slug}-entry-yearly-ref",
                    "brandId": slug,
                    "brandName": canon_name,
                    "name": "入门年付档（基础资料）",
                    "billingCycle": "yearly_converted_only",
                    "billingCycleLabel": "年付折算参考（实付年付总价待核实）",
                    "price": None,
                    "currency": "CNY",
                    "priceDisplay": f"年付约 ¥{eq_p:g}/月（实付总价待核实）",
                    "monthlyEquivalent": eq_p,
                    "trafficGB": gb_v,
                    "trafficCycle": "每月重置",
                    "trafficDisplay": f"{gb_v:g}GB/月",
                    "costPerGB": None,
                    "multiplier": None,
                    "routeTier": None,
                    "claimedSpeed": None,
                    "deviceLimit": None,
                    "discounts": None,
                    "saleStatus": "vendor_reported_partial",
                    "showcaseOrder": 1,
                    "inFixedShowcase": True,
                    "sourceId": "src-brands-v22",
                    "notes": "原资料仅提供年付折合约价，按口径不反推实际一次支付年付总额。",
                })
            elif m_month:
                mp = float(m_month.group(1))
                gb_v = float(m_month.group(2))
                brand_plans.append({
                    "planId": f"{slug}-entry-monthly",
                    "brandId": slug,
                    "brandName": canon_name,
                    "name": "入门月付档（基础资料）",
                    "billingCycle": "monthly",
                    "billingCycleLabel": "月付",
                    "price": mp,
                    "currency": "CNY",
                    "priceDisplay": f"¥{mp:g}/月",
                    "monthlyEquivalent": mp,
                    "trafficGB": gb_v,
                    "trafficCycle": "每月重置",
                    "trafficDisplay": f"{gb_v:g}GB/月",
                    "costPerGB": round(mp / gb_v, 4),
                    "multiplier": None,
                    "routeTier": None,
                    "claimedSpeed": None,
                    "deviceLimit": None,
                    "discounts": None,
                    "saleStatus": "vendor_reported_unverified",
                    "showcaseOrder": 1,
                    "inFixedShowcase": True,
                    "sourceId": "src-brands-v22",
                    "notes": "来源：V2.2 基础数据入门月付记录；完整多档价表待官方页核实。",
                })
            elif m_year:
                yp = float(m_year.group(1))
                brand_plans.append({
                    "planId": f"{slug}-entry-yearly-hist",
                    "brandId": slug,
                    "brandName": canon_name,
                    "name": "历史年付入门记录",
                    "billingCycle": "yearly",
                    "billingCycleLabel": "年付（历史记录）",
                    "price": yp,
                    "currency": "CNY",
                    "priceDisplay": f"¥{yp:g}/年（历史档案）",
                    "monthlyEquivalent": round(yp / 12.0, 2),
                    "trafficGB": None,
                    "trafficCycle": "历史记录（流量待核实）",
                    "trafficDisplay": "待核实",
                    "costPerGB": None,
                    "multiplier": None,
                    "routeTier": None,
                    "claimedSpeed": None,
                    "deviceLimit": None,
                    "discounts": None,
                    "saleStatus": "historical",
                    "showcaseOrder": 1,
                    "inFixedShowcase": True,
                    "sourceId": "src-brands-v22",
                    "notes": "历史档案起价记录，不纳入现行价格榜。",
                })

        # Sort showcase plans in 月付 -> 季付/半年付 -> 年付 -> 一次性 -> 其他
        cycle_rank = {
            "monthly": 1, "quarterly": 2, "semiannual": 3,
            "yearly": 4, "yearly_converted_only": 5, "biennial": 6,
            "triennial": 7, "one_time": 8, "free": 9, "unknown": 10
        }
        if slug != "guangsuyun":
            brand_plans.sort(key=lambda p: (cycle_rank.get(p["billingCycle"], 99), p["price"] if p["price"] is not None else 999999))
            for i_p, p in enumerate(brand_plans, 1):
                p["showcaseOrder"] = i_p
                p["inFixedShowcase"] = i_p <= 4

        plans.extend(brand_plans)

        # Extract historical text speedtest if present in facts_map["performance"]
        perf_fact = facts_map.get("performance", {})
        if perf_fact and perf_fact.get("value"):
            historical_text_perf.append({
                "brandId": slug,
                "brandName": canon_name,
                "summary": perf_fact["value"],
                "status": perf_fact["status"],
                "sourceId": "src-brands-v22",
            })

        # Extract AI & streaming info
        avail_fact = facts_map.get("availability", {})
        compare_fact = facts_map.get("compare", {})
        limits_fact = facts_map.get("limits", {})
        scenario_fact = facts_map.get("scenario", {})

        # Compute entry monthly & yearly reference for filtering (strictly preserving real vs converted)
        real_monthly_prices = [p["price"] for p in brand_plans if p["billingCycle"] == "monthly" and p["price"] is not None and p["price"] > 0 and p["saleStatus"] not in {"conflict_unverified", "historical"}]
        real_yearly_prices = [p["price"] for p in brand_plans if p["billingCycle"] == "yearly" and p["price"] is not None and p["price"] > 0 and p["saleStatus"] not in {"conflict_unverified", "historical"}]
        real_onetime_prices = [p["price"] for p in brand_plans if p["billingCycle"] == "one_time" and p["price"] is not None and p["price"] > 0 and p["saleStatus"] not in {"conflict_unverified", "historical"}]

        min_monthly = min(real_monthly_prices) if real_monthly_prices else None
        min_yearly = min(real_yearly_prices) if real_yearly_prices else None
        min_onetime = min(real_onetime_prices) if real_onetime_prices else None

        # Register affiliate link
        if primary_url:
            affiliate_links.append({
                "linkId": f"aff-{slug}",
                "brandId": slug,
                "brandName": canon_name,
                "url": primary_url,
                "alternateUrls": alternate_urls,
                "couponCodes": coupon_codes,
                "rel": "nofollow sponsored noopener",
                "target": "_blank",
                "disclosure": "含推广链接，通过链接注册可能为本站带来佣金。",
                "verificationStatus": "vendor_url_preserved_unverified_live",
                "sourceId": "src-guangsuyun-special" if slug == "guangsuyun" else "src-brands-v22",
                "checkedAt": BUILD_DATE,
            })

        brands.append({
            "brandId": slug,
            "slug": slug,
            "order": exp_order,
            "name": canon_name,
            "tier": tier_code,
            "tierLabel": tier_label,
            "isPrimary": slug == "guangsuyun",
            "isHistorical": slug in HISTORICAL_SLUGS,
            "accentColor": BRAND_ACCENT_COLORS[idx],
            "canonicalUrl": f"/brands/{slug}/",
            "foundedYear": founded_year,
            "archiveStatus": archive_status,
            "rawArchiveRef": raw_archive_ref,
            "seoTitle": seo_title or f"{canon_name}机场评测与套餐资料｜clash订阅云",
            "h1": seo_h1 or f"{canon_name}机场品牌档案与多设备套餐研究",
            "metaDescription": seo_desc or summary[:150],
            "searchIntent": search_intent,
            "infoGain": info_gain,
            "summary": summary,
            "cautionNote": caution_note,
            "plansSummary": facts_map.get("plans", {}).get("value", ""),
            "networkSummary": facts_map.get("network", {}).get("value", ""),
            "clientSummary": facts_map.get("client", {}).get("value", ""),
            "scenarioSummary": scenario_fact.get("value", ""),
            "compareTargets": compare_fact.get("value", ""),
            "limitsSummary": limits_fact.get("value", ""),
            "offerSummary": offer_val,
            "availabilitySummary": avail_fact.get("value", ""),
            "historicalPerfSummary": perf_fact.get("value", ""),
            "routes": routes,
            "protocols": protocols,
            "regions": regions,
            "supportsClash": supports_clash,
            "hasCustomClient": has_custom_client,
            "thirdPartyRestricted": third_party_restricted,
            "minMonthlyPrice": min_monthly,
            "minYearlyPrice": min_yearly,
            "minOneTimePrice": min_onetime,
            "planCount": len(brand_plans),
            "confirmedPlanCount": len([p for p in brand_plans if p["saleStatus"] == "confirmed_primary"]),
            "affiliateUrl": primary_url,
            "couponCodes": coupon_codes,
            "facts": list(facts_map.values()),
            "faqs": faqs,
            "keywordCount": len(kw_list),
            "evidenceIds": [],  # populated in step 2
            "hasMeasuredScreenshot": False,
            "sourceIds": ["src-guangsuyun-special", "src-brands-v22"] if slug == "guangsuyun" else ["src-brands-v22"],
            "updatedAt": BUILD_DATE,
        })

    return brands, plans, affiliate_links, brand_questions, brand_keywords, historical_text_perf, len(raw_yen_rows)


# =============================================================================
# 2. INGEST ALL 24 AUTHENTIC EVIDENCE SCREENSHOTS
# =============================================================================
BRAND_NAME_TO_SLUG = {name: slug for _, name, slug, _, _ in BRAND_INDEX_MAP}
BRAND_NAME_TO_SLUG["微风"] = "breezenet"
BRAND_NAME_TO_SLUG["SOGO 云"] = "sogoyun"


def ingest_evidence(brands):
    manifest = json.loads((SOURCE_SPEEDTEST / "speedtest-manifest.json").read_text(encoding="utf-8"))
    evidence_items = []
    brand_map = {b["brandId"]: b for b in brands}

    # A. 16 manifest speedtest PNGs (2026-08-11)
    for asset in manifest["assets"]:
        bname = asset["brand"]
        slug = BRAND_NAME_TO_SLUG[bname]
        src_file = SOURCE_SPEEDTEST / asset["file"]
        dest_name = f"{slug}-speedtest-2026-08-11.png"
        dest_file = PUBLIC_EVIDENCE / dest_name
        shutil.copy2(src_file, dest_file)
        w, h = image_dims(dest_file)
        ev_id = f"ev-{slug}-speedtest-20260811"
        tested_at = asset["testedAt"]
        date_only = tested_at[:10]
        time_display = tested_at.replace("T", " ").replace("+08:00", " CST")

        ev = {
            "evidenceId": ev_id,
            "brandId": slug,
            "brandName": brand_map[slug]["name"],
            "type": "speedtest_screenshot",
            "typeLabel": "节点测速原始截图",
            "batchId": manifest["batchId"],
            "sourcePath": f"source/speedtest-pack/{asset['file']}",
            "publicPath": f"/evidence/{dest_name}",
            "width": w,
            "height": h,
            "bytes": dest_file.stat().st_size,
            "sha256": sha256_file(dest_file),
            "observedDate": date_only,
            "observedAt": time_display,
            "timezone": "Asia/Shanghai",
            "protocolDisplayed": asset["protocolDisplayed"],
            "toolFamily": asset["toolFamily"],
            "backendEnv": "珠海联通 9Gbps 32线程" if "miaosu" in asset["toolFamily"] else "珠海联通 5Gbps 32线程",
            "dataStatus": "measured",
            "dataStatusLabel": "原始实测截图",
            "dateConfidence": asset["dateConfidence"],
            "reviewStatus": "review-required",
            "reviewNote": asset.get("reviewNote"),
            "caption": f"测试时间：{time_display}。本图记录当次测试环境下的节点延迟与吞吐结果，仅代表该时间点和测试线路，不代表长期表现或所有用户体验。",
            "alt": f"{brand_map[slug]['name']} 2026-08-11 节点测速截图，包含节点地区、协议、延迟和速度结果。",
            "limitations": [
                "单日单次快照，不能代表长期稳定或全天晚高峰表现",
                "不同品牌测试时间、协议与测试后端不完全一致，不构成严格横向性能排名",
                "无法据此证明 AI 或流媒体解锁能力、线路物理拓扑或服务商运营状态",
                "图中包含 0B/低速或异常高延迟节点，均作为原始记录完整保留",
            ],
            "sourceId": "src-speedtest-pack-20260811",
        }
        evidence_items.append(ev)
        brand_map[slug]["evidenceIds"].append(ev_id)
        brand_map[slug]["hasMeasuredScreenshot"] = True

    # B. 3 additional authentic screenshots in speedtest-pack (微风网络 + 无忧链接 x2)
    extra_speedtests = [
        {
            "src": SOURCE_SPEEDTEST / "微风-节点测速实测.png",
            "dest": "breezenet-speedtest-2026-07-19.png",
            "evId": "ev-breezenet-speedtest-20260719",
            "slug": "breezenet",
            "type": "speedtest_screenshot",
            "typeLabel": "节点测速原始截图",
            "observedDate": "2026-07-19",
            "observedAt": "2026-07-19 18:38:20 CST",
            "protocolDisplayed": "VLESS",
            "toolFamily": "MiaoKo 主端 4.3.3 (696) / 喵速 4.7.0 (A11-32)",
            "backendEnv": "珠海联通 9Gbps 32线程（概要 50/50）",
            "caption": "测试时间：2026-07-19 18:38:20 CST（珠海联通 9Gbps 32线程，VLESS 50 节点）。本图为原始批次补充截图，含 0.00B 与低速异常节点，仅代表当次结果。",
            "alt": "微风网络 2026-07-19 节点测速截图，包含香港、台湾、新加坡、日本与美国节点延迟和速度结果。",
        },
        {
            "src": SOURCE_SPEEDTEST / "无忧链接.jpg",
            "dest": "worryfree-speedtest-2026-07-18.jpg",
            "evId": "ev-worryfree-speedtest-20260718",
            "slug": "worryfree",
            "type": "speedtest_screenshot",
            "typeLabel": "节点测速原始截图",
            "observedDate": "2026-07-18",
            "observedAt": "2026-07-18 21:40:48 CST",
            "protocolDisplayed": "VLESS",
            "toolFamily": "MiaoKo 主端 4.3.3 (696) / 喵速 4.7.0 (A11-32)",
            "backendEnv": "珠海联通 9Gbps 32线程（概要 50/50）",
            "caption": "测试时间：2026-07-18 21:40:48 CST（珠海联通 9Gbps 32线程，VLESS 50 节点）。仅记录当次测试环境下的吞吐与延迟快照。",
            "alt": "无忧链接 2026-07-18 节点测速截图，包含节点地区、协议、延迟和速度结果。",
        },
        {
            "src": SOURCE_SPEEDTEST / "无忧链接2.jpg",
            "dest": "worryfree-streaming-2026-07-18.jpg",
            "evId": "ev-worryfree-streaming-20260718",
            "slug": "worryfree",
            "type": "availability_screenshot",
            "typeLabel": "流媒体脚本检测原始截图",
            "observedDate": "2026-07-18",
            "observedAt": "2026-07-18 21:47:23 CST",
            "protocolDisplayed": "VLESS",
            "toolFamily": "MiaoKo 自定义测试 ynd 御三家流媒体（主端 4.3.3 / 喵速 4.7.0）",
            "backendEnv": "珠海联通 9Gbps 32线程（概要 50/50）",
            "caption": "测试时间：2026-07-18 21:47:23 CST。本图记录 YouTube、Netflix、Disney+ 三项脚本检测结果（含香港 HKG-01 送中记录），不代表账号资格或长期解锁保证。",
            "alt": "无忧链接 2026-07-18 YouTube、Netflix 与 Disney+ 流媒体检测原始截图。",
        },
    ]
    for item in extra_speedtests:
        dest_file = PUBLIC_EVIDENCE / item["dest"]
        shutil.copy2(item["src"], dest_file)
        w, h = image_dims(dest_file)
        slug = item["slug"]
        ev = {
            "evidenceId": item["evId"],
            "brandId": slug,
            "brandName": brand_map[slug]["name"],
            "type": item["type"],
            "typeLabel": item["typeLabel"],
            "batchId": "speedtest-pack-extra-2026-07",
            "sourcePath": f"source/speedtest-pack/{item['src'].name}",
            "publicPath": f"/evidence/{item['dest']}",
            "width": w,
            "height": h,
            "bytes": dest_file.stat().st_size,
            "sha256": sha256_file(dest_file),
            "observedDate": item["observedDate"],
            "observedAt": item["observedAt"],
            "timezone": "Asia/Shanghai",
            "protocolDisplayed": item["protocolDisplayed"],
            "toolFamily": item["toolFamily"],
            "backendEnv": item["backendEnv"],
            "dataStatus": "measured",
            "dataStatusLabel": "原始实测截图",
            "dateConfidence": "visible-in-image",
            "reviewStatus": "review-required",
            "reviewNote": "该文件位于实测资料包内但未列入 16 品牌 JSON 清单，已补充登记原始时间与环境。",
            "caption": item["caption"],
            "alt": item["alt"],
            "limitations": [
                "单次快照记录，不能代表长期稳定或所有地区运营商体验",
                "流媒体脚本检测仅反映测试时刻接口响应，不等同于账号资格或长期播放保证",
            ],
            "sourceId": "src-speedtest-pack-20260811",
        }
        evidence_items.append(ev)
        brand_map[slug]["evidenceIds"].append(item["evId"])
        brand_map[slug]["hasMeasuredScreenshot"] = True

    # C. 5 Guangsuyun multi-carrier speed + AI/streaming unlock screenshots (2026-08-19)
    gsy_extras = [
        {
            "src": SOURCE_GSY_IMG / "photo_2026-08-19_12-13-01.jpg",
            "dest": "guangsuyun-telecom-unlock-2026-08-19.jpg",
            "evId": "ev-guangsuyun-ct-20260819",
            "type": "speed_and_unlock_screenshot",
            "typeLabel": "电信多维测速与解锁原始截图",
            "observedAt": "2026-08-19（文件时间戳）",
            "protocolDisplayed": "Shadowsocks",
            "toolFamily": "MiaoKo 自定义测试 normalspeed（主端 4.3.3 / 喵速 SC-2.3.1）",
            "backendEnv": "长沙电信 2Gbps / 6 线程 / 62 节点",
            "caption": "长沙电信 2Gbps 环境 62 节点综合测试快照（Shadowsocks）：包含 TLS RTT、HTTPS 延迟、IP 类型、Disney+/Netflix/YouTube/OpenAI/Gemini 检测与吞吐。其中香港专线 OpenAI 显示仅 APP(HK)、Gemini 多节点显示失败，新加坡与马来西亚节点显示 Gemini 解锁，均如实保留。",
            "alt": "光速云长沙电信 2Gbps 62 节点测速与 AI 流媒体解锁原始截图。",
        },
        {
            "src": SOURCE_GSY_IMG / "photo_2026-08-19_12-13-50.jpg",
            "dest": "guangsuyun-cmcc-unlock-2026-08-19.jpg",
            "evId": "ev-guangsuyun-cmcc-20260819",
            "type": "speed_and_unlock_screenshot",
            "typeLabel": "移动多维测速与解锁原始截图",
            "observedAt": "2026-08-19（文件时间戳）",
            "protocolDisplayed": "Shadowsocks",
            "toolFamily": "MiaoKo 自定义测试 normalspeed（主端 4.3.3 / 喵速 SC-2.3.1）",
            "backendEnv": "广西移动 2Gbps / 6 线程 / 62 节点",
            "caption": "广西移动 2Gbps 环境 62 节点综合测试快照（Shadowsocks）：包含延迟、IP 风险分、流媒体与 AI 检测以及平均/最高速度（德国01等低速记录完整保留）。",
            "alt": "光速云广西移动 2Gbps 62 节点测速与 AI 流媒体解锁原始截图。",
        },
        {
            "src": SOURCE_GSY_IMG / "photo_2026-08-19_12-13-58.jpg",
            "dest": "guangsuyun-cucc-unlock-2026-08-19.jpg",
            "evId": "ev-guangsuyun-cucc-20260819",
            "type": "speed_and_unlock_screenshot",
            "typeLabel": "联通多维测速与解锁原始截图",
            "observedAt": "2026-08-19（文件时间戳）",
            "protocolDisplayed": "Shadowsocks",
            "toolFamily": "MiaoKo 自定义测试 normalspeed（主端 4.3.3 / 喵速 SC-2.3.1）",
            "backendEnv": "河北联通 2Gbps / 6 线程 / 62 节点",
            "caption": "河北联通 2Gbps 环境 62 节点综合测试快照（Shadowsocks）：呈现华北联通接入下各地区节点延迟、流媒体与 OpenAI/Gemini 状态差异。",
            "alt": "光速云河北联通 2Gbps 62 节点测速与 AI 流媒体解锁原始截图。",
        },
        {
            "src": SOURCE_GSY_IMG / "photo_2026-08-19_12-18-40.jpg",
            "dest": "guangsuyun-vless-streaming-2026-08-19.jpg",
            "evId": "ev-guangsuyun-streaming-20260819",
            "type": "availability_screenshot",
            "typeLabel": "VLESS/AnyTLS 扩展流媒体与 OpenAI 检测截图",
            "observedAt": "2026-08-19（文件时间戳）",
            "protocolDisplayed": "VLESS / AnyTLS",
            "toolFamily": "MiaoKo 自定义测试 基础流媒体（主端 4.3.3 / 喵速 4.7.0）",
            "backendEnv": "珠海联通 9Gbps 单线程 / 70 节点（60 VLESS + 10 电信 AnyTLS）",
            "caption": "珠海联通 9Gbps 单线程 70 节点流媒体与 AI 检测快照：覆盖 YouTube、Netflix、Disney+、Bilibili、TikTok、DAZN、Abema、巴哈姆特、OpenAI 与 Steam，如实保留部分节点送中、TikTok/Abema 失败及请求失败条目。",
            "alt": "光速云 70 节点 VLESS 与 AnyTLS 扩展流媒体及 OpenAI 检测原始截图。",
        },
        {
            "src": SOURCE_GSY_IMG / "photo_2026-08-19_12-20-10.jpg",
            "dest": "guangsuyun-vless-speed-2026-08-19.jpg",
            "evId": "ev-guangsuyun-vless-speed-20260819",
            "type": "speedtest_screenshot",
            "typeLabel": "VLESS 单线程订阅速度原始截图",
            "observedAt": "2026-08-19（文件时间戳）",
            "protocolDisplayed": "VLESS",
            "toolFamily": "MiaoKo 自定义测试 speed（主端 4.3.3 / 喵速 4.7.0）",
            "backendEnv": "珠海联通 9Gbps 单线程 / 展示前 60 节点（概要 70/70）",
            "caption": "珠海联通 9Gbps 单线程 VLESS 测速快照（含 FullCone UDP 类型记录，同时保留美国 02 的 1.60KB 低速异常条目）。不代表用户家用宽带必然跑满该数值。",
            "alt": "光速云 VLESS 节点单线程订阅速度与 UDP 类型检测原始截图。",
        },
    ]
    for item in gsy_extras:
        dest_file = PUBLIC_EVIDENCE / item["dest"]
        shutil.copy2(item["src"], dest_file)
        w, h = image_dims(dest_file)
        ev = {
            "evidenceId": item["evId"],
            "brandId": "guangsuyun",
            "brandName": "光速云",
            "type": item["type"],
            "typeLabel": item["typeLabel"],
            "batchId": "guangsuyun-evidence-2026-08-19",
            "sourcePath": f"source/guangsuyun-evidence/{item['src'].name}",
            "publicPath": f"/evidence/{item['dest']}",
            "width": w,
            "height": h,
            "bytes": dest_file.stat().st_size,
            "sha256": sha256_file(dest_file),
            "observedDate": "2026-08-19",
            "observedAt": item["observedAt"],
            "timezone": "Asia/Shanghai",
            "protocolDisplayed": item["protocolDisplayed"],
            "toolFamily": item["toolFamily"],
            "backendEnv": item["backendEnv"],
            "dataStatus": "measured",
            "dataStatusLabel": "原始实测截图",
            "dateConfidence": "filename-timestamp-image-no-clock",
            "reviewStatus": "review-required",
            "reviewNote": "图内未打印具体时刻，日期依据原始文件名 2026-08-19 登记。",
            "caption": item["caption"],
            "alt": item["alt"],
            "limitations": [
                "属于特定机房测试后端（2Gbps/9Gbps）的快照结果，不等于普通家用宽带实际下载速度",
                "脚本解锁检测仅反映检测时刻 IP 识别状态，不构成长期解锁或平台账号资格保证",
            ],
            "sourceId": "src-guangsuyun-evidence-pack",
        }
        evidence_items.append(ev)
        brand_map["guangsuyun"]["evidenceIds"].append(item["evId"])
        brand_map["guangsuyun"]["hasMeasuredScreenshot"] = True

    return evidence_items


# =============================================================================
# 3. PARSE 28 CLIENTS
# =============================================================================
def parse_clients():
    path = SOURCE_DOCS / "通用机场代理客户端大全与SEO_GEO_AEO知识库_V2.0.txt"
    text = path.read_text(encoding="utf-8")
    blocks = re.split(r"={40,}\n(04\.\d+｜[^\n]+)\n={40,}\n", text)
    # blocks[1], blocks[2], blocks[3], blocks[4]...
    clients = []
    client_questions = []
    client_keywords = []

    platform_map_rules = [
        ("Windows", "windows"),
        ("macOS", "macos"),
        ("Android", "android"),
        ("iOS", "ios"),
        ("iPadOS", "ios"),
        ("Linux", "linux"),
        ("OpenWrt", "openwrt"),
        ("ImmortalWrt", "openwrt"),
    ]

    for i in range(1, len(blocks), 2):
        header = blocks[i].strip()
        body = blocks[i + 1].split("05｜")[0].strip()

        def grab(prefix):
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", body, re.M)
            return m.group(1).strip() if m else ""

        cid = grab("客户端ID")
        name = grab("名称/别名")
        raw_platforms = grab("平台范围")
        official_url = grab("官方项目/产品入口")
        checked_info = grab("资料检查")
        facts_str = grab("功能事实与更新")
        focus = grab("独立研究方向")
        intro = grab("Answer-First介绍")
        seo_title = grab("SEO Title")
        h1 = grab("H1")
        desc = grab("Meta Description")
        raw_kws = grab("搜索关键词（12组候选）")
        intent = grab("搜索意图")
        geo_rel = grab("GEO实体关系")

        # Extract platforms normalized
        plat_codes = []
        for label, code in platform_map_rules:
            if label.lower() in raw_platforms.lower() and code not in plat_codes:
                plat_codes.append(code)

        # Infer core & subscription format strictly from facts_str + focus (unknown if not mentioned)
        combined = f"{name} {facts_str} {focus}"
        cores = []
        for core_name in ["Mihomo", "sing-box", "Xray", "V2Ray", "Clash", "Surge", "Quantumult X"]:
            if re.search(re.escape(core_name), combined, re.I):
                cores.append(core_name)
        formats = []
        for fmt in ["Clash YAML", "sing-box JSON", "节点 URI", "Surge 配置", "Quantumult X 配置", "Stash 配置"]:
            if any(tok.lower() in combined.lower() for tok in fmt.split()):
                if fmt == "Clash YAML" and ("clash" in combined.lower() or "mihomo" in combined.lower()):
                    formats.append(fmt)
                elif fmt == "sing-box JSON" and "sing-box" in combined.lower():
                    formats.append(fmt)
                elif fmt == "Surge 配置" and "surge" in combined.lower():
                    formats.append(fmt)
                elif fmt == "Quantumult X 配置" and "quantumult" in combined.lower():
                    formats.append(fmt)
                elif fmt == "Stash 配置" and "stash" in combined.lower():
                    formats.append(fmt)
        if not formats:
            formats = ["以官方发布说明与内核文档为准"]

        # Extract 3 AEO Q&As
        faqs = []
        for qidx, cn in enumerate(["一", "二", "三"], 1):
            mq = re.search(rf"AEO问答{cn}[：:]\s*(.+)\n答[：:]\s*(.+)", body)
            if mq:
                q_obj = {
                    "questionId": f"q-client-{cid}-{qidx}",
                    "entityIds": [cid],
                    "category": "客户端知识",
                    "question": mq.group(1).strip(),
                    "answer": mq.group(2).strip(),
                    "canonicalUrl": f"/clients/{cid}/",
                    "sectionAnchor": "#faq",
                    "sourceId": "src-clients-v20",
                    "updatedAt": BUILD_DATE,
                }
                faqs.append(q_obj)
                client_questions.append(q_obj)

        kws = [k.strip() for k in re.split(r"[；;、]", raw_kws) if k.strip()]
        for kw in kws:
            client_keywords.append({
                "keyword": kw,
                "intent": "客户端与软件知识",
                "anchor": "规范客户端页",
                "entityId": cid,
                "canonicalUrl": f"/clients/{cid}/",
            })

        is_paid_hint = any(k in (facts_str + focus + name) for k in ["付费", "买断", "订阅制", "App Store", "Surge", "Shadowrocket", "Stash", "Quantumult"])
        pricing_label = "商业付费/商店售价以官方商店为准" if any(k in name for k in ["Shadowrocket", "Stash", "Quantumult", "Surge"]) else "开源/免费入口（具体授权见官方仓库或商店）"

        clients.append({
            "clientId": cid,
            "slug": cid,
            "name": name,
            "platformsRaw": raw_platforms,
            "platforms": plat_codes,
            "officialUrl": official_url,
            "checkedAt": "2026-12-09",
            "checkedNote": checked_info,
            "facts": facts_str,
            "researchFocus": focus,
            "cores": cores or ["以官方说明为准"],
            "configFormats": formats,
            "pricingModel": pricing_label,
            "intro": intro,
            "seoTitle": f"{seo_title}｜clash订阅云" if seo_title else f"{name}客户端资料与兼容指南｜clash订阅云",
            "h1": h1 or f"{name}客户端详解",
            "metaDescription": desc,
            "searchIntent": intent,
            "geoRelations": geo_rel,
            "keywords": kws,
            "faqs": faqs,
            "canonicalUrl": f"/clients/{cid}/",
            "sourceId": "src-clients-v20",
            "updatedAt": BUILD_DATE,
        })

    assert len(clients) == 28, f"Expected 28 clients, found {len(clients)}"
    return clients, client_questions, client_keywords


# =============================================================================
# 4. PARSE 45 AI TOOLS
# =============================================================================
def parse_ai_tools():
    path = SOURCE_DOCS / "通用AI工具大全与SEO_GEO_AEO知识库_V1.0.txt"
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"=====\s*(AI-\d+)｜([^=]+?)\s*=====\n", text)
    tools = []
    questions = []
    keywords = []

    for i in range(1, len(parts), 3):
        code = parts[i].strip()
        name = parts[i + 1].strip()
        body = parts[i + 2].split("04｜")[0].strip()

        def grab(prefix):
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", body, re.M)
            return m.group(1).strip() if m else ""

        category = grab("分类")
        eid = grab("实体ID")
        provider = grab("提供方")
        entry = grab("入口")
        status = grab("状态")
        sources_raw = grab("来源")
        title = grab("Title")
        h1 = grab("H1")
        desc = grab("Description")
        raw_url = grab("规范URL建议")
        slug = raw_url.strip("/").split("/")[-1] if raw_url else eid.replace("ai-", "")
        raw_kws = grab("关键词候选（12组）")
        research_task = grab("主要研究任务")
        limitations = grab("实际限制")
        fact_status = grab("事实状态")

        m_b = re.search(r"B｜Answer-First原创介绍\n(.+?)\nC｜", body, re.S)
        intro = clean_md(m_b.group(1)) if m_b else desc

        faqs = []
        for qidx in (1, 2, 3):
            mq = re.search(rf"Q{qidx}[：:]\s*(.+)\nA[：:]\s*(.+)", body)
            if mq:
                q_obj = {
                    "questionId": f"q-{eid}-{qidx}",
                    "entityIds": [eid],
                    "category": "AI工具知识",
                    "question": mq.group(1).strip(),
                    "answer": mq.group(2).strip(),
                    "canonicalUrl": "/ai/",
                    "sectionAnchor": f"#{slug}",
                    "sourceId": "src-ai-tools-v10",
                    "updatedAt": BUILD_DATE,
                }
                faqs.append(q_obj)
                questions.append(q_obj)

        kws = [k.strip() for k in re.split(r"[、，,;；]", raw_kws) if k.strip()]
        for kw in kws:
            keywords.append({
                "keyword": kw,
                "intent": "AI工具研究",
                "anchor": f"#{slug}",
                "entityId": eid,
                "canonicalUrl": "/ai/",
            })

        tools.append({
            "code": code,
            "toolId": eid,
            "entityId": eid,
            "slug": slug,
            "name": name,
            "category": category,
            "provider": provider,
            "officialUrl": entry,
            "sourceUrls": [u.strip() for u in sources_raw.split(";") if u.strip()],
            "status": status,
            "factStatus": fact_status,
            "testStatus": "未执行实测",
            "intro": intro,
            "researchTask": research_task,
            "limitations": limitations,
            "seoTitle": title,
            "h1": h1,
            "metaDescription": desc,
            "canonicalUrl": f"/ai/#{slug}",
            "keywords": kws,
            "faqs": faqs,
            "isHistorical": "历史档案" in name or "停止" in status,
            "sourceId": "src-ai-tools-v10",
            "checkedAt": "2026-12-09",
        })

    assert len(tools) == 45, f"Expected 45 AI tools, found {len(tools)}"
    return tools, questions, keywords


# =============================================================================
# 5. PARSE 48 FREE RESOURCES
# =============================================================================
def parse_free_resources():
    path = SOURCE_DOCS / "通用免费资源分享大全与SEO_GEO_AEO知识库_V1.0.txt"
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"###\s*(FR-\d+)｜([^\n]+)\n", text)
    resources = []
    questions = []
    keywords = []

    cat_slug_map = {
        "免费网络资源与检测": "network",
        "免费SEO与网站检测": "seo",
        "免费建站与开发资源": "development",
        "免费设计素材与字体": "design",
        "免费在线与办公工具": "utilities",
        "免费开源桌面软件": "software",
        "免费学习、文档与电子书": "learning",
        "免费AI资源": "ai",
    }

    for i in range(1, len(parts), 3):
        code = parts[i].strip()
        name = parts[i + 1].strip()
        body = parts[i + 2].split("# 04｜")[0].split("\n## ")[0].strip()

        def grab(prefix):
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", body, re.M)
            return m.group(1).strip() if m else ""

        line1 = body.splitlines()[0] if body else ""
        rid = re.search(r"资源ID[：:]\s*([^；;]+)", line1)
        prov = re.search(r"提供方[：:]\s*([^；;]+)", line1)
        cat = re.search(r"所属分类[：:]\s*([^；;]+)", line1)
        plat = re.search(r"访问平台[：:]\s*([^。]+)", line1)

        slug = rid.group(1).strip() if rid else code.lower()
        provider = prov.group(1).strip() if prov else "官方提供方"
        category = cat.group(1).strip() if cat else "免费资源"
        platforms = plat.group(1).strip() if plat else "多平台"
        cat_slug = cat_slug_map.get(category, "general")

        official_url = grab("官方入口")
        verify_status = grab("资料核验状态")
        free_type = grab("免费类型")
        intro = grab("Answer-First介绍")
        limitations = grab("使用条件与限制")
        raw_kws = grab("SEO候选词（不代表实际搜索量）")
        tutorial_dir = grab("原创教程选题及步骤方向")

        faqs = []
        for qidx in (1, 2, 3):
            mq = re.search(rf"AEO Q{qidx}[：:]\s*(.+)\nA{qidx}[：:]\s*(.+)", body)
            if mq:
                q_obj = {
                    "questionId": f"q-fr-{slug}-{qidx}",
                    "entityIds": [f"fr-{slug}"],
                    "category": "免费资源知识",
                    "question": mq.group(1).strip(),
                    "answer": mq.group(2).strip(),
                    "canonicalUrl": "/resources/",
                    "sectionAnchor": f"#{slug}",
                    "sourceId": "src-free-resources-v10",
                    "updatedAt": BUILD_DATE,
                }
                faqs.append(q_obj)
                questions.append(q_obj)

        kws = [k.strip() for k in re.split(r"[；;、]", raw_kws) if k.strip()]
        for kw in kws:
            keywords.append({
                "keyword": kw,
                "intent": "免费资源研究",
                "anchor": f"#{slug}",
                "entityId": f"fr-{slug}",
                "canonicalUrl": "/resources/",
            })

        resources.append({
            "code": code,
            "resourceId": f"fr-{slug}",
            "slug": slug,
            "name": name,
            "provider": provider,
            "category": category,
            "categorySlug": cat_slug,
            "platforms": platforms,
            "officialUrl": official_url,
            "verifyStatus": verify_status,
            "freeType": free_type,
            "testStatus": "未执行实测",
            "intro": intro,
            "limitations": limitations,
            "tutorialDirection": tutorial_dir,
            "canonicalUrl": f"/resources/#{slug}",
            "keywords": kws,
            "faqs": faqs,
            "sourceId": "src-free-resources-v10",
            "checkedAt": "2026-12-09",
        })

    assert len(resources) == 48, f"Expected 48 free resources, found {len(resources)}"
    return resources, questions, keywords


# =============================================================================
# 6. PARSE 40 AI SHORT DRAMA TOOLS + CROSS-LIBRARY DEDUP
# =============================================================================
def parse_short_drama(ai_tools, free_resources):
    path = SOURCE_DOCS / "通用AI短剧与AI漫剧制作大全及SEO_GEO_AEO知识库 V1.0.txt"
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"={40,}\n(SD-\d+)｜([^\n]+)\n={40,}\n", text)

    # Build cross-library lookup by normalized name
    ai_by_norm = {}
    for t in ai_tools:
        for alias in [t["name"], t["slug"], t["name"].split("（")[0].strip()]:
            ai_by_norm[alias.lower()] = t
    ai_by_norm["可灵ai kling"] = ai_by_norm.get("可灵ai")
    ai_by_norm["canva"] = ai_by_norm.get("canva ai")
    ai_by_norm["google flow / veo"] = ai_by_norm.get("google flow")

    fr_by_norm = {r["name"].lower(): r for r in free_resources}

    cat_slug_map = {
        "剧本策划与故事开发": "script",
        "角色设计与分镜图像": "image",
        "视频生成模型与创作平台": "video",
        "一站式创作与短剧工作室": "studio",
        "配音、音乐与音频制作": "audio",
        "剪辑、字幕与画质交付": "editing",
    }

    sd_tools = []
    questions = []
    keywords = []
    reused_count = 0

    for i in range(1, len(parts), 3):
        code = parts[i].strip()
        name = parts[i + 1].strip()
        body = parts[i + 2].split("04｜")[0].strip()

        def grab(prefix):
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", body, re.M)
            return m.group(1).strip() if m else ""

        raw_eid = grab("实体ID").split("（")[0].strip()
        cat_line = grab("分类")
        category = cat_line.split("；")[0].strip()
        product_type = cat_line.split("产品类型：")[-1].strip() if "产品类型：" in cat_line else "制作工具"
        official_url = grab("官方或候选入口")
        status_line = grab("资料状态")
        positioning = grab("核心定位")
        raw_kws = grab("关键词候选（12组）")
        task = grab("原创教程与测试任务")
        limitations = grab("使用条件与限制")
        compare_with = grab("比较对象")

        # Strict cross-library dedup: NEVER merge distinct products (e.g., 即梦AI短剧工作室 vs 即梦AI, Seedance vs 即梦, Flow/Veo vs Flow)
        norm_name = name.lower()
        existing_ai = None
        existing_fr = None
        if norm_name in {"chatgpt", "claude", "gemini", "deepseek", "kimi", "豆包", "midjourney", "chatgpt image", "adobe firefly", "canva", "flux", "可灵ai kling", "runway", "elevenlabs", "suno", "udio"}:
            existing_ai = ai_by_norm.get(norm_name)
        if norm_name == "audacity":
            existing_fr = fr_by_norm.get("audacity")

        if existing_ai:
            primary_entity_id = existing_ai["entityId"]
            canonical_url = existing_ai["canonicalUrl"]
            reused_from = "ai_tools"
            reused_count += 1
        elif existing_fr:
            primary_entity_id = existing_fr["resourceId"]
            canonical_url = existing_fr["canonicalUrl"]
            reused_from = "free_resources"
            reused_count += 1
        else:
            primary_entity_id = raw_eid
            canonical_url = f"/ai/short-drama/#{raw_eid}"
            reused_from = None

        cat_slug = cat_slug_map.get(category, "video")

        # Extract 3 AEO Q&As
        faqs = []
        for qidx in (1, 2, 3):
            mq = re.search(rf"(?:AEO问答|Q){qidx}[：:]\s*(.+)\n(?:答|A{qidx}|A)[：:]\s*(.+)", body)
            if mq:
                q_obj = {
                    "questionId": f"q-{raw_eid}-{qidx}",
                    "entityIds": [primary_entity_id],
                    "category": "AI短剧制作",
                    "question": mq.group(1).strip(),
                    "answer": mq.group(2).strip(),
                    "canonicalUrl": "/ai/short-drama/",
                    "sectionAnchor": f"#{raw_eid}",
                    "sourceId": "src-short-drama-v10",
                    "updatedAt": BUILD_DATE,
                }
                faqs.append(q_obj)
                questions.append(q_obj)

        kws = [k.strip() for k in re.split(r"[；;、]", raw_kws) if k.strip()]
        for kw in kws:
            keywords.append({
                "keyword": kw,
                "intent": "AI短剧与漫剧制作",
                "anchor": f"#{raw_eid}",
                "entityId": primary_entity_id,
                "canonicalUrl": "/ai/short-drama/",
            })

        sd_tools.append({
            "code": code,
            "toolId": raw_eid,
            "primaryEntityId": primary_entity_id,
            "reusedFrom": reused_from,
            "name": name,
            "category": category,
            "categorySlug": cat_slug,
            "productType": product_type,
            "officialUrl": official_url,
            "statusLine": status_line,
            "testStatus": "未执行生成实测",
            "positioning": positioning,
            "researchTask": task,
            "limitations": limitations,
            "compareWith": compare_with,
            "canonicalUrl": canonical_url,
            "shortDramaAnchor": f"/ai/short-drama/#{raw_eid}",
            "keywords": kws,
            "faqs": faqs,
            "sourceId": "src-short-drama-v10",
            "checkedAt": "2026-12-11",
        })

    assert len(sd_tools) == 40, f"Expected 40 short drama tools, found {len(sd_tools)}"

    # Also cross-link free resources that overlap with AI tools (ChatGPT Free, Claude Free, Gemini, Perplexity, Ollama, LM Studio)
    fr_overlap_map = {
        "chatgpt-free": "ai-chatgpt",
        "claude-free": "ai-claude",
        "gemini": "ai-gemini",
        "perplexity": "ai-perplexity",
        "ollama": "ai-ollama",
        "lm-studio": "ai-lm-studio",
    }
    for r in free_resources:
        if r["slug"] in fr_overlap_map:
            r["relatedAiEntityId"] = fr_overlap_map[r["slug"]]

    return sd_tools, questions, keywords, reused_count


# =============================================================================
# 7. DOMAIN KNOWLEDGE ENTITIES: CORES, PROTOCOLS, FORMATS, DEVICES, SCENARIOS, REGIONS, RISK EVENTS, CONFLICTS
# =============================================================================
def build_reference_entities():
    devices = [
        {"id": "dev-windows", "name": "Windows 电脑", "slug": "windows", "url": "/devices/windows/", "primaryClients": ["clash-verge-rev", "v2rayn", "flclash", "clash-nyanpasu", "hiddify", "karing", "clash-mi", "clash-party"], "summary": "桌面主力与办公场景，核心关注系统代理与 TUN 虚拟网卡权限、x64/ARM64 架构及多应用分流。"},
        {"id": "dev-macos", "name": "macOS 电脑", "slug": "macos", "url": "/devices/macos/", "primaryClients": ["clash-verge-rev", "flclash", "clash-nyanpasu", "surge-mac", "sing-box-macos", "hiddify", "karing"], "summary": "区分 Apple Silicon (arm64) 与 Intel (x86_64)，关注系统网络扩展权限、开发终端代理变量与多端配置同步。"},
        {"id": "dev-android", "name": "Android 手机与平板", "slug": "android", "url": "/devices/android/", "primaryClients": ["flclash", "v2rayng", "clash-meta-for-android", "nekobox-android", "sing-box-android", "hiddify", "karing", "clash-mi"], "summary": "核心关注 arm64-v8a/armeabi-v7a ABI 匹配、Android VPNService 后台保活、按应用分流与移动网络切换。"},
        {"id": "dev-ios", "name": "iPhone 与 iPad", "slug": "ios", "url": "/devices/ios/", "primaryClients": ["shadowrocket", "stash", "quantumult-x", "surge-ios", "sing-box-ios", "streisand", "hiddify", "karing"], "summary": "仅支持官方 App Store 合法获取，需区分商店地区上架、买断与订阅制费用及 iOS NetworkExtension 内存上限。"},
        {"id": "dev-linux", "name": "Linux 桌面与终端", "slug": "linux", "url": "/devices/linux/", "primaryClients": ["clash-verge-rev", "v2rayn", "flclash", "v2raya", "sing-box-desktop", "hiddify"], "summary": "区分桌面 GUI（DEB/RPM/AppImage）与无头服务器代理，注意 systemd 服务权限、iptables/nftables 与环境变量。"},
        {"id": "dev-router", "name": "路由器与家庭网络", "slug": "router", "url": "/devices/router/", "primaryClients": ["openclash", "passwall2", "nikki", "homeproxy"], "summary": "面向 OpenWrt/ImmortalWrt 软路由的全局与家庭多终端覆盖，需核对固件版本、firewall4、CPU 性能与可用闪存。"},
    ]
    cores = [
        {"id": "core-mihomo", "name": "Mihomo (Clash.Meta)", "type": "网络内核", "formats": ["Clash YAML"], "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC", "AnyTLS"], "summary": "当前桌面与路由 Clash 生态主流开源内核，支持规则分流、Fake-IP/Redir-Host DNS 与现代传输协议。"},
        {"id": "core-singbox", "name": "sing-box", "type": "网络内核", "formats": ["sing-box JSON"], "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC"], "summary": "跨平台通用代理平台内核，采用结构化 JSON 配置，被 Hiddify、Karing、SFA/SFI 及 HomeProxy 广泛采用。"},
        {"id": "core-xray", "name": "Xray-core", "type": "网络内核", "formats": ["节点 URI", "Xray JSON"], "protocols": ["VLESS", "VMess", "Shadowsocks", "Trojan"], "summary": "v2rayN 与 v2rayNG 的常用核心之一，支持 VLESS/REALITY 等传输特性，需与机场节点协议参数逐项核对。"},
    ]
    protocols = [
        {"id": "proto-vless", "name": "VLESS", "transport": "TCP / WS / gRPC / XTLS", "summary": "轻量化无内置加密层协议，通常依赖 TLS/REALITY 提供传输安全，在多家专线与综合机场中普及率较高。"},
        {"id": "proto-ss", "name": "Shadowsocks", "transport": "TCP / UDP (AEAD / 2022)", "summary": "经典轻量代理协议，开销低、客户端覆盖极广；在 2026-08-11 批次 16 家测速截图中 14 家采用该协议测试。"},
        {"id": "proto-trojan", "name": "Trojan", "transport": "TLS over TCP", "summary": "直接复用标准 TLS 握手特征，配置相对简洁，常见于稳定型与多客户端兼容机场。"},
        {"id": "proto-hy2", "name": "Hysteria 2", "transport": "QUIC / UDP", "summary": "基于 UDP/QUIC 与拥塞控制机制的协议，在高丢包链路环境下表现受关注，但受运营商 UDP QoS 与客户端内核支持制约。"},
        {"id": "proto-anytls", "name": "AnyTLS", "transport": "TLS", "summary": "面向减少 TLS 特征指纹的新型传输协议，需客户端与内核版本明确支持（光速云 70 节点流媒体测试图中已出现 10 个电信 AnyTLS 节点）。"},
    ]
    formats = [
        {"id": "fmt-clash-yaml", "name": "Clash YAML 订阅", "summary": "包含 proxies、proxy-groups 与 rules 的结构化 YAML 配置，适用于 Mihomo/Clash 系客户端；节点字段版本需匹配内核。"},
        {"id": "fmt-singbox-json", "name": "sing-box JSON 订阅", "summary": "面向 sing-box 内核的 JSON 配置结构，规则与入出站定义清晰，但不可直接原样导入老旧 Clash 配置解析器。"},
        {"id": "fmt-uri", "name": "通用节点 URI / Base64", "summary": "由 ss://、vless://、trojan:// 等单节点链接经 Base64 编码组成，适合 v2rayN、v2rayNG、Shadowrocket 等导入。"},
    ]
    routes = [
        {"id": "route-iepl", "name": "IEPL 国际以太网专线", "summary": "运营商级二层点对点以太网专线概念，理论上绕过公网拥塞节点；具体是否真实全段专线及入口带宽以服务商实际交付为准。"},
        {"id": "route-iplc", "name": "IPLC 国际专线电路", "summary": "传统国际点对点私有电路概念，常用于低延迟跨境传输；名称本身不构成稳定性保证，仍受入口限流与上游负载影响。"},
        {"id": "route-bgp", "name": "BGP 多线智能中转", "summary": "通过多运营商 BGP 接入入口进行路由调度，改善电信、联通、移动跨网互联体验，成本通常低于全专线。"},
        {"id": "route-direct", "name": "公网直连线路", "summary": "用户本地网络经公网直连海外落地机房，架构简单且价格偏低，但晚高峰国际出口拥塞风险显著高于专线或中转。"},
    ]
    regions = [
        {"id": "reg-hk", "name": "香港节点", "code": "HK", "summary": "物理距离华南最近，延迟通常最低；但部分海外 AI 平台（如 OpenAI/Gemini）对香港 IP 存在地区政策限制。"},
        {"id": "reg-tw", "name": "台湾节点", "code": "TW", "summary": "延迟较低，常用于中文流媒体及部分 AI 服务，具体解锁状态随 IP 类型（商宽/原生/广播）变化。"},
        {"id": "reg-jp", "name": "日本节点", "code": "JP", "summary": "华东与华北接入延迟表现均衡，是 AI 办公、编程开发与日区流媒体的高频节点地区。"},
        {"id": "reg-sg", "name": "新加坡节点", "code": "SG", "summary": "东南亚核心枢纽，在光速云 2026-08-19 实测快照中对 OpenAI、Gemini 与流媒体兼容性较受关注，仍受单节点状态影响。"},
        {"id": "reg-us", "name": "美国节点", "code": "US", "summary": "跨太平洋物理延迟较高（常见 140–250ms+），但对美区 AI 服务与北美流媒体内容覆盖广泛。"},
        {"id": "reg-eu", "name": "欧洲与其他地区节点", "code": "EU", "summary": "包括英国、德国、法国、土耳其、马来西亚、泰国、巴西等，主要服务于特定区域账号、跨境电商或小众媒体需求。"},
    ]
    scenarios = [
        {"id": "sc-multi-device", "name": "手机+电脑+平板多设备共用", "url": "/devices/multi-device/", "summary": "优先核查同时在线设备规则、跨平台 Clash/通用订阅兼容性与总流量汇总，而非仅看单端标称速度。"},
        {"id": "sc-budget", "name": "低预算/学生轻量使用", "url": "/plans/budget/", "summary": "关注年付实际一次支出与月度流量重置规则，区分“年付折合月价”与“真正月付”，并评估长期预付风险。"},
        {"id": "sc-ai-office", "name": "AI 办公与远程开发", "url": "/guides/ai-office-network/", "summary": "同时核查日本/新加坡/美国等节点可用性、IP 风险度与官方账户/地区政策，不把节点连通等同于平台资格。"},
        {"id": "sc-backup", "name": "一次性不限时备用套餐", "url": "/plans/one-time/", "summary": "适合低频备用或主力线路异常时的应急切换，需明确总量非月重置、流量倍率及服务商持续运营风险。"},
    ]
    risk_events = [
        {
            "riskId": "risk-annual-prepay",
            "title": "长期年付/多年付预付款风险",
            "category": "消费与资金风险",
            "severity": "高关注",
            "summary": "网络订阅服务普遍缺乏法定第三方资金托管，选择年付或多年付虽然折合月价更低，但若服务商停运、换主或线路降级，用户可能无法按比例退款。",
            "mitigation": "新品牌优先月付小额试错，确认多设备兼容与晚高峰可用性后再评估长周期套餐。",
            "updatedAt": BUILD_DATE,
        },
        {
            "riskId": "risk-historical-archives",
            "title": "历史档案品牌运营与报价未核验提示",
            "category": "资料时效风险",
            "severity": "中关注",
            "summary": "资料库中宇宙云、灵动云、浪网、边缘节点 4 家属于历史档案记录，其当前价格、套餐及运营状态均未执行实时外网核验，已排除在现行价格榜之外。",
            "mitigation": "仅作历史研究参考，购买前须通过官方渠道核对在售状态与当前条款。",
            "updatedAt": BUILD_DATE,
        },
        {
            "riskId": "risk-fake-speedtest",
            "title": "单次高带宽测速图与标称速率误导风险",
            "category": "证据真实性风险",
            "severity": "中关注",
            "summary": "诸如 2.5Gbps 单节点标称带宽或 5Gbps/9Gbps 机房后端测速截图，反映的是高并发实验条件或接口上限，不能等同于普通家庭宽带晚高峰单线程体感。",
            "mitigation": "核对测试时间、后端带宽、线程数、协议以及是否存在 0B/异常高延迟节点。",
            "updatedAt": BUILD_DATE,
        },
        {
            "riskId": "risk-client-lockin",
            "title": "专属客户端限制与第三方订阅不兼容风险",
            "category": "多设备兼容风险",
            "severity": "中关注",
            "summary": "部分品牌（如快狸月付档仅限专属客户端、一次性档才开放第三方订阅，或无忧链接资料存在冲突）并非全套餐支持 Clash 通用订阅，路由器与 Linux 用户容易踩坑。",
            "mitigation": "下单前确认目标套餐是否明确提供标准 Clash YAML / 通用订阅链接。",
            "updatedAt": BUILD_DATE,
        },
    ]
    return {
        "devices": devices,
        "cores": cores,
        "protocols": protocols,
        "formats": formats,
        "routes": routes,
        "regions": regions,
        "scenarios": scenarios,
        "riskEvents": risk_events,
    }


def build_conflicts():
    return [
        {
            "conflictId": "cf-guangsuyun-plan-tiers",
            "brandId": "guangsuyun",
            "brandName": "光速云",
            "field": "在售套餐档位（4档 vs 7档）",
            "sourceA": "主推光速云品牌信息.txt（明确列出极速版 ¥25/月、定制版 ¥680/月、轻量版 ¥99/年、致敬斯诺克147 ¥147一次性共 4 档）",
            "sourceB": "推广机场品牌清单 V2.2（除上述 4 档外，另保留流光版 ¥34/月、量子版 ¥68/月、无界版 ¥138/月共 7 档记录）",
            "resolution": "首页与主推固定套餐卡片严格以专项资料确认的 4 档展示（月付→年付→一次性）；V2.2 额外 3 档保留于数据底座并标记为冲突待核实状态，在获得新证据前不擅自认定已下架，亦不作为已确认在售产品推广。",
            "status": "open_verification_required",
        },
        {
            "conflictId": "cf-kuaili-url-and-sub",
            "brandId": "kuaili",
            "brandName": "快狸",
            "field": "注册链接重复 HTTPS 与第三方订阅限制",
            "sourceA": "V2.2 附录 A 核定入口 `https://work.kuailicloud.cc/#/?code=AiqyM8oG`",
            "sourceB": "原始文本曾出现重复 `https://https://` 原文；且第三方订阅仅限一次性套餐、年付 30GB 重置周期未明确。",
            "resolution": "展示与跳转使用修正后单 HTTPS 入口，并在档案明确注明第三方订阅限制与重置周期未知。",
            "status": "resolved_with_note",
        },
        {
            "conflictId": "cf-breezenet-pricing",
            "brandId": "breezenet",
            "brandName": "微风网络",
            "field": "详细价表与旧摘要差异",
            "sourceA": "详细价格表：清风年付 ¥137/年（100GB/月）、月付 ¥27/月（200GB）",
            "sourceB": "旧摘要记录存在不同入口价口径",
            "resolution": "以 V2.2 详细价格表优先，旧摘要仅作历史留档；并补充收录 2026-07-19 原始测速截图。",
            "status": "resolved_with_note",
        },
        {
            "conflictId": "cf-worryfree-client",
            "brandId": "worryfree",
            "brandName": "无忧链接",
            "field": "第三方订阅兼容性冲突",
            "sourceA": "旧汇总提及第三方订阅",
            "sourceB": "正文强调专属客户端为主",
            "resolution": "不自动确认 Clash 通用订阅兼容，标记为“冲突待核实”；补充收录 2026-07-18 测速与流媒体截图。",
            "status": "open_verification_required",
        },
        {
            "conflictId": "cf-kexinyun-date",
            "brandId": "kexinyun",
            "brandName": "可信云",
            "field": "测速截图完整日历日期",
            "sourceA": "speedtest-manifest.json 压缩包批次 2026-08-11",
            "sourceB": "截图底部清晰显示时刻 15:32:35 CST，但完整年月日未清晰呈现",
            "resolution": "暂按批次记为 2026-08-11 并标注 dateConfidence=date-inferred-from-batch-time-visible-in-image，发布前复核原记录。",
            "status": "open_verification_required",
        },
        {
            "conflictId": "cf-speedtest-pack-count",
            "brandId": None,
            "brandName": "实测资料包（16 vs 18 品牌）",
            "field": "manifest 清单与目录实际图片数差异",
            "sourceA": "speedtest-manifest.json 登记 16 家 2026-08-11 PNG 截图",
            "sourceB": "目录内另含 微风-节点测速实测.png（2026-07-19）及 无忧链接.jpg / 无忧链接2.jpg（2026-07-18）共 3 张补充截图",
            "resolution": "全部 19 张原始图片保留只读并分类归档：16 家记入 2026-08-11 批次，2 家（3张）记入 2026-07 补充批次。",
            "status": "resolved_with_note",
        },
        {
            "conflictId": "cf-firefly-billing",
            "brandId": "firefly",
            "brandName": "Firefly",
            "field": "96 元年付 vs 原括号按月购买描述",
            "sourceA": "详细价表为 ¥96/年",
            "sourceB": "原文括号曾写“按月购买”",
            "resolution": "采用实际年付口径展示，不作为月付价格误导用户。",
            "status": "resolved_with_note",
        },
        {
            "conflictId": "cf-roxi-missing-vs-present",
            "brandId": "roxi",
            "brandName": "Roxi",
            "field": "注册地址与 2026 运营记载前后矛盾",
            "sourceA": "原文件开头提供注册地址、2026 运营记载及邀请码 leon",
            "sourceB": "末尾缺失列表仍记未获取",
            "resolution": "保留两处记录，引用已提供注册入口与邀请码但标注现行归属、折扣与年付原价待核验。",
            "status": "open_verification_required",
        },
        {
            "conflictId": "cf-low-price-yearly-no-extrapolate",
            "brandId": None,
            "brandName": "低价年付品牌（大佬云/闪电鼠/云界线/榴莲云/环球梯/神行加速/梯子云）",
            "field": "近似折算月价不可反推实际年付总额",
            "sourceA": "部分原资料仅提供近似折算月价",
            "sourceB": "消费口径禁止无真实总价时反推实付金额",
            "resolution": "保留原资料表述，按仅年付折算参考口径处理，不反推实付总额且不参与实付月价直接排序。",
            "status": "resolved_with_note",
        },
        {
            "conflictId": "cf-historical-four-brands",
            "brandId": None,
            "brandName": "宇宙云 / 灵动云 / 浪网 / 边缘节点",
            "field": "历史档案运营与报价时效",
            "sourceA": "V2.2 原始历史价格表（含灵动云/浪网个别缺失流量行）",
            "sourceB": "未执行当前在售核验",
            "resolution": "标记 isHistorical=true，缺失流量置 null，全部排除在现行价格对比榜之外。",
            "status": "open_verification_required",
        },
    ]


def build_sources_registry():
    docs = [
        ("src-fusion-v20", "八份知识资料融合补充指令 V2.0.txt", "V2.0", "2026-12-11", "执行与融合规范"),
        ("src-matrix-v30", "通用全站内容矩阵生产系统 V3.0.txt", "V3.0", "2026-12-11", "内容矩阵与治理规范"),
        ("src-chart-v20", "机场品牌图表样式.txt", "V2.0", "2026-12-09", "数据可视化与证据规范"),
        ("src-clients-v20", "通用机场代理客户端大全与SEO_GEO_AEO知识库_V2.0.txt", "V2.0", "2026-12-09", "28份客户端知识库"),
        ("src-free-resources-v10", "通用免费资源分享大全与SEO_GEO_AEO知识库_V1.0.txt", "V1.0", "2026-12-09", "48份免费资源知识库"),
        ("src-ai-tools-v10", "通用AI工具大全与SEO_GEO_AEO知识库_V1.0.txt", "V1.0", "2026-12-09", "45份AI工具知识库"),
        ("src-short-drama-v10", "通用AI短剧与AI漫剧制作大全及SEO_GEO_AEO知识库 V1.0.txt", "V1.0", "2026-12-11", "40份AI短剧工具知识库"),
        ("src-brands-v22", "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt", "V2.2", "2026-12-09", "34家机场品牌数据库"),
        ("src-guangsuyun-special", "主推光速云品牌信息.txt", "专项版", "2026-12-11", "光速云主推品牌专项资料"),
    ]
    out = []
    for sid, fname, ver, date, scope in docs:
        p = SOURCE_DOCS / fname
        out.append({
            "sourceId": sid,
            "fileName": fname,
            "relativePath": f"source/docs/{fname}",
            "version": ver,
            "docDate": date,
            "scope": scope,
            "bytes": p.stat().st_size,
            "lines": len(p.read_text(encoding="utf-8").splitlines()),
            "sha256": sha256_file(p),
            "readStatus": "fully_ingested",
        })
    out.append({
        "sourceId": "src-speedtest-pack-20260811",
        "fileName": "speedtest-pack (16 manifest PNG + 3 extra screenshots)",
        "relativePath": "source/speedtest-pack/",
        "version": "2026-08-12-v2",
        "docDate": "2026-08-11",
        "scope": "18家品牌原始节点测速与流媒体截图证据包",
        "bytes": sum(f.stat().st_size for f in SOURCE_SPEEDTEST.iterdir() if f.is_file()),
        "lines": None,
        "sha256": sha256_file(SOURCE_SPEEDTEST / "speedtest-manifest.json"),
        "readStatus": "fully_ingested",
    })
    out.append({
        "sourceId": "src-guangsuyun-evidence-pack",
        "fileName": "guangsuyun-evidence (5 MiaoKo screenshots)",
        "relativePath": "source/guangsuyun-evidence/",
        "version": "2026-08-19",
        "docDate": "2026-08-19",
        "scope": "光速云三网测速与流媒体/AI解锁原始截图（5张）",
        "bytes": sum(f.stat().st_size for f in SOURCE_GSY_IMG.iterdir() if f.is_file()),
        "lines": None,
        "sha256": sha256_file(SOURCE_GSY_IMG / "photo_2026-08-19_12-13-01.jpg"),
        "readStatus": "fully_ingested",
    })
    return out


def build_knowledge_graph(brands, plans, clients, ref, evidence, ai_tools, free_resources, sd_tools):
    nodes = []
    edges = []

    for d in ref["devices"]:
        nodes.append({"id": d["id"], "type": "device", "typeLabel": "设备平台", "name": d["name"], "url": d["url"], "summary": d["summary"]})
    for c in ref["cores"]:
        nodes.append({"id": c["id"], "type": "core", "typeLabel": "网络内核", "name": c["name"], "url": "/clients/#cores", "summary": c["summary"]})
    for p in ref["protocols"]:
        nodes.append({"id": p["id"], "type": "protocol", "typeLabel": "网络协议", "name": p["name"], "url": "/network/protocols/", "summary": p["summary"]})
    for f in ref["formats"]:
        nodes.append({"id": f["id"], "type": "format", "typeLabel": "订阅格式", "name": f["name"], "url": "/subscriptions/formats/", "summary": f["summary"]})
    for r in ref["routes"]:
        nodes.append({"id": r["id"], "type": "route", "typeLabel": "线路架构", "name": r["name"], "url": "/network/routes/", "summary": r["summary"]})
    for reg in ref["regions"]:
        nodes.append({"id": reg["id"], "type": "region", "typeLabel": "节点地区", "name": reg["name"], "url": "/network/regions/", "summary": reg["summary"]})

    for cl in clients:
        nodes.append({"id": f"client-{cl['clientId']}", "type": "client", "typeLabel": "代理客户端", "name": cl["name"], "url": cl["canonicalUrl"], "summary": cl["researchFocus"]})
        for pcode in cl["platforms"]:
            dev_id = "dev-router" if pcode == "openwrt" else f"dev-{pcode}"
            edges.append({"from": dev_id, "to": f"client-{cl['clientId']}", "relation": "运行客户端", "evidence": "官方仓库/商店平台记载"})
        for cname in cl["cores"]:
            if "Mihomo" in cname or "Clash" in cname:
                edges.append({"from": f"client-{cl['clientId']}", "to": "core-mihomo", "relation": "使用内核", "evidence": "客户端技术文档"})
                edges.append({"from": f"client-{cl['clientId']}", "to": "fmt-clash-yaml", "relation": "读取订阅格式", "evidence": "Clash YAML 生态"})
            if "sing-box" in cname:
                edges.append({"from": f"client-{cl['clientId']}", "to": "core-singbox", "relation": "使用内核", "evidence": "客户端技术文档"})
                edges.append({"from": f"client-{cl['clientId']}", "to": "fmt-singbox-json", "relation": "读取订阅格式", "evidence": "sing-box 配置规范"})
            if "Xray" in cname or "V2Ray" in cname:
                edges.append({"from": f"client-{cl['clientId']}", "to": "core-xray", "relation": "使用内核", "evidence": "客户端技术文档"})
                edges.append({"from": f"client-{cl['clientId']}", "to": "fmt-uri", "relation": "读取订阅格式", "evidence": "通用节点 URI"})

    # Core -> Protocol edges
    proto_map = {"VLESS": "proto-vless", "Shadowsocks": "proto-ss", "Trojan": "proto-trojan", "Hysteria 2": "proto-hy2", "AnyTLS": "proto-anytls"}
    for core in ref["cores"]:
        for pname in core["protocols"]:
            if pname in proto_map:
                edges.append({"from": core["id"], "to": proto_map[pname], "relation": "支持协议", "evidence": "内核公开规范"})

    # Brands -> Routes, Protocols, Regions, Formats, Evidence
    route_map = {"IEPL": "route-iepl", "IPLC": "route-iplc", "BGP": "route-bgp", "直连": "route-direct"}
    reg_map = {"香港": "reg-hk", "台湾": "reg-tw", "日本": "reg-jp", "新加坡": "reg-sg", "美国": "reg-us"}
    for b in brands:
        bid = f"brand-{b['brandId']}"
        nodes.append({"id": bid, "type": "brand", "typeLabel": "机场品牌", "name": b["name"], "url": b["canonicalUrl"], "summary": b["infoGain"] or b["summary"][:80]})
        for rt in b["routes"]:
            if rt in route_map:
                edges.append({"from": bid, "to": route_map[rt], "relation": "资料记载线路", "evidence": "品牌原始资料"})
        for pr in b["protocols"]:
            if pr in proto_map:
                edges.append({"from": bid, "to": proto_map[pr], "relation": "资料记载协议", "evidence": "品牌原始资料"})
        for rg in b["regions"]:
            if rg in reg_map:
                edges.append({"from": bid, "to": reg_map[rg], "relation": "资料记载地区", "evidence": "品牌原始资料"})
        if b["supportsClash"] and not b["thirdPartyRestricted"]:
            edges.append({"from": bid, "to": "fmt-clash-yaml", "relation": "资料声明支持", "evidence": "品牌客户端说明（以实际套餐为准）"})
        if b["hasMeasuredScreenshot"]:
            edges.append({"from": bid, "to": f"ev-group-{b['brandId']}", "relation": "关联实测证据", "evidence": f"{len(b['evidenceIds'])} 张原始截图"})
            nodes.append({"id": f"ev-group-{b['brandId']}", "type": "evidence", "typeLabel": "实测证据", "name": f"{b['name']}原始截图({len(b['evidenceIds'])}张)", "url": f"/brands/{b['brandId']}/#evidence", "summary": "真实原始截图档案，非长期稳定性保证"})

    # Deduplicate edges
    seen = set()
    uniq_edges = []
    for e in edges:
        k = (e["from"], e["to"], e["relation"])
        if k not in seen:
            seen.add(k)
            uniq_edges.append(e)

    return {"nodes": nodes, "edges": uniq_edges}


def main():
    brands, plans, affiliate_links, brand_qs, brand_kws, hist_perf, raw_yen_count = parse_brands()
    evidence = ingest_evidence(brands)
    clients, client_qs, client_kws = parse_clients()
    ai_tools, ai_qs, ai_kws = parse_ai_tools()
    free_res, fr_qs, fr_kws = parse_free_resources()
    sd_tools, sd_qs, sd_kws, sd_reused = parse_short_drama(ai_tools, free_res)
    ref = build_reference_entities()
    conflicts = build_conflicts()
    sources = build_sources_registry()
    graph = build_knowledge_graph(brands, plans, clients, ref, evidence, ai_tools, free_res, sd_tools)

    # Core pillar AEO questions (Section 17)
    core_aeo_questions = [
        {
            "questionId": "q-core-1",
            "entityIds": ["fmt-clash-yaml", "client-clash-verge-rev"],
            "category": "Clash订阅基础",
            "question": "Clash 是否自带机场订阅？",
            "answer": "不自带。Clash Verge Rev、FlClash、Mihomo 等客户端软件仅负责本地网络规则调度与连接管理，本身不包含任何节点或订阅服务；用户必须另行准备兼容的订阅配置文件才能连接网络。",
            "canonicalUrl": "/subscriptions/",
            "sectionAnchor": "#faq",
            "sourceId": "src-clients-v20",
            "updatedAt": BUILD_DATE,
        },
        {
            "questionId": "q-core-2",
            "entityIds": ["dev-windows", "dev-ios", "dev-android"],
            "category": "多设备使用",
            "question": "手机电脑能否共用一个机场套餐？",
            "answer": "取决于具体品牌与套餐的同时在线设备政策和订阅格式支持。若套餐不限制设备数或允许足够同时在线终端，并提供 Clash/通用订阅链接，即可在 Windows、macOS、Android、iOS 等多设备同步使用，但全部设备共享同一账户流量池。",
            "canonicalUrl": "/devices/multi-device/",
            "sectionAnchor": "#faq",
            "sourceId": "src-brands-v22",
            "updatedAt": BUILD_DATE,
        },
        {
            "questionId": "q-core-3",
            "entityIds": ["dev-windows", "dev-ios"],
            "category": "流量估算",
            "question": "多设备共享流量如何计算？",
            "answer": "多设备共享流量等于各终端每月实际下行与上行流量之和再乘以所用节点的流量倍率。例如电脑日均 2 小时高清视频与 AI 办公，叠加手机社媒和后台同步，往往比单设备预估高出 40%–80%，建议通过本站多设备流量估算器按设备拆分计算。",
            "canonicalUrl": "/tools/",
            "sectionAnchor": "#traffic-estimator",
            "sourceId": "src-matrix-v30",
            "updatedAt": BUILD_DATE,
        },
        {
            "questionId": "q-core-4",
            "entityIds": ["core-mihomo", "proto-vless"],
            "category": "技术架构",
            "question": "客户端与网络协议有什么区别？",
            "answer": "客户端是运行在操作系统的图形或命令行软件（如 Clash Verge Rev、v2rayN、Shadowrocket），负责配置管理与界面交互；网络协议（如 VLESS、Shadowsocks、Trojan、Hysteria 2）则是客户端内置内核与远程服务器之间的数据传输规范。客户端支持某协议并不自动代表兼容所有机场套餐。",
            "canonicalUrl": "/clients/",
            "sectionAnchor": "#faq",
            "sourceId": "src-clients-v20",
            "updatedAt": BUILD_DATE,
        },
        {
            "questionId": "q-core-5",
            "entityIds": ["route-iepl", "route-iplc"],
            "category": "网络线路",
            "question": "IEPL 与 IPLC 是什么意思？",
            "answer": "IEPL（国际以太网专线）与 IPLC（国际私有租用电路）均指跨境点对点专线传输架构，理论上绕开公网国际出口拥塞段以降低抖动和丢包。但“标注 IEPL/IPLC”属于品牌宣传资料，实际体验仍受入口带宽配比、晚高峰并发与落地机房质量影响。",
            "canonicalUrl": "/network/routes/",
            "sectionAnchor": "#faq",
            "sourceId": "src-chart-v20",
            "updatedAt": BUILD_DATE,
        },
        {
            "questionId": "q-core-6",
            "entityIds": ["brand-guangsuyun"],
            "category": "性能口径",
            "question": "机场宣传的 2.5Gbps 是否等于用户实际速度？",
            "answer": "不等于。例如光速云极速版等套餐资料标注“单节点最高 2.5Gbps”，属于服务端单节点端口标称规格上限，并非对单个家庭宽带用户或晚高峰时段的保底速率。实际速度同时受本地宽带上限、Wi-Fi 损耗、客户端单线程性能和目标服务器限速制约。",
            "canonicalUrl": "/brands/guangsuyun/",
            "sectionAnchor": "#faq",
            "sourceId": "src-guangsuyun-special",
            "updatedAt": BUILD_DATE,
        },
        {
            "questionId": "q-core-7",
            "entityIds": ["reg-hk", "reg-jp", "reg-us"],
            "category": "节点地区",
            "question": "不同地区节点的网络体验为什么不同？",
            "answer": "不同地区节点在物理传输距离、海底光缆路由、出口 IP 归属类型（机房 IP 或商宽/原生 IP）以及目标平台的地域合规政策上存在显著差异。香港节点通常延迟最低但对部分 AI 平台受限，新加坡与日本兼顾延迟与兼容，美国延迟较高但美区应用覆盖更广。",
            "canonicalUrl": "/network/regions/",
            "sectionAnchor": "#faq",
            "sourceId": "src-chart-v20",
            "updatedAt": BUILD_DATE,
        },
        {
            "questionId": "q-core-8",
            "entityIds": ["fmt-clash-yaml", "fmt-singbox-json"],
            "category": "兼容核查",
            "question": "如何判断品牌提供的订阅格式是否兼容？",
            "answer": "需同时核对三项条件：一是所购具体套餐是否开放第三方通用订阅（而非仅限专属客户端）；二是订阅输出为 Clash YAML、sing-box JSON 还是节点 URI；三是本地客户端内核版本是否支持该节点协议（例如 AnyTLS 或 Hysteria 2 需新版 Mihomo/sing-box）。",
            "canonicalUrl": "/subscriptions/formats/",
            "sectionAnchor": "#faq",
            "sourceId": "src-clients-v20",
            "updatedAt": BUILD_DATE,
        },
        {
            "questionId": "q-core-9",
            "entityIds": ["brand-guangsuyun"],
            "category": "套餐计费",
            "question": "99 元年付套餐如何计算月均费用？",
            "answer": "以光速云轻量版 99 元/年（69GB/月）为例，按 12 个月折算约为 8.25 元/月，全年名义流量 828GB 折合名义每 GB 约 0.120 元。但必须明确：用户下单时需一次性支付 99 元，不能按 8.25 元逐月扣费，且每月未用完流量默认不跨月结转。",
            "canonicalUrl": "/plans/",
            "sectionAnchor": "#faq",
            "sourceId": "src-guangsuyun-special",
            "updatedAt": BUILD_DATE,
        },
        {
            "questionId": "q-core-10",
            "entityIds": ["brand-guangsuyun"],
            "category": "套餐计费",
            "question": "不限时流量是否等于不限流量？",
            "answer": "不等于。例如光速云致敬斯诺克 147 永久套餐为 147 元一次性买断 247GB 总流量，流量用尽即止，并非每月重置 247GB 或无限流量；此外“不限时/不过期”属于套餐使用规则，不构成对服务商永久运营的承诺。",
            "canonicalUrl": "/plans/one-time/",
            "sectionAnchor": "#faq",
            "sourceId": "src-guangsuyun-special",
            "updatedAt": BUILD_DATE,
        },
    ]

    all_questions = core_aeo_questions + brand_qs + client_qs + ai_qs + fr_qs + sd_qs

    # Build compatibility matrix records (explicitly distinguishing verified/vendor_reported/conditional/conflict/unknown)
    compatibility = []
    for b in brands:
        status = "vendor_reported_clash"
        status_label = "品牌资料支持通用订阅"
        if b["brandId"] == "kuaili":
            status = "conditional_onetime_only"
            status_label = "仅一次性套餐开放第三方订阅"
        elif b["brandId"] == "worryfree":
            status = "conflict_unverified"
            status_label = "资料冲突（待核实）"
        elif b["brandId"] == "liulianyun":
            status = "unknown_protocol"
            status_label = "协议未知（兼容待核实）"
        elif b["thirdPartyRestricted"] and b["hasCustomClient"]:
            status = "custom_client_primary"
            status_label = "以专属客户端为主（通用订阅需核对）"
        elif not b["supportsClash"] and b["hasCustomClient"]:
            status = "custom_client_only_reported"
            status_label = "资料仅列专属客户端"
        compatibility.append({
            "brandId": b["brandId"],
            "brandName": b["name"],
            "supportsClash": b["supportsClash"],
            "hasCustomClient": b["hasCustomClient"],
            "thirdPartyRestricted": b["thirdPartyRestricted"],
            "status": status,
            "statusLabel": status_label,
            "protocols": b["protocols"],
            "clientNote": b["clientSummary"],
            "verifiedScope": "品牌原始资料记载；实际兼容性须按所购具体套餐与客户端版本核验",
            "updatedAt": BUILD_DATE,
        })

    # Build price-history snapshots (single initial snapshot per active plan; never fabricate trends)
    price_history = []
    for p in plans:
        price_history.append({
            "planId": p["planId"],
            "brandId": p["brandId"],
            "planName": p["name"],
            "snapshots": [
                {
                    "observedDate": "2026-12-11" if p["sourceId"] == "src-guangsuyun-special" else "2026-12-09",
                    "price": p["price"],
                    "currency": p["currency"],
                    "billingCycle": p["billingCycle"],
                    "saleStatus": p["saleStatus"],
                    "sourceId": p["sourceId"],
                }
            ],
        })

    # Build content update log
    update_log = [
        {
            "date": BUILD_DATE,
            "type": "站点首版建成与全量数据入库",
            "summary": "完成 9 份原始知识资料及 2 份原始截图证据包（24 张实测图）结构化入库，建立 34 家机场品牌档案、28 份客户端档案、45 份 AI 工具档案、48 份免费资源档案与 40 份 AI 短剧工具档案。",
            "affectedScope": "全站数据底座、实体关系云图与核心页面",
        },
        {
            "date": "2026-12-11",
            "type": "光速云主推专项资料与冲突登记",
            "summary": "依据光速云专项资料锁定 4 档主推固定展示套餐（极速版/定制版/轻量版/致敬斯诺克147），并将 V2.2 清单中的 34/68/138 元月付档登记为待核实冲突记录。",
            "affectedScope": "/brands/guangsuyun/ 及数据冲突报告",
        },
        {
            "date": "2026-08-19",
            "type": "光速云三网测速与流媒体解锁截图归档",
            "summary": "归档光速云长沙电信、广西移动、河北联通 62 节点测速解锁截图及珠海联通 70 节点 VLESS/AnyTLS 测速与流媒体截图（共 5 张）。",
            "affectedScope": "/brands/guangsuyun/#evidence",
        },
        {
            "date": "2026-08-11",
            "type": "16 品牌测速实测批次归档（含 7 月补充 2 品牌）",
            "summary": "归档 2026-08-11 批次 16 家机场原始测速截图，并补充登记微风网络（2026-07-19）与无忧链接（2026-07-18）3 张原始测试图。",
            "affectedScope": "/network/evidence/ 及对应 18 家品牌页面",
        },
    ]

    # Write all structured JSON files
    outputs = {
        "brands.json": brands,
        "plans.json": plans,
        "price-history.json": price_history,
        "clients.json": clients,
        "reference-entities.json": ref,
        "compatibility.json": compatibility,
        "evidence.json": evidence,
        "historical-text-performance.json": hist_perf,
        "risk-events.json": ref["riskEvents"],
        "sources.json": sources,
        "conflicts.json": conflicts,
        "affiliate-links.json": affiliate_links,
        "ai-tools.json": ai_tools,
        "free-resources.json": free_res,
        "short-drama-tools.json": sd_tools,
        "entity-relationship-map.json": graph,
        "geo-question-bank.json": all_questions,
        "keyword-master.json": {
            "generatedAt": BUILD_DATE,
            "note": "所有关键词均为基于资料与搜索意图整理的候选词，未伪造实际搜索量或竞争度。",
            "counts": {
                "brandKeywords": len(brand_kws),
                "clientKeywords": len(client_kws),
                "aiToolKeywords": len(ai_kws),
                "freeResourceKeywords": len(fr_kws),
                "shortDramaKeywords": len(sd_kws),
                "total": len(brand_kws) + len(client_kws) + len(ai_kws) + len(fr_kws) + len(sd_kws),
            },
            "brandKeywords": brand_kws,
            "clientKeywords": client_kws,
            "aiToolKeywords": ai_kws,
            "freeResourceKeywords": fr_kws,
            "shortDramaKeywords": sd_kws,
        },
        "content-update-log.json": update_log,
        "site-stats.json": {
            "generatedAt": BUILD_DATE,
            "brandCount": len(brands),
            "featuredBrandCount": len([b for b in brands if b["tier"] in {"primary", "featured"}]),
            "historicalBrandCount": len([b for b in brands if b["isHistorical"]]),
            "rawPriceTableRowsV22": raw_yen_count,
            "structuredPlanCount": len(plans),
            "guangsuyunConfirmedPlans": 4,
            "guangsuyunConflictPlans": 3,
            "clientCount": len(clients),
            "platformCount": 6,
            "evidenceScreenshotCount": len(evidence),
            "brandsWithScreenshotCount": len([b for b in brands if b["hasMeasuredScreenshot"]]),
            "aiToolCount": len(ai_tools),
            "freeResourceCount": len(free_res),
            "shortDramaToolCount": len(sd_tools),
            "shortDramaReusedEntities": sd_reused,
            "graphNodeCount": len(graph["nodes"]),
            "graphEdgeCount": len(graph["edges"]),
            "questionCount": len(all_questions),
            "conflictCount": len(conflicts),
            "affiliateLinkCount": len(affiliate_links),
        },
    }

    for fname, payload in outputs.items():
        (DATA_DIR / fname).write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    print("=== INGESTION COMPLETE ===")
    print(json.dumps(outputs["site-stats.json"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
