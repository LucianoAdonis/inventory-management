import { ref } from 'vue'

// Persisted desktop sidebar collapse state (icon rail vs full nav). This is
// unrelated to the mobile off-canvas drawer in App.vue (isSidebarOpen),
// which always renders the expanded layout regardless of this flag --
// the collapsed-rail styles only activate under the >=1024px media query.
const STORAGE_KEY = 'sidebar-collapsed'

// Reading localStorage can throw in private-browsing/embedded contexts, so
// default to expanded (false) rather than letting the module crash on import.
function readStoredCollapsed() {
  try {
    return localStorage.getItem(STORAGE_KEY) === 'true'
  } catch {
    return false
  }
}

// Shared singleton ref, same pattern as useFilters/useTheme, so every
// component importing useSidebar sees the same collapsed state.
const isCollapsed = ref(readStoredCollapsed())

export function useSidebar() {
  const setCollapsed = (next) => {
    isCollapsed.value = next
    try {
      localStorage.setItem(STORAGE_KEY, String(next))
    } catch {
      // Ignore write failures (e.g. private browsing storage quota); the
      // state still applies for the rest of this session via the ref.
    }
  }

  const toggleCollapsed = () => {
    setCollapsed(!isCollapsed.value)
  }

  return {
    isCollapsed,
    setCollapsed,
    toggleCollapsed
  }
}
