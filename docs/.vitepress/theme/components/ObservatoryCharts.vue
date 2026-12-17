<script setup lang="ts">
import { computed } from 'vue'
import brands from '../../../../data/brands.json'
import plans from '../../../../data/plans.json'
import clients from '../../../../data/clients.json'
import evidence from '../../../../data/evidence.json'

const props = defineProps<{
  chart:
    | 'monthly-pricing'
    | 'cost-per-gb'
    | 'client-platform-matrix'
    | 'region-coverage'
    | 'evidence-coverage'
    | 'network-path-concept'
    | 'brand-evidence-gallery'
  brandId?: string
}>()

function toWebpPath(publicPath: string): string {
  return publicPath.replace(/^\/evidence\/(.+)\.(png|jpe?g)$/i, '/evidence/webp/$1.webp')
}

// 1. Comparable active monthly plans (zero-based bar chart)
const monthlySeries = computed(() => {
  const rows = plans
    .filter(
      (p) =>
        p.billingCycle === 'monthly' &&
        p.price !== null &&
        p.price > 0 &&
        p.price <= 60 &&
        p.saleStatus !== 'conflict_unverified' &&
        p.saleStatus !== 'historical'
    )
    .reduce((acc: any[], p) => {
      if (!acc.some((x) => x.brandId === p.brandId)) {
        acc.push(p)
      }
      return acc
    }, [])
    .sort((a, b) => (a.price || 0) - (b.price || 0))
    .slice(0, 14)
  const maxVal = Math.max(...rows.map((r) => r.price || 0), 1)
  return rows.map((r) => ({ ...r, pct: Math.round(((r.price || 0) / maxVal) * 100) }))
})

// 2. Comparable nominal cost per GB (monthly active plans with known GB)
const costPerGbSeries = computed(() => {
  const rows = plans
    .filter(
      (p) =>
        p.billingCycle === 'monthly' &&
        p.costPerGB !== null &&
        p.costPerGB > 0 &&
        p.saleStatus !== 'conflict_unverified' &&
        p.saleStatus !== 'historical'
    )
    .reduce((acc: any[], p) => {
      const existing = acc.find((x) => x.brandId === p.brandId)
      if (!existing || (p.costPerGB || 99) < (existing.costPerGB || 99)) {
        return [...acc.filter((x) => x.brandId !== p.brandId), p]
      }
      return acc
    }, [])
    .sort((a, b) => (a.costPerGB || 99) - (b.costPerGB || 99))
    .slice(0, 12)
  const maxVal = Math.max(...rows.map((r) => r.costPerGB || 0), 0.1)
  return rows.map((r) => ({ ...r, pct: Math.round(((r.costPerGB || 0) / maxVal) * 100) }))
})

// 3. Client platform distribution
const platformStats = computed(() => {
  const keys = [
    { key: 'windows', label: 'Windows' },
    { key: 'macos', label: 'macOS' },
    { key: 'android', label: 'Android' },
    { key: 'ios', label: 'iOS / iPadOS' },
    { key: 'linux', label: 'Linux' },
    { key: 'openwrt', label: 'OpenWrt 软路由' },
  ]
  return keys.map((k) => {
    const matched = clients.filter((c) => c.platforms.includes(k.key))
    return { ...k, count: matched.length, names: matched.map((c) => c.name).join('、') }
  })
})

// 4. Region mention distribution across 34 brands (vendor_reported)
const regionStats = computed(() => {
  const regs = ['香港', '日本', '新加坡', '美国', '台湾', '英国', '德国', '法国', '马来西亚', '韩国']
  const list = regs.map((r) => ({
    region: r,
    count: brands.filter((b) => b.regions.includes(r)).length,
  }))
  const maxC = Math.max(...list.map((x) => x.count), 1)
  return list.map((x) => ({ ...x, pct: Math.round((x.count / maxC) * 100) }))
})

// 5. Evidence coverage counts (strictly reporting counts, never trust scores)
const coverageSummary = computed(() => {
  const withShot = brands.filter((b) => b.hasMeasuredScreenshot).length
  const histOnly = brands.filter((b) => b.isHistorical).length
  const noShotActive = brands.filter((b) => !b.hasMeasuredScreenshot && !b.isHistorical).length
  return { total: brands.length, withShot, noShotActive, histOnly, totalShots: evidence.length }
})

// 6. Brand-specific or all evidence screenshots
const brandEvidence = computed(() =>
  props.brandId ? evidence.filter((e) => e.brandId === props.brandId) : evidence
)
</script>

<template>
  <!-- Chart 1: Monthly Pricing Comparison -->
  <div v-if="chart === 'monthly-pricing'" class="obs-frame">
    <div class="obs-header">
      <div>
        <h3 class="obs-title">现行月付入门价横向对照（仅同周期月付档）</h3>
        <span class="obs-meta">数据属性：品牌资料记载（未独立下单核验） · 单位：CNY/月 · 已排除历史档案与年付折算价</span>
      </div>
      <span class="sky-badge neutral">零基线条形图</span>
    </div>
    <div class="obs-bars">
      <div v-for="row in monthlySeries" :key="row.planId" class="obs-bar-row">
        <a :href="`/brands/${row.brandId}/`" class="obs-bar-label">
          {{ row.brandName }} <small>{{ row.name }}</small>
        </a>
        <div class="obs-bar-track">
          <div
            class="obs-bar-fill"
            :style="{
              width: row.pct + '%',
              background: row.brandId === 'guangsuyun' ? '#54C6A0' : '#8CA9D6',
            }"
          ></div>
        </div>
        <span class="obs-bar-val num">¥{{ row.price }}/月（{{ row.trafficGB || '?' }}GB）</span>
      </div>
    </div>
    <div class="obs-watermark">
      <span>口径限制：仅比较实际月付价，年付折算月价不混排；价格变动以各品牌结算页为准。</span>
      <span class="obs-watermark-brand">整理/制图：clash订阅云 · clashvergety.homes</span>
    </div>
  </div>

  <!-- Chart 2: Nominal Cost per GB -->
  <div v-else-if="chart === 'cost-per-gb'" class="obs-frame">
    <div class="obs-header">
      <div>
        <h3 class="obs-title">月付套餐名义每 GB 成本研究（CNY/GB）</h3>
        <span class="obs-meta">计算公式：月付实际价格 ÷ 月度名义流量额度 · 仅含已知有效额度之非历史月付档</span>
      </div>
      <span class="sky-badge ok">公开可复算口径</span>
    </div>
    <div class="obs-bars">
      <div v-for="row in costPerGbSeries" :key="row.planId" class="obs-bar-row">
        <a :href="`/brands/${row.brandId}/`" class="obs-bar-label">{{ row.brandName }}</a>
        <div class="obs-bar-track">
          <div
            class="obs-bar-fill"
            :style="{
              width: row.pct + '%',
              background: row.brandId === 'guangsuyun' ? '#54C6A0' : '#8CA9D6',
            }"
          ></div>
        </div>
        <span class="obs-bar-val num">¥{{ row.costPerGB?.toFixed(3) }}/GB（¥{{ row.price }}/{{ row.trafficGB }}GB）</span>
      </div>
    </div>
    <div class="obs-watermark">
      <span>名义每 GB 成本不等于实际使用成本，亦未计入高倍率节点损耗与未用完重置流量。</span>
      <span class="obs-watermark-brand">整理/制图：clash订阅云 · clashvergety.homes</span>
    </div>
  </div>

  <!-- Chart 3: Client Platform Matrix -->
  <div v-else-if="chart === 'client-platform-matrix'" class="obs-frame">
    <div class="obs-header">
      <div>
        <h3 class="obs-title">六大平台代理客户端覆盖统计（28 份独立档案）</h3>
        <span class="obs-meta">来源：客户端知识库 V2.0（2026-12-09 核对官方入口） · 跨平台软件按各支持平台分别计数</span>
      </div>
    </div>
    <div class="obs-grid-3">
      <div v-for="p in platformStats" :key="p.key" class="obs-panel">
        <div class="obs-kpi-head">
          <strong>{{ p.label }}</strong>
          <span class="obs-kpi-num num">{{ p.count }} 款</span>
        </div>
        <p class="obs-kpi-desc">{{ p.names }}</p>
      </div>
    </div>
    <div class="obs-watermark">
      <span>软件平台覆盖不代表自动兼容所有机场套餐，需同时核查订阅格式与内核协议。</span>
      <span class="obs-watermark-brand">整理/制图：clash订阅云 · clashvergety.homes</span>
    </div>
  </div>

  <!-- Chart 4: Regional Coverage Distribution -->
  <div v-else-if="chart === 'region-coverage'" class="obs-frame">
    <div class="obs-header">
      <div>
        <h3 class="obs-title">34 家品牌资料记载之节点地区提及频次</h3>
        <span class="obs-meta">数据属性：品牌资料记载 · 仅反映文档提及地区覆盖，不代表服务器物理位置或实时在线节点数</span>
      </div>
    </div>
    <div class="obs-bars">
      <div v-for="r in regionStats" :key="r.region" class="obs-bar-row">
        <span class="obs-bar-label">{{ r.region }}</span>
        <div class="obs-bar-track">
          <div class="obs-bar-fill" :style="{ width: r.pct + '%', background: '#8CA9D6' }"></div>
        </div>
        <span class="obs-bar-val num">{{ r.count }} 家品牌提及</span>
      </div>
    </div>
    <div class="obs-watermark">
      <span>地区标注与 IP 地理定位、真实落地机房位置须分别核验。</span>
      <span class="obs-watermark-brand">整理/制图：clash订阅云 · clashvergety.homes</span>
    </div>
  </div>

  <!-- Chart 5: Evidence Coverage Report -->
  <div v-else-if="chart === 'evidence-coverage'" class="obs-frame">
    <div class="obs-header">
      <div>
        <h3 class="obs-title">全站事实证据完整度统计（仅反映资料覆盖，非信任或性能评分）</h3>
        <span class="obs-meta">统计分母：34 家收录品牌档案 · 证据核验状态：全部 24 张原始图保持只读归档</span>
      </div>
    </div>
    <div class="obs-grid-4">
      <div class="obs-panel">
        <div class="obs-kpi-label">收录品牌总数</div>
        <div class="obs-kpi-big num">{{ coverageSummary.total }}</div>
        <div class="obs-kpi-sub">全部具备独立档案</div>
      </div>
      <div class="obs-panel">
        <div class="obs-kpi-label">含原始测速/解锁截图</div>
        <div class="obs-kpi-big num" style="color: #54C6A0;">{{ coverageSummary.withShot }}</div>
        <div class="obs-kpi-sub">共 {{ coverageSummary.totalShots }} 张原始截图</div>
      </div>
      <div class="obs-panel">
        <div class="obs-kpi-label">仅品牌资料（尚未实测）</div>
        <div class="obs-kpi-big num" style="color: #E7B96B;">{{ coverageSummary.noShotActive }}</div>
        <div class="obs-kpi-sub">明确标注未实测</div>
      </div>
      <div class="obs-panel">
        <div class="obs-kpi-label">历史留档品牌</div>
        <div class="obs-kpi-big num" style="color: #A0AABC;">{{ coverageSummary.histOnly }}</div>
        <div class="obs-kpi-sub">排除出当前价格榜</div>
      </div>
    </div>
    <div class="obs-watermark">
      <span>证据覆盖率仅说明本站当前归档程度，不构成品牌速度、稳定性或安全性评价。</span>
      <span class="obs-watermark-brand">整理/制图：clash订阅云 · clashvergety.homes</span>
    </div>
  </div>

  <!-- Chart 6: Network Path Technical Concept Diagram -->
  <div v-else-if="chart === 'network-path-concept'" class="obs-frame">
    <div class="obs-header">
      <div>
        <h3 class="obs-title">跨境网络传输通用原理示意（非任何单一品牌物理拓扑）</h3>
        <span class="obs-meta">图种属性：通用技术原理示意（illustration） · 虚线表示公网段，实线表示专线概念段</span>
      </div>
      <span class="sky-badge neutral">原理示意</span>
    </div>
    <svg
      viewBox="0 0 820 210"
      width="820"
      height="210"
      class="path-svg"
      role="img"
      aria-label="通用跨境网络传输原理示意图：对比公网直连与专线中转在用户设备、入口节点、传输链路、海外出口与目标服务之间的概念路径"
    >
      <!-- Row 1: Direct -->
      <text x="16" y="34" fill="#B3C0D1" font-size="12" font-weight="700">1. 公网直连架构（概念示意）</text>
      <rect x="16" y="46" width="136" height="44" rx="8" fill="#172235" stroke="#334155" />
      <text x="84" y="72" text-anchor="middle" fill="#F1F5F9" font-size="12">用户设备与客户端</text>
      <line x1="152" y1="68" x2="296" y2="68" stroke="#E7B96B" stroke-width="2" stroke-dasharray="6 4" />
      <text x="224" y="60" text-anchor="middle" fill="#E7B96B" font-size="10.5">公网跨境出口（易拥塞）</text>
      <rect x="296" y="46" width="176" height="44" rx="8" fill="#172235" stroke="#334155" />
      <text x="384" y="72" text-anchor="middle" fill="#F1F5F9" font-size="12">海外落地服务器节点</text>
      <line x1="472" y1="68" x2="620" y2="68" stroke="#8CA9D6" stroke-width="2" />
      <rect x="620" y="46" width="180" height="44" rx="8" fill="#172235" stroke="#334155" />
      <text x="710" y="72" text-anchor="middle" fill="#F1F5F9" font-size="12">目标网站 / AI / 流媒体</text>

      <!-- Row 2: Relay / IEPL / IPLC -->
      <text x="16" y="128" fill="#54C6A0" font-size="12" font-weight="700">2. 中转 / IEPL / IPLC 专线架构（概念示意）</text>
      <rect x="16" y="140" width="136" height="44" rx="8" fill="#172235" stroke="#54C6A0" />
      <text x="84" y="166" text-anchor="middle" fill="#F1F5F9" font-size="12">用户设备与客户端</text>
      <line x1="152" y1="162" x2="232" y2="162" stroke="#8CA9D6" stroke-width="2" />
      <rect x="232" y="140" width="132" height="44" rx="8" fill="#1E2B40" stroke="#54C6A0" />
      <text x="298" y="166" text-anchor="middle" fill="#F1F5F9" font-size="12">接入入口 / BGP</text>
      <line x1="364" y1="162" x2="460" y2="162" stroke="#54C6A0" stroke-width="2.6" />
      <text x="412" y="154" text-anchor="middle" fill="#54C6A0" font-size="10.5">专线/中转传输</text>
      <rect x="460" y="140" width="132" height="44" rx="8" fill="#1E2B40" stroke="#54C6A0" />
      <text x="526" y="166" text-anchor="middle" fill="#F1F5F9" font-size="12">海外出口落地</text>
      <line x1="592" y1="162" x2="640" y2="162" stroke="#8CA9D6" stroke-width="2" />
      <rect x="640" y="140" width="160" height="44" rx="8" fill="#172235" stroke="#334155" />
      <text x="720" y="166" text-anchor="middle" fill="#F1F5F9" font-size="12">目标海外服务</text>
    </svg>
    <div class="obs-watermark">
      <span>注意：标注“IEPL/IPLC”属于服务商资料口径，实际路由、入口限速与出口 IP 归属仍需核查。</span>
      <span class="obs-watermark-brand">整理/制图：clash订阅云 · clashvergety.homes</span>
    </div>
  </div>

  <!-- Chart 7: Authentic Evidence Screenshot Gallery -->
  <div v-else-if="chart === 'brand-evidence-gallery'" class="obs-frame">
    <div class="obs-header">
      <div>
        <h3 class="obs-title">原始实测截图证据档案（共 {{ brandEvidence.length }} 张）</h3>
        <span class="obs-meta">数据属性：用户提供原始测试截图（只读留档，未修改数值） · 仅代表截图当次环境结果</span>
      </div>
      <span class="sky-badge ok">原始实测留档</span>
    </div>
    <div v-if="brandEvidence.length === 0" class="obs-panel">
      <p style="margin: 0; color: #B3C0D1;">当前品牌尚未归档原始实测截图，正文仅基于品牌资料与消费口径研究，不生成虚假测速图。</p>
    </div>
    <div v-else class="ev-grid">
      <figure v-for="ev in brandEvidence" :key="ev.evidenceId" class="obs-panel ev-card">
        <div class="ev-head">
          <strong>{{ ev.brandName }} · {{ ev.typeLabel }}</strong>
          <span class="ev-tag">{{ ev.observedDate }}</span>
        </div>
        <div class="ev-meta">
          <span>测试时间：{{ ev.observedAt }}</span> ·
          <span>协议：{{ ev.protocolDisplayed }}</span> ·
          <span>环境：{{ ev.backendEnv }}</span>
        </div>
        <a :href="ev.publicPath" target="_blank" rel="noopener noreferrer" class="ev-img-link" title="点击新标签查看未压缩原始测试截图">
          <picture>
            <source :srcset="toWebpPath(ev.publicPath)" type="image/webp" />
            <img
              :src="ev.publicPath"
              :alt="ev.alt"
              :width="ev.width"
              :height="ev.height"
              loading="lazy"
              decoding="async"
              class="ev-img"
            />
          </picture>
        </a>
        <figcaption class="ev-caption">
          {{ ev.caption }}
          <span v-if="ev.reviewNote" class="ev-warn"> 复核备注：{{ ev.reviewNote }}</span>
        </figcaption>
      </figure>
    </div>
    <div class="obs-watermark">
      <span>局限声明：单次截图不代表长期稳定、全天晚高峰体验或平台长期解锁保证。</span>
      <span class="obs-watermark-brand">归档展示：clash订阅云 · clashvergety.homes</span>
    </div>
  </div>
</template>

<style scoped>
.obs-bars {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.obs-bar-row {
  display: grid;
  grid-template-columns: 165px 1fr 165px;
  gap: 10px;
  align-items: center;
  font-size: 0.85rem;
}
@media (max-width: 680px) {
  .obs-bar-row {
    grid-template-columns: 1fr;
    gap: 4px;
  }
}
.obs-bar-label {
  color: #F1F5F9;
  text-decoration: none;
  font-weight: 600;
}
.obs-bar-label small {
  color: #B3C0D1;
  font-weight: 400;
}
.obs-bar-track {
  height: 14px;
  background: #1E2B40;
  border-radius: 999px;
  overflow: hidden;
  border: 1px solid #29374B;
}
.obs-bar-fill {
  height: 100%;
  border-radius: 999px;
}
.obs-bar-val {
  color: #E2E8F0;
  text-align: right;
  font-size: 0.82rem;
}
@media (max-width: 680px) {
  .obs-bar-val {
    text-align: left;
  }
}
.obs-grid-3 {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
}
.obs-grid-4 {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
}
@media (max-width: 820px) {
  .obs-grid-3, .obs-grid-4 {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 480px) {
  .obs-grid-3, .obs-grid-4 {
    grid-template-columns: 1fr;
  }
}
.obs-kpi-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 6px;
}
.obs-kpi-num {
  color: #54C6A0;
  font-weight: 700;
}
.obs-kpi-desc {
  margin: 0;
  font-size: 0.8rem;
  color: #B3C0D1;
  line-height: 1.5;
}
.obs-kpi-label {
  font-size: 0.8rem;
  color: #B3C0D1;
}
.obs-kpi-big {
  font-size: 1.7rem;
  font-weight: 800;
  margin: 4px 0;
  color: #F1F5F9;
}
.obs-kpi-sub {
  font-size: 0.76rem;
  color: #A0AABC;
}
.path-svg {
  width: 100%;
  height: auto;
  display: block;
}
.ev-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 780px) {
  .ev-grid {
    grid-template-columns: 1fr;
  }
}
.ev-card {
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.ev-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  font-size: 0.9rem;
}
.ev-tag {
  background: #29374B;
  color: #54C6A0;
  padding: 2px 8px;
  border-radius: 6px;
  font-size: 0.76rem;
}
.ev-meta {
  font-size: 0.76rem;
  color: #B3C0D1;
}
.ev-img-link {
  display: block;
  border-radius: 8px;
  overflow: hidden;
  border: 1px solid #334155;
  background: #0B1120;
}
.ev-img {
  width: 100%;
  height: auto;
  display: block;
  max-height: 460px;
  object-fit: contain;
}
.ev-caption {
  font-size: 0.8rem;
  color: #CBD5E1;
  line-height: 1.55;
}
.ev-warn {
  color: #E7B96B;
}
</style>
