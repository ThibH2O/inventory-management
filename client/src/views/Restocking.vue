<script setup>
import { ref, computed, watch, onMounted, onBeforeUnmount } from 'vue'
import { api } from '../api'
import { useI18n } from '../composables/useI18n'
import { formatCurrencyWithDecimals } from '../utils/currency'

const { t, currentCurrency, currentLocale, translateProductName } = useI18n()

const DEBOUNCE_MS = 250
const SLIDER_STEP = 100 // USD
const DEFAULT_BUDGET = 5000 // USD

// The slider always works in USD; only the displayed text is converted.
const budget = ref(DEFAULT_BUDGET)
const sliderMax = ref(DEFAULT_BUDGET)
const result = ref(null)
const loading = ref(true)
const error = ref(null)

const submitting = ref(false)
const submitError = ref(null)
const placedOrder = ref(null)

// Budget that the currently displayed recommendations were computed for.
// Differs from `budget` while a debounced fetch is pending or in flight.
const resultBudget = computed(() => result.value?.budget)
const isStale = computed(() => result.value !== null && resultBudget.value !== budget.value)

const recommendations = computed(() => result.value?.recommendations ?? [])

const money = (amount, decimals = 2) =>
  formatCurrencyWithDecimals(amount, currentCurrency.value, decimals)

const canSubmit = computed(
  () => recommendations.value.length > 0 && !submitting.value && !loading.value && !isStale.value
)

const formatDate = (value) => {
  const date = new Date(value)
  // Guard against missing/invalid dates from the server
  if (!value || isNaN(date.getTime())) return '-'
  return date.toLocaleDateString(currentLocale.value === 'ja' ? 'ja-JP' : 'en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  })
}

// Out-of-order protection: only the response of the latest request is applied.
let requestId = 0

const loadRecommendations = async () => {
  const myId = ++requestId
  const requested = budget.value
  loading.value = true
  error.value = null
  try {
    const data = await api.getRestockRecommendations(requested)
    if (myId !== requestId) return
    result.value = data
    // Slider max = cost of covering every shortfall, rounded up to the step
    const max = Math.ceil((data.total_shortfall_cost || 0) / SLIDER_STEP) * SLIDER_STEP
    sliderMax.value = Math.max(max, SLIDER_STEP)
    // Keep the default inside the range when the shortfall is smaller than it
    if (budget.value > sliderMax.value) budget.value = sliderMax.value
  } catch (err) {
    if (myId !== requestId) return
    error.value = t('restocking.loadError')
    console.error('Failed to load recommendations:', err)
  } finally {
    if (myId === requestId) loading.value = false
  }
}

// Debounce fetches while the slider is dragged
let debounceTimer = null
watch(budget, () => {
  placedOrder.value = null
  submitError.value = null
  clearTimeout(debounceTimer)
  debounceTimer = setTimeout(loadRecommendations, DEBOUNCE_MS)
})

const placeOrder = async () => {
  if (!canSubmit.value) return
  submitting.value = true
  submitError.value = null
  placedOrder.value = null
  try {
    // Prices come from the server; only SKU and quantity are sent
    placedOrder.value = await api.createRestockOrder({
      items: recommendations.value.map(r => ({
        item_sku: r.item_sku,
        quantity: r.recommended_quantity
      })),
      budget: result.value.budget
    })
  } catch (err) {
    const detail = err.response?.data?.detail
    // 422 returns a list of validation errors rather than a string
    submitError.value = typeof detail === 'string'
      ? detail
      : Array.isArray(detail)
        ? detail.map(d => d.msg).join('; ')
        : t('restocking.orderFailed')
  } finally {
    submitting.value = false
  }
}

onMounted(loadRecommendations)
onBeforeUnmount(() => clearTimeout(debounceTimer))
</script>

<template>
  <div class="restocking">
    <div class="page-header">
      <p>{{ t('restocking.description') }}</p>
    </div>

    <div v-if="loading && !result && !error" class="loading">{{ t('common.loading') }}</div>
    <div v-else-if="error && !result" class="error">{{ error }}</div>
    <div v-else-if="result">
      <div class="card">
        <div class="slider-row">
          <label for="budget-slider" class="slider-label">{{ t('restocking.budgetLabel') }}</label>
          <span class="slider-value">{{ money(budget, 0) }}</span>
        </div>
        <input
          id="budget-slider"
          v-model.number="budget"
          type="range"
          min="0"
          :max="sliderMax"
          :step="SLIDER_STEP / 2"
          class="budget-slider"
        />
        <div class="slider-scale">
          <span>{{ money(0, 0) }}</span>
          <span>{{ money(sliderMax, 0) }}</span>
        </div>
      </div>

      <div v-if="error" class="error">{{ error }}</div>

      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-label">{{ t('restocking.stats.budget') }}</div>
          <div class="stat-value">{{ money(result.budget, 0) }}</div>
        </div>
        <div class="stat-card info">
          <div class="stat-label">{{ t('restocking.stats.recommendedTotal') }}</div>
          <div class="stat-value">{{ money(result.total_cost) }}</div>
        </div>
        <div class="stat-card success">
          <div class="stat-label">{{ t('restocking.stats.remaining') }}</div>
          <div class="stat-value">{{ money(result.remaining_budget) }}</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">{{ t('restocking.stats.itemCount') }}</div>
          <div class="stat-value">{{ recommendations.length }}</div>
        </div>
      </div>

      <div class="card">
        <div class="card-header">
          <h3 class="card-title">{{ t('restocking.recommendations') }}</h3>
          <button
            type="button"
            class="btn btn-primary place-order-btn"
            :disabled="!canSubmit"
            @click="placeOrder"
          >
            {{ submitting ? t('restocking.placing') : t('restocking.placeOrder') }}
          </button>
        </div>

        <div v-if="placedOrder" class="success-message" role="status">
          {{ t('restocking.orderSuccess', {
            orderNumber: placedOrder.order_number,
            date: formatDate(placedOrder.expected_delivery)
          }) }}
          <router-link to="/orders" class="success-link">{{ t('restocking.viewOrders') }}</router-link>
        </div>
        <div v-if="submitError" class="error" role="alert">{{ submitError }}</div>

        <div v-if="recommendations.length === 0" class="empty-state">
          {{ t('restocking.empty') }}
        </div>
        <div v-else class="table-container" :class="{ refreshing: loading || isStale }">
          <table>
            <thead>
              <tr>
                <th>{{ t('restocking.table.sku') }}</th>
                <th>{{ t('restocking.table.item') }}</th>
                <th>{{ t('restocking.table.trend') }}</th>
                <th class="num">{{ t('restocking.table.currentStock') }}</th>
                <th class="num">{{ t('restocking.table.forecast') }}</th>
                <th class="num">{{ t('restocking.table.shortfall') }}</th>
                <th class="num">{{ t('restocking.table.recommendedQty') }}</th>
                <th class="num">{{ t('restocking.table.unitCost') }}</th>
                <th class="num">{{ t('restocking.table.lineCost') }}</th>
                <th class="num">{{ t('restocking.table.leadTime') }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="rec in recommendations" :key="rec.item_sku">
                <td><strong>{{ rec.item_sku }}</strong></td>
                <td>{{ translateProductName(rec.item_name) }}</td>
                <td>
                  <span :class="['badge', rec.trend]">{{ t(`trends.${rec.trend}`) }}</span>
                </td>
                <td class="num">{{ rec.current_stock.toLocaleString() }}</td>
                <td class="num">{{ rec.forecasted_demand.toLocaleString() }}</td>
                <td class="num">{{ rec.shortfall.toLocaleString() }}</td>
                <td class="num"><strong>{{ rec.recommended_quantity.toLocaleString() }}</strong></td>
                <td class="num">{{ money(rec.unit_cost) }}</td>
                <td class="num"><strong>{{ money(rec.line_cost) }}</strong></td>
                <td class="num">{{ rec.lead_time_days }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.slider-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: var(--space-3);
}

.slider-label {
  color: var(--text-muted);
  font-size: var(--text-base);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.slider-value {
  font-size: var(--text-xl);
  font-weight: var(--weight-semibold);
  color: var(--text);
  letter-spacing: -0.025em;
}

.budget-slider {
  width: 100%;
  accent-color: var(--primary);
}

.slider-scale {
  display: flex;
  justify-content: space-between;
  margin-top: var(--space-1);
  color: var(--text-muted);
  font-size: var(--text-sm);
}

.refreshing {
  opacity: 0.6;
  transition: opacity 0.15s ease;
}

.success-message {
  background: var(--success-soft);
  border: 1px solid var(--success-border);
  color: var(--success-text);
  padding: var(--space-4);
  border-radius: var(--radius-md);
  margin-bottom: var(--space-4);
  font-size: var(--text-md);
}

.success-link {
  margin-left: var(--space-2);
  color: var(--primary);
  font-weight: 600;
}

.empty-state {
  text-align: center;
  padding: var(--space-8);
  color: var(--text-muted);
  font-size: var(--text-md);
}
</style>
