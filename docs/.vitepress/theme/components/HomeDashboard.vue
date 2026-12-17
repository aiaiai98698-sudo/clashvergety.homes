<script setup lang="ts">
import { ref, computed } from 'vue'
import brands from '../../../../data/brands.json'
import plans from '../../../../data/plans.json'
import updateLog from '../../../../data/content-update-log.json'
import stats from '../../../../data/site-stats.json'
import SkyCloudHero from './SkyCloudHero.vue'
import AffiliateButton from './AffiliateButton.vue'
import BrandDirectory from './BrandDirectory.vue'
import NetworkCloudGraph from './NetworkCloudGraph.vue'
import ObservatoryCharts from './ObservatoryCharts.vue'

const guangsuyun = brands.find((b) => b.brandId === 'guangsuyun')!
const gsyShowcasePlans = plans
  .filter((p) => p.brandId === 'guangsuyun' && p.inFixedShowcase)
  .sort((a, b) => a.showcaseOrder - b.showcaseOrder)

const deviceEntries = [
  { title: 'Windows 电脑', sub: 'Clash Verge Rev / v2rayN · 系统代理与 TUN', href: '/devices/windows/' },
  { title: 'macOS 电脑', sub: 'Apple Silicon / Intel · Surge Mac / FlClash', href: '/devices/macos/' },
  { title: 'Android 手机', sub: 'FlClash / v2rayNG · ABI 与按应用分流', href: '/devices/android/' },
  { title: 'iPhone 与 iPad', sub: 'Shadowrocket / Stash · 官方商店正版指南', href: '/devices/ios/' },
  { title: 'Linux 终端', sub: '桌面 GUI / v2rayA / sing-box 命令行', href: '/devices/linux/' },
  { title: '路由器与家庭网络', sub: 'OpenClash / Nikki / HomeProxy 局域网覆盖', href: '/devices/router/' },
]

// Section F Quick Matcher (strictly rule-based, transparent)
const qCycle = ref<'monthly' | 'yearly' | 'one_time'>('monthly')
const qMaxPrice = ref(30)
const qMatches = computed(() =>
  plans
    .filter(
      (p) =>
        p.billingCycle === qCycle.value &&
        p.saleStatus !== 'historical' &&
        p.saleStatus !== 'conflict_unverified' &&
        p.price !== null &&
        p.price > 0 &&
        p.price <= qMaxPrice.value
    )
    .sort((a, b) => (a.price || 0) - (b.price || 0))
    .slice(0, 6)
)
</script>

<template>
  <div class="home-page">
    <!-- A. Original Sky Cloud Hero -->
    <SkyCloudHero />

    <div class="sky-container home-sections">
      <!-- B. 6-Device Quick Entry -->
      <section class="home-sec" aria-labelledby="sec-devices">
        <div class="sec-head">
          <div>
            <h2 id="sec-devices">多设备场景快速入口</h2>
            <p>先确定设备与客户端，再核对订阅格式与协议兼容，避免买到不适配终端的套餐。</p>
          </div>
          <a href="/devices/" class="sec-more">进入设备专题总览 →</a>
        </div>
        <div class="device-grid">
          <a v-for="d in deviceEntries" :key="d.href" :href="d.href" class="sky-card dev-card">
            <strong>{{ d.title }}</strong>
            <span>{{ d.sub }}</span>
          </a>
        </div>
      </section>

      <!-- C. Guangsuyun Featured Primary Research -->
      <section class="home-sec" aria-labelledby="sec-gsy">
        <div class="sec-head">
          <div>
            <span class="sky-badge ok" style="margin-bottom: 6px;">第一主推品牌专项研究 · 透明商业展示</span>
            <h2 id="sec-gsy">光速云重点研究：4 档确认套餐、Clash 兼容与 6 张原始实测截图</h2>
            <p>
              资料记载 2020 年运营，支持自研客户端与 Clash / Shadowrocket 第三方订阅。下方固定套餐严格按“月付 → 年付 → 一次性”展示专项资料确认的 4 档产品（V2.2 另记 34/68/138 元月付档已登记冲突待核实）。
            </p>
          </div>
          <a href="/brands/guangsuyun/" class="sky-btn sky-btn-primary">阅读光速云万字旗舰评测</a>
        </div>

        <div class="gsy-layout">
          <div class="gsy-plans-grid">
            <article v-for="p in gsyShowcasePlans" :key="p.planId" class="sky-card gsy-plan-card">
              <div class="gsy-plan-top">
                <span class="sky-badge">{{ p.billingCycleLabel }}</span>
                <span class="sky-badge neutral">{{ p.discounts }}</span>
              </div>
              <h3>{{ p.name }}</h3>
              <p class="gsy-price num">{{ p.priceDisplay }}</p>
              <p class="gsy-traffic">{{ p.trafficDisplay }}</p>
              <ul class="gsy-bullets">
                <li>线路资料：{{ p.routeTier }}</li>
                <li>设备资料：{{ p.deviceLimit }}</li>
                <li v-if="p.claimedSpeed && p.claimedSpeed !== '未单独注明'">规格说明：{{ p.claimedSpeed }}</li>
              </ul>
              <p class="gsy-note">{{ p.notes }}</p>
            </article>
          </div>

          <aside class="sky-card gsy-aside">
            <h3>光速云核心核验要点</h3>
            <ul class="gsy-check-ul">
              <li><strong>价格口径：</strong>轻量版 99 元/年折合 8.25 元/月，并非实际月付；147 元套餐为 247GB 一次性总量，非每月重置。</li>
              <li><strong>带宽口径：</strong>极速版标注“单节点最高 2.5Gbps”为品牌标称端口规格，不代表家用宽带实测速率。</li>
              <li><strong>实测证据：</strong>本站已归档 2026-08-11 节点测速图及 2026-08-19 电信/移动/联通 62 节点与 70 节点流媒体原始截图共 6 张。</li>
              <li><strong>优惠提示：</strong>新人优惠码资料记载 <code>AMM</code>（轻量版与 147 元套餐专项资料注明不打折，活动条件以结算页为准）。</li>
            </ul>
            <AffiliateButton brand-id="guangsuyun" label="前往光速云注册入口" />
          </aside>
        </div>
      </section>

      <!-- D. Comprehensive 34-Brand Directory -->
      <section class="home-sec" aria-labelledby="sec-brands">
        <div class="sec-head">
          <div>
            <h2 id="sec-brands">综合机场品牌数据库（全部 {{ stats.brandCount }} 家收录）</h2>
            <p>默认按指定商业展示顺序排列（前 15 家为主推与重点推荐，16–34 为其他收录），支持按月付/年付/实测截图主动筛选；4 家历史档案已明确标注。</p>
          </div>
          <a href="/brands/" class="sec-more">进入完整 34 家品牌库 →</a>
        </div>
        <BrandDirectory :limit="12" :show-filters="true" />
      </section>

      <!-- E. Interactive Network Subscription Cloud Map -->
      <section class="home-sec" aria-labelledby="sec-graph">
        <div class="sec-head">
          <div>
            <h2 id="sec-graph">网络订阅云图：设备、客户端、内核、协议与品牌关系</h2>
            <p>探索 {{ stats.graphNodeCount }} 个网络知识实体与 {{ stats.graphEdgeCount }} 条可追溯语义关联，直达对应专题与档案。</p>
          </div>
          <a href="/tools/#cloud-graph" class="sec-more">打开全屏工具版 →</a>
        </div>
        <NetworkCloudGraph :compact="true" />
      </section>

      <!-- F. Quick Device & Plan Matcher -->
      <section class="home-sec" aria-labelledby="sec-matcher">
        <div class="sec-head">
          <div>
            <h2 id="sec-matcher">快速预算与周期套餐筛选</h2>
            <p>固定商业卡片与自主筛选严格分离：按真实付款周期与预算直接筛出透明候选档位。</p>
          </div>
          <a href="/tools/#scenario-filter" class="sec-more">打开全部 12 款消费决策工具 →</a>
        </div>
        <div class="sky-card">
          <div class="matcher-bar">
            <label>
              付款周期
              <select v-model="qCycle" class="m-input">
                <option value="monthly">月付套餐</option>
                <option value="yearly">年付套餐</option>
                <option value="one_time">一次性不限时</option>
              </select>
            </label>
            <label>
              单次实付上限（CNY）
              <input v-model.number="qMaxPrice" type="number" min="5" max="1000" class="m-input" />
            </label>
          </div>
          <div class="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>品牌</th>
                  <th>套餐</th>
                  <th>实付价格</th>
                  <th>名义流量</th>
                  <th>名义每 GB</th>
                  <th>品牌档案</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="p in qMatches" :key="p.planId">
                  <td>{{ p.brandName }}</td>
                  <td>{{ p.name }}</td>
                  <td class="num">{{ p.priceDisplay }}</td>
                  <td>{{ p.trafficDisplay }}</td>
                  <td class="num">{{ p.costPerGB ? `¥${p.costPerGB.toFixed(3)}` : '待核实' }}</td>
                  <td><a :href="`/brands/${p.brandId}/`">查看详情 →</a></td>
                </tr>
                <tr v-if="qMatches.length === 0">
                  <td colspan="6">当前条件下无匹配项，可调高预算上限（如年付调至 150 元）。</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- G. Network Observatory & Evidence -->
      <section class="home-sec" aria-labelledby="sec-obs">
        <div class="sec-head">
          <div>
            <h2 id="sec-obs">线路、节点观测与真实证据覆蓋</h2>
            <p>所有图表基于统一 JSON 数据底座动态生成，零虚构测速、零虚假在线率，原始实测截图完整保留测试时间与异常条目。</p>
          </div>
          <a href="/network/evidence/" class="sec-more">查阅全部 24 张原始实测截图 →</a>
        </div>
        <ObservatoryCharts chart="evidence-coverage" />
        <ObservatoryCharts chart="monthly-pricing" />
      </section>

      <!-- H & I. Asymmetric Editorial Pillars + Guides -->
      <section class="home-sec" aria-labelledby="sec-pillars">
        <div class="sec-head">
          <div>
            <h2 id="sec-pillars">原创旗舰研究、使用教程与故障排查</h2>
            <p>三大内容体系协同互链：品牌数据研究、多设备客户端教程与风险避坑档案。</p>
          </div>
        </div>
        <div class="asym-grid">
          <div class="sky-card">
            <h3>旗舰深度研究（S / A 级支柱）</h3>
            <ul class="link-list">
              <li><a href="/brands/guangsuyun/">光速云万字级完整深度评测：4 档套餐、三网实测与多端兼容</a></li>
              <li><a href="/airports/">Clash 订阅与机场推荐全指南：34 家品牌选择框架</a></li>
              <li><a href="/devices/multi-device/">手机、电脑与平板多设备网络订阅选择研究</a></li>
              <li><a href="/network/routes/">IEPL / IPLC / BGP 专线与网络性能指标完整研究</a></li>
              <li><a href="/clients/">28 份代理客户端、内核、协议与订阅格式关系指南</a></li>
              <li><a href="/plans/">月付、年付与不限时一次性流量消费研究</a></li>
            </ul>
          </div>
          <div class="sky-card">
            <h3>高频教程与故障排查</h3>
            <ul class="link-list">
              <li><a href="/guides/clash-setup/">Clash Verge Rev / FlClash 订阅导入与基础配置</a></li>
              <li><a href="/guides/troubleshooting/">订阅更新失败、节点超时与连接异常分步排查</a></li>
              <li><a href="/guides/tun-dns/">系统代理、TUN 虚拟网卡与 DNS 分流原理</a></li>
              <li><a href="/guides/ai-office-network/">AI 办公（ChatGPT/Claude/Gemini）与流媒体网络条件</a></li>
              <li><a href="/guides/vpn-vs-proxy/">VPN、游戏加速器与机场代理服务的本质区别</a></li>
              <li><a href="/risk/">机场跑路预警、长期预付风险与数据冲突台账</a></li>
            </ul>
          </div>
        </div>
      </section>

      <!-- J & K. Update Log + Extended Knowledge Resources -->
      <section class="home-sec" aria-labelledby="sec-ext">
        <div class="asym-grid">
          <div class="sky-card">
            <h2 id="sec-ext" style="font-size: 1.18rem; margin: 0 0 12px;">数据来源与真实更新记录</h2>
            <ul class="log-list">
              <li v-for="(item, i) in updateLog" :key="i">
                <span class="sky-badge neutral num">{{ item.date }}</span>
                <div>
                  <strong>{{ item.type }}</strong>
                  <p>{{ item.summary }}</p>
                </div>
              </li>
            </ul>
            <a href="/about/changelog/" class="sec-more">查看完整更新与核验台账 →</a>
          </div>

          <div class="sky-card">
            <h2 style="font-size: 1.18rem; margin: 0 0 12px;">扩展知识资源（AI 工具 · 免费资源 · AI 短剧）</h2>
            <p style="font-size: 0.88rem; color: var(--sky-muted); margin: 0 0 14px;">
              完整导入 133 份扩展工具与资源档案并执行跨库实体去重（不强制绑定机场购买，工具官方资格与网络条件独立说明）。
            </p>
            <div class="ext-cards">
              <a href="/ai/" class="ext-item">
                <strong>AI 工具知识库（{{ stats.aiToolCount }} 份）</strong>
                <span>对话、办公、编程开发、搜索研究、图像视频与本地模型</span>
              </a>
              <a href="/resources/" class="ext-item">
                <strong>免费资源分享大全（{{ stats.freeResourceCount }} 份）</strong>
                <span>网络检测、SEO 工具、开源桌面软件、学习文档与设计素材</span>
              </a>
              <a href="/ai/short-drama/" class="ext-item">
                <strong>AI 短剧与漫剧制作大全（{{ stats.shortDramaToolCount }} 份）</strong>
                <span>六类工具、九步制作工作流、角色一致性、成本计算与版权核查</span>
              </a>
            </div>
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.home-sections {
  display: flex;
  flex-direction: column;
  gap: 40px;
  padding-top: 32px;
}
.sec-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 12px;
  margin-bottom: 16px;
}
.sec-head h2 {
  margin: 0 0 6px;
  font-size: clamp(1.25rem, 2.2vw, 1.62rem);
  color: var(--sky-heading);
  font-weight: 800;
}
.sec-head p {
  margin: 0;
  font-size: 0.92rem;
  color: var(--sky-muted);
  max-width: 820px;
}
.sec-more {
  color: var(--sky-primary);
  font-weight: 700;
  font-size: 0.9rem;
  text-decoration: none;
  white-space: nowrap;
}
.sec-more:hover {
  text-decoration: underline;
}
.device-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 860px) {
  .device-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 500px) {
  .device-grid {
    grid-template-columns: 1fr;
  }
}
.dev-card {
  display: flex;
  flex-direction: column;
  gap: 5px;
  text-decoration: none;
  padding: 16px 18px;
}
.dev-card strong {
  color: var(--sky-heading);
  font-size: 1.02rem;
}
.dev-card span {
  color: var(--sky-muted);
  font-size: 0.84rem;
}
.gsy-layout {
  display: grid;
  grid-template-columns: 1.45fr 0.85fr;
  gap: 18px;
  align-items: start;
}
@media (max-width: 960px) {
  .gsy-layout {
    grid-template-columns: 1fr;
  }
}
.gsy-plans-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 600px) {
  .gsy-plans-grid {
    grid-template-columns: 1fr;
  }
}
.gsy-plan-card {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.gsy-plan-top {
  display: flex;
  justify-content: space-between;
  gap: 6px;
  flex-wrap: wrap;
}
.gsy-plan-card h3 {
  margin: 0;
  font-size: 1.04rem;
  color: var(--sky-heading);
}
.gsy-price {
  margin: 0;
  font-size: 1.24rem;
  font-weight: 800;
  color: var(--sky-primary);
}
.gsy-traffic {
  margin: 0;
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--sky-ok);
}
.gsy-bullets {
  margin: 4px 0;
  padding-left: 16px;
  font-size: 0.82rem;
  color: var(--sky-heading);
  line-height: 1.6;
}
.gsy-note {
  margin: auto 0 0;
  font-size: 0.78rem;
  color: var(--sky-muted);
  line-height: 1.5;
}
.gsy-aside h3 {
  margin: 0 0 12px;
  font-size: 1.08rem;
  color: var(--sky-heading);
}
.gsy-check-ul {
  margin: 0 0 16px;
  padding-left: 16px;
  font-size: 0.86rem;
  line-height: 1.65;
  color: var(--sky-muted);
}
.gsy-check-ul strong {
  color: var(--sky-heading);
}
.matcher-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  margin-bottom: 14px;
}
.matcher-bar label {
  display: flex;
  flex-direction: column;
  gap: 5px;
  font-size: 0.84rem;
  font-weight: 600;
}
.m-input {
  border: 1px solid var(--sky-border);
  border-radius: 9px;
  padding: 8px 12px;
  min-width: 190px;
  background: #FFFFFF;
}
.asym-grid {
  display: grid;
  grid-template-columns: 1.12fr 0.88fr;
  gap: 18px;
}
@media (max-width: 860px) {
  .asym-grid {
    grid-template-columns: 1fr;
  }
}
.link-list {
  margin: 12px 0 0;
  padding-left: 18px;
  display: flex;
  flex-direction: column;
  gap: 9px;
}
.link-list a {
  color: var(--sky-heading);
  text-decoration: none;
  font-size: 0.92rem;
  font-weight: 500;
}
.link-list a:hover {
  color: var(--sky-primary);
  text-decoration: underline;
}
.log-list {
  list-style: none;
  padding: 0;
  margin: 0 0 14px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.log-list li {
  display: flex;
  gap: 10px;
  align-items: flex-start;
  font-size: 0.85rem;
}
.log-list p {
  margin: 3px 0 0;
  color: var(--sky-muted);
  line-height: 1.5;
}
.ext-cards {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.ext-item {
  display: flex;
  flex-direction: column;
  gap: 3px;
  padding: 12px 14px;
  border-radius: 11px;
  background: var(--sky-bg);
  border: 1px solid var(--sky-border);
  text-decoration: none;
}
.ext-item:hover {
  border-color: var(--sky-primary);
}
.ext-item strong {
  color: var(--sky-heading);
  font-size: 0.95rem;
}
.ext-item span {
  color: var(--sky-muted);
  font-size: 0.82rem;
}
</style>
