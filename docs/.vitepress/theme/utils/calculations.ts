export interface PlanCalcInput {
  price: number | null;
  billingCycle: string;
  trafficGB: number | null;
  isAnnualTotalTraffic?: boolean;
}

export interface PlanCalcResult {
  monthlyEquivalent: number | null;
  nominalCostPerGB: number | null;
  warning: string | null;
}

/**
 * Compute transparent nominal metrics for a subscription plan.
 * Strictly refuses invalid/missing inputs and never fabricates unknown prices.
 */
export function computePlanMetrics(input: PlanCalcInput): PlanCalcResult {
  const { price, billingCycle, trafficGB, isAnnualTotalTraffic = false } = input;
  if (price === null || !Number.isFinite(price) || price < 0) {
    return {
      monthlyEquivalent: null,
      nominalCostPerGB: null,
      warning: '缺少实际支付金额，按口径拒绝反推价格或每 GB 成本。',
    };
  }
  if (billingCycle === 'yearly_converted_only') {
    return {
      monthlyEquivalent: null,
      nominalCostPerGB: null,
      warning: '该记录仅为年付折算参考，未提供实付总额，不参与实付口径计算。',
    };
  }
  let monthlyEquivalent: number | null = null;
  let totalCycleGB: number | null = null;

  if (billingCycle === 'monthly') {
    monthlyEquivalent = round2(price);
    totalCycleGB = trafficGB && trafficGB > 0 ? trafficGB : null;
  } else if (billingCycle === 'quarterly') {
    monthlyEquivalent = round2(price / 3);
    totalCycleGB = trafficGB && trafficGB > 0 ? trafficGB * 3 : null;
  } else if (billingCycle === 'semiannual') {
    monthlyEquivalent = round2(price / 6);
    totalCycleGB = trafficGB && trafficGB > 0 ? trafficGB * 6 : null;
  } else if (billingCycle === 'yearly') {
    monthlyEquivalent = round2(price / 12);
    if (trafficGB && trafficGB > 0) {
      totalCycleGB = isAnnualTotalTraffic ? trafficGB : trafficGB * 12;
    }
  } else if (billingCycle === 'one_time') {
    monthlyEquivalent = null;
    totalCycleGB = trafficGB && trafficGB > 0 ? trafficGB : null;
  }

  const nominalCostPerGB =
    totalCycleGB && totalCycleGB > 0 ? round4(price / totalCycleGB) : null;

  return {
    monthlyEquivalent,
    nominalCostPerGB,
    warning:
      nominalCostPerGB === null
        ? '缺少有效流量周期或额度，无法计算名义每 GB 成本。'
        : null,
  };
}

export interface DeviceTrafficItem {
  label: string;
  dailyVideoHours: number;
  videoGbPerHour: number; // e.g., 1080p ~ 1.5GB/h, 4K ~ 5GB/h
  dailyWorkHours: number;
  workGbPerHour: number; // browsing/AI/docs ~ 0.15GB/h
  extraMonthlyGB: number; // downloads/backups/sync
}

export interface MultiDeviceTrafficResult {
  perDeviceMonthlyGB: { label: string; rawGB: number; billedGB: number }[];
  totalRawMonthlyGB: number;
  totalBilledMonthlyGB: number;
  recommendedTierLabel: string;
  error: string | null;
}

export function estimateMultiDeviceTraffic(
  devices: DeviceTrafficItem[],
  multiplier: number
): MultiDeviceTrafficResult {
  if (!Number.isFinite(multiplier) || multiplier <= 0 || multiplier > 20) {
    return {
      perDeviceMonthlyGB: [],
      totalRawMonthlyGB: 0,
      totalBilledMonthlyGB: 0,
      recommendedTierLabel: '输入异常',
      error: '流量倍率必须大于 0 且不超过 20。',
    };
  }
  const perDeviceMonthlyGB = devices.map((d) => {
    const vh = clampNonNegative(d.dailyVideoHours);
    const vgb = clampNonNegative(d.videoGbPerHour);
    const wh = clampNonNegative(d.dailyWorkHours);
    const wgb = clampNonNegative(d.workGbPerHour);
    const ext = clampNonNegative(d.extraMonthlyGB);
    const raw = round2((vh * vgb + wh * wgb) * 30 + ext);
    const billed = round2(raw * multiplier);
    return { label: d.label, rawGB: raw, billedGB: billed };
  });

  const totalRawMonthlyGB = round2(
    perDeviceMonthlyGB.reduce((acc, item) => acc + item.rawGB, 0)
  );
  const totalBilledMonthlyGB = round2(
    perDeviceMonthlyGB.reduce((acc, item) => acc + item.billedGB, 0)
  );

  let recommendedTierLabel = '轻量档（60GB–100GB/月）';
  if (totalBilledMonthlyGB > 500) {
    recommendedTierLabel = '超重度/团队档（500GB+/月）';
  } else if (totalBilledMonthlyGB > 200) {
    recommendedTierLabel = '重度多端档（250GB–500GB/月）';
  } else if (totalBilledMonthlyGB > 100) {
    recommendedTierLabel = '主流日常档（120GB–200GB/月）';
  }

  return {
    perDeviceMonthlyGB,
    totalRawMonthlyGB,
    totalBilledMonthlyGB,
    recommendedTierLabel,
    error: null,
  };
}

export interface OneTimeDurationResult {
  estimatedMonths: number | null;
  effectiveMonthlyBilledGB: number | null;
  error: string | null;
}

export function estimateOneTimeDuration(
  remainingGB: number,
  monthlyUsageGB: number,
  multiplier = 1
): OneTimeDurationResult {
  if (!Number.isFinite(remainingGB) || remainingGB <= 0) {
    return { estimatedMonths: null, effectiveMonthlyBilledGB: null, error: '剩余流量必须大于 0 GB。' };
  }
  if (!Number.isFinite(monthlyUsageGB) || monthlyUsageGB <= 0) {
    return { estimatedMonths: null, effectiveMonthlyBilledGB: null, error: '预计月均用量必须大于 0 GB。' };
  }
  if (!Number.isFinite(multiplier) || multiplier <= 0) {
    return { estimatedMonths: null, effectiveMonthlyBilledGB: null, error: '流量倍率必须大于 0。' };
  }
  const effectiveMonthlyBilledGB = round2(monthlyUsageGB * multiplier);
  const estimatedMonths = round2(remainingGB / effectiveMonthlyBilledGB);
  return { estimatedMonths, effectiveMonthlyBilledGB, error: null };
}

export interface SubscriptionCostInput {
  months: number;
  serviceBillingCycle: 'monthly' | 'yearly' | 'one_time';
  servicePrice: number;
  oneTimeSoftwareCost: number; // e.g., Shadowrocket / Stash / Surge buyout
  recurringSoftwareMonthly: number;
}

export interface SubscriptionCostResult {
  totalServiceSpend: number;
  totalSoftwareSpend: number;
  grandTotal: number;
  averageMonthly: number;
  chargePeriods: number;
  error: string | null;
}

export function calculateSubscriptionCost(
  input: SubscriptionCostInput
): SubscriptionCostResult {
  const { months, serviceBillingCycle, servicePrice, oneTimeSoftwareCost, recurringSoftwareMonthly } = input;
  if (!Number.isFinite(months) || months <= 0 || months > 120) {
    return {
      totalServiceSpend: 0,
      totalSoftwareSpend: 0,
      grandTotal: 0,
      averageMonthly: 0,
      chargePeriods: 0,
      error: '规划周期须在 1 至 120 个月之间。',
    };
  }
  if (servicePrice < 0 || oneTimeSoftwareCost < 0 || recurringSoftwareMonthly < 0) {
    return {
      totalServiceSpend: 0,
      totalSoftwareSpend: 0,
      grandTotal: 0,
      averageMonthly: 0,
      chargePeriods: 0,
      error: '费用金额不可为负数。',
    };
  }
  let chargePeriods = 1;
  if (serviceBillingCycle === 'monthly') {
    chargePeriods = Math.ceil(months);
  } else if (serviceBillingCycle === 'yearly') {
    chargePeriods = Math.ceil(months / 12);
  } else {
    chargePeriods = 1;
  }
  const totalServiceSpend = round2(chargePeriods * servicePrice);
  const totalSoftwareSpend = round2(
    oneTimeSoftwareCost + Math.ceil(months) * recurringSoftwareMonthly
  );
  const grandTotal = round2(totalServiceSpend + totalSoftwareSpend);
  const averageMonthly = round2(grandTotal / months);
  return {
    totalServiceSpend,
    totalSoftwareSpend,
    grandTotal,
    averageMonthly,
    chargePeriods,
    error: null,
  };
}

export interface ShortDramaCostInput {
  episodes: number;
  secondsPerEpisode: number;
  retryFactor: number; // e.g., 3.5x generation retries
  pricePerSecond: number;
  currency: 'CNY' | 'USD';
  membershipShare: number;
  audioAndAssetsCost: number;
  laborAndEditingCost: number;
}

export interface ShortDramaCostResult {
  finalFinishedSeconds: number;
  billedGenerationSeconds: number;
  videoGenerationCost: number;
  nonVideoCost: number;
  totalEstimatedBudget: number;
  costPerFinishedMinute: number;
  currency: 'CNY' | 'USD';
  error: string | null;
}

export function calculateShortDramaBudget(
  input: ShortDramaCostInput
): ShortDramaCostResult {
  const {
    episodes,
    secondsPerEpisode,
    retryFactor,
    pricePerSecond,
    currency,
    membershipShare,
    audioAndAssetsCost,
    laborAndEditingCost,
  } = input;

  if (
    !Number.isFinite(episodes) ||
    episodes <= 0 ||
    !Number.isFinite(secondsPerEpisode) ||
    secondsPerEpisode <= 0 ||
    !Number.isFinite(retryFactor) ||
    retryFactor < 1 ||
    !Number.isFinite(pricePerSecond) ||
    pricePerSecond < 0 ||
    membershipShare < 0 ||
    audioAndAssetsCost < 0 ||
    laborAndEditingCost < 0
  ) {
    return {
      finalFinishedSeconds: 0,
      billedGenerationSeconds: 0,
      videoGenerationCost: 0,
      nonVideoCost: 0,
      totalEstimatedBudget: 0,
      costPerFinishedMinute: 0,
      currency,
      error: '参数不合法：集数与单集秒数须大于 0，返工系数须大于等于 1，费用不可为负数。',
    };
  }

  const finalFinishedSeconds = round2(episodes * secondsPerEpisode);
  const billedGenerationSeconds = round2(finalFinishedSeconds * retryFactor);
  const videoGenerationCost = round2(billedGenerationSeconds * pricePerSecond);
  const nonVideoCost = round2(membershipShare + audioAndAssetsCost + laborAndEditingCost);
  const totalEstimatedBudget = round2(videoGenerationCost + nonVideoCost);
  const costPerFinishedMinute = round2(
    totalEstimatedBudget / (finalFinishedSeconds / 60)
  );

  return {
    finalFinishedSeconds,
    billedGenerationSeconds,
    videoGenerationCost,
    nonVideoCost,
    totalEstimatedBudget,
    costPerFinishedMinute,
    currency,
    error: null,
  };
}

function clampNonNegative(v: number): number {
  return Number.isFinite(v) && v > 0 ? v : 0;
}

function round2(v: number): number {
  return Math.round(v * 100) / 100;
}

function round4(v: number): number {
  return Math.round(v * 10000) / 10000;
}
