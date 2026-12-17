#!/usr/bin/env node
import assert from 'node:assert/strict'
import {
  computePlanMetrics,
  estimateMultiDeviceTraffic,
  estimateOneTimeDuration,
  calculateSubscriptionCost,
  calculateShortDramaBudget,
} from '../docs/.vitepress/theme/utils/calculations.ts'

let passed = 0
function test(name, fn) {
  fn()
  passed++
  console.log(`  PASS: ${name}`)
}

console.log('Running calculator & data-rule unit tests...')

test('Guangsuyun speed monthly (25 CNY / 168GB)', () => {
  const res = computePlanMetrics({ price: 25, billingCycle: 'monthly', trafficGB: 168 })
  assert.equal(res.monthlyEquivalent, 25)
  assert.equal(res.nominalCostPerGB, 0.1488)
  assert.equal(res.warning, null)
})

test('Guangsuyun lite yearly (99 CNY / 69GB monthly)', () => {
  const res = computePlanMetrics({ price: 99, billingCycle: 'yearly', trafficGB: 69 })
  assert.equal(res.monthlyEquivalent, 8.25)
  assert.equal(res.nominalCostPerGB, 0.1196)
})

test('Guangsuyun Snooker 147 one-time (147 CNY / 247GB total)', () => {
  const res = computePlanMetrics({ price: 147, billingCycle: 'one_time', trafficGB: 247 })
  assert.equal(res.monthlyEquivalent, null)
  assert.equal(res.nominalCostPerGB, 0.5951)
})

test('Refuses extrapolating yearly_converted_only without total price', () => {
  const res = computePlanMetrics({ price: null, billingCycle: 'yearly_converted_only', trafficGB: 60 })
  assert.equal(res.monthlyEquivalent, null)
  assert.equal(res.nominalCostPerGB, null)
  assert.ok(res.warning)
})

test('Multi-device traffic estimator calculates raw & multiplied GB', () => {
  const res = estimateMultiDeviceTraffic(
    [
      { label: 'PC', dailyVideoHours: 2, videoGbPerHour: 1.5, dailyWorkHours: 4, workGbPerHour: 0.15, extraMonthlyGB: 10 },
      { label: 'Phone', dailyVideoHours: 1, videoGbPerHour: 1.0, dailyWorkHours: 1, workGbPerHour: 0.1, extraMonthlyGB: 5 },
    ],
    1.5
  )
  assert.equal(res.error, null)
  assert.equal(res.totalRawMonthlyGB, 156)
  assert.equal(res.totalBilledMonthlyGB, 234)
})

test('Multi-device traffic estimator rejects invalid multiplier', () => {
  const res = estimateMultiDeviceTraffic([], 0)
  assert.ok(res.error)
})

test('One-time traffic duration handles valid & invalid inputs', () => {
  const ok = estimateOneTimeDuration(247, 20, 1)
  assert.equal(ok.error, null)
  assert.equal(ok.estimatedMonths, 12.35)
  const bad = estimateOneTimeDuration(247, 0, 1)
  assert.ok(bad.error)
})

test('Subscription + software TCO separates one-time vs recurring', () => {
  const res = calculateSubscriptionCost({
    months: 12,
    serviceBillingCycle: 'monthly',
    servicePrice: 25,
    oneTimeSoftwareCost: 22,
    recurringSoftwareMonthly: 0,
  })
  assert.equal(res.totalServiceSpend, 300)
  assert.equal(res.totalSoftwareSpend, 22)
  assert.equal(res.grandTotal, 322)
})

test('Short drama budget calculates retry seconds & rejects invalid retry < 1', () => {
  const ok = calculateShortDramaBudget({
    episodes: 10,
    secondsPerEpisode: 60,
    retryFactor: 3,
    pricePerSecond: 0.5,
    currency: 'CNY',
    membershipShare: 100,
    audioAndAssetsCost: 100,
    laborAndEditingCost: 200,
  })
  assert.equal(ok.finalFinishedSeconds, 600)
  assert.equal(ok.billedGenerationSeconds, 1800)
  assert.equal(ok.videoGenerationCost, 900)
  assert.equal(ok.totalEstimatedBudget, 1300)
  const bad = calculateShortDramaBudget({
    episodes: 10,
    secondsPerEpisode: 60,
    retryFactor: 0.5,
    pricePerSecond: 0.5,
    currency: 'CNY',
    membershipShare: 0,
    audioAndAssetsCost: 0,
    laborAndEditingCost: 0,
  })
  assert.ok(bad.error)
})

console.log(`ALL ${passed} UNIT TESTS PASSED.`)
