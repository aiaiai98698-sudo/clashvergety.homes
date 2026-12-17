<script setup lang="ts">
import { ref, computed } from 'vue'
import graphData from '../../../../data/entity-relationship-map.json'

const props = withDefaults(
  defineProps<{
    compact?: boolean
  }>(),
  {
    compact: false,
  }
)

const typeOptions = [
  { key: 'all', label: '全部实体' },
  { key: 'device', label: '设备平台' },
  { key: 'client', label: '代理客户端' },
  { key: 'core', label: '网络内核' },
  { key: 'protocol', label: '网络协议' },
  { key: 'format', label: '订阅格式' },
  { key: 'route', label: '线路架构' },
  { key: 'region', label: '节点地区' },
  { key: 'brand', label: '机场品牌' },
]

const selectedType = ref('brand')
const searchKw = ref('')
const selectedNodeId = ref('brand-guangsuyun')

const nodeMap = new Map(graphData.nodes.map((n) => [n.id, n]))

const filteredNodes = computed(() => {
  const kw = searchKw.value.trim().toLowerCase()
  return graphData.nodes.filter((n) => {
    if (selectedType.value !== 'all' && n.type !== selectedType.value) return false
    if (kw && !n.name.toLowerCase().includes(kw) && !n.summary.toLowerCase().includes(kw)) {
      return false
    }
    return true
  })
})

const selectedNode = computed(
  () => nodeMap.get(selectedNodeId.value) || graphData.nodes[0]
)

const relatedEdges = computed(() => {
  const id = selectedNode.value.id
  const out: Array<{ direction: string; relation: string; peer: any; evidence: string }> = []
  for (const e of graphData.edges) {
    if (e.from === id && nodeMap.has(e.to)) {
      out.push({
        direction: '指向',
        relation: e.relation,
        peer: nodeMap.get(e.to),
        evidence: e.evidence,
      })
    } else if (e.to === id && nodeMap.has(e.from)) {
      out.push({
        direction: '来自',
        relation: e.relation,
        peer: nodeMap.get(e.from),
        evidence: e.evidence,
      })
    }
  }
  return out
})

const radialPositions = computed(() => {
  const items = relatedEdges.value.slice(0, 10)
  const cx = 280
  const cy = 155
  const rx = 200
  const ry = 112
  return items.map((rel, idx) => {
    const angle = (Math.PI * 2 * idx) / Math.max(items.length, 1) - Math.PI / 2
    return {
      ...rel,
      x: Math.round(cx + rx * Math.cos(angle)),
      y: Math.round(cy + ry * Math.sin(angle)),
    }
  })
})
</script>

<template>
  <div class="graph-shell" id="cloud-graph">
    <div class="graph-top">
      <div>
        <h3 class="graph-title">网络订阅实体云图浏览器</h3>
        <p class="graph-sub">
          共收录 <strong>{{ graphData.nodes.length }}</strong> 个知识实体、<strong>{{ graphData.edges.length }}</strong> 条可追溯关系。点击任意实体节点，查看其客户端、协议、订阅格式、线路资料与证据关联（品牌与实体关系不代表真实物理网络链路）。
        </p>
      </div>
      <span class="sky-badge ok">本地静态运行 · 不收集订阅链接</span>
    </div>

    <div class="graph-controls">
      <div class="graph-tabs" role="tablist" aria-label="实体类型筛选">
        <button
          v-for="opt in typeOptions"
          :key="opt.key"
          type="button"
          :class="['gtab', { active: selectedType === opt.key }]"
          @click="selectedType = opt.key"
        >
          {{ opt.label }}
        </button>
      </div>
      <input
        v-model="searchKw"
        type="search"
        class="gsearch"
        placeholder="筛选实体名称，如：光速云、Clash Verge Rev、VLESS、IEPL..."
        aria-label="筛选云图实体"
      />
    </div>

    <div class="graph-body">
      <div class="graph-list-col" role="listbox" aria-label="实体列表">
        <button
          v-for="node in filteredNodes.slice(0, compact ? 18 : 48)"
          :key="node.id"
          type="button"
          :class="['gnode-btn', { active: selectedNode.id === node.id }]"
          @click="selectedNodeId = node.id"
        >
          <span class="gnode-name">{{ node.name }}</span>
          <span class="gnode-type">{{ node.typeLabel }}</span>
        </button>
        <p v-if="filteredNodes.length === 0" class="gempty">无匹配实体，请切换类型或清空搜索词。</p>
      </div>

      <div class="graph-visual-col">
        <div class="obs-frame graph-canvas-box">
          <div class="obs-header">
            <div>
              <p class="obs-title">{{ selectedNode.name }}（{{ selectedNode.typeLabel }}）</p>
              <span class="obs-meta">{{ selectedNode.summary }}</span>
            </div>
            <a :href="selectedNode.url" class="sky-btn sky-btn-primary" style="padding: 6px 12px; min-height: 34px; font-size: 0.82rem;">
              打开实体档案 →
            </a>
          </div>

          <svg
            viewBox="0 0 560 310"
            width="560"
            height="310"
            class="graph-svg"
            role="img"
            :aria-label="`${selectedNode.name} 的关联实体关系云图`"
          >
            <g v-for="(item, i) in radialPositions" :key="'edge-' + i">
              <line
                x1="280"
                y1="155"
                :x2="item.x"
                :y2="item.y"
                stroke="#334155"
                stroke-width="1.6"
                stroke-dasharray="4 3"
              />
              <text
                :x="Math.round((280 + item.x) / 2)"
                :y="Math.round((155 + item.y) / 2) - 4"
                text-anchor="middle"
                fill="#B3C0D1"
                font-size="9.5"
              >
                {{ item.relation }}
              </text>
              <g
                class="svg-peer"
                tabindex="0"
                role="button"
                :aria-label="`切换到关联实体 ${item.peer.name}`"
                @click="selectedNodeId = item.peer.id"
                @keydown.enter.prevent="selectedNodeId = item.peer.id"
              >
                <rect
                  :x="item.x - 62"
                  :y="item.y - 16"
                  width="124"
                  height="32"
                  rx="8"
                  fill="#1E2B40"
                  stroke="#54C6A0"
                  stroke-width="1.2"
                />
                <text
                  :x="item.x"
                  :y="item.y + 4"
                  text-anchor="middle"
                  fill="#F1F5F9"
                  font-size="10.5"
                  font-weight="600"
                >
                  {{ item.peer.name.length > 11 ? item.peer.name.slice(0, 10) + '…' : item.peer.name }}
                </text>
              </g>
            </g>

            <!-- Center Node -->
            <rect x="206" y="131" width="148" height="48" rx="12" fill="#2765BB" stroke="#E1EDFC" stroke-width="2" />
            <text x="280" y="152" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700">
              {{ selectedNode.name.length > 12 ? selectedNode.name.slice(0, 11) + '…' : selectedNode.name }}
            </text>
            <text x="280" y="168" text-anchor="middle" fill="#E1EDFC" font-size="9.5">
              {{ selectedNode.typeLabel }} · {{ relatedEdges.length }} 条关系
            </text>
          </svg>

          <div class="obs-watermark">
            <span>关联数据源自统一知识底座（非物理链路拓扑）</span>
            <span class="obs-watermark-brand">clash订阅云 · clashvergety.homes</span>
          </div>
        </div>

        <!-- Static HTML Accessible Relationship Table -->
        <div class="table-scroll">
          <table>
            <thead>
              <tr>
                <th>方向</th>
                <th>语义关系</th>
                <th>关联实体</th>
                <th>实体类别</th>
                <th>依据来源</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(rel, idx) in relatedEdges.slice(0, compact ? 8 : 20)" :key="idx">
                <td>{{ rel.direction }}</td>
                <td>{{ rel.relation }}</td>
                <td><a :href="rel.peer.url">{{ rel.peer.name }}</a></td>
                <td>{{ rel.peer.typeLabel }}</td>
                <td>{{ rel.evidence }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.graph-shell {
  background: #FFFFFF;
  border: 1px solid var(--sky-border);
  border-radius: 16px;
  padding: 20px;
  margin: 18px 0;
}
.graph-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 12px;
  margin-bottom: 14px;
}
.graph-title {
  margin: 0 0 6px;
  font-size: 1.15rem;
  color: var(--sky-heading);
}
.graph-sub {
  margin: 0;
  font-size: 0.88rem;
  color: var(--sky-muted);
  max-width: 780px;
}
.graph-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}
.graph-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.gtab {
  border: 1px solid var(--sky-border);
  background: var(--sky-bg);
  color: var(--sky-heading);
  border-radius: 999px;
  padding: 5px 12px;
  font-size: 0.82rem;
  cursor: pointer;
}
.gtab.active {
  background: var(--sky-primary);
  border-color: var(--sky-primary);
  color: #FFFFFF;
}
.gsearch {
  border: 1px solid var(--sky-border);
  border-radius: 9px;
  padding: 7px 12px;
  min-width: 240px;
  flex: 0 1 300px;
  font-size: 0.86rem;
}
.graph-body {
  display: grid;
  grid-template-columns: 260px 1fr;
  gap: 16px;
}
@media (max-width: 860px) {
  .graph-body {
    grid-template-columns: 1fr;
  }
}
.graph-list-col {
  border: 1px solid var(--sky-border);
  border-radius: 12px;
  padding: 8px;
  max-height: 460px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 6px;
  background: var(--sky-bg);
}
.gnode-btn {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  text-align: left;
  padding: 8px 10px;
  border-radius: 8px;
  border: 1px solid transparent;
  background: #FFFFFF;
  color: var(--sky-heading);
  font-size: 0.85rem;
  cursor: pointer;
}
.gnode-btn.active {
  background: var(--sky-primary);
  color: #FFFFFF;
}
.gnode-type {
  font-size: 0.72rem;
  opacity: 0.8;
  white-space: nowrap;
}
.graph-canvas-box {
  margin-top: 0;
  margin-bottom: 14px;
}
.graph-svg {
  width: 100%;
  height: auto;
  display: block;
}
.svg-peer {
  cursor: pointer;
}
.gempty {
  font-size: 0.84rem;
  color: var(--sky-muted);
  padding: 12px;
}
</style>
