// CSV export helpers. Values are written raw (numbers unformatted, ISO dates) so the
// file works in any spreadsheet regardless of the UI locale.

// Excel only detects UTF-8 (needed for Japanese headers) when the file starts with a BOM
const BOM = '\uFEFF'

// A string cell starting with one of these is executed as a formula by Excel/Sheets,
// so user-controlled text like "=HYPERLINK(...)" could run on open (CSV injection)
const FORMULA_PREFIX = /^[=+\-@\t\r]/

export function escapeCsvValue(value) {
  if (value === null || value === undefined) return ''
  if (typeof value === 'number') return Number.isFinite(value) ? String(value) : ''
  let text = String(value)
  if (FORMULA_PREFIX.test(text)) text = `'${text}`
  // RFC 4180: quote fields containing a delimiter, quote, or line break; double inner quotes
  if (/[",\r\n]/.test(text)) text = `"${text.replace(/"/g, '""')}"`
  return text
}

// columns: [{ header, key } | { header, value: (row) => any }]
export function toCsv(rows, columns) {
  const lines = [columns.map((col) => escapeCsvValue(col.header))]
  for (const row of rows) {
    lines.push(
      columns.map((col) => escapeCsvValue(col.value ? col.value(row) : row[col.key]))
    )
  }
  return BOM + lines.map((cells) => cells.join(',')).join('\r\n') + '\r\n'
}

// e.g. csvFilename('inventory', ['Tokyo', 'Circuit Boards']) -> inventory-tokyo-circuit-boards-2026-12-15.csv
export function csvFilename(base, parts = [], date = new Date()) {
  const slug = parts
    .filter((part) => part && part !== 'all')
    .map((part) =>
      String(part)
        .toLowerCase()
        .replace(/[^a-z0-9]+/g, '-')
        .replace(/^-|-$/g, '')
    )
    .filter(Boolean)
  const day = date.toISOString().slice(0, 10)
  return [base, ...slug, day].join('-') + '.csv'
}

export function downloadCsv(filename, rows, columns) {
  const blob = new Blob([toCsv(rows, columns)], { type: 'text/csv;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = filename
  document.body.appendChild(link)
  link.click()
  link.remove()
  URL.revokeObjectURL(url)
}
