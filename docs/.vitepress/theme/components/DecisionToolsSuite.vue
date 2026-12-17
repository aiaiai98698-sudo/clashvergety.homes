<script setup lang="ts">
import { ref, computed } from 'vue'
import brands from '../../../../data/brands.json'
import plans from '../../../../data/plans.json'
import clients from '../../../../data/clients.json'
import compatibility from '../../../../data/compatibility.json'
import evidence from '../../../../data/evidence.json'
import conflicts from '../../../../data/conflicts.json'
import sources from '../../../../data/sources.json'
import NetworkCloudGraph from './NetworkCloudGraph.vue'
import AffiliateButton from './AffiliateButton.vue'
import {
  estimateMultiDeviceTraffic,
  estimateOneTimeDuration,
  calculateSubscriptionCost,
  calculateShortDramaBudget,
} from '../utils/calculations'

const props = withDefaults(
  defineProps<{
    only?: string
  }>(),
  {
    only: 'all',
  }
)

const activeTool = ref(props.only === 'all' ? 'cloud-graph' : props.only)

const toolList = [
  { id: 'cloud-graph', num: '01', name: '网络订阅云图浏览器' },
  { id: 'compatibility', num: '02', name: '多设备兼容性查询' },
  { id: 'scenario-filter', num: '03', name: '设备场景筛选器' },
  { id: 'traffic-estimator', num: '04', name: '多设备流量估算器' },
  { id: 'plan-sorter', num: '05', name: '套餐价格排序工具' },
  { id: 'brand-compare', num: '06', name: '多品牌并排比较器' },
  { id: 'client-route-query', num: '07', name: '客户端与线路条件查询' },
  { id: 'onetime-calc', num: '08', name: '一次性流量周期计算器' },
  { id: 'subscription-cost', num: '09', name: '订阅总费用计算器' },
  { id: 'troubleshooter', num: '10', name: '网络故障诊断助手' },
  { id: 'evidence-viewer', num: '11', name: '事实证据与冲突查阅器' },
  { id: 'short-drama-cost', num: '12', name: 'AI短剧制作成本计算器' },
]

function showTool(id: string) {
  return props.only === 'all' ? activeTool.value === id : props.only === id
}

// Tool 2: Multi-device compatibility query
const compatPlatform = ref('windows')
const compatBrand = ref('guangsuyun')
const compatBrandRecord = computed(() =>
  compatibility.find((c) => c.brandId === compatBrand.value)
)
const compatPlatformClients = computed(() =>
  clients.filter((c) => c.platforms.includes(compatPlatform.value))
)

// Tool 3: Scenario filter (transparent rules, NO opaque score)
const filterBudget = ref(35)
const filterMinGB = ref(100)
const filterCycle = ref<'monthly' | 'yearly' | 'one_time'>('monthly')
const filterRequireClash = ref(true)
const filterRequireScreenshot = ref(false)

const scenarioMatches = computed(() => {
  return plans
    .filter((p) => {
      if (p.saleStatus === 'historical' || p.saleStatus === 'conflict_unverified') return false
      if (p.billingCycle !== filterCycle.value) return false
      if (p.price === null || p.price > filterBudget.value) return false
      if (p.trafficGB !== null && p.trafficGB < filterMinGB.value) return false
      const b = brands.find((x) => x.brandId === p.brandId)
      if (!b) return false
      if (filterRequireClash.value && (!b.supportsClash || b.thirdPartyRestricted)) return false
      if (filterRequireScreenshot.value && !b.hasMeasuredScreenshot) return false
      return true
    })
    .sort((a, b) => (a.price || 0) - (b.price || 0))
    .slice(0, 20)
})

// Tool 4: Multi-device traffic estimator
const devRows = ref([
  { label: '主力电脑（Windows / Mac）', dailyVideoHours: 1.5, videoGbPerHour: 1.5, dailyWorkHours: 4, workGbPerHour: 0.15, extraMonthlyGB: 15 },
  { label: '智能手机（iPhone / Android）', dailyVideoHours: 1.0, videoGbPerHour: 1.0, dailyWorkHours: 2, workGbPerHour: 0.1, extraMonthlyGB: 8 },
  { label: '平板 / 家庭其他终端', dailyVideoHours: 0.5, videoGbPerHour: 1.5, dailyWorkHours: 0.5, workGbPerHour: 0.08, extraMonthlyGB: 5 },
])
const trafficMultiplier = ref(1.0)
const trafficResult = computed(() =>
  estimateMultiDeviceTraffic(devRows.value, Number(trafficMultiplier.value))
)

// Tool 5: Plan price sorter (strictly separated cycles)
const sortCycle = ref<'monthly' | 'yearly' | 'one_time'>('monthly')
const sortMetric = ref<'price' | 'costPerGB'>('price')
const sortedPlans = computed(() => {
  const valid = plans.filter(
    (p) =>
      p.billingCycle === sortCycle.value &&
      p.saleStatus !== 'historical' &&
      p.saleStatus !== 'conflict_unverified' &&
      p.price !== null &&
      p.price > 0
  )
  return [...valid]
    .sort((a, b) => {
      if (sortMetric.value === 'costPerGB') {
        const ca = a.costPerGB ?? 9999
        const cb = b.costPerGB ?? 9999
        return ca - cb
      }
      return (a.price || 9999) - (b.price || 9999)
    })
    .slice(0, 24)
})

// Tool 6: Multi-brand side-by-side compare
const compareIds = ref<string[]>(['guangsuyun', 'twilight', 'flycat', 'breezenet'])
const comparedBrands = computed(() =>
  compareIds.value
    .map((id) => brands.find((b) => b.brandId === id))
    .filter((x): x is (typeof brands)[number] => Boolean(x))
)

// Tool 7: Client & route condition query
const queryRoute = ref('IEPL')
const queryProtocol = ref('VLESS')
const matchedRouteBrands = computed(() =>
  brands.filter(
    (b) =>
      (!queryRoute.value || b.routes.includes(queryRoute.value)) &&
      (!queryProtocol.value || b.protocols.includes(queryProtocol.value))
  )
)

// Tool 8: One-time traffic duration calculator
const otRemainingGB = ref(247)
const otMonthlyUsage = ref(35)
const otMultiplier = ref(1.0)
const otResult = computed(() =>
  estimateOneTimeDuration(Number(otRemainingGB.value), Number(otMonthlyUsage.value), Number(otMultiplier.value))
)

// Tool 9: Total subscription + software cost calculator
const subMonths = ref(12)
const subCycle = ref<'monthly' | 'yearly' | 'one_time'>('monthly')
const subServicePrice = ref(25)
const subOneTimeSoft = ref(22)
const subRecurringSoft = ref(0)
const subCostResult = computed(() =>
  calculateSubscriptionCost({
    months: Number(subMonths.value),
    serviceBillingCycle: subCycle.value,
    servicePrice: Number(subServicePrice.value),
    oneTimeSoftwareCost: Number(subOneTimeSoft.value),
    recurringSoftwareMonthly: Number(subRecurringSoft.value),
  })
)

// Tool 10: Network fault troubleshooter
const symptom = ref('sub_update_fail')
const symptomGuides: Record<string, { title: string; checks: string[]; nextUrl: string }> = {
  sub_update_fail: {
    title: '订阅链接更新失败 / 无法拉取配置文件',
    checks: [
      '确认所购套餐是否开放第三方通用订阅（例如部分品牌月付仅限专属客户端）。',
      '核对本地系统时间与时区是否准确，偏差过大常导致 TLS 握手失败。',
      '检查客户端是否开启“经由代理更新订阅”或尝试关闭旧系统代理后直连拉取。',
      '确认订阅格式与客户端内核一致（如 Mihomo 对应 Clash YAML，sing-box 对应 JSON）。',
    ],
    nextUrl: '/guides/troubleshooting/',
  },
  node_timeout: {
    title: '节点全部超时（Timeout）或延迟异常',
    checks: [
      '核对套餐流量是否已耗尽或到期，重置周期未到时节点会统一拒绝转发。',
      '检查客户端内核版本是否支持节点协议（例如 AnyTLS 或 Hysteria 2 需新版内核）。',
      '排查本地是否同时运行多个代理软件、加速器或企业 VPN 造成端口与路由冲突。',
      '切换移动热点对比，判断是否为局部宽带 DNS 污染或运营商 UDP 限速。',
    ],
    nextUrl: '/guides/troubleshooting/',
  },
  tun_dns_leak: {
    title: '开启系统代理后部分应用不走代理 / DNS 解析异常',
    checks: [
      '命令行工具、部分桌面客户端与游戏不读取系统 HTTP 代理，需按需配置 TUN 虚拟网卡或环境变量。',
      'Windows 开启 TUN 需要服务模式或管理员权限；macOS 需授权系统网络扩展。',
      '检查浏览器是否开启独立安全 DNS（DoH）绕过客户端 Fake-IP 分流规则。',
    ],
    nextUrl: '/guides/tun-dns/',
  },
  ai_region_block: {
    title: '节点可连但 ChatGPT / Claude / Gemini 提示地区不可用',
    checks: [
      '参考光速云等实测记录：香港节点常对 OpenAI/Gemini 存在平台地域限制，建议切换日本、新加坡或美国节点核查。',
      '区分“节点 IP 地区”与“平台账号注册资格/风控策略”，IP 可达不等于必然通过平台验证。',
      '排查浏览器 WebRTC 或本地 DNS 是否泄露原始地区特征，勿轻信“永久全解锁”宣传。',
    ],
    nextUrl: '/guides/ai-office-network/',
  },
}

// Tool 11: Evidence & conflicts viewer
const evBrandFilter = ref('all')
const filteredEvidence = computed(() =>
  evBrandFilter.value === 'all'
    ? evidence
    : evidence.filter((e) => e.brandId === evBrandFilter.value)
)

// Tool 12: AI short drama production budget calculator
const sdEpisodes = ref(12)
const sdSecondsPerEp = ref(90)
const sdRetryFactor = ref(3.5)
const sdPricePerSec = ref(0.6)
const sdCurrency = ref<'CNY' | 'USD'>('CNY')
const sdMember = ref(200)
const sdAudio = ref(150)
const sdLabor = ref(500)
const sdResult = computed(() =>
  calculateShortDramaBudget({
    episodes: Number(sdEpisodes.value),
    secondsPerEpisode: Number(sdSecondsPerEp.value),
    retryFactor: Number(sdRetryFactor.value),
    pricePerSecond: Number(sdPricePerSec.value),
    currency: sdCurrency.value,
    membershipShare: Number(sdMember.value),
    audioAndAssetsCost: Number(sdAudio.value),
    laborAndEditingCost: Number(sdLabor.value),
  })
)
</script>

<template>
  <div class="tools-wrap">
    <nav v-if="only === 'all'" class="tools-nav" aria-label="12款原创消费决策工具导航">
      <button
        v-for="t in toolList"
        :key="t.id"
        type="button"
        :class="['tbtn', { active: activeTool === t.id }]"
        @click="activeTool = t.id"
      >
        <span class="tnum num">{{ t.num }}</span>
        <span>{{ t.name }}</span>
      </button>
    </nav>

    <!-- Tool 01 -->
    <section v-if="showTool('cloud-graph')">
      <NetworkCloudGraph />
    </section>

    <!-- Tool 02 -->
    <section v-if="showTool('compatibility')" class="sky-card tool-box" id="compat-query">
      <h3>02｜多设备兼容性查询</h3>
      <p class="tool-desc">分别查询操作系统对应的已收录客户端与目标品牌的第三方订阅条件。软件支持某协议不自动代表套餐兼容。</p>
      <div class="form-grid-2">
        <label>
          目标设备平台
          <select v-model="compatPlatform" class="tinput">
            <option value="windows">Windows 电脑</option>
            <option value="macos">macOS 电脑</option>
            <option value="android">Android 手机/平板</option>
            <option value="ios">iPhone / iPad (iOS)</option>
            <option value="linux">Linux 桌面与终端</option>
            <option value="openwrt">OpenWrt 路由器</option>
          </select>
        </label>
        <label>
          查询机场品牌
          <select v-model="compatBrand" class="tinput">
            <option v-for="b in brands" :key="b.brandId" :value="b.brandId">
              {{ String(b.order).padStart(2, '0') }}. {{ b.name }}
            </option>
          </select>
        </label>
      </div>
      <div v-if="compatBrandRecord" class="result-panel">
        <p><strong>{{ compatBrandRecord.brandName }} 兼容状态：</strong><span class="sky-badge">{{ compatBrandRecord.statusLabel }}</span></p>
        <p><strong>品牌客户端资料：</strong>{{ compatBrandRecord.clientNote }}</p>
        <p><strong>资料记载协议：</strong>{{ compatBrandRecord.protocols.join('、') || '未知（待核实）' }}</p>
        <p><strong>当前平台已收录客户端（{{ compatPlatformClients.length }} 款）：</strong>
          <span v-for="(c, i) in compatPlatformClients" :key="c.clientId">
            <a :href="c.canonicalUrl">{{ c.name }}</a><span v-if="i < compatPlatformClients.length - 1">、</span>
          </span>
        </p>
        <p class="tool-hint">{{ compatBrandRecord.verifiedScope }}</p>
      </div>
    </section>

    <!-- Tool 03 -->
    <section v-if="showTool('scenario-filter')" class="sky-card tool-box" id="scenario-filter">
      <h3>03｜设备场景与预算筛选器（公开规则筛选，无黑箱推荐分）</h3>
      <p class="tool-desc">按明确付款周期、预算上限、流量门槛及兼容条件直接筛选结构化套餐（已自动排除 4 家历史档案与光速云待核实冲突档）。</p>
      <div class="form-grid-3">
        <label>
          付款周期
          <select v-model="filterCycle" class="tinput">
            <option value="monthly">月付套餐</option>
            <option value="yearly">年付套餐</option>
            <option value="one_time">一次性不限时流量</option>
          </select>
        </label>
        <label>
          单次实付预算上限（CNY）
          <input v-model.number="filterBudget" type="number" min="1" max="2000" class="tinput" />
        </label>
        <label>
          最低名义流量门槛（GB）
          <input v-model.number="filterMinGB" type="number" min="0" max="5000" class="tinput" />
        </label>
      </div>
      <div class="check-row">
        <label><input v-model="filterRequireClash" type="checkbox" /> 要求资料明确支持 Clash / 通用订阅</label>
        <label><input v-model="filterRequireScreenshot" type="checkbox" /> 仅看含原始实测截图品牌</label>
      </div>
      <div class="table-scroll" style="margin-top: 12px;">
        <table>
          <thead>
            <tr>
              <th>品牌</th>
              <th>套餐名称</th>
              <th>实付价格</th>
              <th>流量与周期</th>
              <th>名义每 GB</th>
              <th>详情</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="p in scenarioMatches" :key="p.planId">
              <td><a :href="`/brands/${p.brandId}/`">{{ p.brandName }}</a></td>
              <td>{{ p.name }}</td>
              <td class="num">{{ p.priceDisplay }}</td>
              <td>{{ p.trafficDisplay }}</td>
              <td class="num">{{ p.costPerGB ? `¥${p.costPerGB.toFixed(3)}` : '待核实' }}</td>
              <td><a :href="`/brands/${p.brandId}/#pricing`">查看核验</a></td>
            </tr>
            <tr v-if="scenarioMatches.length === 0">
              <td colspan="6">当前条件下无完全匹配项，建议调高预算上限或放宽周期/截图条件。</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- Tool 04 -->
    <section v-if="showTool('traffic-estimator')" class="sky-card tool-box" id="traffic-estimator">
      <h3>04｜多设备共享流量估算器</h3>
      <p class="tool-desc">分别输入各终端日均流媒体观看、办公检索与其他下载同步用量，结合节点倍率估算每月总流量。</p>
      <div class="table-scroll">
        <table>
          <thead>
            <tr>
              <th>设备类别</th>
              <th>日均视频（小时）</th>
              <th>视频码率（GB/时）</th>
              <th>日均办公/AI（小时）</th>
              <th>月度额外同步（GB）</th>
              <th>计费月流量</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(d, idx) in devRows" :key="idx">
              <td>{{ d.label }}</td>
              <td><input v-model.number="d.dailyVideoHours" type="number" step="0.5" min="0" max="24" class="tinput-sm" /></td>
              <td><input v-model.number="d.videoGbPerHour" type="number" step="0.5" min="0" max="15" class="tinput-sm" /></td>
              <td><input v-model.number="d.dailyWorkHours" type="number" step="0.5" min="0" max="24" class="tinput-sm" /></td>
              <td><input v-model.number="d.extraMonthlyGB" type="number" step="1" min="0" max="1000" class="tinput-sm" /></td>
              <td class="num"><strong>{{ trafficResult.perDeviceMonthlyGB[idx]?.billedGB ?? 0 }} GB</strong></td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="form-grid-2" style="margin-top: 12px;">
        <label>
          常用节点平均流量倍率（如 ×1、×1.5、×2）
          <input v-model.number="trafficMultiplier" type="number" step="0.1" min="0.1" max="20" class="tinput" />
        </label>
        <div class="result-panel" style="margin-top: 0;">
          <p v-if="trafficResult.error" class="err-text">{{ trafficResult.error }}</p>
          <template v-else>
            <p>原始月流量：<strong>{{ trafficResult.totalRawMonthlyGB }} GB</strong> · 乘倍率后计费需求：<strong class="num" style="color: var(--sky-primary);">{{ trafficResult.totalBilledMonthlyGB }} GB/月</strong></p>
            <p>参考档位区间：<strong>{{ trafficResult.recommendedTierLabel }}</strong></p>
          </template>
        </div>
      </div>
    </section>

    <!-- Tool 05 -->
    <section v-if="showTool('plan-sorter')" class="sky-card tool-box" id="plan-sorter">
      <h3>05｜同周期套餐价格排序工具</h3>
      <p class="tool-desc">严格分周期排序：月付、年付、一次性总量绝不混排，不将年付折算月价冒充真实月付。</p>
      <div class="form-grid-2">
        <label>
          选择单一付款周期
          <select v-model="sortCycle" class="tinput">
            <option value="monthly">仅看月付套餐（按实付月价）</option>
            <option value="yearly">仅看年付套餐（按实付年总价）</option>
            <option value="one_time">仅看一次性不限时流量包</option>
          </select>
        </label>
        <label>
          排序指标
          <select v-model="sortMetric" class="tinput">
            <option value="price">按单次实际支付金额升序</option>
            <option value="costPerGB">按名义每 GB 成本升序</option>
          </select>
        </label>
      </div>
      <div class="table-scroll" style="margin-top: 12px;">
        <table>
          <thead>
            <tr>
              <th>排名</th>
              <th>品牌</th>
              <th>套餐名称</th>
              <th>周期</th>
              <th>实付金额</th>
              <th>折合月价</th>
              <th>流量额度</th>
              <th>名义每 GB</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(p, i) in sortedPlans" :key="p.planId">
              <td class="num">{{ i + 1 }}</td>
              <td><a :href="`/brands/${p.brandId}/`">{{ p.brandName }}</a></td>
              <td>{{ p.name }}</td>
              <td>{{ p.billingCycleLabel }}</td>
              <td class="num">¥{{ p.price }}</td>
              <td class="num">{{ p.monthlyEquivalent ? `¥${p.monthlyEquivalent}/月` : '不适用（一次性）' }}</td>
              <td>{{ p.trafficDisplay }}</td>
              <td class="num">{{ p.costPerGB ? `¥${p.costPerGB.toFixed(3)}` : '待核实' }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- Tool 06 -->
    <section v-if="showTool('brand-compare')" class="sky-card tool-box" id="brand-compare">
      <h3>06｜多品牌并排比较器（最多 4 家）</h3>
      <p class="tool-desc">横向核对最多 4 家品牌的真实价格资料、线路、协议、客户端支持、原始截图证据与限制条件。</p>
      <div class="form-grid-4">
        <label v-for="slot in [0, 1, 2, 3]" :key="slot">
          对比位 {{ slot + 1 }}
          <select v-model="compareIds[slot]" class="tinput">
            <option v-for="b in brands" :key="b.brandId" :value="b.brandId">
              {{ String(b.order).padStart(2, '0') }}. {{ b.name }}
            </option>
          </select>
        </label>
      </div>
      <div class="table-scroll" style="margin-top: 14px;">
        <table>
          <thead>
            <tr>
              <th>核对维度</th>
              <th v-for="b in comparedBrands" :key="b.brandId">
                <a :href="b.canonicalUrl">{{ b.name }}</a>
              </th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>商业定位 / 档案状态</td>
              <td v-for="b in comparedBrands" :key="b.brandId">{{ b.isHistorical ? '历史留档' : b.tierLabel }}</td>
            </tr>
            <tr>
              <td>实付月付起价</td>
              <td v-for="b in comparedBrands" :key="b.brandId" class="num">{{ b.minMonthlyPrice ? `¥${b.minMonthlyPrice}/月` : '见年付/基础资料' }}</td>
            </tr>
            <tr>
              <td>实付年付起价</td>
              <td v-for="b in comparedBrands" :key="b.brandId" class="num">{{ b.minYearlyPrice ? `¥${b.minYearlyPrice}/年` : '未提供明确总价' }}</td>
            </tr>
            <tr>
              <td>线路与协议资料</td>
              <td v-for="b in comparedBrands" :key="b.brandId">{{ [...b.routes, ...b.protocols].join(' · ') || '待核实' }}</td>
            </tr>
            <tr>
              <td>Clash 通用订阅</td>
              <td v-for="b in comparedBrands" :key="b.brandId">{{ b.thirdPartyRestricted ? '受限（核对具体套餐）' : b.supportsClash ? '资料记载支持' : '以专属客户端为主' }}</td>
            </tr>
            <tr>
              <td>已归档实测截图</td>
              <td v-for="b in comparedBrands" :key="b.brandId">{{ b.hasMeasuredScreenshot ? `${b.evidenceIds.length} 张原始图` : '尚未实测' }}</td>
            </tr>
            <tr>
              <td>核对限制条件</td>
              <td v-for="b in comparedBrands" :key="b.brandId">{{ b.limitsSummary || '核对最新在售与条款' }}</td>
            </tr>
            <tr>
              <td>透明推广入口</td>
              <td v-for="b in comparedBrands" :key="b.brandId">
                <AffiliateButton :brand-id="b.brandId" label="注册入口" :compact="true" />
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <p class="aff-disclosure">含推广链接，通过链接注册可能为本站带来佣金。对比仅基于现有资料，未知项不计为较差。</p>
    </section>

    <!-- Tool 07 -->
    <section v-if="showTool('client-route-query')" class="sky-card tool-box" id="route-query">
      <h3>07｜客户端与线路协议条件查询</h3>
      <p class="tool-desc">按线路架构（IEPL/IPLC/BGP）与传输协议（VLESS/Shadowsocks/Trojan）交叉查询资料记载品牌。</p>
      <div class="form-grid-2">
        <label>
          线路架构资料
          <select v-model="queryRoute" class="tinput">
            <option value="">不限线路</option>
            <option value="IEPL">IEPL 专线</option>
            <option value="IPLC">IPLC 专线</option>
            <option value="BGP">BGP 中转调度</option>
            <option value="中转">中转线路</option>
            <option value="直连">公网直连</option>
          </select>
        </label>
        <label>
          传输协议资料
          <select v-model="queryProtocol" class="tinput">
            <option value="">不限协议</option>
            <option value="VLESS">VLESS</option>
            <option value="Shadowsocks">Shadowsocks</option>
            <option value="Trojan">Trojan</option>
            <option value="Hysteria 2">Hysteria 2</option>
          </select>
        </label>
      </div>
      <div class="result-panel">
        <p>共找到 <strong>{{ matchedRouteBrands.length }}</strong> 家资料匹配品牌（仅代表品牌资料记载，不代表全套餐或独立拓扑实测）：</p>
        <div class="chip-wrap">
          <a v-for="b in matchedRouteBrands" :key="b.brandId" :href="b.canonicalUrl" class="brand-chip">
            {{ b.name }}（{{ b.routes.join('/') || '线路见详' }} · {{ b.protocols.join('/') || '协议待核' }}）
          </a>
        </div>
      </div>
    </section>

    <!-- Tool 08 -->
    <section v-if="showTool('onetime-calc')" class="sky-card tool-box" id="onetime-calc">
      <h3>08｜一次性流量使用周期计算器</h3>
      <p class="tool-desc">以光速云 147 元 247GB 永久套餐等一次性流量包为例，按预计月用量与节点倍率估算可用月数（不构成运营期限承诺）。</p>
      <div class="form-grid-3">
        <label>
          一次性剩余总流量（GB）
          <input v-model.number="otRemainingGB" type="number" min="1" max="50000" class="tinput" />
        </label>
        <label>
          预计每月实际用量（GB）
          <input v-model.number="otMonthlyUsage" type="number" min="1" max="5000" class="tinput" />
        </label>
        <label>
          平均节点流量倍率
          <input v-model.number="otMultiplier" type="number" step="0.1" min="0.1" max="10" class="tinput" />
        </label>
      </div>
      <div class="result-panel">
        <p v-if="otResult.error" class="err-text">{{ otResult.error }}</p>
        <template v-else>
          <p>按月均扣减 <strong class="num">{{ otResult.effectiveMonthlyBilledGB }} GB</strong> 计算，预计可使用约 <strong class="num" style="color: var(--sky-primary); font-size: 1.25rem;">{{ otResult.estimatedMonths }} 个月</strong>。</p>
          <p class="tool-hint">注意：该结果为算术估算，不代表对服务商持续运营期限或节点倍率不变的保证。</p>
        </template>
      </div>
    </section>

    <!-- Tool 09 -->
    <section v-if="showTool('subscription-cost')" class="sky-card tool-box" id="subscription-cost">
      <h3>09｜软件授权 + 网络订阅总费用计算器</h3>
      <p class="tool-desc">区分一次性软件买断费（如 iOS 端 Shadowrocket / Stash）与周期性网络订阅支出，计算规划周期总花费。</p>
      <div class="form-grid-3">
        <label>
          规划使用时长（月）
          <input v-model.number="subMonths" type="number" min="1" max="60" class="tinput" />
        </label>
        <label>
          订阅计费方式
          <select v-model="subCycle" class="tinput">
            <option value="monthly">按月续费</option>
            <option value="yearly">按年续费（整年扣款）</option>
            <option value="one_time">一次性流量包</option>
          </select>
        </label>
        <label>
          单周期订阅价格（CNY）
          <input v-model.number="subServicePrice" type="number" min="0" class="tinput" />
        </label>
        <label>
          一次性客户端买断费用（CNY，如 0 或 22）
          <input v-model.number="subOneTimeSoft" type="number" min="0" class="tinput" />
        </label>
        <label>
          月付软件订阅费（CNY，如无填 0）
          <input v-model.number="subRecurringSoft" type="number" min="0" class="tinput" />
        </label>
      </div>
      <div class="result-panel">
        <p v-if="subCostResult.error" class="err-text">{{ subCostResult.error }}</p>
        <template v-else>
          <p>
            网络订阅支出（{{ subCostResult.chargePeriods }} 期）：<strong class="num">¥{{ subCostResult.totalServiceSpend }}</strong> ·
            软件支出：<strong class="num">¥{{ subCostResult.totalSoftwareSpend }}</strong> ·
            总支出：<strong class="num" style="color: var(--sky-primary); font-size: 1.2rem;">¥{{ subCostResult.grandTotal }}</strong>
            （折合月均 ¥{{ subCostResult.averageMonthly }}/月）
          </p>
        </template>
      </div>
    </section>

    <!-- Tool 10 -->
    <section v-if="showTool('troubleshooter')" class="sky-card tool-box" id="troubleshooter">
      <h3>10｜网络故障交互诊断助手</h3>
      <p class="tool-desc">无需上传订阅链接、密码或私人配置，选择当前异常现象即可获取分步排查清单。</p>
      <div class="check-row">
        <button
          v-for="(val, key) in symptomGuides"
          :key="key"
          type="button"
          :class="['tbtn', { active: symptom === key }]"
          @click="symptom = String(key)"
        >
          {{ val.title.split(' / ')[0] }}
        </button>
      </div>
      <div class="result-panel">
        <p><strong>当前排查项：{{ symptomGuides[symptom].title }}</strong></p>
        <ol class="check-list">
          <li v-for="(step, i) in symptomGuides[symptom].checks" :key="i">{{ step }}</li>
        </ol>
        <a :href="symptomGuides[symptom].nextUrl" class="sky-btn sky-btn-outline" style="margin-top: 8px;">阅读完整故障排查指南 →</a>
      </div>
    </section>

    <!-- Tool 11 -->
    <section v-if="showTool('evidence-viewer')" class="sky-card tool-box" id="evidence-viewer">
      <h3>11｜事实证据与数据冲突查阅器</h3>
      <p class="tool-desc">按品牌核查本站归档的 {{ evidence.length }} 张原始实测截图、{{ conflicts.length }} 条数据冲突处理记录与 {{ sources.length }} 份原始来源索引。</p>
      <div class="form-grid-2">
        <label>
          按品牌筛选原始实测截图
          <select v-model="evBrandFilter" class="tinput">
            <option value="all">全部含截图品牌（共 {{ evidence.length }} 张）</option>
            <option v-for="b in brands.filter((x) => x.hasMeasuredScreenshot)" :key="b.brandId" :value="b.brandId">
              {{ b.name }}（{{ b.evidenceIds.length }} 张）
            </option>
          </select>
        </label>
      </div>
      <div class="table-scroll" style="margin-top: 12px;">
        <table>
          <thead>
            <tr>
              <th>品牌</th>
              <th>证据类型</th>
              <th>采集时间</th>
              <th>协议与环境</th>
              <th>原图入口</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="ev in filteredEvidence" :key="ev.evidenceId">
              <td><a :href="`/brands/${ev.brandId}/#evidence`">{{ ev.brandName }}</a></td>
              <td>{{ ev.typeLabel }}</td>
              <td class="num">{{ ev.observedAt }}</td>
              <td>{{ ev.protocolDisplayed }} · {{ ev.backendEnv }}</td>
              <td><a :href="ev.publicPath" target="_blank" rel="noopener noreferrer">查看原图 ↗</a></td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- Tool 12 -->
    <section v-if="showTool('short-drama-cost')" class="sky-card tool-box" id="short-drama-cost">
      <h3>12｜AI 短剧与漫剧制作成本估算器</h3>
      <p class="tool-desc">按用户输入集数、单集时长、生成返工系数及计费单价估算参考预算（结果标明估算假设，不当作真实官方报价）。</p>
      <div class="form-grid-4">
        <label>总集数<input v-model.number="sdEpisodes" type="number" min="1" class="tinput" /></label>
        <label>每集成片秒数<input v-model.number="sdSecondsPerEp" type="number" min="5" class="tinput" /></label>
        <label>生成返工系数（≥1）<input v-model.number="sdRetryFactor" type="number" step="0.5" min="1" class="tinput" /></label>
        <label>视频每秒单价<input v-model.number="sdPricePerSec" type="number" step="0.1" min="0" class="tinput" /></label>
        <label>币种
          <select v-model="sdCurrency" class="tinput">
            <option value="CNY">人民币（CNY）</option>
            <option value="USD">美元（USD）</option>
          </select>
        </label>
        <label>会员分摊费用<input v-model.number="sdMember" type="number" min="0" class="tinput" /></label>
        <label>配音与素材授权<input v-model.number="sdAudio" type="number" min="0" class="tinput" /></label>
        <label>剪辑与人工费用<input v-model.number="sdLabor" type="number" min="0" class="tinput" /></label>
      </div>
      <div class="result-panel">
        <p v-if="sdResult.error" class="err-text">{{ sdResult.error }}</p>
        <template v-else>
          <p>
            成片总时长：<strong class="num">{{ sdResult.finalFinishedSeconds }} 秒</strong> ·
            预计计费生成：<strong class="num">{{ sdResult.billedGenerationSeconds }} 秒</strong> ·
            视频生成估算：<strong class="num">{{ sdResult.currency }} {{ sdResult.videoGenerationCost }}</strong> ·
            总预算估算：<strong class="num" style="color: var(--sky-primary); font-size: 1.2rem;">{{ sdResult.currency }} {{ sdResult.totalEstimatedBudget }}</strong>
            （约 {{ sdResult.currency }} {{ sdResult.costPerFinishedMinute }} / 成片分钟）
          </p>
          <p class="tool-hint">估算基于当前用户输入参数，不同平台积分/分辨率/会员换算口径与商用授权条件需在官方结算页核实。</p>
        </template>
      </div>
    </section>
  </div>
</template>

<style scoped>
.tools-nav {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 18px;
}
.tbtn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  border: 1px solid var(--sky-border);
  background: #FFFFFF;
  color: var(--sky-heading);
  padding: 7px 12px;
  border-radius: 10px;
  font-size: 0.84rem;
  font-weight: 600;
  cursor: pointer;
}
.tbtn.active {
  background: var(--sky-primary);
  border-color: var(--sky-primary);
  color: #FFFFFF;
}
.tnum {
  opacity: 0.75;
  font-size: 0.76rem;
}
.tool-box {
  margin: 16px 0;
}
.tool-box h3 {
  margin: 0 0 6px;
  font-size: 1.12rem;
  color: var(--sky-heading);
}
.tool-desc {
  margin: 0 0 14px;
  font-size: 0.88rem;
  color: var(--sky-muted);
}
.form-grid-2 {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}
.form-grid-3 {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
}
.form-grid-4 {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10px;
}
@media (max-width: 780px) {
  .form-grid-2, .form-grid-3, .form-grid-4 {
    grid-template-columns: 1fr;
  }
}
label {
  display: flex;
  flex-direction: column;
  gap: 5px;
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--sky-heading);
}
.tinput {
  border: 1px solid var(--sky-border);
  border-radius: 9px;
  padding: 8px 10px;
  font-size: 0.9rem;
  background: #FFFFFF;
  color: var(--sky-heading);
}
.tinput-sm {
  width: 78px;
  border: 1px solid var(--sky-border);
  border-radius: 7px;
  padding: 5px 7px;
  font-size: 0.86rem;
}
.check-row {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 12px;
}
.check-row label {
  flex-direction: row;
  align-items: center;
  font-weight: 500;
}
.result-panel {
  margin-top: 14px;
  padding: 14px 16px;
  border-radius: 12px;
  background: var(--sky-bg);
  border: 1px solid var(--sky-border);
  font-size: 0.9rem;
}
.result-panel p {
  margin: 0 0 6px;
}
.tool-hint {
  font-size: 0.8rem;
  color: var(--sky-muted);
}
.err-text {
  color: var(--sky-warn);
  font-weight: 700;
}
.chip-wrap {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 8px;
}
.brand-chip {
  background: #FFFFFF;
  border: 1px solid var(--sky-border);
  border-radius: 8px;
  padding: 5px 10px;
  font-size: 0.82rem;
  color: var(--sky-primary);
  text-decoration: none;
}
.brand-chip:hover {
  background: var(--sky-tint);
}
.check-list {
  margin: 8px 0 8px 18px;
  padding: 0;
  line-height: 1.65;
}
</style>
