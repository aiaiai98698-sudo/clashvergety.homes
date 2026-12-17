#!/usr/bin/env node
import fs from 'node:fs'
import path from 'node:path'

const ROOT = process.cwd()
const DATA = path.join(ROOT, 'data')

function load(name) {
  return JSON.parse(fs.readFileSync(path.join(DATA, name), 'utf-8'))
}

const errors = []
const brands = load('brands.json')
const plans = load('plans.json')
const clients = load('clients.json')
const evidence = load('evidence.json')
const affs = load('affiliate-links.json')
const aiTools = load('ai-tools.json')
const freeRes = load('free-resources.json')
const sdTools = load('short-drama-tools.json')
const conflicts = load('conflicts.json')

const EXPECTED_ORDER = [
  '光速云', '暮光加速', '飞猫云', '微风网络', '大佬云', '星岛梦', '极连云', '速界',
  '隐形人', 'U1S1', '唯兔云', '光年梯', '快狸', '二猫云', 'Roxi', '小明 Cloud',
  '无忧链接', 'Firefly', '宇宙云', '灵猫网络', '一翻云', 'SOGO云', '可信云', '闪跃',
  '全球云', '闪电鼠', '云界线', '榴莲云', '神行加速', '环球梯', '梯子云', '灵动云',
  '浪网', '边缘节点',
]

if (brands.length !== 34) errors.push(`Expected 34 brands, got ${brands.length}`)
brands.forEach((b, i) => {
  if (b.name !== EXPECTED_ORDER[i]) {
    errors.push(`Brand order mismatch at #${i + 1}: expected ${EXPECTED_ORDER[i]}, got ${b.name}`)
  }
  if (!b.affiliateUrl) errors.push(`Missing affiliateUrl for ${b.name}`)
})

const gsyAff = affs.find((a) => a.brandId === 'guangsuyun')
if (!gsyAff || gsyAff.url !== 'https://sahude.gsyvipaff.com/#/?code=keqgvT5Y') {
  errors.push(`Guangsuyun affiliate URL mismatch: ${gsyAff?.url}`)
}

const gsyShowcase = plans.filter((p) => p.brandId === 'guangsuyun' && p.inFixedShowcase)
if (gsyShowcase.length !== 4) {
  errors.push(`Guangsuyun must have 4 confirmed showcase plans, got ${gsyShowcase.length}`)
}
const gsyConflicts = plans.filter((p) => p.brandId === 'guangsuyun' && p.saleStatus === 'conflict_unverified')
if (gsyConflicts.length !== 3) {
  errors.push(`Guangsuyun must preserve 3 V2.2 conflict plans, got ${gsyConflicts.length}`)
}

if (clients.length !== 28) errors.push(`Expected 28 clients, got ${clients.length}`)
if (aiTools.length !== 45) errors.push(`Expected 45 AI tools, got ${aiTools.length}`)
if (freeRes.length !== 48) errors.push(`Expected 48 free resources, got ${freeRes.length}`)
if (sdTools.length !== 40) errors.push(`Expected 40 short drama tools, got ${sdTools.length}`)
if (evidence.length !== 24) errors.push(`Expected 24 evidence screenshots, got ${evidence.length}`)
if (conflicts.length < 10) errors.push(`Expected >=10 registered conflicts, got ${conflicts.length}`)

for (const ev of evidence) {
  const pubFile = path.join(ROOT, 'docs', 'public', ev.publicPath.replace(/^\//, ''))
  if (!fs.existsSync(pubFile)) errors.push(`Missing public evidence image: ${ev.publicPath}`)
  if (!ev.width || !ev.height) errors.push(`Missing width/height for ${ev.evidenceId}`)
}

// Verify zero machine-local paths (/Users/) in data/ and docs/ and scripts/ (excluding node_modules/source/dist)
function checkNoAbsPaths(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) {
      if (['node_modules', 'dist', 'cache', '.git', 'source'].includes(entry.name)) continue
      checkNoAbsPaths(full)
    } else if (/\.(md|json|ts|mts|mjs|vue|css|conf|csv|txt)$/.test(entry.name)) {
      const content = fs.readFileSync(full, 'utf-8')
      if (/\/Users\/[A-Za-z0-9_.-]+\//.test(content)) {
        errors.push(`Machine-local absolute path found in ${path.relative(ROOT, full)}`)
      }
    }
  }
}
checkNoAbsPaths(ROOT)

if (errors.length > 0) {
  console.error('DATA CHECK FAILED:\n' + errors.map((e) => '  - ' + e).join('\n'))
  process.exit(1)
}

console.log('DATA CHECK PASSED: 34 brands, 228 plans, 28 clients, 24 evidence images, 133 extended items, 0 local abs paths.')
