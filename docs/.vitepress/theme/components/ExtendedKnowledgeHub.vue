<script setup lang="ts">
import { ref, computed } from 'vue'
import aiTools from '../../../../data/ai-tools.json'
import freeResources from '../../../../data/free-resources.json'
import shortDramaTools from '../../../../data/short-drama-tools.json'

const props = defineProps<{
  dataset: 'ai' | 'resources' | 'short-drama'
}>()

const selectedCat = ref('全部')
const query = ref('')

const rawItems = computed(() => {
  if (props.dataset === 'ai') {
    return aiTools.map((t) => ({
      id: t.slug,
      code: t.code,
      name: t.name,
      category: t.category,
      meta: `${t.provider} · ${t.status}`,
      summary: t.intro,
      limitations: t.limitations,
      url: t.officialUrl,
      badge: t.isHistorical ? '历史档案' : '官方资料·未实测',
      reusedNote: null as string | null,
    }))
  }
  if (props.dataset === 'resources') {
    return freeResources.map((r) => ({
      id: r.slug,
      code: r.code,
      name: r.name,
      category: r.category,
      meta: `${r.provider} · ${r.freeType} · ${r.platforms}`,
      summary: r.intro,
      limitations: r.limitations,
      url: r.officialUrl,
      badge: r.freeType,
      reusedNote: (r as any).relatedAiEntityId ? '跨库关联 AI 实体' : null,
    }))
  }
  return shortDramaTools.map((s) => ({
    id: s.toolId,
    code: s.code,
    name: s.name,
    category: s.category,
    meta: `${s.productType} · ${s.statusLine}`,
    summary: s.positioning,
    limitations: s.limitations,
    url: s.officialUrl,
    badge: s.reusedFrom ? '跨库复用主实体' : '短剧独立工具档案',
    reusedNote: s.reusedFrom ? `已关联规范路径：${s.canonicalUrl}` : null,
  }))
})

const categories = computed(() => ['全部', ...Array.from(new Set(rawItems.value.map((x) => x.category)))])

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase()
  return rawItems.value.filter((item) => {
    if (selectedCat.value !== '全部' && item.category !== selectedCat.value) return false
    if (q && !item.name.toLowerCase().includes(q) && !item.summary.toLowerCase().includes(q) && !item.category.toLowerCase().includes(q)) {
      return false
    }
    return true
  })
})
</script>

<template>
  <div class="ek-wrap">
    <div class="sky-card ek-controls">
      <div class="ek-tabs">
        <button
          v-for="cat in categories"
          :key="cat"
          type="button"
          :class="['ek-tab', { active: selectedCat === cat }]"
          @click="selectedCat = cat"
        >
          {{ cat }}
        </button>
      </div>
      <input v-model="query" type="search" class="ek-search" placeholder="筛选名称、分类或功能..." aria-label="筛选知识库条目" />
    </div>

    <div class="ek-grid">
      <article v-for="item in filtered" :key="item.code" :id="item.id" class="sky-card ek-card">
        <div class="ek-head">
          <strong>{{ item.code }} · {{ item.name }}</strong>
          <span class="sky-badge neutral">{{ item.badge }}</span>
        </div>
        <p class="ek-meta">{{ item.category }} · {{ item.meta }}</p>
        <p class="ek-desc">{{ item.summary }}</p>
        <p class="ek-lim"><strong>限制与条件：</strong>{{ item.limitations }}</p>
        <p v-if="item.reusedNote" class="ek-reuse">{{ item.reusedNote }}</p>
        <div class="ek-foot">
          <a :href="item.url" target="_blank" rel="noopener noreferrer">官方/来源入口 ↗</a>
        </div>
      </article>
    </div>
  </div>
</template>

<style scoped>
.ek-controls {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 10px;
  align-items: center;
  margin-bottom: 16px;
}
.ek-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.ek-tab {
  border: 1px solid var(--sky-border);
  background: var(--sky-bg);
  color: var(--sky-heading);
  border-radius: 999px;
  padding: 4px 11px;
  font-size: 0.8rem;
  cursor: pointer;
}
.ek-tab.active {
  background: var(--sky-primary);
  border-color: var(--sky-primary);
  color: #FFFFFF;
}
.ek-search {
  border: 1px solid var(--sky-border);
  border-radius: 8px;
  padding: 6px 10px;
  min-width: 210px;
  font-size: 0.85rem;
}
.ek-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 720px) {
  .ek-grid {
    grid-template-columns: 1fr;
  }
}
.ek-card {
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.ek-head {
  display: flex;
  justify-content: space-between;
  gap: 8px;
  align-items: center;
  flex-wrap: wrap;
}
.ek-meta {
  margin: 0;
  font-size: 0.78rem;
  color: var(--sky-primary);
}
.ek-desc {
  margin: 0;
  font-size: 0.86rem;
  color: var(--sky-heading);
  line-height: 1.55;
}
.ek-lim {
  margin: 0;
  font-size: 0.8rem;
  color: var(--sky-muted);
  line-height: 1.5;
}
.ek-reuse {
  margin: 0;
  font-size: 0.76rem;
  color: var(--sky-ok);
  font-weight: 600;
}
.ek-foot {
  margin-top: auto;
  padding-top: 6px;
  font-size: 0.84rem;
}
</style>
