<script setup lang="ts">
import { ref, onMounted, onUnmounted, computed } from 'vue'
import brands from '../../../../data/brands.json'
import clients from '../../../../data/clients.json'

const props = withDefaults(
  defineProps<{
    mode?: 'modal-trigger' | 'inline'
  }>(),
  {
    mode: 'modal-trigger',
  }
)

interface SearchResultItem {
  url: string
  title: string
  excerpt: string
  category: string
}

const isOpen = ref(props.mode === 'inline')
const query = ref('')
const categoryFilter = ref('全部')
const loading = ref(false)
const engineReady = ref(false)
const engineMode = ref<'pagefind' | 'fallback'>('fallback')
const results = ref<SearchResultItem[]>([])
let pagefindApi: any = null

const categories = ['全部', '机场品牌', '客户端', '设备与订阅', '网络与套餐', '教程与风险', '工具与知识库']

function classifyUrl(url: string): string {
  if (url.includes('/brands/') || url.includes('/airports/')) return '机场品牌'
  if (url.includes('/clients/')) return '客户端'
  if (url.includes('/devices/') || url.includes('/subscriptions/')) return '设备与订阅'
  if (url.includes('/network/') || url.includes('/plans/')) return '网络与套餐'
  if (url.includes('/guides/') || url.includes('/risk/')) return '教程与风险'
  return '工具与知识库'
}

const fallbackIndex = computed<SearchResultItem[]>(() => {
  const list: SearchResultItem[] = []
  for (const b of brands) {
    list.push({
      url: b.canonicalUrl,
      title: `${b.name} 品牌档案与套餐研究`,
      excerpt: `${b.plansSummary || b.summary} ${b.networkSummary || ''}`.slice(0, 140),
      category: '机场品牌',
    })
  }
  for (const c of clients) {
    list.push({
      url: c.canonicalUrl,
      title: `${c.name} 客户端知识档案`,
      excerpt: `${c.platformsRaw} · ${c.researchFocus} · ${c.facts}`.slice(0, 140),
      category: '客户端',
    })
  }
  return list
})

async function initPagefind() {
  if (engineReady.value || typeof window === 'undefined') return
  try {
    const pfUrl = '/pagefind/pagefind.js'
    const mod = await import(/* @vite-ignore */ pfUrl)
    if (mod && typeof mod.search === 'function') {
      pagefindApi = mod
      if (typeof mod.init === 'function') await mod.init()
      engineMode.value = 'pagefind'
    }
  } catch {
    engineMode.value = 'fallback'
  } finally {
    engineReady.value = true
  }
}

async function runSearch() {
  const q = query.value.trim()
  if (!q) {
    results.value = []
    return
  }
  loading.value = true
  try {
    await initPagefind()
    if (engineMode.value === 'pagefind' && pagefindApi) {
      const searchRes = await pagefindApi.search(q)
      const sliced = (searchRes?.results || []).slice(0, 24)
      const loaded = await Promise.all(sliced.map((r: any) => r.data()))
      results.value = loaded.map((item: any) => {
        const cleanUrl = String(item.url || '/').replace(/index\.html$/, '')
        return {
          url: cleanUrl,
          title: item.meta?.title || cleanUrl,
          excerpt: item.excerpt || '',
          category: classifyUrl(cleanUrl),
        }
      })
    } else {
      const low = q.toLowerCase()
      results.value = fallbackIndex.value
        .filter(
          (item) =>
            item.title.toLowerCase().includes(low) ||
            item.excerpt.toLowerCase().includes(low)
        )
        .slice(0, 20)
    }
  } finally {
    loading.value = false
  }
}

const filteredResults = computed(() => {
  if (categoryFilter.value === '全部') return results.value
  return results.value.filter((r) => r.category === categoryFilter.value)
})

function openModal() {
  isOpen.value = true
  initPagefind()
}

function closeModal() {
  if (props.mode === 'modal-trigger') {
    isOpen.value = false
  }
}

function handleKeydown(e: KeyboardEvent) {
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
    e.preventDefault()
    openModal()
  } else if (e.key === 'Escape' && isOpen.value && props.mode === 'modal-trigger') {
    closeModal()
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
  if (props.mode === 'inline') {
    initPagefind()
  }
})

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown)
})
</script>

<template>
  <div class="pf-wrap">
    <button
      v-if="mode === 'modal-trigger'"
      type="button"
      class="pf-trigger"
      aria-label="打开全站 Pagefind 搜索"
      @click="openModal"
    >
      <span aria-hidden="true">⌕</span>
      <span class="pf-trigger-text">搜索</span>
      <kbd>⌘K</kbd>
    </button>

    <div
      v-if="isOpen"
      :class="mode === 'modal-trigger' ? 'pf-backdrop' : 'pf-inline-box'"
      @click.self="closeModal"
    >
      <div class="pf-panel" role="dialog" aria-label="全站检索">
        <div class="pf-input-row">
          <input
            v-model="query"
            type="search"
            class="pf-input"
            placeholder="输入关键词，例如：光速云、Clash Verge Rev、IEPL、不限时、AI短剧..."
            aria-label="全站搜索输入框"
            @input="runSearch"
          />
          <button
            v-if="mode === 'modal-trigger'"
            type="button"
            class="pf-close"
            aria-label="关闭搜索窗口"
            @click="closeModal"
          >
            关闭
          </button>
        </div>

        <div class="pf-cats" role="tablist" aria-label="搜索结果分类筛选">
          <button
            v-for="cat in categories"
            :key="cat"
            type="button"
            :class="['pf-cat-btn', { active: categoryFilter === cat }]"
            @click="categoryFilter = cat"
          >
            {{ cat }}
          </button>
        </div>

        <div class="pf-meta-bar">
          <span>索引引擎：{{ engineMode === 'pagefind' ? 'Pagefind 全站静态索引' : '本地结构化索引' }}</span>
          <span v-if="query.trim()">匹配 {{ filteredResults.length }} 条结果</span>
        </div>

        <div class="pf-results">
          <p v-if="loading" class="pf-empty">正在检索全站索引...</p>
          <p v-else-if="query.trim() && filteredResults.length === 0" class="pf-empty">
            未找到与“{{ query }}”匹配的条目。建议尝试品牌简称（如“光速云”“飞猫云”）、协议名（VLESS、IEPL）或客户端名称（Clash Verge Rev、Shadowrocket）。
          </p>
          <div v-else-if="!query.trim()" class="pf-suggestions">
            <p class="pf-sug-title">热门检索词：</p>
            <div class="pf-sug-chips">
              <button
                v-for="kw in ['光速云', 'Clash Verge Rev', 'IEPL', '不限时', 'Shadowrocket', 'AI短剧']"
                :key="kw"
                type="button"
                class="pf-chip"
                @click="query = kw; runSearch()"
              >
                {{ kw }}
              </button>
            </div>
          </div>
          <ul v-else class="pf-list">
            <li v-for="item in filteredResults" :key="item.url" class="pf-item">
              <a :href="item.url" class="pf-link" @click="closeModal">
                <div class="pf-item-head">
                  <strong>{{ item.title }}</strong>
                  <span class="sky-badge neutral">{{ item.category }}</span>
                </div>
                <p class="pf-excerpt" v-html="item.excerpt"></p>
                <span class="pf-url">{{ item.url }}</span>
              </a>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.pf-trigger {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 10px;
  border-radius: 999px;
  border: 1px solid var(--sky-border);
  background: var(--sky-bg);
  color: var(--sky-muted);
  font-size: 0.82rem;
  white-space: nowrap;
  flex-shrink: 0;
  cursor: pointer;
  margin-right: 8px;
}
.pf-trigger:hover {
  border-color: var(--sky-primary);
  color: var(--sky-primary);
}
.pf-trigger kbd {
  font-size: 0.72rem;
  background: #FFFFFF;
  border: 1px solid var(--sky-border);
  border-radius: 4px;
  padding: 1px 5px;
}
@media (max-width: 1180px) {
  .pf-trigger {
    padding: 5px 8px;
    margin-right: 4px;
    gap: 4px;
  }
  .pf-trigger kbd {
    display: none;
  }
}
@media (max-width: 1160px) {
  .pf-trigger-text {
    display: none;
  }
}
.pf-backdrop {
  position: fixed;
  inset: 0;
  z-index: 200;
  background: rgba(16, 24, 39, 0.56);
  display: flex;
  justify-content: center;
  align-items: flex-start;
  padding: 64px 14px 20px;
}
.pf-inline-box {
  width: 100%;
}
.pf-panel {
  width: 100%;
  max-width: 740px;
  background: #FFFFFF;
  border: 1px solid var(--sky-border);
  border-radius: 16px;
  padding: 18px;
  box-shadow: 0 20px 50px rgba(16, 24, 39, 0.25);
  max-height: 80vh;
  display: flex;
  flex-direction: column;
}
.pf-inline-box .pf-panel {
  max-width: 100%;
  max-height: none;
  box-shadow: none;
}
.pf-input-row {
  display: flex;
  gap: 8px;
}
.pf-input {
  flex: 1;
  border: 1.5px solid var(--sky-border);
  border-radius: 10px;
  padding: 10px 14px;
  font-size: 0.96rem;
  color: var(--sky-heading);
  background: var(--sky-bg);
}
.pf-input:focus {
  outline: none;
  border-color: var(--sky-primary);
  background: #FFFFFF;
}
.pf-close {
  border: 1px solid var(--sky-border);
  background: #FFFFFF;
  color: var(--sky-heading);
  border-radius: 10px;
  padding: 0 14px;
  cursor: pointer;
  font-size: 0.86rem;
}
.pf-cats {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-top: 12px;
}
.pf-cat-btn {
  border: 1px solid var(--sky-border);
  background: #FFFFFF;
  color: var(--sky-muted);
  border-radius: 999px;
  padding: 4px 11px;
  font-size: 0.8rem;
  cursor: pointer;
}
.pf-cat-btn.active {
  background: var(--sky-primary);
  border-color: var(--sky-primary);
  color: #FFFFFF;
}
.pf-meta-bar {
  display: flex;
  justify-content: space-between;
  font-size: 0.78rem;
  color: var(--sky-muted);
  margin: 10px 0 8px;
}
.pf-results {
  overflow-y: auto;
  flex: 1;
}
.pf-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.pf-item {
  border: 1px solid var(--sky-border);
  border-radius: 12px;
  transition: border-color 0.15s ease;
}
.pf-item:hover {
  border-color: var(--sky-primary);
}
.pf-link {
  display: block;
  padding: 12px 14px;
  text-decoration: none !important;
  color: inherit;
}
.pf-item-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}
.pf-excerpt {
  margin: 6px 0 4px;
  font-size: 0.86rem;
  color: var(--sky-muted);
  line-height: 1.5;
}
.pf-excerpt :deep(mark) {
  background: var(--sky-tint);
  color: var(--sky-primary);
  padding: 0 2px;
  border-radius: 3px;
}
.pf-url {
  font-size: 0.76rem;
  color: var(--sky-primary);
}
.pf-empty {
  color: var(--sky-muted);
  font-size: 0.9rem;
  padding: 18px 6px;
}
.pf-suggestions {
  padding: 10px 2px;
}
.pf-sug-title {
  font-size: 0.82rem;
  color: var(--sky-muted);
  margin: 0 0 8px;
}
.pf-sug-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.pf-chip {
  border: 1px solid var(--sky-border);
  background: var(--sky-bg);
  color: var(--sky-heading);
  border-radius: 8px;
  padding: 5px 12px;
  font-size: 0.84rem;
  cursor: pointer;
}
.pf-chip:hover {
  border-color: var(--sky-primary);
  color: var(--sky-primary);
}
</style>
