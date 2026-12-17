#!/usr/bin/env node
import fs from 'node:fs'
import path from 'node:path'

const ROOT = process.cwd()
const DIST = path.join(ROOT, 'docs', '.vitepress', 'dist')
const REPORTS = path.join(ROOT, 'reports')
fs.mkdirSync(REPORTS, { recursive: true })

const INDEXABLE = process.env.INDEXABLE !== 'false'
const SITE_URL = 'https://clashvergety.homes'

function walkHtml(dir, isRoot = true) {
  const out = []
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, e.name)
    if (e.isDirectory()) {
      if (isRoot && ['assets', 'pagefind', 'evidence', 'brand', 'og', 'public-data'].includes(e.name)) continue
      out.push(...walkHtml(full, false))
    } else if (e.name.endsWith('.html')) {
      out.push(full)
    }
  }
  return out
}

const htmlFiles = walkHtml(DIST)
const routeSet = new Set()
for (const f of htmlFiles) {
  const rel = path.relative(DIST, f).replace(/\\/g, '/')
  if (rel === 'index.html') routeSet.add('/')
  else if (rel.endsWith('/index.html')) routeSet.add('/' + rel.slice(0, -'index.html'.length))
  routeSet.add('/' + rel)
}

const issues = []
const linkGraph = []
let faqChecked = 0
let faqMismatches = 0
let imgChecked = 0
let imgMissingDims = 0
let fakeRatingCount = 0
let rawIsoDateLeaks = 0

for (const f of htmlFiles) {
  const rel = path.relative(DIST, f).replace(/\\/g, '/')
  const html = fs.readFileSync(f, 'utf-8')
  const isNoIndexExpected = !INDEXABLE || rel === '404.html' || rel.startsWith('search/')

  // 1. Title & Description & Canonical
  if (!/<title>[^<]+<\/title>/i.test(html)) issues.push(`[Title] Missing <title> in ${rel}`)
  if (!/<meta[^>]+name="description"[^>]+content="[^"]+"/i.test(html)) issues.push(`[Meta] Missing description in ${rel}`)
  if (!/<link[^>]+rel="canonical"[^>]+href="https:\/\/clashvergety\.homes\//i.test(html)) {
    issues.push(`[Canonical] Missing or invalid canonical in ${rel}`)
  }

  // 2. Robots meta
  const mRobots = html.match(/<meta[^>]+name="robots"[^>]+content="([^"]+)"/i)
  const robotsVal = mRobots ? mRobots[1].toLowerCase().replace(/\s+/g, '') : ''
  if (isNoIndexExpected && robotsVal !== 'noindex,nofollow') {
    issues.push(`[Robots] Expected noindex,nofollow on ${rel}, got "${robotsVal}"`)
  }
  if (!isNoIndexExpected && robotsVal !== 'index,follow') {
    issues.push(`[Robots] Expected index,follow on ${rel}, got "${robotsVal}"`)
  }

  // 3. Single H1 (404.html is VitePress client-hydrated NotFound shell, verified in browser E2E)
  const h1Count = (html.match(/<h1[\s>]/gi) || []).length
  if (rel !== '404.html' && h1Count !== 1) issues.push(`[H1] Expected 1 <h1> on ${rel}, found ${h1Count}`)

  // 4. JSON-LD check + Verbatim FAQPage sync
  const jsonLdMatches = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/gi)]
  for (const jm of jsonLdMatches) {
    let parsed
    try {
      parsed = JSON.parse(jm[1])
    } catch {
      issues.push(`[Schema] Invalid JSON-LD on ${rel}`)
      continue
    }
    const str = JSON.stringify(parsed)
    if (str.includes('AggregateRating')) {
      fakeRatingCount++
      issues.push(`[Schema] Forbidden AggregateRating on ${rel}`)
    }
    const nodes = Array.isArray(parsed['@graph']) ? parsed['@graph'] : [parsed]
    for (const node of nodes) {
      if (node['@type'] === 'FAQPage' && Array.isArray(node.mainEntity)) {
        const h3Texts = [...html.matchAll(/<h3[^>]*>([\s\S]*?)<\/h3>/gi)].map((m) =>
          m[1].replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&#8203;/g, '').trim()
        )
        for (const qObj of node.mainEntity) {
          faqChecked++
          const qName = String(qObj.name || '').trim()
          if (!h3Texts.some((h) => h === qName || h.startsWith(qName))) {
            faqMismatches++
            issues.push(`[FAQSync] FAQ question not synced verbatim with visible <h3> on ${rel}: "${qName}"`)
          }
        }
      }
    }
  }

  // 5. Explicit width & height on <img>
  for (const im of html.matchAll(/<img\b[^>]*>/gi)) {
    imgChecked++
    const tag = im[0]
    if (!/\bwidth="/i.test(tag) || !/\bheight="/i.test(tag)) {
      imgMissingDims++
      issues.push(`[IMG] Missing explicit width/height in ${rel}: ${tag.slice(0, 90)}`)
    }
  }

  // 6. Check raw ISO date leak in visible body
  const bodyOnly = html.split('<body')[1] || ''
  if (/T00:00:00\.000Z/.test(bodyOnly)) {
    rawIsoDateLeaks++
    issues.push(`[Date] Raw ISO T00:00:00.000Z leaked in ${rel}`)
  }

  // 7. Internal links check
  const sourceUrl = rel === 'index.html' ? '/' : '/' + rel.replace(/index\.html$/, '')
  const outLinks = new Set()
  for (const lm of bodyOnly.matchAll(/href="(\/[^"#?]*)/gi)) {
    const target = lm[1]
    if (
      target.startsWith('/assets/') ||
      target.startsWith('/evidence/') ||
      target.startsWith('/brand/') ||
      target.startsWith('/og/') ||
      target === '/favicon.svg' ||
      target === '/sitemap.xml' ||
      target === '/rss.xml' ||
      target === '/llms.txt' ||
      target === '/robots.txt'
    ) {
      const staticPath = path.join(DIST, target.replace(/^\//, ''))
      if (!fs.existsSync(staticPath)) {
        issues.push(`[Asset] Broken static asset link ${target} on ${rel}`)
      }
      continue
    }
    outLinks.add(target)
    const normalized = target.endsWith('/') || target.endsWith('.html') ? target : target + '/'
    if (!routeSet.has(target) && !routeSet.has(normalized)) {
      issues.push(`[BrokenLink] ${sourceUrl} -> ${target}`)
    }
  }
  linkGraph.push({ source: sourceUrl, outboundCount: outLinks.size, targets: [...outLinks] })
}

// 8. Check robots.txt, sitemap.xml, rss.xml, llms.txt, _headers, pagefind
for (const reqFile of ['robots.txt', 'sitemap.xml', 'rss.xml', 'llms.txt', '_headers', 'pagefind/pagefind.js']) {
  if (!fs.existsSync(path.join(DIST, reqFile))) {
    issues.push(`[Artifact] Missing required built file: ${reqFile}`)
  }
}
const headersTxt = fs.readFileSync(path.join(DIST, '_headers'), 'utf-8')
if (/X-Robots-Tag:\s*noindex/i.test(headersTxt)) {
  issues.push('[Headers] Forbidden X-Robots-Tag: noindex found in _headers')
}
const sitemapTxt = fs.readFileSync(path.join(DIST, 'sitemap.xml'), 'utf-8')
const sitemapUrls = [...sitemapTxt.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1])
if (INDEXABLE && sitemapUrls.length < 100) {
  issues.push(`[Sitemap] Unexpectedly low sitemap URL count: ${sitemapUrls.length}`)
}
if (sitemapUrls.some((u) => u.includes('/404') || u.includes('/search/'))) {
  issues.push('[Sitemap] 404 or /search/ leaked into sitemap.xml')
}

// Orphan page check
const inboundCounts = {}
for (const node of linkGraph) {
  for (const t of node.targets) {
    inboundCounts[t] = (inboundCounts[t] || 0) + 1
  }
}
const orphans = linkGraph
  .map((n) => n.source)
  .filter((u) => u !== '/' && u !== '/404.html' && !inboundCounts[u])

fs.writeFileSync(
  path.join(REPORTS, 'internal-link-graph.json'),
  JSON.stringify({ generatedAt: '2026-12-17', pages: linkGraph.length, orphans, graph: linkGraph }, null, 2) + '\n',
  'utf-8'
)

const reportMd = `# SEO / GEO / AEO 全站技术审计报告

- **审计时间**：2026-12-17
- **当前索引模式**：\`INDEXABLE=${INDEXABLE}\`
- **构建 HTML 页面总数**：${htmlFiles.length}
- **Sitemap 收录可索引 URL 数**：${sitemapUrls.length}
- **FAQPage JSON-LD 逐字同步检查**：共核对 ${faqChecked} 题，错位数 **${faqMismatches}**
- **图片显式 width/height 检查**：共核对 ${imgChecked} 处 \`<img>\`，缺失数 **${imgMissingDims}**
- **虚假 AggregateRating 检查**：**${fakeRatingCount}**
- **原始 ISO 时间戳泄露**：**${rawIsoDateLeaks}**
- **孤立页面数**：${orphans.length}
- **严重问题总数**：**${issues.length}**

${issues.length === 0 ? '> 全部 SEO / GEO / AEO 技术项检查通过（0 阻塞错误）。' : '## 检出问题列表\n\n' + issues.map((i) => `- ${i}`).join('\n')}
`
fs.writeFileSync(path.join(REPORTS, 'seo-geo-aeo-audit.md'), reportMd, 'utf-8')

if (issues.length > 0) {
  console.error('SEO AUDIT FAILED:\n' + issues.slice(0, 30).join('\n'))
  process.exit(1)
}
console.log(
  `SEO AUDIT PASSED: ${htmlFiles.length} pages, ${sitemapUrls.length} sitemap URLs, ${faqChecked} FAQs synced (0 mismatch), ${imgChecked} imgs with explicit dims, 0 broken links.`
)
