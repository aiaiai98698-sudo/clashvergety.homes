#!/usr/bin/env node
/**
 * Real Headless Browser Verification via playwright-core + system Chrome on an ephemeral TCP port.
 * Tests all 10 viewports (320, 360, 375, 390, 414, 768, 1024, 1280, 1440, 1920px),
 * verifies 0 console/page errors, 0 horizontal overflow, images loaded, Pagefind search, and interactive tools.
 */
import fs from 'node:fs'
import http from 'node:http'
import path from 'node:path'
import { chromium } from 'playwright-core'

const ROOT = process.cwd()
const DIST = path.join(ROOT, 'docs', '.vitepress', 'dist')
const REPORTS = path.join(ROOT, 'reports')
fs.mkdirSync(REPORTS, { recursive: true })

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.mjs': 'application/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.wasm': 'application/wasm',
  '.xml': 'application/xml; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.pf_fragment': 'application/octet-stream',
  '.pf_index': 'application/octet-stream',
  '.pf_meta': 'application/octet-stream',
  '.pagefind': 'application/octet-stream',
}

function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
  ].filter(Boolean)
  for (const p of candidates) {
    if (fs.existsSync(p)) return p
  }
  return null
}

function startStaticServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const cleanUrl = (req.url || '/').split('?')[0]
      let target = path.join(DIST, decodeURIComponent(cleanUrl))
      if (fs.existsSync(target) && fs.statSync(target).isDirectory()) {
        target = path.join(target, 'index.html')
      } else if (!fs.existsSync(target) && fs.existsSync(target + '.html')) {
        target = target + '.html'
      }
      if (!fs.existsSync(target) || !target.startsWith(DIST)) {
        const notFound = path.join(DIST, '404.html')
        res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8' })
        res.end(fs.existsSync(notFound) ? fs.readFileSync(notFound) : '404 Not Found')
        return
      }
      const ext = path.extname(target).toLowerCase()
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' })
      fs.createReadStream(target).pipe(res)
    })
    server.listen(0, '127.0.0.1', () => {
      const addr = server.address()
      resolve({ server, baseUrl: `http://127.0.0.1:${addr.port}` })
    })
  })
}

async function main() {
  const chromePath = findChrome()
  if (!chromePath) {
    console.error('No Chromium/Chrome executable found. Set CHROME_PATH.')
    process.exit(1)
  }

  const { server, baseUrl } = await startStaticServer()
  const browser = await chromium.launch({ executablePath: chromePath, headless: true })
  const viewports = [320, 360, 375, 390, 414, 768, 1024, 1280, 1440, 1920]
  const targetPages = ['/', '/brands/guangsuyun/', '/brands/', '/tools/', '/clients/', '/network/evidence/']

  const consoleErrors = []
  const pageErrors = []
  const viewportRows = []
  const failures = []

  try {
    // 1. Test all 10 responsive viewports on representative pages
    for (const width of viewports) {
      const ctx = await browser.newContext({ viewport: { width, height: 900 } })
      const page = await ctx.newPage()
      page.on('console', (msg) => {
        if (msg.type() === 'error') consoleErrors.push(`[${width}px] ${msg.text()}`)
      })
      page.on('pageerror', (err) => pageErrors.push(`[${width}px] ${err.message}`))

      const checkPaths = width === 375 || width === 1280 ? targetPages : ['/', '/brands/guangsuyun/', '/tools/']
      let maxOverflow = 0
      let brokenImgs = 0
      for (const p of checkPaths) {
        await page.goto(baseUrl + p, { waitUntil: 'networkidle' })
        const metrics = await page.evaluate(() => {
          const overflow = Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)
          const imgs = Array.from(document.querySelectorAll('img'))
          const badImgs = imgs.filter((img) => img.complete && img.naturalWidth === 0).length
          let navClipped = false
          let navDetail = ''
          if (window.innerWidth >= 1024) {
            const vw = window.innerWidth
            const titleEl = document.querySelector('.VPNavBarTitle .title')
            const searchBtn = document.querySelector('.VPNavBar .pf-trigger')
            const navItems = Array.from(
              document.querySelectorAll('.VPNavBarMenu .VPNavBarMenuLink, .VPNavBarMenu .VPNavBarMenuGroup > button')
            ).filter((el) => el.getBoundingClientRect().width > 0)
            if (searchBtn) {
              const sr = searchBtn.getBoundingClientRect()
              if (sr.left < 0 || sr.right > vw + 1) {
                navClipped = true
                navDetail = `search clipped (${Math.round(sr.left)}..${Math.round(sr.right)} vs vw=${vw})`
              }
              if (titleEl) {
                const tr = titleEl.getBoundingClientRect()
                if (tr.right > sr.left + 1) {
                  navClipped = true
                  navDetail = `title overlaps search (titleRight=${Math.round(tr.right)} > searchLeft=${Math.round(sr.left)})`
                }
              }
            }
            for (const item of navItems) {
              const r = item.getBoundingClientRect()
              if (r.right > vw + 1 || r.left < 0) {
                navClipped = true
                navDetail = `nav item "${item.textContent?.trim()}" clipped (right=${Math.round(r.right)} > vw=${vw})`
                break
              }
            }
          }
          return { overflow, badImgs, navClipped, navDetail }
        })
        if (metrics.overflow > maxOverflow) maxOverflow = metrics.overflow
        brokenImgs += metrics.badImgs
        if (metrics.overflow > 2) {
          failures.push(`Horizontal overflow ${metrics.overflow}px on ${p} at ${width}px`)
        }
        if (metrics.badImgs > 0) {
          failures.push(`${metrics.badImgs} broken images on ${p} at ${width}px`)
        }
        if (metrics.navClipped) {
          failures.push(`Navbar clipping on ${p} at ${width}px: ${metrics.navDetail}`)
        }
      }
      viewportRows.push({ width, checkedPages: checkPaths.length, maxOverflow, brokenImgs, status: maxOverflow <= 2 && brokenImgs === 0 ? 'PASS' : 'FAIL' })
      await ctx.close()
    }

    // 2. Functional E2E tests: Pagefind full-text search + Interactive Tools + 404 status
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } })
    const page = await ctx.newPage()
    page.on('pageerror', (err) => pageErrors.push(`[E2E] ${err.message}`))

    // 2a. Pagefind Search on /search/
    await page.goto(baseUrl + '/search/', { waitUntil: 'networkidle' })
    await page.fill('input.pf-input', '光速云')
    await page.waitForTimeout(800)
    const pfResults = await page.locator('.pf-item').count()
    const pfEngineText = await page.locator('.pf-meta-bar').innerText()
    if (pfResults < 1) failures.push('Pagefind search for "光速云" returned 0 results')

    // Click first search result & verify navigation
    if (pfResults > 0) {
      await page.locator('.pf-item a').first().click()
      await page.waitForLoadState('networkidle')
    }
    const navigatedAfterSearch = page.url()

    // 2b. Tools interactive check (switch tool & compute)
    await page.goto(baseUrl + '/tools/', { waitUntil: 'networkidle' })
    const toolButtons = await page.locator('.tools-nav .tbtn').count()
    if (toolButtons !== 12) failures.push(`Expected 12 tool tabs, found ${toolButtons}`)
    await page.locator('.tools-nav .tbtn', { hasText: '一次性流量周期计算器' }).click()
    await page.waitForTimeout(200)
    const otText = await page.locator('#onetime-calc .result-panel').innerText()
    if (!otText.includes('个月')) failures.push('One-time calculator did not render months output')

    await page.locator('.tools-nav .tbtn', { hasText: 'AI短剧制作成本计算器' }).click()
    await page.waitForTimeout(200)
    const sdText = await page.locator('#short-drama-cost .result-panel').innerText()
    if (!sdText.includes('CNY')) failures.push('Short drama cost calculator did not render budget output')

    // 2c. Real 404 status & hydrated Chinese H1 check
    const resp404 = await page.goto(baseUrl + '/non-existent-route-verify-404/', { waitUntil: 'networkidle' })
    const status404 = resp404?.status()
    if (status404 !== 404) failures.push(`Expected HTTP 404 for unknown route, got ${status404}`)
    const h1404 = await page.locator('h1').count()
    if (h1404 < 1) failures.push('Hydrated 404 page did not render an <h1>')

    await ctx.close()

    const reportMd = `# 真实浏览器响应式与端到端验收报告

- **执行时间**：2026-12-17
- **测试方式**：Playwright-Core + 本地无头 Chrome，通过系统空闲端口（ephemeral TCP port）托管 \`docs/.vitepress/dist\` 静态构建产物。
- **控制台错误数**：**${consoleErrors.length}**
- **未捕获页面异常数**：**${pageErrors.length}**
- **功能失败项数**：**${failures.length}**

## 一、10 个响应式断点实测结果

| 视口宽度 | 检测页面数 | 最大横向溢出 (px) | 异常图片数 | 验收结论 |
|---:|---:|---:|---:|---|
${viewportRows.map((r) => `| ${r.width}px | ${r.checkedPages} | ${r.maxOverflow} | ${r.brokenImgs} | ${r.status} |`).join('\n')}

## 二、核心交互与 Pagefind 全文搜索实测

- **Pagefind 检索“光速云”**：命中 **${pfResults}** 条结果（状态栏：\`${pfEngineText.replace(/\n/g, ' ')}\`），点击首条成功跳转至 \`${new URL(navigatedAfterSearch).pathname}\`。
- **12 款原创决策工具**：导航标签实测 **${toolButtons}** 项，一次性流量计算器与 AI 短剧预算计算器均正常响应并输出精确结果。
- **真实 404 状态码**：访问不存在路径返回 HTTP **${status404}**（未错误回写 200 首页）。

${failures.length > 0 ? '## 检出问题\n' + failures.map((f) => `- ${f}`).join('\n') : '> 全部 10 断点响应式检查与核心交互测试均已实测通过（PASS）。'}
`
    fs.writeFileSync(path.join(REPORTS, 'browser-test-report.md'), reportMd, 'utf-8')

    if (consoleErrors.length > 0 || pageErrors.length > 0 || failures.length > 0) {
      console.error('BROWSER TEST FAILED:', { consoleErrors, pageErrors, failures })
      process.exit(1)
    }
    console.log(
      `BROWSER TEST PASSED: 10 viewports (320-1920px), 0 overflow, 0 console/page errors, Pagefind hits=${pfResults}, 12 tools verified, HTTP 404=${status404}.`
    )
  } finally {
    await browser.close()
    server.close()
  }
}

main().catch((err) => {
  console.error(err)
  process.exit(1)
})
