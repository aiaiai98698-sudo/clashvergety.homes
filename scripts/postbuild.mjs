#!/usr/bin/env node
import fs from 'node:fs'
import path from 'node:path'

const ROOT = process.cwd()
const DOCS_DIR = path.join(ROOT, 'docs')
const DIST_DIR = path.join(DOCS_DIR, '.vitepress', 'dist')
const DATA_DIR = path.join(ROOT, 'data')
const SITE_URL = 'https://clashvergety.homes'
const INDEXABLE = process.env.INDEXABLE !== 'false'

function walk(dir, ext) {
  const out = []
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) {
      if (entry.name === '.vitepress' || entry.name === 'public' || entry.name === 'assets' || entry.name === 'pagefind') continue
      out.push(...walk(full, ext))
    } else if (entry.name.endsWith(ext)) {
      out.push(full)
    }
  }
  return out
}

function parseFrontmatter(md) {
  const m = md.match(/^---\n([\s\S]*?)\n---/)
  if (!m) return {}
  const fm = {}
  for (const line of m[1].split('\n')) {
    const kv = line.match(/^([A-Za-z0-9_]+):\s*(.+)$/)
    if (kv) {
      let v = kv[2].trim()
      if ((v.startsWith('"') && v.endsWith('"')) || (v.startsWith("'") && v.endsWith("'"))) {
        v = v.slice(1, -1)
      }
      fm[kv[1]] = v
    }
  }
  return fm
}

function mdToUrlPath(absPath) {
  const rel = path.relative(DOCS_DIR, absPath).replace(/\\/g, '/')
  if (rel === 'index.md') return '/'
  if (rel === '404.md') return '/404.html'
  if (rel.endsWith('/index.md')) return '/' + rel.slice(0, -'index.md'.length)
  return '/' + rel.replace(/\.md$/, '.html')
}

function xmlEscape(s) {
  return String(s || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;')
}

const mdFiles = walk(DOCS_DIR, '.md')
const pages = mdFiles.map((f) => {
  const raw = fs.readFileSync(f, 'utf-8')
  const fm = parseFrontmatter(raw)
  const urlPath = mdToUrlPath(f)
  const isNoIndex = fm.noindex === 'true' || urlPath === '/404.html' || urlPath.startsWith('/search/')
  const lastmod = (fm.dateModified || '2026-12-17').slice(0, 10)
  return {
    urlPath,
    fullUrl: `${SITE_URL}${urlPath}`,
    title: fm.title || 'clash订阅云',
    description: fm.description || '',
    lastmod,
    isNoIndex,
  }
})

// 1. robots.txt (sync dist & public)
const robotsTxt = INDEXABLE
  ? `User-agent: *\nAllow: /\n\nSitemap: ${SITE_URL}/sitemap.xml\n`
  : `User-agent: *\nDisallow: /\n`
fs.writeFileSync(path.join(DIST_DIR, 'robots.txt'), robotsTxt, 'utf-8')
fs.writeFileSync(path.join(DOCS_DIR, 'public', 'robots.txt'), robotsTxt, 'utf-8')

// 2. sitemap.xml (real per-URL lastmod; excludes 404 & /search/ & noindex)
const indexablePages = INDEXABLE
  ? pages.filter((p) => !p.isNoIndex).sort((a, b) => a.urlPath.localeCompare(b.urlPath))
  : []

const sitemapXml = [
  '<?xml version="1.0" encoding="UTF-8"?>',
  '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
  ...indexablePages.map((p) => {
    const priority =
      p.urlPath === '/'
        ? '1.0'
        : p.urlPath === '/brands/guangsuyun/' || p.urlPath === '/airports/' || p.urlPath === '/brands/'
          ? '0.9'
          : p.urlPath.startsWith('/brands/') || p.urlPath.startsWith('/clients/')
            ? '0.8'
            : '0.7'
    return `  <url>\n    <loc>${xmlEscape(p.fullUrl)}</loc>\n    <lastmod>${p.lastmod}</lastmod>\n    <priority>${priority}</priority>\n  </url>`
  }),
  '</urlset>\n',
].join('\n')
fs.writeFileSync(path.join(DIST_DIR, 'sitemap.xml'), sitemapXml, 'utf-8')

// 3. rss.xml
const rssItems = indexablePages
  .filter((p) => p.urlPath !== '/' && !p.urlPath.startsWith('/about/'))
  .slice(0, 40)
  .map(
    (p) => `    <item>
      <title>${xmlEscape(p.title)}</title>
      <link>${xmlEscape(p.fullUrl)}</link>
      <guid>${xmlEscape(p.fullUrl)}</guid>
      <description>${xmlEscape(p.description)}</description>
      <pubDate>${new Date(p.lastmod + 'T00:00:00Z').toUTCString()}</pubDate>
    </item>`
  )
  .join('\n')

const rssXml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>clash订阅云（clashvergety.homes）</title>
    <link>${SITE_URL}/</link>
    <description>Clash订阅服务、34家机场品牌档案、多设备客户端与网络观测原创研究。</description>
    <language>zh-CN</language>
    <lastBuildDate>${new Date().toUTCString()}</lastBuildDate>
${rssItems}
  </channel>
</rss>
`
fs.writeFileSync(path.join(DIST_DIR, 'rss.xml'), rssXml, 'utf-8')

// 4. llms.txt (GEO/AEO auxiliary index)
const stats = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'site-stats.json'), 'utf-8'))
const llmsTxt = `# clash订阅云 (clashvergety.homes)

> 中文专业网络服务知识平台：专注 Clash 订阅服务、机场品牌研究、多设备客户端兼容、网络线路协议观测与透明消费决策。
> 本站非 Clash 官方软件项目，不提供自建云网络、节点托管或盗版软件。

## 关键实体与核验规模（${stats.generatedAt}）
- 机场品牌独立档案：${stats.brandCount} 家（第一主推：光速云；含 15 家商业重点推荐与 19 家其他收录，其中 4 家历史留档排除出现行价格榜）
- 结构化套餐记录：${stats.structuredPlanCount} 条（光速云确认展示 4 档 + V2.2 冲突待核实 3 档）
- 原始实测截图证据：${stats.evidenceScreenshotCount} 张（覆盖 ${stats.brandsWithScreenshotCount} 家品牌，均保留测试时间、环境及局限）
- 多设备客户端档案：${stats.clientCount} 份（覆盖 Windows/macOS/Android/iOS/Linux/OpenWrt）
- 扩展知识库：${stats.aiToolCount} 份 AI 工具、${stats.freeResourceCount} 份免费资源、${stats.shortDramaToolCount} 份 AI 短剧工具
- 网络实体关系云图：${stats.graphNodeCount} 个实体、${stats.graphEdgeCount} 条可追溯关系

## 核心规范入口
- 首页：${SITE_URL}/
- 光速云万字旗舰评测：${SITE_URL}/brands/guangsuyun/
- 全部 34 家机场品牌数据库：${SITE_URL}/brands/
- 综合机场推荐指南：${SITE_URL}/airports/
- Clash 订阅全指南：${SITE_URL}/subscriptions/
- 多设备网络订阅研究：${SITE_URL}/devices/multi-device/
- 28 份代理客户端知识库：${SITE_URL}/clients/
- 套餐价格与消费研究：${SITE_URL}/plans/
- 24 张原始实测截图证据库：${SITE_URL}/network/evidence/
- 12 款消费决策工具与实体云图：${SITE_URL}/tools/
- 数据冲突与待核实台账：${SITE_URL}/risk/conflicts/
- AI 工具与 AI 短剧制作专题：${SITE_URL}/ai/ 及 ${SITE_URL}/ai/short-drama/
- 免费资源分享大全：${SITE_URL}/resources/
`
fs.writeFileSync(path.join(DIST_DIR, 'llms.txt'), llmsTxt, 'utf-8')

// 5. Public sanitized data dictionary snapshot
const pubDataDir = path.join(DIST_DIR, 'public-data')
fs.mkdirSync(pubDataDir, { recursive: true })
fs.writeFileSync(
  path.join(pubDataDir, 'site-stats.json'),
  JSON.stringify(stats, null, 2) + '\n',
  'utf-8'
)

// 6. Inject Pagefind body scoping & ignore chrome (nav/sidebar/outline/footer) in built HTML
const builtHtmlFiles = walk(DIST_DIR, '.html')
let pfScopedCount = 0
for (const htmlFile of builtHtmlFiles) {
  const rel = path.relative(DIST_DIR, htmlFile).replace(/\\/g, '/')
  if (rel === '404.html' || rel.startsWith('search/')) continue
  let html = fs.readFileSync(htmlFile, 'utf-8')
  const orig = html
  // Mark primary content container as data-pagefind-body
  if (html.includes('<main class="main"')) {
    html = html.replace('<main class="main"', '<main data-pagefind-body class="main"')
  } else if (html.includes('id="VPContent"')) {
    html = html.replace('id="VPContent"', 'id="VPContent" data-pagefind-body')
  }
  // Ignore non-body navigation & chrome elements
  html = html
    .replace(/<header class="VPNav"/g, '<header data-pagefind-ignore="all" class="VPNav"')
    .replace(/<aside class="VPSidebar"/g, '<aside data-pagefind-ignore="all" class="VPSidebar"')
    .replace(/<div class="VPLocalNav"/g, '<div data-pagefind-ignore="all" class="VPLocalNav"')
    .replace(/<div class="aside-container"/g, '<div data-pagefind-ignore="all" class="aside-container"')
    .replace(/<footer class="VPDocFooter"/g, '<footer data-pagefind-ignore="all" class="VPDocFooter"')
  if (html !== orig) {
    fs.writeFileSync(htmlFile, html, 'utf-8')
    pfScopedCount++
  }
}

console.log(
  `postbuild OK: INDEXABLE=${INDEXABLE}, sitemap URLs=${indexablePages.length}, pagefind-body scoped=${pfScopedCount}, rss/llms/robots generated.`
)
