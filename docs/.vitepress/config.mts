import { defineConfig, type HeadConfig } from 'vitepress'
import fs from 'node:fs'
import path from 'node:path'

const SITE_URL = 'https://clashvergety.homes'
const SITE_NAME = 'clash订阅云'
const INDEXABLE = process.env.INDEXABLE !== 'false'

// Load structured brand & client slugs for sidebar links
const dataDir = path.resolve(process.cwd(), 'data')
const brands = JSON.parse(fs.readFileSync(path.join(dataDir, 'brands.json'), 'utf-8')) as Array<{
  brandId: string
  name: string
  order: number
  tier: string
  canonicalUrl: string
}>
const clients = JSON.parse(fs.readFileSync(path.join(dataDir, 'clients.json'), 'utf-8')) as Array<{
  clientId: string
  name: string
  canonicalUrl: string
}>

function buildVerificationTags(): HeadConfig[] {
  const tags: HeadConfig[] = []
  if (process.env.SITE_VERIFY_GOOGLE) {
    tags.push(['meta', { name: 'google-site-verification', content: process.env.SITE_VERIFY_GOOGLE }])
  }
  if (process.env.SITE_VERIFY_BING) {
    tags.push(['meta', { name: 'msvalidate.01', content: process.env.SITE_VERIFY_BING }])
  }
  if (process.env.SITE_VERIFY_BAIDU) {
    tags.push(['meta', { name: 'baidu-site-verification', content: process.env.SITE_VERIFY_BAIDU }])
  }
  if (process.env.SITE_VERIFY_SHENMA) {
    tags.push(['meta', { name: 'shenma-site-verification', content: process.env.SITE_VERIFY_SHENMA }])
  }
  return tags
}

function toCanonicalPath(relativePath: string): string {
  if (relativePath === 'index.md') return '/'
  if (relativePath === '404.md') return '/404.html'
  let p = '/' + relativePath.replace(/\\/g, '/')
  if (p.endsWith('/index.md')) {
    p = p.slice(0, -'index.md'.length)
  } else if (p.endsWith('.md')) {
    p = p.slice(0, -'.md'.length) + '.html'
  }
  return p
}

export default defineConfig({
  lang: 'zh-CN',
  title: SITE_NAME,
  titleTemplate: ':title｜clash订阅云',
  description: 'clash订阅云聚焦 Clash 订阅服务、机场推荐、多设备兼容、网络线路协议研究与透明消费决策。',
  appearance: false,
  lastUpdated: false,
  ignoreDeadLinks: false,

  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' }],
    ['meta', { name: 'theme-color', content: '#2765BB' }],
    ['meta', { property: 'og:site_name', content: SITE_NAME }],
    ['meta', { property: 'og:locale', content: 'zh_CN' }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ['link', { rel: 'alternate', type: 'application/rss+xml', title: `${SITE_NAME} RSS`, href: '/rss.xml' }],
    ...buildVerificationTags(),
  ],

  vite: {
    build: {
      chunkSizeWarningLimit: 500,
      rollupOptions: {
        output: {
          manualChunks(id) {
            if (id.includes('/data/geo-question-bank.json')) return 'data-geo'
            if (id.includes('/data/entity-relationship-map.json')) return 'data-graph'
            if (id.includes('/data/ai-tools.json') || id.includes('/data/free-resources.json') || id.includes('/data/short-drama-tools.json')) return 'data-extended'
            if (id.includes('/data/brands.json') || id.includes('/data/plans.json') || id.includes('/data/clients.json') || id.includes('/data/evidence.json') || id.includes('/data/conflicts.json')) return 'data-core'
          },
        },
      },
    },
  },

  markdown: {
    config(md) {
      const defaultRender =
        md.renderer.rules.link_open ||
        function (tokens, idx, options, _env, self) {
          return self.renderToken(tokens, idx, options)
        }
      md.renderer.rules.link_open = (tokens, idx, options, env, self) => {
        const hrefIndex = tokens[idx].attrIndex('href')
        if (hrefIndex >= 0) {
          const href = tokens[idx].attrs?.[hrefIndex]?.[1] || ''
          if (/^https?:\/\//i.test(href) && !href.startsWith(SITE_URL)) {
            const isAff = /aff\.|code=|roxi123\.us|xiaomingtg\.com/i.test(href)
            tokens[idx].attrSet('target', '_blank')
            tokens[idx].attrSet('rel', isAff ? 'nofollow sponsored noopener' : 'noopener noreferrer')
          }
        }
        return defaultRender(tokens, idx, options, env, self)
      }
    },
  },

  transformHead({ pageData }) {
    const heads: HeadConfig[] = []
    const canonicalPath = toCanonicalPath(pageData.relativePath)
    const canonicalUrl = `${SITE_URL}${canonicalPath}`
    const fm = pageData.frontmatter || {}
    const isNoIndexPage =
      !INDEXABLE ||
      fm.noindex === true ||
      pageData.relativePath === '404.md' ||
      canonicalPath.startsWith('/search/')

    heads.push(['link', { rel: 'canonical', href: canonicalUrl }])
    heads.push(['meta', { name: 'robots', content: isNoIndexPage ? 'noindex, nofollow' : 'index, follow' }])

    const pageTitle = fm.seoTitle || pageData.title || SITE_NAME
    const pageDesc = fm.description || pageData.description || 'clash订阅云：看懂网络订阅，连接每一种使用场景。'
    const ogFile =
      canonicalPath.startsWith('/brands/guangsuyun')
        ? 'guangsuyun-og.png'
        : canonicalPath.startsWith('/airports') || canonicalPath.startsWith('/brands') || canonicalPath.startsWith('/plans')
          ? 'airports-og.png'
          : canonicalPath.startsWith('/tools')
            ? 'tools-og.png'
            : canonicalPath.startsWith('/network/evidence')
              ? 'evidence-og.png'
              : canonicalPath.startsWith('/ai') || canonicalPath.startsWith('/resources')
                ? 'ai-short-drama-og.png'
                : 'default-og.png'
    const ogImageUrl = `${SITE_URL}/og/${ogFile}`
    heads.push(['meta', { property: 'og:title', content: pageTitle }])
    heads.push(['meta', { property: 'og:description', content: pageDesc }])
    heads.push(['meta', { property: 'og:url', content: canonicalUrl }])
    heads.push(['meta', { property: 'og:type', content: canonicalPath === '/' ? 'website' : 'article' }])
    heads.push(['meta', { property: 'og:image', content: ogImageUrl }])
    heads.push(['meta', { property: 'og:image:width', content: '1200' }])
    heads.push(['meta', { property: 'og:image:height', content: '630' }])
    heads.push(['meta', { name: 'twitter:title', content: pageTitle }])
    heads.push(['meta', { name: 'twitter:description', content: pageDesc }])
    heads.push(['meta', { name: 'twitter:image', content: ogImageUrl }])

    // Build semantic JSON-LD graph
    const graph: Record<string, unknown>[] = [
      {
        '@type': 'Organization',
        '@id': `${SITE_URL}/#organization`,
        name: SITE_NAME,
        url: `${SITE_URL}/`,
        logo: `${SITE_URL}/brand/logo.svg`,
        sameAs: ['https://t.me/XXFF555333'],
      },
      {
        '@type': 'WebSite',
        '@id': `${SITE_URL}/#website`,
        url: `${SITE_URL}/`,
        name: SITE_NAME,
        inLanguage: 'zh-CN',
        publisher: { '@id': `${SITE_URL}/#organization` },
      },
    ]

    const schemaType = fm.schemaType || (canonicalPath === '/' ? 'CollectionPage' : 'Article')
    if (canonicalPath !== '/404.html') {
      const pageNode: Record<string, unknown> = {
        '@type': schemaType,
        '@id': `${canonicalUrl}#main`,
        url: canonicalUrl,
        name: pageTitle,
        headline: fm.h1 || pageTitle,
        description: pageDesc,
        inLanguage: 'zh-CN',
        isPartOf: { '@id': `${SITE_URL}/#website` },
      }
      if (schemaType === 'Article' || schemaType === 'TechArticle') {
        pageNode.author = { '@id': `${SITE_URL}/#organization` }
        pageNode.publisher = { '@id': `${SITE_URL}/#organization` }
        if (fm.datePublished) pageNode.datePublished = String(fm.datePublished).slice(0, 10)
        if (fm.dateModified) pageNode.dateModified = String(fm.dateModified).slice(0, 10)
      }
      graph.push(pageNode)

      // BreadcrumbList
      const segments = canonicalPath.split('/').filter(Boolean)
      const crumbItems: Record<string, unknown>[] = [
        { '@type': 'ListItem', position: 1, name: SITE_NAME, item: `${SITE_URL}/` },
      ]
      let acc = ''
      segments.forEach((seg, idx) => {
        acc += `/${seg}`
        const isLast = idx === segments.length - 1
        crumbItems.push({
          '@type': 'ListItem',
          position: idx + 2,
          name: isLast ? (fm.breadcrumbTitle || pageData.title || seg) : seg,
          item: `${SITE_URL}${acc}/`,
        })
      })
      graph.push({
        '@type': 'BreadcrumbList',
        itemListElement: crumbItems,
      })

      // FAQPage JSON-LD synced verbatim with visible <h3> Q&As defined in frontmatter.faqItems
      if (Array.isArray(fm.faqItems) && fm.faqItems.length > 0) {
        graph.push({
          '@type': 'FAQPage',
          mainEntity: fm.faqItems.map((item: { q: string; a: string }) => ({
            '@type': 'Question',
            name: item.q,
            acceptedAnswer: {
              '@type': 'Answer',
              text: item.a,
            },
          })),
        })
      }
    }

    heads.push([
      'script',
      { type: 'application/ld+json' },
      JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }),
    ])

    return heads
  },

  themeConfig: {
    logo: { src: '/brand/logo.svg', alt: 'clash订阅云', width: 140, height: 32 },
    siteTitle: false,
    outline: {
      level: [2, 3],
      label: '本页阅读目录',
    },
    docFooter: {
      prev: '上一篇',
      next: '下一篇',
    },
    returnToTopLabel: '返回顶部',
    sidebarMenuLabel: '栏目导航',
    darkModeSwitchLabel: '外观',

    nav: [
      {
        text: '机场推荐',
        items: [
          { text: '综合机场推荐总览', link: '/airports/' },
          { text: '全部 34 家品牌数据库', link: '/brands/' },
          { text: '光速云旗舰深度评测（第一主推）', link: '/brands/guangsuyun/' },
          { text: '稳定与专线机场研究', link: '/airports/iepl-iplc/' },
          { text: '高性价比与低预算机场', link: '/airports/budget/' },
          { text: '大流量与备用机场研究', link: '/airports/high-traffic-backup/' },
          { text: '品牌横向比较合集', link: '/airports/comparisons/' },
        ],
      },
      {
        text: 'Clash订阅',
        items: [
          { text: 'Clash 订阅全指南', link: '/subscriptions/' },
          { text: '订阅格式（YAML / JSON / URI）', link: '/subscriptions/formats/' },
          { text: '自研客户端 vs 第三方通用订阅', link: '/subscriptions/custom-vs-third-party/' },
          { text: '订阅管理与安全规范', link: '/subscriptions/management/' },
        ],
      },
      {
        text: '设备场景',
        items: [
          { text: '多设备场景总览', link: '/devices/' },
          { text: '手机+电脑多设备共用研究', link: '/devices/multi-device/' },
          { text: 'Windows 电脑订阅专题', link: '/devices/windows/' },
          { text: 'macOS 电脑订阅专题', link: '/devices/macos/' },
          { text: 'Android 手机订阅专题', link: '/devices/android/' },
          { text: 'iPhone 与 iPad 订阅专题', link: '/devices/ios/' },
          { text: 'Linux 桌面与终端专题', link: '/devices/linux/' },
          { text: 'OpenWrt 路由器与家庭网络', link: '/devices/router/' },
        ],
      },
      {
        text: '套餐研究',
        items: [
          { text: '月付 / 年付 / 不限时消费研究', link: '/plans/' },
          { text: '低预算与学生套餐分析', link: '/plans/budget/' },
          { text: '不限时一次性流量套餐专题', link: '/plans/one-time/' },
          { text: '大流量与多端团队套餐', link: '/plans/large-traffic/' },
          { text: '历史价格与优惠核查', link: '/plans/price-history/' },
        ],
      },
      {
        text: '网络观测',
        items: [
          { text: '网络观测与性能研究总览', link: '/network/' },
          { text: 'IEPL / IPLC / BGP / 直连线路解析', link: '/network/routes/' },
          { text: 'VLESS / SS / Trojan / Hysteria 2 协议', link: '/network/protocols/' },
          { text: '全球节点地区与 IP 类型研究', link: '/network/regions/' },
          { text: '24 张原始实测截图证据库', link: '/network/evidence/' },
        ],
      },
      {
        text: '客户端',
        items: [
          { text: '28 份客户端完整数据库', link: '/clients/' },
          { text: 'Clash Verge Rev 专题', link: '/clients/clash-verge-rev/' },
          { text: 'FlClash 跨平台客户端', link: '/clients/flclash/' },
          { text: 'v2rayN 桌面多核心客户端', link: '/clients/v2rayn/' },
          { text: 'Shadowrocket iOS 客户端', link: '/clients/shadowrocket/' },
          { text: 'OpenClash 软路由客户端', link: '/clients/openclash/' },
        ],
      },
      {
        text: '教程与风险',
        items: [
          { text: '教程百科与故障排查总览', link: '/guides/' },
          { text: '订阅更新失败与节点超时排查', link: '/guides/troubleshooting/' },
          { text: '系统代理、TUN 与 DNS 原理', link: '/guides/tun-dns/' },
          { text: 'AI 办公与流媒体网络条件研究', link: '/guides/ai-office-network/' },
          { text: 'VPN、加速器与机场代理区别', link: '/guides/vpn-vs-proxy/' },
          { text: '风险档案与消费避坑指南', link: '/risk/' },
          { text: '数据冲突与待核实台账', link: '/risk/conflicts/' },
        ],
      },
      {
        text: '实用工具',
        link: '/tools/',
      },
      {
        text: '知识资源',
        items: [
          { text: 'AI 工具知识库（45 份）', link: '/ai/' },
          { text: 'AI 短剧与 AI 漫剧制作专题（40 份）', link: '/ai/short-drama/' },
          { text: '免费资源分享库（48 份）', link: '/resources/' },
          { text: '站内全文搜索', link: '/search/' },
        ],
      },
    ],

    sidebar: {
      '/airports/': [
        {
          text: '机场推荐与专题研究',
          items: [
            { text: '综合机场推荐总览', link: '/airports/' },
            { text: '全部 34 家品牌数据库', link: '/brands/' },
            { text: '光速云旗舰深评（主推）', link: '/brands/guangsuyun/' },
            { text: 'IEPL / IPLC 专线机场研究', link: '/airports/iepl-iplc/' },
            { text: '高性价比与低预算机场', link: '/airports/budget/' },
            { text: '大流量与备用机场研究', link: '/airports/high-traffic-backup/' },
            { text: '品牌横向比较合集', link: '/airports/comparisons/' },
            { text: '光速云 vs 暮光加速 / 星岛梦 / Roxi', link: '/airports/compare-guangsuyun-peers/' },
            { text: '18 元档极连云 vs 光年梯', link: '/airports/compare-18yuan-tier/' },
            { text: '25 元档光速云 vs 速界 / 可信云 / SOGO云', link: '/airports/compare-25yuan-tier/' },
          ],
        },
      ],
      '/brands/': [
        {
          text: '第一主推与重点推荐（15 家）',
          collapsed: false,
          items: [
            { text: '全部 34 家品牌数据库', link: '/brands/' },
            ...brands
              .filter((b) => b.tier === 'primary' || b.tier === 'featured')
              .map((b) => ({
                text: `${String(b.order).padStart(2, '0')}. ${b.name}${b.order === 1 ? '（主推）' : ''}`,
                link: b.canonicalUrl,
              })),
          ],
        },
        {
          text: '其他收录与历史档案（19 家）',
          collapsed: true,
          items: brands
            .filter((b) => b.tier === 'listed')
            .map((b) => ({
              text: `${String(b.order).padStart(2, '0')}. ${b.name}`,
              link: b.canonicalUrl,
            })),
        },
      ],
      '/subscriptions/': [
        {
          text: 'Clash 订阅专题',
          items: [
            { text: 'Clash 订阅与服务全指南', link: '/subscriptions/' },
            { text: '订阅格式解析（YAML / JSON / URI）', link: '/subscriptions/formats/' },
            { text: '自研客户端 vs 第三方通用订阅', link: '/subscriptions/custom-vs-third-party/' },
            { text: '订阅链接管理与隐私安全', link: '/subscriptions/management/' },
          ],
        },
      ],
      '/devices/': [
        {
          text: '多设备场景研究',
          items: [
            { text: '多设备订阅场景总览', link: '/devices/' },
            { text: '手机+电脑多设备共用研究', link: '/devices/multi-device/' },
            { text: 'Windows 电脑订阅专题', link: '/devices/windows/' },
            { text: 'macOS 电脑订阅专题', link: '/devices/macos/' },
            { text: 'Android 手机订阅专题', link: '/devices/android/' },
            { text: 'iPhone 与 iPad 订阅专题', link: '/devices/ios/' },
            { text: 'Linux 桌面与终端专题', link: '/devices/linux/' },
            { text: 'OpenWrt 路由器与家庭网络', link: '/devices/router/' },
            { text: '学生与低预算轻度使用', link: '/devices/student-light/' },
            { text: '远程办公与重度流量需求', link: '/devices/office-heavy/' },
          ],
        },
      ],
      '/plans/': [
        {
          text: '套餐价格与消费研究',
          items: [
            { text: '月付 / 年付 / 不限时消费总览', link: '/plans/' },
            { text: '低预算与年付折算陷阱研究', link: '/plans/budget/' },
            { text: '不限时一次性流量套餐研究', link: '/plans/one-time/' },
            { text: '大流量与多端高并发套餐', link: '/plans/large-traffic/' },
            { text: '单位流量成本（每 GB）口径解析', link: '/plans/cost-per-gb/' },
            { text: '优惠码与历史价格快照记录', link: '/plans/price-history/' },
          ],
        },
      ],
      '/network/': [
        {
          text: '网络观测与技术百科',
          items: [
            { text: '网络观测研究总览', link: '/network/' },
            { text: 'IEPL / IPLC / BGP / 直连线路详解', link: '/network/routes/' },
            { text: 'VLESS / SS / Trojan / Hysteria 2 协议', link: '/network/protocols/' },
            { text: '全球节点地区与原生 IP 研究', link: '/network/regions/' },
            { text: '延迟、抖动、丢包与标称带宽', link: '/network/metrics/' },
            { text: '24 张原始实测截图证据库', link: '/network/evidence/' },
          ],
        },
      ],
      '/clients/': [
        {
          text: '客户端知识库（28 份）',
          items: [
            { text: '客户端数据库总览', link: '/clients/' },
            ...clients.map((c) => ({
              text: c.name,
              link: c.canonicalUrl,
            })),
          ],
        },
      ],
      '/guides/': [
        {
          text: '教程百科与故障诊断',
          items: [
            { text: '教程与故障排查总览', link: '/guides/' },
            { text: 'Clash 订阅导入与基础配置', link: '/guides/clash-setup/' },
            { text: '订阅更新失败与节点超时排查', link: '/guides/troubleshooting/' },
            { text: '系统代理、TUN 与 DNS 原理', link: '/guides/tun-dns/' },
            { text: 'AI 办公与流媒体网络条件研究', link: '/guides/ai-office-network/' },
            { text: 'VPN、加速器与机场代理区别', link: '/guides/vpn-vs-proxy/' },
          ],
        },
      ],
      '/risk/': [
        {
          text: '风险档案与透明治理',
          items: [
            { text: '消费风险与避坑指南总览', link: '/risk/' },
            { text: '年付预付风险与免费机场警示', link: '/risk/prepay-and-free/' },
            { text: '数据冲突与待核实记录台账', link: '/risk/conflicts/' },
            { text: '历史档案品牌与替代研究', link: '/risk/historical-alternatives/' },
          ],
        },
      ],
      '/tools/': [
        {
          text: '12 款原创决策工具',
          items: [
            { text: '实用工具中心（12 合 1）', link: '/tools/' },
            { text: '网络订阅实体云图', link: '/tools/#cloud-graph' },
            { text: '多设备流量与费用计算', link: '/tools/#traffic-estimator' },
            { text: '多品牌并排比较器', link: '/tools/#brand-compare' },
          ],
        },
      ],
      '/ai/': [
        {
          text: 'AI 工具与 AI 短剧专题',
          items: [
            { text: 'AI 工具知识库总览（45 份）', link: '/ai/' },
            { text: 'AI 短剧与 AI 漫剧制作大全（40 份）', link: '/ai/short-drama/' },
            { text: 'AI 短剧九步工作流与角色一致性', link: '/ai/short-drama/workflow/' },
            { text: 'AI 短剧制作成本模型与版权合规', link: '/ai/short-drama/cost-and-rights/' },
            { text: '免费资源分享大全（48 份）', link: '/resources/' },
          ],
        },
      ],
      '/resources/': [
        {
          text: '免费资源与开源工具',
          items: [
            { text: '免费资源分享库总览（48 份）', link: '/resources/' },
            { text: 'AI 工具知识库（45 份）', link: '/ai/' },
            { text: 'AI 短剧与漫剧制作专题', link: '/ai/short-drama/' },
          ],
        },
      ],
      '/about/': [
        {
          text: '关于与合规声明',
          items: [
            { text: '关于 clash订阅云', link: '/about/' },
            { text: '隐私声明', link: '/about/privacy/' },
            { text: '使用条款与商业披露', link: '/about/terms/' },
            { text: '免责声明与纠错渠道', link: '/about/disclaimer/' },
            { text: '全站数据更新记录', link: '/about/changelog/' },
            { text: 'HTML 网站地图', link: '/sitemap/' },
          ],
        },
      ],
    },
  },
})
