<script setup lang="ts">
import { ref, computed } from 'vue'
import stats from '../../../../data/site-stats.json'

interface DeviceNode {
  id: string
  label: string
  client: string
  format: string
  routeHint: string
  href: string
  x: number
  y: number
}

const deviceNodes: DeviceNode[] = [
  { id: 'windows', label: 'Windows 电脑', client: 'Clash Verge Rev / v2rayN', format: 'Clash YAML / 节点 URI', routeHint: '系统代理 + TUN 虚拟网卡', href: '/devices/windows/', x: 92, y: 74 },
  { id: 'macos', label: 'macOS 电脑', client: 'Clash Verge Rev / Surge Mac', format: 'Clash YAML / Surge 配置', routeHint: 'Apple Silicon / Intel 原生适配', href: '/devices/macos/', x: 92, y: 162 },
  { id: 'android', label: 'Android 手机', client: 'FlClash / v2rayNG / Hiddify', format: 'Clash YAML / sing-box JSON', routeHint: 'VPNService 按应用分流', href: '/devices/android/', x: 92, y: 250 },
  { id: 'ios', label: 'iPhone / iPad', client: 'Shadowrocket / Stash / Surge', format: '通用订阅 / Stash YAML', routeHint: '官方商店正版与内存限制核对', href: '/devices/ios/', x: 468, y: 74 },
  { id: 'linux', label: 'Linux 终端', client: 'Clash Verge Rev / v2rayA', format: 'Clash YAML / sing-box JSON', routeHint: '桌面 GUI 或 systemd 透明代理', href: '/devices/linux/', x: 468, y: 162 },
  { id: 'router', label: 'OpenWrt 路由器', client: 'OpenClash / Nikki / HomeProxy', format: 'Mihomo / sing-box 规则集', routeHint: '家庭局域网多设备统一覆盖', href: '/devices/router/', x: 468, y: 250 },
]

const activeId = ref<string>('windows')
const activeNode = computed(
  () => deviceNodes.find((d) => d.id === activeId.value) || deviceNodes[0]
)
</script>

<template>
  <section class="hero-band">
    <div class="sky-container hero-grid">
      <div class="hero-copy">
        <div class="hero-eyebrow">
          <span class="sky-badge">clash订阅云 · clashvergety.homes</span>
          <span class="sky-badge ok">看懂网络订阅，连接每一种使用场景</span>
        </div>
        <h1 class="hero-h1">Clash订阅与机场推荐：多设备网络服务选择指南</h1>
        <p class="hero-lead">
          以“设备 → 客户端 → 订阅格式 → 网络协议 → 线路节点 → 品牌套餐 → 实测证据”八阶模型，拆解
          <strong>{{ stats.brandCount }}</strong> 家机场品牌档案、<strong>{{ stats.clientCount }}</strong> 份多平台客户端资料与
          <strong>{{ stats.evidenceScreenshotCount }}</strong> 张原始实测截图，帮助你在透明数据口径下做出理性消费决策。
        </p>
        <div class="hero-actions">
          <a href="/airports/" class="sky-btn sky-btn-primary">查看综合机场推荐</a>
          <a href="/brands/guangsuyun/" class="sky-btn sky-btn-outline">光速云旗舰深评（主推）</a>
          <a href="/tools/" class="sky-btn sky-btn-outline">进入 12 款决策工具</a>
        </div>
        <dl class="hero-stats">
          <div>
            <dt>机场品牌档案</dt>
            <dd class="num">{{ stats.brandCount }} 家</dd>
          </div>
          <div>
            <dt>结构化套餐</dt>
            <dd class="num">{{ stats.structuredPlanCount }} 条</dd>
          </div>
          <div>
            <dt>原始实测截图</dt>
            <dd class="num">{{ stats.evidenceScreenshotCount }} 张</dd>
          </div>
          <div>
            <dt>多端客户端</dt>
            <dd class="num">{{ stats.clientCount }} 份</dd>
          </div>
        </dl>
      </div>

      <div class="hero-cloud-card" aria-label="天空网络云端概念拓扑结构">
        <div class="cloud-card-head">
          <strong>多设备网络订阅概念云图</strong>
          <span class="cloud-note">概念结构示意 · 非实时在线监控</span>
        </div>

        <svg
          viewBox="0 0 560 326"
          width="560"
          height="326"
          class="cloud-svg"
          role="img"
          aria-label="等轴测天空网络云端架构：展示六类设备通过客户端与订阅格式连接网络协议与品牌服务的概念关系"
        >
          <defs>
            <linearGradient id="cloudCoreGrad" x1="210" y1="90" x2="350" y2="230" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stop-color="#2765BB" />
              <stop offset="100%" stop-color="#348B80" />
            </linearGradient>
          </defs>

          <!-- Subtle Isometric Background Grid -->
          <polygon points="280,18 524,158 280,308 36,158" fill="#F3F7FC" stroke="#D4E1EF" stroke-width="1.2" />
          <polygon points="280,58 466,162 280,268 94,162" fill="#EBF2FB" stroke="#D4E1EF" stroke-width="1" stroke-dasharray="4 4" />

          <!-- Connection Paths -->
          <g v-for="node in deviceNodes" :key="'line-' + node.id">
            <path
              :d="node.x < 280 ? `M ${node.x + 70} ${node.y} C 210 ${node.y}, 210 162, 232 162` : `M ${node.x - 70} ${node.y} C 350 ${node.y}, 350 162, 328 162`"
              fill="none"
              :stroke="activeId === node.id ? '#2765BB' : '#B9CEE6'"
              :stroke-width="activeId === node.id ? 2.6 : 1.4"
              :stroke-dasharray="activeId === node.id ? 'none' : '5 4'"
            />
          </g>

          <!-- Center Isometric Cloud Hub -->
          <g transform="translate(280, 162)">
            <polygon points="0,-54 68,-16 0,22 -68,-16" fill="url(#cloudCoreGrad)" opacity="0.96" />
            <polygon points="-68,-16 0,22 0,44 -68,6" fill="#1D4F96" />
            <polygon points="68,-16 0,22 0,44 68,6" fill="#2A756B" />
            <text x="0" y="-16" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">Clash 订阅云图</text>
            <text x="0" y="3" text-anchor="middle" fill="#E1EDFC" font-size="10">内核 · 协议 · 线路 · 套餐</text>
          </g>

          <!-- Interactive 6 Device Nodes -->
          <g
            v-for="node in deviceNodes"
            :key="node.id"
            class="svg-node"
            tabindex="0"
            role="button"
            :aria-label="`查看 ${node.label} 订阅连接概念路径`"
            @click="activeId = node.id"
            @keydown.enter.prevent="activeId = node.id"
            @keydown.space.prevent="activeId = node.id"
          >
            <rect
              :x="node.x - 70"
              :y="node.y - 24"
              width="140"
              height="48"
              rx="10"
              :fill="activeId === node.id ? '#2765BB' : '#FFFFFF'"
              :stroke="activeId === node.id ? '#173557' : '#C3D6EB'"
              stroke-width="1.5"
            />
            <text
              :x="node.x"
              :y="node.y - 3"
              text-anchor="middle"
              :fill="activeId === node.id ? '#FFFFFF' : '#173557'"
              font-size="12"
              font-weight="700"
            >
              {{ node.label }}
            </text>
            <text
              :x="node.x"
              :y="node.y + 13"
              text-anchor="middle"
              :fill="activeId === node.id ? '#E1EDFC' : '#617D99'"
              font-size="9.5"
            >
              {{ node.client.split('/')[0].trim() }}
            </text>
          </g>
        </svg>

        <div class="cloud-detail">
          <div class="cloud-detail-row">
            <span class="sky-badge">{{ activeNode.label }}</span>
            <span class="cloud-detail-text">常见客户端：<strong>{{ activeNode.client }}</strong></span>
          </div>
          <div class="cloud-detail-row">
            <span class="cloud-detail-text">订阅格式：{{ activeNode.format }} · 要点：{{ activeNode.routeHint }}</span>
            <a :href="activeNode.href" class="cloud-link">进入专题 →</a>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.hero-band {
  padding: 36px 0 28px;
  background: linear-gradient(180deg, #EAF2FC 0%, #F3F7FC 100%);
  border-bottom: 1px solid var(--sky-border);
}
.hero-grid {
  display: grid;
  grid-template-columns: 1.08fr 0.92fr;
  gap: 28px;
  align-items: center;
}
@media (max-width: 980px) {
  .hero-grid {
    grid-template-columns: 1fr;
  }
}
.hero-eyebrow {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 14px;
}
.hero-h1 {
  font-size: clamp(1.65rem, 3.2vw, 2.38rem);
  line-height: 1.24;
  color: var(--sky-heading);
  font-weight: 800;
  margin: 0 0 14px;
}
.hero-lead {
  font-size: 1rem;
  line-height: 1.72;
  color: var(--sky-muted);
  margin: 0 0 20px;
}
.hero-lead strong {
  color: var(--sky-heading);
}
.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 22px;
}
.hero-stats {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10px;
  margin: 0;
  padding: 14px;
  background: #FFFFFF;
  border: 1px solid var(--sky-border);
  border-radius: 14px;
}
@media (max-width: 520px) {
  .hero-stats {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
.hero-stats dt {
  font-size: 0.76rem;
  color: var(--sky-muted);
}
.hero-stats dd {
  margin: 2px 0 0;
  font-size: 1.15rem;
  font-weight: 800;
  color: var(--sky-primary);
}
.hero-cloud-card {
  background: #FFFFFF;
  border: 1px solid var(--sky-border);
  border-radius: 18px;
  padding: 16px;
  box-shadow: 0 10px 28px rgba(23, 53, 87, 0.07);
}
.cloud-card-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
  font-size: 0.9rem;
}
.cloud-note {
  font-size: 0.75rem;
  color: var(--sky-muted);
  background: var(--sky-bg);
  padding: 2px 8px;
  border-radius: 6px;
}
.cloud-svg {
  width: 100%;
  height: auto;
  display: block;
}
.svg-node {
  cursor: pointer;
}
.svg-node:focus {
  outline: 2px solid var(--sky-primary);
}
.cloud-detail {
  margin-top: 10px;
  padding-top: 10px;
  border-top: 1px solid var(--sky-border);
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.cloud-detail-row {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  font-size: 0.84rem;
}
.cloud-detail-text {
  color: var(--sky-muted);
}
.cloud-detail-text strong {
  color: var(--sky-heading);
}
.cloud-link {
  color: var(--sky-primary);
  font-weight: 700;
  text-decoration: none;
}
.cloud-link:hover {
  text-decoration: underline;
}
</style>
