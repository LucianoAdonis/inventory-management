// Run with: npm test (node's built-in test runner; no extra dependencies)
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { escapeCsvValue, toCsv, csvFilename } from './csv.js'

test('plain values and numbers pass through unchanged', () => {
  assert.equal(escapeCsvValue('PCB-001'), 'PCB-001')
  assert.equal(escapeCsvValue(24.99), '24.99')
  assert.equal(escapeCsvValue(0), '0')
})

test('null, undefined and non-finite numbers become empty cells', () => {
  assert.equal(escapeCsvValue(null), '')
  assert.equal(escapeCsvValue(undefined), '')
  assert.equal(escapeCsvValue(NaN), '')
})

test('commas, quotes and line breaks are quoted per RFC 4180', () => {
  assert.equal(escapeCsvValue('a,b'), '"a,b"')
  assert.equal(escapeCsvValue('5" bolt'), '"5"" bolt"')
  assert.equal(escapeCsvValue('line1\nline2'), '"line1\nline2"')
})

test('formula-like strings are neutralized but negative numbers are not', () => {
  assert.equal(escapeCsvValue('=SUM(A1)'), "'=SUM(A1)")
  assert.equal(escapeCsvValue('+1'), "'+1")
  assert.equal(escapeCsvValue('@cmd'), "'@cmd")
  assert.equal(escapeCsvValue('-x'), "'-x")
  assert.equal(escapeCsvValue(-5), '-5')
})

test('toCsv writes BOM, header row, CRLF line endings and computed columns', () => {
  const csv = toCsv(
    [{ sku: 'A', qty: 2, cost: 1.5 }],
    [
      { header: 'SKU', key: 'sku' },
      { header: '在庫', key: 'qty' },
      { header: 'Value', value: (row) => row.qty * row.cost }
    ]
  )
  assert.equal(csv, '\uFEFFSKU,在庫,Value\r\nA,2,3\r\n')
})

test('toCsv with no rows still writes the header', () => {
  assert.equal(toCsv([], [{ header: 'SKU', key: 'sku' }]), '\uFEFFSKU\r\n')
})

test('csvFilename slugifies active filters and skips "all"', () => {
  const date = new Date('2026-12-15T12:00:00Z')
  assert.equal(csvFilename('inventory', ['all', 'all'], date), 'inventory-2026-12-15.csv')
  assert.equal(
    csvFilename('inventory', ['San Francisco', 'Circuit Boards'], date),
    'inventory-san-francisco-circuit-boards-2026-12-15.csv'
  )
})
