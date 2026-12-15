import { ref, computed, watch } from 'vue'

// Shared theme state (singleton pattern, same shape as useFilters.js).
// `preference` is what the user asked for; `resolvedTheme` is what is
// actually applied (it follows the OS setting when preference is 'system').
const STORAGE_KEY = 'app-theme'
const VALID_PREFERENCES = ['light', 'dark', 'system']

// Reading localStorage can throw in some embedded/private-browsing contexts,
// so fall back to 'system' rather than letting the module crash on import.
function readStoredPreference() {
  try {
    const stored = localStorage.getItem(STORAGE_KEY)
    return VALID_PREFERENCES.includes(stored) ? stored : 'system'
  } catch {
    return 'system'
  }
}

const preference = ref(readStoredPreference())

// Track the OS color scheme live so 'system' preference updates without a
// reload when the user flips their OS setting while the app is open.
const mediaQuery = typeof window !== 'undefined' && window.matchMedia
  ? window.matchMedia('(prefers-color-scheme: dark)')
  : null

const systemPrefersDark = ref(mediaQuery ? mediaQuery.matches : false)

if (mediaQuery) {
  const handleSystemChange = (event) => {
    systemPrefersDark.value = event.matches
  }
  // addEventListener is the modern API; addListener is the Safari <14 fallback.
  // This module is a singleton, so the listener is only ever attached once.
  if (mediaQuery.addEventListener) {
    mediaQuery.addEventListener('change', handleSystemChange)
  } else if (mediaQuery.addListener) {
    mediaQuery.addListener(handleSystemChange)
  }
}

// The theme actually rendered: 'system' resolves to the live OS preference.
const resolvedTheme = computed(() => {
  if (preference.value === 'system') {
    return systemPrefersDark.value ? 'dark' : 'light'
  }
  return preference.value
})

// Keep the DOM in sync so CSS selectors like :root[data-theme="dark"] apply.
// `immediate: true` so this runs once on module load, matching the inline
// no-flash script in index.html (which sets the same attribute before the
// app mounts) so there is no visible flicker on hydration.
watch(
  resolvedTheme,
  (theme) => {
    if (typeof document !== 'undefined') {
      document.documentElement.dataset.theme = theme
    }
  },
  { immediate: true }
)

export function useTheme() {
  const setPreference = (next) => {
    if (!VALID_PREFERENCES.includes(next)) return
    preference.value = next
    try {
      localStorage.setItem(STORAGE_KEY, next)
    } catch {
      // Ignore write failures (e.g. private browsing storage quota); the
      // preference still applies for the rest of this session via the ref.
    }
  }

  return {
    // State
    preference,
    resolvedTheme,

    // Methods
    setPreference
  }
}
