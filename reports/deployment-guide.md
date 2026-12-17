# 部署与运维交接指南（deployment-guide）

## 一、构建产物与运行环境

- **Node.js 版本**：`Node >= 20`（仓库根目录已配置 `.node-version` 为 `22`，`package.json` 已声明 `"engines": { "node": ">=20" }`）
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
