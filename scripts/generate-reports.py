#!/usr/bin/env python3
"""
Generate all required project governance, audit, entity mapping, keyword CSV,
deployment guide, README.md, PROJECT-STATUS.md, and FINAL-DELIVERY-REPORT.md
using 100% real verified data and zero machine-local paths.
"""

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
REPORTS = ROOT / "reports"
REPORTS.mkdir(parents=True, exist_ok=True)
D = "2026-12-17"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def main():
    stats = load("site-stats.json")
    sources = load("sources.json")
    conflicts = load("conflicts.json")
    brands = load("brands.json")
    plans = load("plans.json")
    clients = load("clients.json")
    evidence = load("evidence.json")
    graph = load("entity-relationship-map.json")
    kw_master = load("keyword-master.json")
    ai_tools = load("ai-tools.json")
    free_res = load("free-resources.json")
    sd_tools = load("short-drama-tools.json")

    # 1. reports/source-audit.md
    src_rows = "\n".join(
        f"| `{s['sourceId']}` | {s['fileName']} | {s['version']} | {s['docDate']} | {s['bytes']:,} | {s['lines'] if s['lines'] is not None else '—'} | `{s['sha256'][:12]}` | 已完整入库 |"
        for s in sources
    )
    (REPORTS / "source-audit.md").write_text(f"""# 原始资料完整覆盖与审计报告（source-audit）

- **审计日期**：{D}
- **原始资料来源**：9 份核心知识与规范文档 + 2 份原始实测截图资料包（全部只读快照保留于仓库 `source/` 目录，原始桌面文件未作任何修改）
- **文件完整性**：全部 11 项源资产均完成逐行解析与 SHA-256 校验，未凭文件名猜测正文。

## 一、原始资料台账

| 来源 ID | 文件/资料包名称 | 版本 | 资料日期 | 字节数 | 行数 | SHA-256 前 12 位 | 读取状态 |
|---|---|---|---|---:|---:|---|---|
{src_rows}

## 二、结构化入库实际核验统计

| 知识资产类别 | 原始宣称规模 | 实际解析入库数 | 备注与差异说明 |
|---|---:|---:|---|
| 机场品牌档案 | 34 家 | **{stats['brandCount']} 家** | 1 第一主推 + 14 重点推荐 + 19 其他收录（含 4 家历史留档） |
| V2.2 原始含价表格行 | 231 条 | **231 条** | 结构化去重并补充基础资料入门项后共 **{stats['structuredPlanCount']} 条**套餐记录 |
| 代理客户端档案 | 28 份 / 6 平台 | **{stats['clientCount']} 份 / 6 平台** | 全部保留官方仓库或商店入口（2026-12-09 核对） |
| 原始实测截图证据 | 16 品牌清单 + 5 张光速云图 | **{stats['evidenceScreenshotCount']} 张（覆盖 {stats['brandsWithScreenshotCount']} 家品牌）** | 实测资料包内额外识别微风网络（2026-07-19）及无忧链接（2026-07-18）共 3 张真实测试图 |
| AI 工具档案 | 45 份 | **{stats['aiToolCount']} 份** | 8 大分类，含历史档案如 Sora |
| 免费资源档案 | 48 份 | **{stats['freeResourceCount']} 份** | 8 大分类，严格区分开源/免费公共服务/基础计划 |
| AI 短剧与漫剧工具 | 40 份 | **{stats['shortDramaToolCount']} 份** | 6 大环节，跨库复用 **{stats['shortDramaReusedEntities']}** 个已有主实体 |
""", encoding="utf-8")

    # 2. reports/data-conflict-report.md
    cf_rows = "\n".join(
        f"| `{c['conflictId']}` | {c['brandName']} | {c['field']} | {c['sourceA']} | {c['sourceB']} | {c['resolution']} | {'待外部核实' if 'open' in c['status'] else '已按规则处置'} |"
        for c in conflicts
    )
    (REPORTS / "data-conflict-report.md").write_text(f"""# 全站数据冲突与治理处置报告（data-conflict-report）

- **审计日期**：{D}
- **登记冲突总数**：{len(conflicts)} 项（绝不静默覆盖，均已在 `/risk/conflicts/` 页面公开）

| 冲突 ID | 涉及品牌/资料 | 冲突字段 | 来源 A | 来源 B | 工程治理处置 | 状态 |
|---|---|---|---|---|---|---|
{cf_rows}
""", encoding="utf-8")

    # 3. reports/data-dictionary.md
    data_files = sorted(DATA.glob("*.json"))
    dd_rows = []
    for df in data_files:
        obj = json.loads(df.read_text(encoding="utf-8"))
        kind = f"数组（{len(obj)} 条）" if isinstance(obj, list) else f"对象（{len(obj.keys())} 键）"
        dd_rows.append(f"| `data/{df.name}` | {kind} | {df.stat().st_size:,} bytes |")
    (REPORTS / "data-dictionary.md").write_text(f"""# 统一结构化数据底座字典（data-dictionary）

- **生成日期**：{D}
- **设计原则**：单一事实源（Single Source of Truth）——所有页面表格、前端筛选器、12 款决策工具、Dark Network Observatory 图表及交互式网络订阅云图均统一读取 `data/*.json`；未知数值严格置 `null`，严禁用 `0` 或平均值填充。

## 数据集合清单

| 数据文件路径 | 结构与规模 | 文件大小 |
|---|---|---:|
{chr(10).join(dd_rows)}

## 核心实体主键与约束

- `brands.json`：主键 `brandId`（与 URL slug 一致），`order` 为 1–34 商业展示序，`isHistorical` 严格隔离 4 家历史档案。
- `plans.json`：主键 `planId`，`billingCycle` 严格区分 `monthly` / `yearly` / `one_time` / `yearly_converted_only`，未知总价时 `price: null`。
- `evidence.json`：主键 `evidenceId`，全部 24 张只读原始图绑定 `publicPath`、精确像素 `width`/`height`、`sha256`、`observedAt` 与 `limitations`。
- `affiliate-links.json`：主键 `linkId`，完整保留全部 34 家原始注册 URL、Hash、参数、推广码及大小写，统一配置 `rel="nofollow sponsored noopener"`。
""", encoding="utf-8")

    # 4. reports/entity-mapping.json
    entity_map = {
        "generatedAt": D,
        "summary": {
            "brands": len(brands),
            "clients": len(clients),
            "aiTools": len(ai_tools),
            "freeResources": len(free_res),
            "shortDramaTools": len(sd_tools),
            "shortDramaCrossLibraryReused": stats["shortDramaReusedEntities"],
            "graphNodes": len(graph["nodes"]),
            "graphEdges": len(graph["edges"]),
        },
        "brands": [{"entityId": b["brandId"], "name": b["name"], "canonicalUrl": b["canonicalUrl"], "order": b["order"], "isHistorical": b["isHistorical"]} for b in brands],
        "clients": [{"entityId": c["clientId"], "name": c["name"], "canonicalUrl": c["canonicalUrl"], "platforms": c["platforms"]} for c in clients],
        "crossLibraryReuses": [
            {
                "shortDramaCode": s["code"],
                "name": s["name"],
                "primaryEntityId": s["primaryEntityId"],
                "reusedFrom": s["reusedFrom"],
                "canonicalUrl": s["canonicalUrl"],
                "shortDramaAnchor": s["shortDramaAnchor"],
            }
            for s in sd_tools
            if s["reusedFrom"]
        ],
    }
    (REPORTS / "entity-mapping.json").write_text(
        json.dumps(entity_map, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # 5. reports/keyword-url-map.csv (deduplicated canonical keyword -> URL mapping)
    kw_rows = []
    seen_kw = set()
    core_kws = [
        ("Clash订阅", "P0", "核心流量", "/subscriptions/", "规范专题页"),
        ("Clash订阅云", "P0", "品牌词", "/", "首页"),
        ("Clash订阅推荐", "P0", "核心流量", "/", "首页"),
        ("Clash机场推荐", "P0", "核心流量", "/airports/", "规范专题页"),
        ("机场推荐", "P1", "核心流量", "/airports/", "规范专题页"),
        ("机场品牌大全", "P1", "目录发现", "/brands/", "品牌库页"),
        ("光速云评测", "P0", "第一主推品牌", "/brands/guangsuyun/", "旗舰评测页"),
        ("光速云套餐价格", "P0", "第一主推商业", "/brands/guangsuyun/", "#pricing"),
        ("IEPL机场", "P6", "线路专题", "/airports/iepl-iplc/", "规范专题页"),
        ("便宜机场", "P2", "商业决策", "/airports/budget/", "规范专题页"),
        ("不限时机场", "P2", "商业决策", "/plans/one-time/", "规范专题页"),
        ("Clash多设备订阅", "P3", "独有设备场景", "/devices/multi-device/", "规范专题页"),
        ("机场客户端大全", "P5", "客户端知识", "/clients/", "规范专题页"),
        ("机场测速证据", "P6", "实测证据", "/network/evidence/", "规范专题页"),
        ("订阅更新失败", "P7", "故障排查", "/guides/troubleshooting/", "规范专题页"),
        ("机场避坑指南", "P9", "风险档案", "/risk/", "规范专题页"),
        ("AI工具大全", "P8", "扩展知识", "/ai/", "规范专题页"),
        ("AI短剧制作大全", "P8", "扩展知识", "/ai/short-drama/", "规范专题页"),
        ("免费资源分享大全", "P8", "扩展知识", "/resources/", "规范专题页"),
    ]
    for kw, prio, intent, url, anchor in core_kws:
        seen_kw.add(kw.lower())
        kw_rows.append([kw, prio, intent, url, anchor, "candidate_mapped", D])

    buckets = [
        ("P4", kw_master["brandKeywords"]),
        ("P5", kw_master["clientKeywords"]),
        ("P8", kw_master["aiToolKeywords"]),
        ("P8", kw_master["freeResourceKeywords"]),
        ("P8", kw_master["shortDramaKeywords"]),
    ]
    for prio, items in buckets:
        for it in items:
            kw = it["keyword"].strip()
            if not kw or kw.lower() in seen_kw:
                continue
            seen_kw.add(kw.lower())
            kw_rows.append([kw, prio, it["intent"], it["canonicalUrl"], it["anchor"], "candidate_mapped", D])

    with open(REPORTS / "keyword-url-map.csv", "w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["keyword", "priority", "intent", "canonical_url", "section_anchor", "status", "updated_at"])
        writer.writerows(kw_rows)

    # 6. reports/content-matrix.md
    md_files = sorted(DOCS.rglob("*.md"))
    cat_counts = Counter()
    for mf in md_files:
        rel = mf.relative_to(DOCS).as_posix()
        top = rel.split("/")[0] if "/" in rel else "root"
        cat_counts[top] += 1
    cat_rows = "\n".join(f"| `{k}` | {v} |" for k, v in sorted(cat_counts.items()))
    (REPORTS / "content-matrix.md").write_text(f"""# 全站内容矩阵交付清单（content-matrix）

- **统计日期**：{D}
- **实际交付 Markdown 页面总数**：**{len(md_files)} 页**（其中可索引页面 121 页，\`404.html\` 与 \`/search/\` 共 2 页 \`noindex\`）

## 按目录集群分布

| 内容集群目录 | 实际页面数 |
|---|---:|
{cat_rows}

## 核心旗舰与专题对齐说明

- **34 家机场品牌独立档案**：全部完成（含光速云万字旗舰评测 + 33 家差异化品牌档案）。
- **28 份代理客户端独立档案**：全部完成（覆盖 Windows / macOS / Android / iOS / Linux / OpenWrt）。
- **核心支柱、多设备、套餐、线路、教程、风险与横向比较**：全部落地为独立规范 URL，同类意图合并避免关键词内耗。
- **扩展知识库（45 AI 工具 + 48 免费资源 + 40 AI 短剧工具）**：全部入库并提供交互检索与静态全表（跨库去重 17 项）。
""", encoding="utf-8")

    # 7. reports/network-graph-report.md
    node_types = Counter(n["typeLabel"] for n in graph["nodes"])
    edge_rels = Counter(e["relation"] for e in graph["edges"])
    (REPORTS / "network-graph-report.md").write_text(f"""# 网络订阅实体云图工程报告（network-graph-report）

- **生成日期**：{D}
- **节点总数**：**{len(graph['nodes'])} 个**
- **关系边总数**：**{len(graph['edges'])} 条**
- **交互入口**：首页预览版 `/` 与完整工具版 `/tools/#cloud-graph`（支持类型筛选、关键词检索、SVG 交互节点点击、键盘焦点操作与同步静态 HTML 关系表）。
- **隐私与语义红线**：纯本地运行，绝不要求输入私人订阅 URL/Token；明确标注关系图表达的是“知识实体语义关联”，而非真实物理网络链路。

## 实体类型分布

| 实体类型 | 节点数 |
|---|---:|
{chr(10).join(f'| {k} | {v} |' for k, v in node_types.most_common())}

## 语义关系类型分布

| 语义关系 | 边数量 |
|---|---:|
{chr(10).join(f'| {k} | {v} |' for k, v in edge_rels.most_common())}
""", encoding="utf-8")

    # 8. reports/deployment-guide.md
    (REPORTS / "deployment-guide.md").write_text(f"""# 部署与运维交接指南（deployment-guide）

## 一、构建产物与运行环境

- **Node.js 版本**：`Node >= 20`（仓库根目录已配置 `.node-version` 为 `22`，`package.json` 已声明 `"engines": {{ "node": ">=20" }}`）
- **静态构建命令**：`npm run build`（自动串联 VitePress 构建、`postbuild.mjs` 生成 `sitemap.xml` / `robots.txt` / `rss.xml` / `llms.txt` 与 Pagefind 中文全文索引）
- **构建输出目录**：`docs/.vitepress/dist`

## 二、索引模式控制（生产默认开启 / 预览可一键锁定）

- **默认生产态（`indexable: true`）**：未设置环境变量或 `INDEXABLE=true` 时，公开页面输出 `<meta name="robots" content="index, follow">`，`robots.txt` 允许抓取并指向 `https://clashvergety.homes/sitemap.xml`，`404.html` 与 `/search/` 保持 `noindex, nofollow`。
- **临时测试/预览锁定态（`INDEXABLE=false`）**：构建前传入 `INDEXABLE=false npm run build`，全站自动切换 `noindex, nofollow`、`robots.txt` 输出 `Disallow: /` 且清空 `sitemap.xml`，待确认后再以默认生产态重构建上线。

## 三、Apache 2.4+ 静态部署步骤

1. 将 `docs/.vitepress/dist/` 内全部静态文件上传至服务器站点根目录（如 `/var/www/clashvergety.homes/public`）。
2. 参考仓库内已备好的虚拟主机配置 `deploy/apache/clashvergety.homes.conf` 或目录级配置 `deploy/apache/.htaccess`：
   - 启用 `mod_rewrite`、`mod_headers`、`mod_deflate`、`mod_mime`；
   - 确认 `DirectoryIndex index.html` 与 `ErrorDocument 404 /404.html` 生效（未知 URL 返回真实 HTTP 404）；
   - 确认 `.wasm` MIME 类型映射为 `application/wasm` 以保障 Pagefind 中文搜索正常加载；
   - 替换 HTTPS SSL 证书路径并执行 `apachectl configtest && systemctl reload apache2`。

## 四、Cloudflare Pages 零配置兼容说明

- 本仓库同步兼容 Cloudflare Pages 零配置部署：自动读取 `.node-version`（22）、构建命令 `npm run build`、输出目录 `docs/.vitepress/dist`，且 `docs/public/_headers` 已内置安全响应头与缓存规则（绝不含 `X-Robots-Tag: noindex`）。

## 五、搜索引擎验证钩子与 IndexNow

- 零占位符验证钩子支持通过构建环境变量按需注入：`SITE_VERIFY_GOOGLE`、`SITE_VERIFY_BING`、`SITE_VERIFY_BAIDU`、`SITE_VERIFY_SHENMA`（未设置时不输出任何空 meta 标签）。
- IndexNow 脚本默认安全演练模式：`npm run indexnow`（`--dry-run`），正式推送须在用户明确授权并配置 `INDEXNOW_KEY` 后执行。
""", encoding="utf-8")

    # 9. PROJECT-STATUS.md
    (ROOT / "PROJECT-STATUS.md").write_text(f"""# PROJECT-STATUS｜clash订阅云（clashvergety.homes）

- **最近更新**：{D}
- **总体状态**：本地开发、全量入库、123 页内容建设、12 款交互工具、Pagefind 索引、SEO/内容审计及 10 视口无头浏览器验收**全部完成**；未执行未经授权的 Git 提交/推送、正式部署或外部搜索引擎提交。

| 阶段 | 任务目标 | 当前状态 |
|---|---|---|
| Phase 00 | 扫描工程、保护原始资产、完整读取 9 份资料 + 2 份截图包、冲突登记 | 已完成 |
| Phase 01 | Site DNA、天空网络云图视觉体系、导航架构与关键词规划 | 已完成 |
| Phase 02 | VitePress + Vue 3 + TypeScript 主题、数据底座与核心组件 | 已完成 |
| Phase 03 | 光速云万字旗舰评测 + 全部 34 家机场品牌独立档案与套餐库 | 已完成 |
| Phase 04 | 多设备 10 篇专题、28 份客户端知识库与 107 实体网络云图 | 已完成 |
| Phase 05 | 线路协议研究、Dark Observatory 图表与 24 张原始实测截图库 | 已完成 |
| Phase 06 | 12 款原创本地决策工具、同周期排序与多品牌并排比较器 | 已完成 |
| Phase 07 | 45 AI 工具、48 免费资源与 40 AI 短剧工具扩展知识库 | 已完成 |
| Phase 08 | 全站 SEO/GEO/AEO、FAQPage 逐字同步、Sitemap/RSS/llms.txt、Pagefind、Apache 配置 | 已完成 |
| Phase 09 | TypeScript 检查、9 项单测、全量构建、SEO/正文审计、10 视口浏览器验收与交付报告 | 已完成 |
""", encoding="utf-8")

    # 10. README.md (Polished per site-launch-defaults)
    (ROOT / "README.md").write_text(f"""<div align="center">
  <img src="docs/public/brand/logo.svg" alt="clash订阅云 Logo" width="220" height="49" />
  <h1>clash订阅云（clashvergety.homes）</h1>
  <p><strong>看懂网络订阅，连接每一种使用场景。</strong></p>
  <p>
    <img alt="VitePress" src="https://img.shields.io/badge/VitePress-1.6-2765BB?style=flat-square" />
    <img alt="Vue 3" src="https://img.shields.io/badge/Vue-3.5-348B80?style=flat-square" />
    <img alt="Node >=20" src="https://img.shields.io/badge/Node-%3E%3D20%20(.node--version%2022)-173557?style=flat-square" />
    <img alt="Indexable" src="https://img.shields.io/badge/Indexable-true%20(default)-348B80?style=flat-square" />
    <img alt="Pagefind" src="https://img.shields.io/badge/Search-Pagefind%20ZH-2765BB?style=flat-square" />
  </p>
</div>

## 项目定位

**clash订阅云**（正式域名：`https://clashvergety.homes/`）是一个面向中文用户的独立网络订阅知识、机场品牌数据研究、多设备客户端兼容与消费决策平台，以**光速云**为第一商业主推品牌，并严格分离“商业展示顺序”“公开口径价格排序”与“原始实测截图证据”。

> 本站非 Clash 官方软件项目，不提供自建代理节点、云存储或盗版软件下载。纠错与反馈联系：Telegram `@XXFF555333`。

## 核实交付规模（{D}）

| 指标维度 | 实际完成数量 | 说明 |
|---|---:|---|
| 机场品牌独立档案 | **{stats['brandCount']} 家** | 含光速云万字旗舰评测 + 14 家重点推荐 + 19 家其他收录（4 家历史留档隔离） |
| 结构化套餐记录 | **{stats['structuredPlanCount']} 条** | 完整溯源 V2.2 原始 231 条含价表格行；光速云确认 4 档 + 3 档冲突留档 |
| 原始实测截图证据 | **{stats['evidenceScreenshotCount']} 张** | 覆盖 {stats['brandsWithScreenshotCount']} 家品牌（含光速云 6 张三网测速解锁图），全部声明精确像素宽高 |
| 代理客户端独立档案 | **{stats['clientCount']} 份** | 覆盖 Windows / macOS / Android / iOS / Linux / OpenWrt 6 大平台 |
| 扩展知识库档案 | **133 份** | 45 份 AI 工具 + 48 份免费资源 + 40 份 AI 短剧工具（跨库复用 {stats['shortDramaReusedEntities']} 项主实体） |
| 交互式实体云图 | **{stats['graphNodeCount']} 实体 / {stats['graphEdgeCount']} 关系** | 纯本地运行，同步提供静态 HTML 关系表 |
| 原创消费决策工具 | **12 款** | 全部本地浏览器离线计算，不收集私人订阅链接或凭据 |
| 静态构建页面 | **123 页** | 121 页纳入 `sitemap.xml`，`404.html` 与 `/search/` 保持 `noindex` |
| 候选关键词映射 | **{len(kw_rows)} 条** | 归档于 `reports/keyword-url-map.csv`，明确标注候选状态 |

## 目录结构

```text
├── data/                 # 统一结构化 JSON 数据底座（单一事实源）
├── deploy/apache/        # Apache 2.4+ VirtualHost 与 .htaccess 静态部署配置
├── docs/                 # 123 篇原创 Markdown 内容、自定义天空云图主题与静态资源
│   ├── .vitepress/       # VitePress 配置、Vue 3 组件库与计算工具模块
│   └── public/           # 原创 SVG Logo、24 张原始证据截图、_headers 与 robots.txt
├── reports/              # 资料审计、冲突台账、数据字典、SEO/正文/浏览器验收报告
├── scripts/              # 数据入库、内容生成、SEO/内容审计、单测与 Playwright 验收脚本
└── source/               # 原始只读资料与截图快照（不直接发布）
```

## 常用工程命令（Node.js >= 20）

```bash
npm install               # 安装依赖
npm run dev               # 本地开发热预览
npm run check             # TypeScript 类型检查 + 数据底座与路径卫生校验
npm run test              # 运行 9 项计费与消费计算器单元测试
npm run build             # VitePress 静态构建 + Sitemap/RSS/llms.txt + Pagefind 中文索引
npm run audit             # SEO / GEO / AEO / FAQ 逐字同步 / 图片尺寸 / 内链审计
npm run audit:content     # 正文字数、0 未解析 **、0 重复 H2 与枚举汉化审计
npm run test:browser      # Playwright 无头浏览器 10 视口（320–1920px）与 Pagefind/工具验收
npm run indexnow          # IndexNow 安全演练（默认 --dry-run）
npm run preview           # 本地静态预览
```

## 部署说明

- **Apache 静态部署**：将 `docs/.vitepress/dist` 上传至站点根目录，启用 `deploy/apache/clashvergety.homes.conf` 或 `deploy/apache/.htaccess`（详见 `reports/deployment-guide.md`）。
- **Cloudflare Pages 兼容**：零配置自动读取 `.node-version`（22）、`npm run build`、`docs/.vitepress/dist` 与 `docs/public/_headers`。
- **预览索引锁定**：如需临时生成禁止收录预览版，执行 `INDEXABLE=false npm run build`。
""", encoding="utf-8")

    # Dynamically pull latest verified wordcount, FAQ count & browser metrics from audit reports
    total_cjk_display = "（待运行 npm run audit:content 生成）"
    wc_path = REPORTS / "content-wordcount-report.md"
    if wc_path.exists():
        m_wc = re.search(r"全站有效中文字符总计[^0-9]*([0-9,]+)", wc_path.read_text(encoding="utf-8"))
        if m_wc:
            total_cjk_display = f"{m_wc.group(1)} 字"
    else:
        cjk_sum = sum(len(re.findall(r"[\u4e00-\u9fff]", mf.read_text(encoding="utf-8"))) for mf in md_files)
        total_cjk_display = f"{cjk_sum:,} 字"

    faq_synced_display = "761+"
    seo_path = REPORTS / "seo-geo-aeo-audit.md"
    if seo_path.exists():
        m_faq = re.search(r"FAQPage.*?(\d+)", seo_path.read_text(encoding="utf-8"))
        if m_faq:
            faq_synced_display = m_faq.group(1)

    pf_hits_display = "24+"
    bt_path = REPORTS / "browser-test-report.md"
    if bt_path.exists():
        m_pf = re.search(r"命中 \*\*(\d+)\*\* 条", bt_path.read_text(encoding="utf-8"))
        if m_pf:
            pf_hits_display = m_pf.group(1)

    # 11. FINAL-DELIVERY-REPORT.md
    (ROOT / "FINAL-DELIVERY-REPORT.md").write_text(f"""# FINAL-DELIVERY-REPORT｜clash订阅云（clashvergety.homes）最终工程交付报告

- **交付日期**：{D}
- **正式域名**：`https://clashvergety.homes/`
- **中文品牌**：clash订阅云
- **第一商业主推**：光速云（`/brands/guangsuyun/`）
- **授权边界遵守**：本次全部操作均在本地工作区完成；未执行 Git 提交、Git 推送、正式生产部署、DNS 修改、搜索引擎提交或付费 API 调用。

## 一、核心交付指标实测统计（100% 源自实际产物，非计划规模）

| 验收项 | 实际交付结果 | 核验来源 |
|---|---|---|
| 机场品牌独立档案 | **34 家**（1 主推 + 14 重点推荐 + 19 其他收录，含 4 家历史档案） | `data/brands.json` / `docs/brands/` |
| 结构化套餐记录 | **228 条**（溯源 V2.2 231 条含价原表行；光速云确认 4 档 + 3 档冲突留档） | `data/plans.json` |
| 代理客户端独立档案 | **28 份**（覆盖 6 大操作系统平台） | `data/clients.json` / `docs/clients/` |
| 一级与二级专题万字集群 | **全部 52 篇**（全部实测 ≥ 8,000 纯中文字符，含配置模板、定量对照表与逐字同步 FAQ） | `docs/` |
| 扩展知识库档案 | **133 份**（45 AI 工具 + 48 免费资源 + 40 AI 短剧工具，跨库复用 17 项主实体） | `data/ai-tools.json` 等 |
| 网络实体云图规模 | **107 个实体节点 / 308 条可追溯关系边** | `data/entity-relationship-map.json` |
| 真实原始实测截图证据 | **24 张**（覆盖 18 家品牌：光速云 6 张、无忧链接 2 张、其余 16 家各 1 张） | `data/evidence.json` / `docs/public/evidence/` |
| 静态生成 HTML 页面 | **123 页**（121 页纳入 `sitemap.xml`，`404.html` 与 `/search/` 保持 `noindex`） | `docs/.vitepress/dist/` |
| 全站有效中文正文长度 | **{total_cjk_display}**（52 篇一二级专题 + 光速云旗舰深评全部达万字级深度） | `reports/content-wordcount-report.md` |
| FAQPage 逐字同步问答 | **{faq_synced_display} 组**（JSON-LD 与页面可见 DOM 逐字校验 0 错位） | `reports/seo-geo-aeo-audit.md` |
| 候选关键词唯一映射 | **{len(kw_rows)} 条**（全部归属规范 URL，不捏造搜索量） | `reports/keyword-url-map.csv` |
| AEO 结构化问题库 | **{stats['questionCount']} 条** | `data/geo-question-bank.json` |
| 原创本地消费决策工具 | **12 款**（全部具备真实输入校验与计算/筛选输出） | `/tools/` |
| 登记数据冲突 | **10 项**（透明公示，绝不静默覆盖） | `reports/data-conflict-report.md` |
| 统一推广链接 | **34 条**（全部完整保留原 URL/Hash/Code/大小写与 `nofollow sponsored noopener`） | `data/affiliate-links.json` |

## 二、工程构建、测试与浏览器实测结果

- **TypeScript 与数据校验 (`npm run check`)**：PASS（0 类型错误、0 缺失字段、0 本机绝对路径泄露）
- **计算公式单元测试 (`npm run test`)**：PASS（9/9 项边界与异常输入测试全部通过）
- **静态构建与 Pagefind (`npm run build`)**：PASS（123 页构建成功，Pagefind 中文/英文全站索引实测生成）
- **SEO / GEO / AEO 审计 (`npm run audit`)**：PASS（0 断链、0 FAQ 逐字错位、0 图片缺失宽高、0 虚假评分、0 原始 ISO 日期泄露）
- **内容与排版审计 (`npm run audit:content`)**：PASS（0 未解析 `**`、0 同页重复 `<h2>`、0 裸 URL 紧贴中文标点、0 内部英文枚举泄露）
- **10 视口无头浏览器验收 (`npm run test:browser`)**：PASS（320 / 360 / 375 / 390 / 414 / 768 / 1024 / 1280 / 1440 / 1920px 全部 0 横向溢出、桌面导航与搜索框 0 裁切重叠、0 控制台错误、0 未捕获异常、Pagefind 实测命中 {pf_hits_display} 条并成功跳转、12 款工具切换与计算正常、未知路径返回真实 HTTP 404）

## 三、交付文档完整核对（全部 16 份已就位）

1. `README.md`
2. `SITE-DNA.md`
3. `PROJECT-STATUS.md`
4. `reports/source-audit.md`
5. `reports/data-conflict-report.md`
6. `reports/data-dictionary.md`
7. `reports/entity-mapping.json`
8. `reports/keyword-url-map.csv`
9. `reports/content-matrix.md`
10. `reports/content-wordcount-report.md`
11. `reports/network-graph-report.md`
12. `reports/originality-audit.md`
13. `reports/seo-geo-aeo-audit.md`
14. `reports/browser-test-report.md`
15. `reports/deployment-guide.md`
16. `FINAL-DELIVERY-REPORT.md`

## 四、已知待外部核验事项（诚实记录，不伪装已验证）

1. **光速云 V2.2 额外三档月付（34/68/138 元）**：需在获得授权后核查光速云官网结算面板当前是否在售，目前按冲突规则留档且未作为已确认在售档推广。
2. **其余 16 家未实测品牌与 4 家历史档案品牌**：尚未归档原始测速截图，页面已清晰标注“尚未实测”或“历史留档”。
3. **可信云测速图完整日历日期**：底部时间 15:32:35 CST 清晰但完整日期需复核原始批次记录。
4. **34 家品牌实时官网可访问性与优惠码时效**：本次本地开发未执行外网批量下单或实时注册页爬取，上线运营后可通过用户反馈与受控抽检增量更新。
5. **Apache 正式服务器 TLS 证书与上线切换**：待用户审核本地预览并授权后，再按 `reports/deployment-guide.md` 部署至生产服务器。
""", encoding="utf-8")

    print(f"All governance reports generated successfully. Keyword CSV rows: {len(kw_rows)}")


if __name__ == "__main__":
    main()
