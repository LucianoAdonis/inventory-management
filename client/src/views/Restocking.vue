<template>
  <div class="restocking">
    <div class="page-header">
      <h2>{{ t('restocking.title') }}</h2>
      <p>{{ t('restocking.description') }}</p>
      <p class="filters-note">{{ t('restocking.filtersNote') }}</p>
    </div>

    <div v-if="loading" class="loading">{{ t('common.loading') }}</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else-if="candidates.length === 0" class="card">
      <p class="empty-state">{{ t('restocking.empty') }}</p>
    </div>
    <div v-else>
      <div v-if="submitSuccess" class="success-banner">
        <p class="success-banner-title">{{ t('restocking.orderPlaced', { orderNumber: submitSuccess.order_number }) }}</p>
        <p class="success-banner-details">
          {{ t('restocking.orderTotal', { total: formatCurrency(submitSuccess.total_value, currentCurrency) }) }}
          &middot;
          {{ t('restocking.expectedDelivery', { date: formatDate(submitSuccess.expected_delivery) }) }}
        </p>
        <router-link to="/orders" class="view-orders-link">{{ t('restocking.viewInOrders') }}</router-link>
      </div>

      <div class="card budget-card">
        <div class="card-header">
          <h3 class="card-title">{{ t('restocking.budget') }}</h3>
        </div>
        <div class="budget-amount">{{ formatCurrency(budget, currentCurrency) }}</div>
        <input
          type="range"
          class="budget-slider"
          :min="0"
          :max="maxBudget"
          :step="step"
          v-model.number="budget"
          :aria-label="t('restocking.budgetSliderLabel')"
          :aria-valuetext="formatCurrency(budget, currentCurrency)"
          :style="sliderStyle"
        />
        <div class="budget-range-labels">
          <span>{{ formatCurrency(0, currentCurrency) }}</span>
          <span>{{ formatCurrency(maxBudget, currentCurrency) }}</span>
        </div>
      </div>

      <div class="stats-grid">
        <div class="stat-card info">
          <div class="stat-label">{{ t('restocking.stats.selectedTotal') }}</div>
          <div class="stat-value">{{ formatCurrency(selectedTotal, currentCurrency) }}</div>
        </div>
        <div class="stat-card" :class="remaining < 0 ? 'danger' : 'success'">
          <div class="stat-label">{{ t('restocking.stats.remaining') }}</div>
          <div class="stat-value">{{ formatCurrency(remaining, currentCurrency) }}</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">{{ t('restocking.stats.itemsSelected') }}</div>
          <div class="stat-value">{{ selectedSkus.size }}</div>
        </div>
      </div>

      <div class="card">
        <div class="card-header">
          <h3 class="card-title">{{ t('restocking.candidatesTitle') }} ({{ candidates.length }})</h3>
        </div>
        <div class="table-container">
          <table>
            <thead>
              <tr>
                <th class="col-check">
                  <label class="check-label">
                    <input
                      type="checkbox"
                      ref="selectAllRef"
                      :checked="allSelected"
                      :aria-label="t('restocking.selectAll')"
                      @change="toggleSelectAll"
                    />
                  </label>
                </th>
                <th>{{ t('restocking.table.sku') }}</th>
                <th>{{ t('restocking.table.item') }}</th>
                <th>{{ t('restocking.table.category') }}</th>
                <th class="col-numeric">{{ t('restocking.table.stock') }}</th>
                <th class="col-numeric">{{ t('restocking.table.forecast') }}</th>
                <th class="col-numeric">{{ t('restocking.table.orderQty') }}</th>
                <th class="col-numeric">{{ t('restocking.table.unitCost') }}</th>
                <th class="col-numeric">{{ t('restocking.table.lineCost') }}</th>
                <th class="col-numeric">{{ t('restocking.table.leadTime') }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="candidate in candidates" :key="candidate.sku">
                <td class="col-check">
                  <label class="check-label">
                    <input
                      type="checkbox"
                      :checked="selectedSkus.has(candidate.sku)"
                      :aria-label="t('restocking.selectItem', { name: translateProductName(candidate.name) })"
                      @change="toggleSku(candidate.sku)"
                    />
                  </label>
                </td>
                <td class="col-sku"><strong>{{ candidate.sku }}</strong></td>
                <td class="col-item">
                  {{ translateProductName(candidate.name) }}
                  <span v-if="recommendedSkus.has(candidate.sku)" class="badge success recommended-badge">
                    {{ t('restocking.recommended') }}
                  </span>
                </td>
                <td>{{ translateCategory(candidate.category) }}</td>
                <td class="col-numeric">{{ candidate.current_stock }}</td>
                <td class="col-numeric">{{ candidate.forecasted_demand }}</td>
                <td class="col-numeric">{{ candidate.recommended_qty }}</td>
                <td class="col-numeric">{{ formatCurrencyWithDecimals(candidate.unit_cost, currentCurrency, 2) }}</td>
                <td class="col-numeric">{{ formatCurrency(candidate.line_cost, currentCurrency) }}</td>
                <td class="col-numeric">{{ t('restocking.leadTimeDays', { count: candidate.lead_time_days }) }}</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="order-footer">
          <div v-if="overBudget" class="error footer-message">{{ t('restocking.overBudgetWarning') }}</div>
          <div v-if="submitError" class="error footer-message">{{ submitError }}</div>

          <div class="order-footer-row">
            <div class="order-summary">
              {{ t('restocking.summaryLine', {
                count: selectedSkus.size,
                selected: formatCurrency(selectedTotal, currentCurrency),
                budget: formatCurrency(budget, currentCurrency)
              }) }}
            </div>
            <div class="order-footer-actions">
              <button
                v-if="selectionDiffersFromRecommendation"
                class="reset-recommendation-btn"
                type="button"
                @click="resetToRecommendation"
              >
                {{ t('restocking.resetToRecommendation') }}
              </button>
              <button class="place-order-btn" :disabled="!canSubmit" @click="placeOrder">
                {{ submitting ? t('restocking.placingOrder') : t('restocking.placeOrder') }}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch, watchEffect, onMounted } from 'vue'
import { api } from '../api'
import { useI18n } from '../composables/useI18n'
import { formatCurrency, formatCurrencyWithDecimals } from '../utils/currency'

export default {
  name: 'Restocking',
  setup() {
    const { t, currentCurrency, currentLocale, translateProductName } = useI18n()

    const loading = ref(true)
    const error = ref(null)
    const candidates = ref([])

    const step = 500
    const budget = ref(0)
    // Selection is a Set of SKUs the user wants to order; starts in sync with the
    // greedy recommendation and is re-synced whenever the budget slider moves.
    const selectedSkus = ref(new Set())

    const submitting = ref(false)
    const submitError = ref(null)
    const submitSuccess = ref(null)

    // Slider max: total line cost of every candidate, rounded up to the next $1000
    const maxBudget = computed(() => {
      const total = candidates.value.reduce((sum, c) => sum + c.line_cost, 0)
      return Math.ceil(total / 1000) * 1000
    })

    // Greedy walk in server order (largest recommended_qty first): include an item
    // only if its full line cost still fits in what's left of the budget, then keep
    // going - this intentionally skips items that don't fit rather than stopping.
    const recommendedSkus = computed(() => {
      const set = new Set()
      let spent = 0
      for (const candidate of candidates.value) {
        if (spent + candidate.line_cost <= budget.value) {
          set.add(candidate.sku)
          spent += candidate.line_cost
        }
      }
      return set
    })

    // Any time the budget changes, drop the user's manual picks and start over
    // from the recommendation for the new budget.
    watch(budget, () => {
      selectedSkus.value = new Set(recommendedSkus.value)
    })

    const selectedTotal = computed(() => {
      const total = candidates.value
        .filter(c => selectedSkus.value.has(c.sku))
        .reduce((sum, c) => sum + c.line_cost, 0)
      // Round to cents like the server does, so float drift can't flag an exact-budget order as over
      return Math.round(total * 100) / 100
    })

    const remaining = computed(() => budget.value - selectedTotal.value)
    const overBudget = computed(() => selectedTotal.value > budget.value)
    const canSubmit = computed(() => {
      return selectedSkus.value.size > 0 && !overBudget.value && !submitting.value
    })

    // Exposed as --fill on the slider; the webkit/moz track gradients read this
    // percentage to draw the filled portion up to the thumb.
    const sliderStyle = computed(() => {
      const pct = maxBudget.value > 0 ? (budget.value / maxBudget.value) * 100 : 0
      return { '--fill': pct + '%' }
    })

    const toggleSku = (sku) => {
      const next = new Set(selectedSkus.value)
      if (next.has(sku)) {
        next.delete(sku)
      } else {
        next.add(sku)
      }
      selectedSkus.value = next
    }

    // Header checkbox: ref so we can set the native indeterminate property,
    // which has no HTML attribute equivalent.
    const selectAllRef = ref(null)
    const allSelected = computed(() => {
      return candidates.value.length > 0 && selectedSkus.value.size === candidates.value.length
    })
    const someSelected = computed(() => {
      return selectedSkus.value.size > 0 && !allSelected.value
    })
    watchEffect(() => {
      if (selectAllRef.value) {
        selectAllRef.value.indeterminate = someSelected.value
      }
    })
    const toggleSelectAll = () => {
      selectedSkus.value = allSelected.value
        ? new Set()
        : new Set(candidates.value.map(c => c.sku))
    }

    // Lets the footer offer a one-click return to the budget-derived picks
    // once the user has manually diverged from them.
    const selectionDiffersFromRecommendation = computed(() => {
      if (selectedSkus.value.size !== recommendedSkus.value.size) return true
      for (const sku of selectedSkus.value) {
        if (!recommendedSkus.value.has(sku)) return true
      }
      return false
    })
    const resetToRecommendation = () => {
      selectedSkus.value = new Set(recommendedSkus.value)
    }

    const translateCategory = (category) => {
      const categoryMap = {
        'Circuit Boards': t('categories.circuitBoards'),
        'Sensors': t('categories.sensors'),
        'Actuators': t('categories.actuators'),
        'Controllers': t('categories.controllers'),
        'Power Supplies': t('categories.powerSupplies')
      }
      return categoryMap[category] || category
    }

    const formatDate = (dateString) => {
      const date = new Date(dateString)
      if (isNaN(date.getTime())) return dateString
      const locale = currentLocale.value === 'ja' ? 'ja-JP' : 'en-US'
      return date.toLocaleDateString(locale, { year: 'numeric', month: 'short', day: 'numeric' })
    }

    const loadData = async () => {
      loading.value = true
      error.value = null
      try {
        candidates.value = await api.getRestockCandidates()
        // Seed the budget at the midpoint of the slider range; assigning here
        // (rather than relying on the ref's initial value) triggers the budget
        // watcher above so the recommendation is applied once data is in.
        budget.value = Math.round((maxBudget.value / 2) / step) * step
      } catch (err) {
        error.value = 'Failed to load restocking candidates: ' + err.message
      } finally {
        loading.value = false
      }
    }

    const placeOrder = async () => {
      if (!canSubmit.value) return
      submitting.value = true
      submitError.value = null
      submitSuccess.value = null
      try {
        const items = candidates.value
          .filter(c => selectedSkus.value.has(c.sku))
          .map(({ sku, recommended_qty }) => ({ sku, quantity: recommended_qty }))
        submitSuccess.value = await api.createRestockOrder({ budget: budget.value, items })
      } catch (err) {
        const detail = err.response?.data?.detail
        if (Array.isArray(detail)) {
          // 422 validation errors come back as a list of {msg, ...} objects
          submitError.value = detail.map(d => d.msg).join(', ')
        } else if (typeof detail === 'string') {
          submitError.value = detail
        } else {
          submitError.value = t('restocking.genericError')
        }
      } finally {
        submitting.value = false
      }
    }

    onMounted(loadData)

    return {
      t,
      currentCurrency,
      loading,
      error,
      candidates,
      step,
      budget,
      maxBudget,
      sliderStyle,
      selectedSkus,
      recommendedSkus,
      selectedTotal,
      remaining,
      overBudget,
      canSubmit,
      submitting,
      submitError,
      submitSuccess,
      toggleSku,
      selectAllRef,
      allSelected,
      toggleSelectAll,
      selectionDiffersFromRecommendation,
      resetToRecommendation,
      translateCategory,
      translateProductName,
      formatCurrency,
      formatCurrencyWithDecimals,
      formatDate,
      placeOrder
    }
  }
}
</script>

<style scoped>
/* Page description note: the global filter bar doesn't apply to this page */
.filters-note {
  color: var(--color-muted);
  font-size: 13px;
  margin-top: var(--space-1);
}

.budget-card {
  display: flex;
  flex-direction: column;
}

.budget-amount {
  font-size: 2rem;
  font-weight: 700;
  color: var(--color-ink);
  letter-spacing: -0.025em;
  /* Tight grouping: amount -> slider -> range labels read as one unit */
  margin-bottom: var(--space-2);
}

/*
 * Custom range slider.
 * The <input> itself is a transparent 28px-tall hit area (thumb-radius-sized
 * padding above/below the visible 8px track) so the whole band is clickable/
 * draggable, not just the thin track. The visible track is drawn on the
 * ::-webkit-slider-runnable-track / ::-moz-range-track pseudo-elements.
 */
.budget-slider {
  -webkit-appearance: none;
  appearance: none;
  width: 100%;
  height: 28px;
  background: transparent;
  outline: none;
  cursor: pointer;
  margin: 0 0 var(--space-1);
}

.budget-slider::-webkit-slider-runnable-track {
  height: 8px;
  border-radius: 999px;
  /*
   * Fill stop is computed from --fill (percent of budget), corrected so the
   * color boundary lands under the thumb's visual center rather than its
   * left edge: at --fill=0% the stop is THUMB/2 (12px) in, at --fill=100%
   * it's THUMB/2 in from the right, matching how far the 24px thumb can
   * actually travel inside the track.
   */
  background: linear-gradient(
    to right,
    var(--color-primary) 0,
    var(--color-primary) calc(var(--fill) * (100% - 24px) / 100% + 12px),
    var(--color-border) calc(var(--fill) * (100% - 24px) / 100% + 12px),
    var(--color-border) 100%
  );
}

.budget-slider::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: var(--color-primary);
  /* Surface-colored ring separates the thumb from the track behind it */
  border: 3px solid var(--color-surface);
  /* Center the 24px thumb on the 8px track: (8 - 24) / 2 */
  margin-top: -8px;
  cursor: grab;
  box-shadow: var(--shadow-raised);
  transition: transform 120ms ease;
}

.budget-slider::-webkit-slider-thumb:hover,
.budget-slider::-webkit-slider-thumb:active {
  transform: scale(1.1);
}

.budget-slider::-webkit-slider-thumb:active {
  cursor: grabbing;
}

.budget-slider::-moz-range-track {
  height: 8px;
  border-radius: 999px;
  background: var(--color-border);
}

/* Firefox computes the progress width natively, already stopping at the thumb center */
.budget-slider::-moz-range-progress {
  height: 8px;
  border-radius: 999px;
  background: var(--color-primary);
}

.budget-slider::-moz-range-thumb {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: var(--color-primary);
  border: 3px solid var(--color-surface);
  cursor: grab;
  box-shadow: var(--shadow-raised);
  transition: transform 120ms ease;
}

.budget-slider::-moz-range-thumb:hover,
.budget-slider::-moz-range-thumb:active {
  transform: scale(1.1);
}

.budget-slider::-moz-range-thumb:active {
  cursor: grabbing;
}

@media (prefers-reduced-motion: reduce) {
  .budget-slider::-webkit-slider-thumb,
  .budget-slider::-moz-range-thumb {
    transition: none;
  }
}

.budget-slider:focus-visible::-webkit-slider-thumb {
  box-shadow: 0 0 0 4px var(--focus-ring), var(--shadow-raised);
}

.budget-slider:focus-visible::-moz-range-thumb {
  box-shadow: 0 0 0 4px var(--focus-ring), var(--shadow-raised);
}

.budget-range-labels {
  display: flex;
  justify-content: space-between;
  color: var(--color-muted);
  font-size: 0.813rem;
}

.col-check {
  width: var(--space-10);
}

/* Larger tap target than the raw 16px checkbox */
.check-label {
  display: inline-flex;
  cursor: pointer;
}

.check-label input[type='checkbox'] {
  width: 18px;
  height: 18px;
  cursor: pointer;
  accent-color: var(--color-primary);
}

/* Numeric columns: right-aligned, fixed-width digits so values line up */
.col-numeric {
  text-align: right;
  font-variant-numeric: tabular-nums;
}

.col-sku {
  white-space: nowrap;
}

/* Data cells stay on one line except the item name, and headers may wrap
   ("Order / Qty"), so the table fits the card at laptop widths; min-width keeps
   the item column readable on mobile, where .table-container scrolls instead */
.restocking td {
  white-space: nowrap;
}

.restocking td.col-item {
  white-space: normal;
  min-width: 180px;
}

.recommended-badge {
  margin-left: var(--space-2);
  white-space: nowrap;
}

/* Footer lives inside the candidates card, below the table */
.order-footer {
  border-top: 1px solid var(--color-border);
  margin-top: var(--space-4);
  padding-top: var(--space-4);
}

.footer-message {
  margin: 0 0 var(--space-3);
}

.order-footer-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-4);
}

.order-summary {
  color: var(--color-text);
  font-size: 14px;
}

.order-footer-actions {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  flex-shrink: 0;
}

.reset-recommendation-btn {
  height: 40px;
  padding: 0 var(--space-4);
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  color: var(--color-text);
  font-size: 0.875rem;
  font-weight: 500;
  cursor: pointer;
  transition: background 0.15s ease, border-color 0.15s ease;
}

.reset-recommendation-btn:hover {
  background: var(--color-canvas);
  border-color: var(--color-border-strong);
}

.place-order-btn {
  height: 40px;
  padding: 0 var(--space-6);
  /* Primary action button: --color-primary/--color-on-primary invert in dark
     mode (near-black-on-light becomes light-on-dark), so no direction is
     hard-coded here */
  background: var(--color-primary);
  color: var(--color-on-primary);
  border: none;
  border-radius: var(--radius-sm);
  font-size: 0.938rem;
  font-weight: 600;
  cursor: pointer;
  transition: opacity 0.2s ease;
}

.place-order-btn:hover:not(:disabled) {
  /* Fading toward the surface behind it reads as "darker" in light mode and
     "dimmer" in dark mode without hard-coding either direction's shade */
  opacity: 0.85;
}

.place-order-btn:disabled {
  background: var(--color-border-strong);
  color: var(--color-subtle);
  cursor: not-allowed;
}

/* Mobile: summary line first, then full-width action buttons stacked below */
@media (max-width: 640px) {
  .order-footer-row {
    flex-direction: column;
    align-items: stretch;
  }

  .order-footer-actions {
    flex-direction: column;
    width: 100%;
  }

  .reset-recommendation-btn,
  .place-order-btn {
    width: 100%;
  }
}

.success-banner {
  background: var(--color-success-bg);
  border: 1px solid var(--color-success-border);
  color: var(--color-success-fg);
  padding: var(--space-4) var(--space-5);
  border-radius: var(--radius-md);
  margin-bottom: var(--space-5);
}

.success-banner-title {
  font-weight: 700;
  margin-bottom: var(--space-1);
}

.success-banner-details {
  font-size: 0.875rem;
  margin-bottom: var(--space-2);
}

.view-orders-link {
  color: var(--color-success-fg);
  font-weight: 600;
  text-decoration: underline;
}

.empty-state {
  color: var(--color-muted);
  text-align: center;
  padding: var(--space-8) 0;
}
</style>
