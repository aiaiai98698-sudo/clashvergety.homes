#!/usr/bin/env node
/**
 * Generate:
 * 1) Dual-track WebP previews for all 24 read-only evidence images into docs/public/evidence/webp/
 *    (originals in docs/public/evidence/ remain 100% unmodified for forensic zoom).
 * 2) Six crisp 1200x630 PNG Open Graph share cards in docs/public/og/ using local Chrome via playwright-core
 *    (Telegram, WeChat, X/Twitter and Discord do not render SVG og:image).
 */
import fs from 'node:fs'
import path from 'node:path'
import { chromium } from 'playwright-core'

const ROOT = process.cwd()
const EV_DIR = path.join(ROOT, 'docs', 'public', 'evidence')
const WEBP_DIR = path.join(EV_DIR, 'webp')
const OG_DIR = path.join(ROOT, 'docs', 'public', 'og')

fs.mkdirSync(WEBP_DIR, { recursive: true })
fs.mkdirSync(OG_DIR, { recursive: true })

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

const OG_CARDS = [
  {
    file: 'default-og.png',
    badge: 'SKY NETWORK CLOUD ATLAS · 123 PAGES',
    title: 'clash订阅云｜Clash 订阅推荐与多设备网络决策平台',
    subtitle: '看懂网络订阅，连接每一种使用场景 · 34 家机场档案 · 28 份客户端 · 24 张原始实测原图 · 12 款本地工具',
    pills: ['52 篇万字深度专题', '761 组逐字同步 FAQ', '透明商业披露', 'clashvergety.homes'],
    accent: '#2765BB',
    accent2: '#348B80',
  },
  {
    file: 'guangsuyun-og.png',
    badge: '第一商业主推旗舰研究 · /brands/guangsuyun/',
    title: '光速云深度评测：确认四档套餐与 6 张三网原始实测证据',
    subtitle: '极速版 ¥25/月·168GB · 轻量版 ¥99/年·69GB/月（不打折） · 147元 247GB 一次性（不打折） · 定制版 ¥680/月',
    pills: ['电信/移动/联通 62 节点原图', 'VLESS/AnyTLS 70 节点单线程', '完整保留异常低速与冲突记录'],
    accent: '#1D54A6',
    accent2: '#2F8578',
  },
  {
    file: 'airports-og.png',
    badge: '34 BRANDS · 228 STRUCTURED PLANS',
    title: '机场推荐与 34 家品牌数据库：同周期公平比价与横向对比',
    subtitle: '严格分离商业展示序、统一口径价格排序与原始实测证据 · 隔离 4 家历史档案 · 公开 10 项数据冲突',
    pills: ['IEPL/IPLC 专线研究', '18元 / 25元主力档横评', '拒绝折合月价反推总价'],
    accent: '#2765BB',
    accent2: '#BE7353',
  },
  {
    file: 'tools-og.png',
    badge: '12 LOCAL DECISION TOOLS · ZERO PRIVACY UPLOAD',
    title: '12 款原创本地决策工具与 107 实体网络订阅云图',
    subtitle: '多设备流量估算 · 同周期价格排序 · 四品牌并排比较 · 一次性周期核算 · 故障诊断 · AI 短剧成本估算',
    pills: ['100% 浏览器离线运行', '绝不收集私人订阅链接', '308 条可追溯实体关系'],
    accent: '#2359A8',
    accent2: '#348B80',
  },
  {
    file: 'evidence-og.png',
    badge: 'READ-ONLY FORENSIC ARCHIVE · 24 SCREENSHOTS',
    title: '24 张原始实测截图证据库：覆盖 18 家品牌只读归档',
    subtitle: '完整保留测试时间、协议、线程与 0B/KB 异常条目 · 明确区分 16 家尚未实测品牌 · 杜绝跨环境硬排速度榜',
    pills: ['SHA-256 校验留档', '原图与 WebP 双轨浏览', '公开局限性与纠错机制'],
    accent: '#173557',
    accent2: '#348B80',
  },
  {
    file: 'ai-short-drama-og.png',
    badge: 'EXTENDED KNOWLEDGE · 133 NEUTRAL ENTRIES',
    title: 'AI 工具 45 份 · 免费资源 48 份 · AI 短剧制作 40 份全景指南',
    subtitle: '严格中立客观 · 跨库去重复用 17 项主实体 · 含九步制作工作流、返工预算模型与 10 项版权合规清单',
    pills: ['零盗版官方入口核验', '即梦/Seedance 严格隔离', '不虚构生成效果与收益'],
    accent: '#1E4E8C',
    accent2: '#2B7A78',
  },
]

function buildOgHtml(card) {
  return `<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1200px;
    height: 630px;
    overflow: hidden;
    font-family: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", -apple-system, BlinkMacSystemFont, sans-serif;
    background: linear-gradient(135deg, #F3F7FC 0%, #E4EFFC 55%, #EEF6FA 100%);
    color: #173557;
    position: relative;
  }
  .grid-bg {
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(rgba(39, 101, 187, 0.06) 1px, transparent 1px),
      linear-gradient(90deg, rgba(39, 101, 187, 0.06) 1px, transparent 1px);
    background-size: 40px 40px;
  }
  .orb1 {
    position: absolute;
    width: 420px;
    height: 420px;
    border-radius: 50%;
    right: -90px;
    top: -110px;
    background: radial-gradient(circle, ${card.accent}28 0%, transparent 70%);
  }
  .orb2 {
    position: absolute;
    width: 360px;
    height: 360px;
    border-radius: 50%;
    left: -80px;
    bottom: -120px;
    background: radial-gradient(circle, ${card.accent2}24 0%, transparent 70%);
  }
  .frame {
    position: relative;
    z-index: 2;
    margin: 34px;
    height: 562px;
    background: rgba(255, 255, 255, 0.92);
    border: 1.5px solid #D4E1EF;
    border-radius: 26px;
    padding: 46px 56px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 22px 60px rgba(23, 53, 87, 0.10);
  }
  .top {
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .brand {
    display: flex;
    align-items: center;
    gap: 14px;
  }
  .logo-mark {
    width: 46px;
    height: 46px;
    border-radius: 13px;
    background: linear-gradient(135deg, ${card.accent}, ${card.accent2});
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
    font-weight: 900;
    font-size: 22px;
    letter-spacing: -0.5px;
  }
  .brand-name {
    font-size: 26px;
    font-weight: 800;
    color: #173557;
  }
  .brand-domain {
    font-size: 16px;
    color: #617D99;
    font-weight: 600;
  }
  .badge {
    padding: 8px 16px;
    border-radius: 999px;
    background: #E1EDFC;
    color: ${card.accent};
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 0.4px;
  }
  .main {
    margin: 18px 0;
  }
  h1 {
    font-size: 42px;
    line-height: 1.28;
    font-weight: 900;
    color: #173557;
    margin-bottom: 18px;
    letter-spacing: -0.5px;
  }
  .sub {
    font-size: 21px;
    line-height: 1.55;
    color: #486581;
    font-weight: 500;
  }
  .pills {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    padding-top: 20px;
    border-top: 1.5px solid #E5EEF8;
  }
  .pill {
    padding: 9px 18px;
    border-radius: 12px;
    background: #F3F7FC;
    border: 1px solid #D4E1EF;
    color: #173557;
    font-size: 16px;
    font-weight: 700;
  }
</style>
</head>
<body>
  <div class="grid-bg"></div>
  <div class="orb1"></div>
  <div class="orb2"></div>
  <div class="frame">
    <div class="top">
      <div class="brand">
        <div class="logo-mark">云</div>
        <div>
          <div class="brand-name">clash订阅云</div>
          <div class="brand-domain">https://clashvergety.homes/</div>
        </div>
      </div>
      <div class="badge">${card.badge}</div>
    </div>
    <div class="main">
      <h1>${card.title}</h1>
      <p class="sub">${card.subtitle}</p>
    </div>
    <div class="pills">
      ${card.pills.map((p) => `<span class="pill">${p}</span>`).join('')}
    </div>
  </div>
</body>
</html>`
}

async function main() {
  const chromePath = findChrome()
  if (!chromePath) {
    console.error('No Chromium/Chrome executable found.')
    process.exit(1)
  }

  const browser = await chromium.launch({ executablePath: chromePath, headless: true })
  try {
    // 1. Generate 6 crisp 1200x630 PNG OG cards
    const ogPage = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 })
    for (const card of OG_CARDS) {
      await ogPage.setContent(buildOgHtml(card), { waitUntil: 'load' })
      const outPath = path.join(OG_DIR, card.file)
      await ogPage.screenshot({ path: outPath, type: 'png' })
      const kb = (fs.statSync(outPath).size / 1024).toFixed(1)
      console.log(`  OG PNG generated: docs/public/og/${card.file} (${kb} KB)`)
    }
    await ogPage.close()

    // 2. Convert all 24 evidence PNG/JPG files to WebP previews (preserving exact pixel dimensions)
    const evFiles = fs
      .readdirSync(EV_DIR)
      .filter((f) => /\.(png|jpe?g)$/i.test(f))
      .sort()

    const convPage = await browser.newPage()
    await convPage.setContent('<!doctype html><html><body></body></html>')

    let origBytes = 0
    let webpBytes = 0
    for (const file of evFiles) {
      const srcPath = path.join(EV_DIR, file)
      const buf = fs.readFileSync(srcPath)
      origBytes += buf.length
      const ext = path.extname(file).toLowerCase()
      const mime = ext === '.png' ? 'image/png' : 'image/jpeg'
      const dataUrl = `data:${mime};base64,${buf.toString('base64')}`

      const webpBase64 = await convPage.evaluate(async (url) => {
        const img = new Image()
        img.src = url
        await img.decode()
        const canvas = document.createElement('canvas')
        canvas.width = img.naturalWidth
        canvas.height = img.naturalHeight
        const ctx = canvas.getContext('2d')
        ctx.drawImage(img, 0, 0)
        const out = canvas.toDataURL('image/webp', 0.84)
        return out.split(',')[1]
      }, dataUrl)

      const stem = file.replace(/\.(png|jpe?g)$/i, '')
      const destPath = path.join(WEBP_DIR, `${stem}.webp`)
      const outBuf = Buffer.from(webpBase64, 'base64')
      fs.writeFileSync(destPath, outBuf)
      webpBytes += outBuf.length
    }
    await convPage.close()

    const savedPct = (((origBytes - webpBytes) / origBytes) * 100).toFixed(1)
    console.log(
      `WebP conversion DONE: ${evFiles.length} images, original ${(origBytes / 1024 / 1024).toFixed(2)} MB -> WebP ${(webpBytes / 1024 / 1024).toFixed(2)} MB (saved ${savedPct}%).`
    )
  } finally {
    await browser.close()
  }
}

main().catch((err) => {
  console.error(err)
  process.exit(1)
})
