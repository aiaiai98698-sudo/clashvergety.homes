# 统一结构化数据底座字典（data-dictionary）

- **生成日期**：2026-12-17
- **设计原则**：单一事实源（Single Source of Truth）——所有页面表格、前端筛选器、12 款决策工具、Dark Network Observatory 图表及交互式网络订阅云图均统一读取 `data/*.json`；未知数值严格置 `null`，严禁用 `0` 或平均值填充。

## 数据集合清单

| 数据文件路径 | 结构与规模 | 文件大小 |
|---|---|---:|
| `data/affiliate-links.json` | 数组（34 条） | 17,438 bytes |
| `data/ai-tools.json` | 数组（45 条） | 154,320 bytes |
| `data/brands.json` | 数组（34 条） | 337,046 bytes |
| `data/clients.json` | 数组（28 条） | 129,197 bytes |
| `data/compatibility.json` | 数组（34 条） | 17,442 bytes |
| `data/conflicts.json` | 数组（10 条） | 5,458 bytes |
| `data/content-update-log.json` | 数组（4 条） | 1,506 bytes |
| `data/entity-relationship-map.json` | 对象（2 键） | 78,919 bytes |
| `data/evidence.json` | 数组（24 条） | 41,843 bytes |
| `data/free-resources.json` | 数组（48 条） | 142,217 bytes |
| `data/geo-question-bank.json` | 数组（697 条） | 339,279 bytes |
| `data/historical-text-performance.json` | 数组（33 条） | 10,555 bytes |
| `data/keyword-master.json` | 对象（8 键） | 531,843 bytes |
| `data/plans.json` | 数组（228 条） | 182,616 bytes |
| `data/price-history.json` | 数组（228 条） | 80,871 bytes |
| `data/reference-entities.json` | 对象（8 键） | 12,100 bytes |
| `data/risk-events.json` | 数组（4 条） | 2,194 bytes |
| `data/short-drama-tools.json` | 数组（40 条） | 137,239 bytes |
| `data/site-stats.json` | 对象（21 键） | 584 bytes |
| `data/sources.json` | 数组（11 条） | 5,035 bytes |

## 核心实体主键与约束

- `brands.json`：主键 `brandId`（与 URL slug 一致），`order` 为 1–34 商业展示序，`isHistorical` 严格隔离 4 家历史档案。
- `plans.json`：主键 `planId`，`billingCycle` 严格区分 `monthly` / `yearly` / `one_time` / `yearly_converted_only`，未知总价时 `price: null`。
- `evidence.json`：主键 `evidenceId`，全部 24 张只读原始图绑定 `publicPath`、精确像素 `width`/`height`、`sha256`、`observedAt` 与 `limitations`。
- `affiliate-links.json`：主键 `linkId`，完整保留全部 34 家原始注册 URL、Hash、参数、推广码及大小写，统一配置 `rel="nofollow sponsored noopener"`。
