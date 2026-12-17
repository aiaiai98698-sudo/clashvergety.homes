<script setup lang="ts">
import { ref, computed } from 'vue'
import clients from '../../../../data/clients.json'

const platform = ref('all')
const kw = ref('')

const platformTabs = [
  { key: 'all', label: '全部 28 款' },
  { key: 'windows', label: 'Windows' },
  { key: 'macos', label: 'macOS' },
  { key: 'android', label: 'Android' },
  { key: 'ios', label: 'iOS / iPadOS' },
  { key: 'linux', label: 'Linux' },
  { key: 'openwrt', label: 'OpenWrt 软路由' },
]

const filtered = computed(() => {
  const q = kw.value.trim().toLowerCase()
  return clients.filter((c) => {
    if (platform.value !== 'all' && !c.platforms.includes(platform.value)) return false
    if (q && !c.name.toLowerCase().includes(q) && !c.researchFocus.toLowerCase().includes(q) && !c.facts.toLowerCase().includes(q)) {
      return false
    }
    return true
  })
})
</script>

<template>
  <div class="cl-wrap">
    <div class="sky-card cl-bar">
      <div class="cl-tabs">
        <button
          v-for="tab in platformTabs"
          :key="tab.key"
          type="button"
          :class="['cl-tab', { active: platform === tab.key }]"
          @click="platform = tab.key"
        >
          {{ tab.label }}
        </button>
      </div>
      <input v-model="kw" type="search" class="cl-search" placeholder="筛选客户端名称、内核（Mihomo / sing-box / Xray）..." aria-label="筛选客户端" />
    </div>

    <div class="cl-grid">
      <article v-for="c in filtered" :key="c.clientId" class="sky-card cl-card">
        <div class="cl-head">
          <h3><a :href="c.canonicalUrl">{{ c.name }}</a></h3>
          <span class="sky-badge">{{ c.cores.join(' / ') }}</span>
        </div>
        <p class="cl-plats">支持平台：{{ c.platformsRaw }}</p>
        <p class="cl-focus">{{ c.researchFocus }} · {{ c.facts }}</p>
        <div class="cl-foot">
          <a :href="c.canonicalUrl" class="sky-btn sky-btn-outline" style="padding: 6px 12px; min-height: 34px; font-size: 0.82rem;">查看完整档案</a>
          <a :href="c.officialUrl" target="_blank" rel="noopener noreferrer" class="cl-ext">官方来源 ↗</a>
        </div>
      </article>
    </div>
  </div>
</template>

<style scoped>
.cl-bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 10px;
  align-items: center;
  margin-bottom: 16px;
}
.cl-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.cl-tab {
  border: 1px solid var(--sky-border);
  background: var(--sky-bg);
  color: var(--sky-heading);
  border-radius: 999px;
  padding: 5px 12px;
  font-size: 0.82rem;
  cursor: pointer;
}
.cl-tab.active {
  background: var(--sky-primary);
  border-color: var(--sky-primary);
  color: #FFFFFF;
}
.cl-search {
  border: 1px solid var(--sky-border);
  border-radius: 9px;
  padding: 7px 11px;
  min-width: 220px;
  flex: 0 1 280px;
  font-size: 0.86rem;
}
.cl-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 720px) {
  .cl-grid {
    grid-template-columns: 1fr;
  }
}
.cl-card {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.cl-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}
.cl-head h3 {
  margin: 0;
  font-size: 1.02rem;
}
.cl-plats {
  margin: 0;
  font-size: 0.82rem;
  color: var(--sky-primary);
  font-weight: 600;
}
.cl-focus {
  margin: 0;
  font-size: 0.85rem;
  color: var(--sky-muted);
  line-height: 1.55;
}
.cl-foot {
  margin-top: auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 6px;
}
.cl-ext {
  font-size: 0.82rem;
  color: var(--sky-muted);
}
</style>
