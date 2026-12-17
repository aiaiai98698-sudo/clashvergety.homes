<script setup lang="ts">
import { computed } from 'vue'
import affiliateLinks from '../../../../data/affiliate-links.json'

const props = withDefaults(
  defineProps<{
    brandId: string
    label?: string
    variant?: 'primary' | 'outline'
    compact?: boolean
  }>(),
  {
    label: '',
    variant: 'primary',
    compact: false,
  }
)

const linkRecord = computed(() =>
  affiliateLinks.find((item) => item.brandId === props.brandId)
)

const buttonLabel = computed(() => {
  if (props.label) return props.label
  return linkRecord.value ? `前往 ${linkRecord.value.brandName} 注册入口` : '暂无官方登记入口'
})
</script>

<template>
  <div v-if="linkRecord" class="aff-box">
    <a
      :href="linkRecord.url"
      target="_blank"
      rel="nofollow sponsored noopener"
      :class="['sky-btn', variant === 'primary' ? 'sky-btn-primary' : 'sky-btn-outline']"
    >
      <span>{{ buttonLabel }}</span>
      <span aria-hidden="true">↗</span>
    </a>
    <span v-if="linkRecord.couponCodes && linkRecord.couponCodes.length > 0" class="coupon-pill">
      资料记载优惠码：<code>{{ linkRecord.couponCodes[0] }}</code>
    </span>
    <p v-if="!compact" class="aff-disclosure">
      {{ linkRecord.disclosure }} 实际在售价格、优惠适用范围与服务条款以目标注册页为准。
    </p>
  </div>
</template>

<style scoped>
.aff-box {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 6px;
}
.coupon-pill {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-size: 0.8rem;
  color: var(--sky-heading);
  background: var(--sky-tint);
  padding: 2px 10px;
  border-radius: 6px;
}
.coupon-pill code {
  font-weight: 700;
  color: var(--sky-primary);
}
</style>
