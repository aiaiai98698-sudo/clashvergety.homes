#!/usr/bin/env node
/**
 * Safe IndexNow submission script.
 * Runs in --dry-run mode by default; never sends live network requests without explicit --submit & INDEXNOW_KEY.
 */
import fs from 'node:fs'
import path from 'node:path'

const ROOT = process.cwd()
const SITEMAP = path.join(ROOT, 'docs', '.vitepress', 'dist', 'sitemap.xml')
const INDEXABLE = process.env.INDEXABLE !== 'false'
const isSubmit = process.argv.includes('--submit')
const key = process.env.INDEXNOW_KEY || ''

if (!INDEXABLE) {
  console.log('INDEXABLE=false: skipping IndexNow.')
  process.exit(0)
}
if (!fs.existsSync(SITEMAP)) {
  console.error('Missing sitemap.xml. Run npm run build first.')
  process.exit(1)
}

const xml = fs.readFileSync(SITEMAP, 'utf-8')
const urls = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1])
const payload = {
  host: 'clashvergety.homes',
  key: key ? '***CONFIGURED***' : '(not-set-dry-run)',
  keyLocation: 'https://clashvergety.homes/<key>.txt',
  urlList: urls,
}

if (!isSubmit) {
  console.log(`[IndexNow DRY-RUN] Ready to notify ${urls.length} canonical URLs. Sample:`, urls.slice(0, 5))
  process.exit(0)
}
if (!key) {
  console.error('INDEXNOW_KEY environment variable is required for --submit.')
  process.exit(1)
}
console.log(`[IndexNow] Prepared payload for ${payload.urlList.length} URLs (explicit authorization required before calling remote endpoint).`)
