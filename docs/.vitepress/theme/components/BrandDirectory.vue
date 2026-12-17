<script setup lang="ts">
import { ref, computed } from 'vue'
import brands from '../../../../data/brands.json'
import AffiliateButton from './AffiliateButton.vue'

const props = withDefaults(
  defineProps<{
    limit?: number
    showFilters?: boolean
  }>(),
  {
    limit: 34,
    showFilters: true,
  }
)

const search = ref('')
const tierFilter = ref<'all' | 'featured' | 'listed'>('all')
const evidenceOnly = ref(false)
const clashOnly = ref(false)
const hideHistorical = ref(false)
const sortMode = ref<'commercial' | 'monthly_asc' | 'yearly_asc' | 'evidence_desc'>('commercial')

const filteredBrands = computed(() => {
  const kw = search.value.trim().toLowerCase()
  let list = brands.filter((b) => {
    if (tierFilter.value === 'featured' && b.tier !== 'primary' && b.tier !== 'featured') return false
    if (tierFilter.value === 'listed' && b.tier !== 'listed') return false
    if (evidenceOnly.value && !b.hasMeasuredScreenshot) return false
    if (clashOnly.value && (!b.supportsClash || b.thirdPartyRestricted)) return false
    if (hideHistorical.value && b.isHistorical) return false
    if (
      kw &&
      !b.name.toLowerCase().includes(kw) &&
      !b.summary.toLowerCase().includes(kw) &&
      !b.routes.join(' ').toLowerCase().includes(kw) &&
      !b.protocols.join(' ').toLowerCase().includes(kw)
    ) {
      return false
    }
    return true
  })

  if (sortMode.value === 'commercial') {
    list = [...list].sort((a, b) => a.order - b.order)
  } else if (sortMode.value === 'monthly_asc') {
    list = [...list]
      .filter((b) => !b.isHistorical && b.minMonthlyPrice !== null)
      .sort((a, b) => (a.minMonthlyPrice || 9999) - (b.minMonthlyPrice || 9999))
  } else if (sortMode.value === 'yearly_asc') {
    list = [...list]
      .filter((b) => !b.isHistorical && b.minYearlyPrice !== null)
      .sort((a, b) => (a.minYearlyPrice || 9999) - (b.minYearlyPrice || 9999))
  } else if (sortMode.value === 'evidence_desc') {
    list = [...list].sort((a, b) => b.evidenceIds.length - a.evidenceIds.length || a.order - b.order)
  }

  return list.slice(0, props.limit)
})
</script>

<template>
  <div class="bd-wrap">
    <div v-if="showFilters" class="bd-controls sky-card">
      <div class="bd-row">
        <input
          v-model="search"
          type="search"
          class="bd-search"
          placeholder="搜索品牌名称、协议（VLESS/Trojan）、线路（IEPL/IPLC）..."
          aria-label="搜索机场品牌"
        />
        <select v-model="sortMode" class="bd-select" aria-label="排序口径选择">
          <option value="commercial">默认：指定商业展示顺序（非性能排名）</option>
          <option value="monthly_asc">用户主动排序：实付月付起价由低到高</option>
          <option value="yearly_asc">用户主动排序：实付年付起价由低到高</option>
          <option value="evidence_desc">用户主动排序：已归档实测截图数优先</option>
        </select>
      </div>
      <div class="bd-checks">
        <button type="button" :class="['bd-pill', { active: tierFilter === 'all' }]" @click="tierFilter = 'all'">全部 34 家</button>
        <button type="button" :class="['bd-pill', { active: tierFilter === 'featured' }]" @click="tierFilter = 'featured'">主推与重点（15 家）</button>
        <button type="button" :class="['bd-pill', { active: tierFilter === 'listed' }]" @click="tierFilter = 'listed'">其他收录（19 家）</button>
        <label class="bd-chk"><input v-model="clashOnly" type="checkbox" /> 仅看明确支持 Clash 通用订阅</label>
        <label class="bd-chk"><input v-model="evidenceOnly" type="checkbox" /> 仅看含原始实测截图（18 家）</label>
        <label class="bd-chk"><input v-model="hideHistorical" type="checkbox" /> 隐藏 4 家历史留档品牌</label>
      </div>
      <p class="bd-note">
        当前显示 <strong>{{ filteredBrands.length }}</strong> 家品牌。默认顺序为商业展示顺序，与独立价格排序、原始实测证据严格分离；历史档案不参与现行价格排序。
      </p>
    </div>

    <p v-if="filteredBrands.length === 0" class="sky-card">
      没有符合当前筛选条件的品牌，请放宽条件或清空搜索关键词。
    </p>

    <div v-else class="bd-grid">
      <article
        v-for="b in filteredBrands"
        :key="b.brandId"
        :class="['sky-card bd-card', { primary: b.isPrimary }]"
      >
        <div class="bd-head">
          <div class="bd-title-group">
            <span class="bd-order num">{{ String(b.order).padStart(2, '0') }}</span>
            <div>
              <h3 class="bd-name">
                <a :href="b.canonicalUrl">{{ b.name }}</a>
              </h3>
              <div class="bd-tags">
                <span :class="['sky-badge', b.isPrimary ? 'ok' : b.isHistorical ? 'warn' : '']">
                  {{ b.isHistorical ? '历史档案·待核验' : b.tierLabel }}
                </span>
                <span v-if="b.hasMeasuredScreenshot" class="sky-badge ok">
                  原始截图 {{ b.evidenceIds.length }} 张
                </span>
                <span v-else class="sky-badge neutral">尚未实测</span>
              </div>
            </div>
          </div>
        </div>

        <p class="bd-plans-line">{{ b.plansSummary || b.summary }}</p>

        <dl class="bd-meta">
          <div>
            <dt>线路/协议资料</dt>
            <dd>{{ [...b.routes, ...b.protocols].slice(0, 4).join(' · ') || '见品牌档案' }}</dd>
          </div>
          <div>
            <dt>客户端条件</dt>
            <dd>
              {{ b.thirdPartyRestricted ? '第三方订阅受限（见详情）' : b.supportsClash ? '资料记载支持通用订阅' : '以专属客户端为主' }}
            </dd>
          </div>
        </dl>

        <div class="bd-actions">
          <a :href="b.canonicalUrl" class="sky-btn sky-btn-outline">阅读深度档案</a>
          <AffiliateButton :brand-id="b.brandId" :label="`注册入口`" variant="primary" :compact="true" />
        </div>
        <p class="aff-disclosure">含推广链接，通过链接注册可能为本站带来佣金。</p>
      </article>
    </div>
  </div>
</template>

<style scoped>
.bd-controls {
  margin-bottom: 18px;
}
.bd-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 12px;
}
.bd-search {
  flex: 1 1 260px;
  border: 1px solid var(--sky-border);
  border-radius: 10px;
  padding: 9px 12px;
  font-size: 0.9rem;
}
.bd-select {
  flex: 0 1 320px;
  border: 1px solid var(--sky-border);
  border-radius: 10px;
  padding: 9px 12px;
  font-size: 0.88rem;
  background: #FFFFFF;
}
.bd-checks {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 14px;
  align-items: center;
}
.bd-pill {
  border: 1px solid var(--sky-border);
  background: var(--sky-bg);
  color: var(--sky-heading);
  padding: 5px 12px;
  border-radius: 999px;
  font-size: 0.82rem;
  cursor: pointer;
}
.bd-pill.active {
  background: var(--sky-primary);
  border-color: var(--sky-primary);
  color: #FFFFFF;
}
.bd-chk {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-size: 0.84rem;
  color: var(--sky-heading);
  cursor: pointer;
}
.bd-note {
  margin: 10px 0 0;
  font-size: 0.8rem;
  color: var(--sky-muted);
}
.bd-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}
@media (max-width: 1040px) {
  .bd-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 640px) {
  .bd-grid {
    grid-template-columns: 1fr;
  }
}
.bd-card {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
  padding: 18px;
}
.bd-card.primary {
  border: 2px solid var(--sky-primary);
  background: linear-gradient(180deg, #F6FAFF 0%, #FFFFFF 42%);
}
.bd-title-group {
  display: flex;
  gap: 10px;
  align-items: flex-start;
}
.bd-order {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 30px;
  height: 30px;
  border-radius: 8px;
  background: var(--sky-tint);
  color: var(--sky-primary);
  font-weight: 800;
  font-size: 0.84rem;
  flex-shrink: 0;
}
.bd-name {
  margin: 0 0 6px;
  font-size: 1.06rem;
}
.bd-name a {
  color: var(--sky-heading);
  text-decoration: none;
}
.bd-name a:hover {
  color: var(--sky-primary);
}
.bd-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
}
.bd-plans-line {
  margin: 0;
  font-size: 0.86rem;
  line-height: 1.58;
  color: var(--sky-muted);
}
.bd-meta {
  display: grid;
  grid-template-columns: 1fr;
  gap: 6px;
  margin: 0;
  padding: 10px;
  border-radius: 10px;
  background: var(--sky-bg);
  font-size: 0.82rem;
}
.bd-meta dt {
  color: var(--sky-muted);
  font-size: 0.74rem;
}
.bd-meta dd {
  margin: 1px 0 0;
  color: var(--sky-heading);
  font-weight: 600;
}
.bd-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}
.bd-actions .sky-btn {
  padding: 8px 13px;
  font-size: 0.84rem;
  min-height: 38px;
}
</style>
