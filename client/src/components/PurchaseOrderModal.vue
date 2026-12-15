<template>
  <Teleport to="body">
    <Transition name="modal">
      <div v-if="isOpen && backlogItem" class="modal-overlay" @click="close">
        <div class="modal-container" role="dialog" aria-modal="true" :aria-label="modalTitle" @click.stop>
          <div class="modal-header">
            <h3 class="modal-title">{{ modalTitle }}</h3>
            <button class="close-button" :aria-label="t('purchaseOrder.close')" @click="close">
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
                <path d="M15 5L5 15M5 5L15 15" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
              </svg>
            </button>
          </div>

          <div class="modal-body">
            <!-- Backlog item summary, shown in both create and view mode -->
            <div class="item-summary">
              <div class="summary-row">
                <span class="summary-label">{{ t('purchaseOrder.itemSummary.itemName') }}</span>
                <span class="summary-value">{{ translateProductName(backlogItem.item_name) }}</span>
              </div>
              <div class="summary-grid">
                <div class="summary-cell">
                  <div class="summary-cell-label">{{ t('purchaseOrder.itemSummary.sku') }}</div>
                  <div class="summary-cell-value sku">{{ backlogItem.item_sku }}</div>
                </div>
                <div class="summary-cell">
                  <div class="summary-cell-label">{{ t('purchaseOrder.itemSummary.quantityNeeded') }}</div>
                  <div class="summary-cell-value">{{ backlogItem.quantity_needed }}</div>
                </div>
                <div class="summary-cell">
                  <div class="summary-cell-label">{{ t('purchaseOrder.itemSummary.quantityAvailable') }}</div>
                  <div class="summary-cell-value">{{ backlogItem.quantity_available }}</div>
                </div>
                <div class="summary-cell">
                  <div class="summary-cell-label">{{ t('purchaseOrder.itemSummary.shortage') }}</div>
                  <div class="summary-cell-value danger">{{ shortage }} {{ t('purchaseOrder.units') }}</div>
                </div>
              </div>
            </div>

            <!-- Create mode: new purchase order form -->
            <!-- novalidate: the min="" attributes below are UX hints (keyboard steppers,
                 native date picker range), not the validation path -- validate() re-checks
                 the same rules so our own i18n'd error messages always render, instead of
                 letting the browser's native constraint-validation tooltip block submission
                 silently before handleSubmit ever runs. -->
            <form v-if="mode === 'create'" id="po-create-form" novalidate class="po-form" @submit.prevent="handleSubmit">
              <div class="form-group">
                <label for="po-supplier">{{ t('purchaseOrder.form.supplierName') }}</label>
                <input
                  id="po-supplier"
                  ref="supplierInputRef"
                  v-model="form.supplierName"
                  type="text"
                  class="po-input"
                  :class="{ invalid: errors.supplierName }"
                  :placeholder="t('purchaseOrder.form.supplierNamePlaceholder')"
                />
                <span v-if="errors.supplierName" class="field-error">{{ errors.supplierName }}</span>
              </div>

              <div class="form-row">
                <div class="form-group">
                  <label for="po-quantity">{{ t('purchaseOrder.form.quantity') }}</label>
                  <input
                    id="po-quantity"
                    v-model.number="form.quantity"
                    type="number"
                    min="1"
                    step="1"
                    class="po-input"
                    :class="{ invalid: errors.quantity }"
                  />
                  <span v-if="errors.quantity" class="field-error">{{ errors.quantity }}</span>
                </div>

                <div class="form-group">
                  <label for="po-unit-cost">{{ t('purchaseOrder.form.unitCost') }}</label>
                  <input
                    id="po-unit-cost"
                    v-model.number="form.unitCost"
                    type="number"
                    min="0"
                    step="0.01"
                    class="po-input"
                    :class="{ invalid: errors.unitCost }"
                  />
                  <span v-if="errors.unitCost" class="field-error">{{ errors.unitCost }}</span>
                </div>
              </div>

              <div class="form-group">
                <label for="po-delivery-date">{{ t('purchaseOrder.form.expectedDeliveryDate') }}</label>
                <input
                  id="po-delivery-date"
                  v-model="form.expectedDeliveryDate"
                  type="date"
                  :min="todayISO"
                  class="po-input"
                  :class="{ invalid: errors.expectedDeliveryDate }"
                />
                <span v-if="errors.expectedDeliveryDate" class="field-error">{{ errors.expectedDeliveryDate }}</span>
              </div>

              <div class="form-group">
                <label for="po-notes">{{ t('purchaseOrder.form.notes') }}</label>
                <textarea
                  id="po-notes"
                  v-model="form.notes"
                  rows="3"
                  class="po-textarea"
                  :placeholder="t('purchaseOrder.form.notesPlaceholder')"
                ></textarea>
              </div>

              <div class="total-row">
                <span class="total-label">{{ t('purchaseOrder.form.total') }}</span>
                <span class="total-value">{{ formatCurrency(totalCost, currentCurrency) }}</span>
              </div>

              <div v-if="generalError" class="error">{{ generalError }}</div>
            </form>

            <!-- View mode: fetched purchase order details -->
            <div v-else class="po-view">
              <div v-if="poLoading" class="loading">{{ t('purchaseOrder.details.loading') }}</div>
              <div v-else-if="poError" class="error">{{ poError }}</div>
              <div v-else-if="poData" class="po-details">
                <div class="details-header">
                  <span :class="['badge', statusBadgeClass(poData.status)]">{{ translateStatus(poData.status) }}</span>
                </div>
                <div class="info-grid">
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.details.supplier') }}</div>
                    <div class="info-value">{{ poData.supplier_name }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.details.quantity') }}</div>
                    <div class="info-value">{{ poData.quantity }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.details.unitCost') }}</div>
                    <div class="info-value">{{ formatCurrencyWithDecimals(poData.unit_cost, currentCurrency, 2) }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.details.totalCost') }}</div>
                    <div class="info-value">{{ formatCurrency(poData.quantity * poData.unit_cost, currentCurrency) }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.details.expectedDelivery') }}</div>
                    <div class="info-value">{{ formatDate(poData.expected_delivery_date) }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.details.createdDate') }}</div>
                    <div class="info-value">{{ formatDate(poData.created_date) }}</div>
                  </div>
                </div>
                <div class="info-item notes-item">
                  <div class="info-label">{{ t('purchaseOrder.details.notes') }}</div>
                  <div class="info-value">{{ poData.notes || t('purchaseOrder.details.noNotes') }}</div>
                </div>
              </div>
            </div>
          </div>

          <div class="modal-footer">
            <button type="button" class="btn-secondary" @click="close">
              {{ mode === 'create' ? t('purchaseOrder.form.cancel') : t('purchaseOrder.close') }}
            </button>
            <button
              v-if="mode === 'create'"
              type="submit"
              form="po-create-form"
              class="btn-primary"
              :disabled="submitting"
            >
              {{ submitting ? t('purchaseOrder.form.submitting') : t('purchaseOrder.form.submit') }}
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { computed, nextTick, onMounted, onUnmounted, reactive, ref, watch } from 'vue'
import { api } from '../api'
import { useI18n } from '../composables/useI18n'
import { formatCurrency, formatCurrencyWithDecimals } from '../utils/currency'

const { t, currentLocale, currentCurrency, translateProductName } = useI18n()

const props = defineProps({
  isOpen: {
    type: Boolean,
    default: false
  },
  backlogItem: {
    type: Object,
    default: null
  },
  mode: {
    type: String,
    default: 'create',
    validator: (value) => ['create', 'view'].includes(value)
  },
  // Matching inventory item, used only to prefill the unit cost field in create mode
  inventoryItem: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['close', 'po-created'])

const modalTitle = computed(() => (props.mode === 'create' ? t('purchaseOrder.createTitle') : t('purchaseOrder.viewTitle')))

const shortage = computed(() => {
  if (!props.backlogItem) return 0
  return Math.max(0, props.backlogItem.quantity_needed - props.backlogItem.quantity_available)
})

// ---- Create mode state ----
const supplierInputRef = ref(null)
const form = reactive({
  supplierName: '',
  quantity: 1,
  unitCost: '',
  expectedDeliveryDate: '',
  notes: ''
})
const errors = ref({})
const generalError = ref('')
const submitting = ref(false)

// Local-date formatting (avoids the UTC off-by-one day that toISOString() can introduce)
const formatDateInput = (date) => {
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  return `${year}-${month}-${day}`
}

const todayISO = computed(() => formatDateInput(new Date()))
const defaultDeliveryDate = computed(() => {
  const date = new Date()
  date.setDate(date.getDate() + 14)
  return formatDateInput(date)
})

const totalCost = computed(() => {
  const qty = Number(form.quantity)
  const cost = Number(form.unitCost)
  if (!Number.isFinite(qty) || !Number.isFinite(cost)) return 0
  return qty * cost
})

const resetForm = () => {
  const needed = props.backlogItem?.quantity_needed ?? 0
  const available = props.backlogItem?.quantity_available ?? 0
  const shortfall = Math.max(1, needed - available)

  form.supplierName = ''
  form.quantity = shortfall
  form.unitCost = props.inventoryItem?.unit_cost != null ? props.inventoryItem.unit_cost : ''
  form.expectedDeliveryDate = defaultDeliveryDate.value
  form.notes = ''
  errors.value = {}
  generalError.value = ''
}

// Mirrors the server-side validation in CreatePurchaseOrderRequest so the user
// sees the same rules before round-tripping to the API.
const validate = () => {
  const nextErrors = {}

  if (!form.supplierName.trim()) {
    nextErrors.supplierName = t('purchaseOrder.errors.supplierNameRequired')
  }

  const qty = Number(form.quantity)
  if (!Number.isFinite(qty) || qty < 1) {
    nextErrors.quantity = t('purchaseOrder.errors.quantityMin')
  }

  const cost = Number(form.unitCost)
  if (form.unitCost === '' || !Number.isFinite(cost) || cost < 0) {
    nextErrors.unitCost = t('purchaseOrder.errors.unitCostMin')
  }

  if (!form.expectedDeliveryDate) {
    nextErrors.expectedDeliveryDate = t('purchaseOrder.errors.expectedDeliveryDateRequired')
  } else if (form.expectedDeliveryDate < todayISO.value) {
    // ISO yyyy-mm-dd strings compare correctly with plain string comparison
    nextErrors.expectedDeliveryDate = t('purchaseOrder.errors.expectedDeliveryDatePast')
  }

  errors.value = nextErrors
  return Object.keys(nextErrors).length === 0
}

// Extracts a human-readable message from a FastAPI error response:
// a plain string detail (404/409) or a list of Pydantic validation errors (422)
const parseServerError = (err, fallbackKey) => {
  const detail = err?.response?.data?.detail
  if (Array.isArray(detail)) {
    return detail.map((d) => d.msg).join(' ')
  }
  if (typeof detail === 'string') {
    return detail
  }
  return t(fallbackKey)
}

const handleSubmit = async () => {
  generalError.value = ''
  if (!validate()) return

  submitting.value = true
  try {
    const payload = {
      backlog_item_id: props.backlogItem.id,
      supplier_name: form.supplierName.trim(),
      quantity: Number(form.quantity),
      unit_cost: Number(form.unitCost),
      expected_delivery_date: form.expectedDeliveryDate,
      notes: form.notes.trim() || undefined
    }
    const purchaseOrder = await api.createPurchaseOrder(payload)
    emit('po-created', purchaseOrder)
    emit('close')
  } catch (err) {
    generalError.value = parseServerError(err, 'purchaseOrder.errors.generic')
  } finally {
    submitting.value = false
  }
}

// ---- View mode state ----
const poData = ref(null)
const poLoading = ref(false)
const poError = ref('')

const loadPurchaseOrder = async () => {
  if (!props.backlogItem) return
  poLoading.value = true
  poError.value = ''
  poData.value = null
  try {
    poData.value = await api.getPurchaseOrderByBacklogItem(props.backlogItem.id)
  } catch (err) {
    poError.value = parseServerError(err, 'purchaseOrder.details.loadError')
  } finally {
    poLoading.value = false
  }
}

const statusBadgeClass = (status) => {
  const map = {
    Pending: 'warning',
    Approved: 'info',
    Shipped: 'info',
    Received: 'success',
    Delivered: 'success',
    Cancelled: 'danger',
    Rejected: 'danger'
  }
  return map[status] || 'info'
}

const translateStatus = (status) => {
  const statusMap = {
    Pending: t('purchaseOrder.status.pending'),
    Approved: t('purchaseOrder.status.approved'),
    Shipped: t('purchaseOrder.status.shipped'),
    Received: t('purchaseOrder.status.received'),
    Cancelled: t('purchaseOrder.status.cancelled')
  }
  return statusMap[status] || status
}

const formatDate = (dateString) => {
  if (!dateString) return '-'
  const date = new Date(dateString)
  if (Number.isNaN(date.getTime())) return '-'
  const locale = currentLocale.value === 'ja' ? 'ja-JP' : 'en-US'
  return date.toLocaleDateString(locale, { year: 'numeric', month: 'long', day: 'numeric' })
}

// Reacts to the modal being opened (or switched between create/view) by either
// resetting the create form or fetching the existing purchase order
watch(
  () => [props.isOpen, props.mode, props.backlogItem],
  async ([open, mode]) => {
    if (!open) return
    if (mode === 'create') {
      resetForm()
      await nextTick()
      supplierInputRef.value?.focus()
    } else {
      await loadPurchaseOrder()
    }
  },
  { immediate: true }
)

const close = () => {
  emit('close')
}

const handleKeydown = (event) => {
  if (event.key === 'Escape' && props.isOpen) {
    close()
  }
}

onMounted(() => window.addEventListener('keydown', handleKeydown))
onUnmounted(() => window.removeEventListener('keydown', handleKeydown))
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  inset: 0;
  background: var(--color-overlay);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
  padding: var(--space-4);
}

.modal-container {
  background: var(--color-surface-raised);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-raised);
  max-width: 640px;
  width: 100%;
  max-height: 90vh;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--space-5) var(--space-6);
  border-bottom: 1px solid var(--color-border);
}

.modal-title {
  font-size: 18px;
  font-weight: 600;
  color: var(--color-ink);
  letter-spacing: -0.01em;
}

.close-button {
  background: none;
  border: none;
  color: var(--color-muted);
  cursor: pointer;
  padding: var(--space-2);
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: var(--radius-sm);
  transition: background-color 0.15s ease, color 0.15s ease;
}

.close-button:hover {
  background: var(--color-surface-muted);
  color: var(--color-ink);
}

.modal-body {
  flex: 1;
  overflow-y: auto;
  padding: var(--space-6);
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
}

.item-summary {
  background: var(--color-surface-muted);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: var(--space-4);
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.summary-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: var(--space-3);
}

.summary-label {
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--color-muted);
}

.summary-value {
  font-size: 16px;
  font-weight: 600;
  color: var(--color-ink);
}

.summary-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  gap: var(--space-3);
}

.summary-cell-label {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--color-muted);
  margin-bottom: var(--space-1);
}

.summary-cell-value {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-ink);
  font-variant-numeric: tabular-nums;
}

.summary-cell-value.sku {
  font-family: 'Monaco', 'Courier New', monospace;
  color: var(--color-info);
  font-weight: 500;
}

.summary-cell-value.danger {
  color: var(--color-danger);
}

.po-form,
.po-view {
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
}

.form-row {
  display: flex;
  gap: var(--space-4);
}

.form-row .form-group {
  flex: 1;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.form-group label {
  font-size: 13px;
  font-weight: 600;
  color: var(--color-text);
}

.po-input,
.po-textarea {
  padding: var(--space-3);
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-sm);
  font-size: 14px;
  font-family: inherit;
  background: var(--color-surface);
  color: var(--color-ink);
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.po-input:focus,
.po-textarea:focus {
  outline: none;
  border-color: var(--color-info);
  box-shadow: 0 0 0 3px var(--focus-ring);
}

.po-input.invalid,
.po-textarea.invalid {
  border-color: var(--color-danger-border);
}

.po-textarea {
  resize: vertical;
  min-height: 72px;
}

.field-error {
  font-size: 12px;
  color: var(--color-danger-fg);
}

.total-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: var(--space-3) var(--space-4);
  background: var(--color-surface-muted);
  border-radius: var(--radius-sm);
}

.total-label {
  font-size: 13px;
  font-weight: 600;
  color: var(--color-muted);
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.total-value {
  font-size: 18px;
  font-weight: 700;
  color: var(--color-ink);
  font-variant-numeric: tabular-nums;
}

.details-header {
  display: flex;
  justify-content: flex-end;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: var(--space-4);
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.info-label {
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--color-muted);
}

.info-value {
  font-size: 14px;
  color: var(--color-ink);
  font-weight: 500;
}

.notes-item {
  margin-top: var(--space-2);
}

.modal-footer {
  padding: var(--space-5) var(--space-6);
  border-top: 1px solid var(--color-border);
  display: flex;
  justify-content: flex-end;
  gap: var(--space-3);
}

.btn-secondary {
  padding: var(--space-2) var(--space-5);
  background: var(--color-surface-muted);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  font-weight: 500;
  font-size: 14px;
  color: var(--color-text);
  cursor: pointer;
  transition: background-color 0.15s ease, border-color 0.15s ease;
  font-family: inherit;
}

.btn-secondary:hover {
  background: var(--color-border);
}

.btn-primary {
  padding: var(--space-2) var(--space-5);
  background: var(--color-primary);
  color: var(--color-on-primary);
  border: none;
  border-radius: var(--radius-sm);
  font-weight: 600;
  font-size: 14px;
  cursor: pointer;
  transition: opacity 0.15s ease;
  font-family: inherit;
}

.btn-primary:hover:not(:disabled) {
  opacity: 0.9;
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* Modal transition animations */
.modal-enter-active,
.modal-leave-active {
  transition: opacity 0.2s ease;
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}

.modal-enter-active .modal-container,
.modal-leave-active .modal-container {
  transition: transform 0.2s ease;
}

.modal-enter-from .modal-container,
.modal-leave-to .modal-container {
  transform: scale(0.95);
}
</style>
