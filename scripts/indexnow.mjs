#!/usr/bin/env node
/**
 * Safe IndexNow submission script.
 * Runs in --dry-run mode by default; only sends live POST to api.indexnow.org when invoked with --submit and INDEXNOW_KEY.
 */
import fs from 'node:fs'
import path from 'node:path'

const ROOT = process.cwd()
const SITEMAP = path.join(ROOT, 'docs', '.vitepress', 'dist', 'sitemap.xml')
const INDEXABLE = process.env.INDEXABLE !== 'false'
const isSubmit = process.argv.includes('--submit')
const key = (process.env.INDEXNOW_KEY || '').trim()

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

if (!isSubmit) {
  console.log(`[IndexNow DRY-RUN] Ready to notify ${urls.length} canonical URLs. Sample:`, urls.slice(0, 5))
  process.exit(0)
}
if (!key) {
  console.error('INDEXNOW_KEY environment variable is required for --submit.')
  process.exit(1)
}

const payload = {
  host: 'clashvergety.homes',
  key,
  keyLocation: `https://clashvergety.homes/${key}.txt`,
  urlList: urls,
}

const res = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify(payload),
})
const bodyText = await res.text()
console.log(`[IndexNow SUBMIT] HTTP ${res.status} (${urls.length} URLs)${bodyText ? ' | ' + bodyText.slice(0, 200) : ''}`)
if (res.status !== 200 && res.status !== 202) {
  process.exit(1)
}
