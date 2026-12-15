<template>
  <div class="app-shell" :class="{ 'sidebar-collapsed': isCollapsed }">
    <div
      v-if="isSidebarOpen"
      class="sidebar-backdrop"
      @click="closeSidebar"
    ></div>

    <aside class="sidebar" :class="{ 'is-open': isSidebarOpen }">
      <div class="sidebar-brand">
        <div class="brand-mark" aria-hidden="true">{{ brandMonogram }}</div>
        <div class="brand-text">
          <h1 class="brand-name">{{ t('nav.companyName') }}</h1>
          <span class="brand-subtitle">{{ t('nav.subtitle') }}</span>
        </div>
      </div>

      <nav class="sidebar-nav" aria-label="Main">
        <router-link
          to="/"
          class="nav-link"
          :class="{ active: $route.path === '/' }"
          :aria-current="$route.path === '/' ? 'page' : null"
          @mouseenter="showTooltip($event, t('nav.overview'))"
          @mouseleave="hideTooltip"
          @focus="showTooltip($event, t('nav.overview'))"
          @blur="hideTooltip"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <rect x="3" y="3" width="8" height="8" rx="1.5" />
            <rect x="13" y="3" width="8" height="8" rx="1.5" />
            <rect x="13" y="13" width="8" height="8" rx="1.5" />
            <rect x="3" y="13" width="8" height="8" rx="1.5" />
          </svg>
          <span class="nav-label">{{ t('nav.overview') }}</span>
        </router-link>

        <span class="nav-heading"><span class="nav-heading-text">{{ t('nav.sections.operations') }}</span></span>

        <router-link
          to="/inventory"
          class="nav-link"
          :class="{ active: $route.path === '/inventory' }"
          :aria-current="$route.path === '/inventory' ? 'page' : null"
          @mouseenter="showTooltip($event, t('nav.inventory'))"
          @mouseleave="hideTooltip"
          @focus="showTooltip($event, t('nav.inventory'))"
          @blur="hideTooltip"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <path d="M3.5 7.5 12 3.5l8.5 4L12 11.5l-8.5-4Z" />
            <path d="M3.5 7.5v9l8.5 4 8.5-4v-9" />
            <path d="M12 11.5V20.5" />
          </svg>
          <span class="nav-label">{{ t('nav.inventory') }}</span>
        </router-link>

        <router-link
          to="/orders"
          class="nav-link"
          :class="{ active: $route.path === '/orders' }"
          :aria-current="$route.path === '/orders' ? 'page' : null"
          @mouseenter="showTooltip($event, t('nav.orders'))"
          @mouseleave="hideTooltip"
          @focus="showTooltip($event, t('nav.orders'))"
          @blur="hideTooltip"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <rect x="5" y="3.5" width="14" height="17" rx="2" />
            <path d="M9 3.5h6v3H9z" />
            <path d="M8.5 11h7M8.5 15h7" />
          </svg>
          <span class="nav-label">{{ t('nav.orders') }}</span>
        </router-link>

        <router-link
          to="/restocking"
          class="nav-link"
          :class="{ active: $route.path === '/restocking' }"
          :aria-current="$route.path === '/restocking' ? 'page' : null"
          @mouseenter="showTooltip($event, t('nav.restocking'))"
          @mouseleave="hideTooltip"
          @focus="showTooltip($event, t('nav.restocking'))"
          @blur="hideTooltip"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <path d="M20 11A8 8 0 0 0 6.3 6.3L4 8.6" />
            <path d="M4 4v5h5" />
            <path d="M4 13a8 8 0 0 0 13.7 4.7L20 15.4" />
            <path d="M20 20v-5h-5" />
          </svg>
          <span class="nav-label">{{ t('nav.restocking') }}</span>
        </router-link>

        <router-link
          to="/backlog"
          class="nav-link"
          :class="{ active: $route.path === '/backlog' }"
          :aria-current="$route.path === '/backlog' ? 'page' : null"
          @mouseenter="showTooltip($event, t('nav.backlog'))"
          @mouseleave="hideTooltip"
          @focus="showTooltip($event, t('nav.backlog'))"
          @blur="hideTooltip"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <rect x="4" y="4" width="16" height="4.5" rx="1" />
            <rect x="4" y="10.75" width="16" height="4.5" rx="1" />
            <rect x="4" y="17.5" width="10" height="2.5" rx="1" />
          </svg>
          <span class="nav-label">{{ t('nav.backlog') }}</span>
        </router-link>

        <span class="nav-heading"><span class="nav-heading-text">{{ t('nav.sections.planning') }}</span></span>

        <router-link
          to="/demand"
          class="nav-link"
          :class="{ active: $route.path === '/demand' }"
          :aria-current="$route.path === '/demand' ? 'page' : null"
          @mouseenter="showTooltip($event, t('nav.demandForecast'))"
          @mouseleave="hideTooltip"
          @focus="showTooltip($event, t('nav.demandForecast'))"
          @blur="hideTooltip"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <path d="M3.5 16.5 9 11l4 4 7.5-8.5" />
            <path d="M15 6.5h5.5V12" />
          </svg>
          <span class="nav-label">{{ t('nav.demandForecast') }}</span>
        </router-link>

        <span class="nav-heading"><span class="nav-heading-text">{{ t('nav.sections.finance') }}</span></span>

        <router-link
          to="/spending"
          class="nav-link"
          :class="{ active: $route.path === '/spending' }"
          :aria-current="$route.path === '/spending' ? 'page' : null"
          @mouseenter="showTooltip($event, t('nav.finance'))"
          @mouseleave="hideTooltip"
          @focus="showTooltip($event, t('nav.finance'))"
          @blur="hideTooltip"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <path d="M4 20V11" />
            <path d="M10 20V6" />
            <path d="M16 20v-7" />
            <path d="M20 20V4" />
          </svg>
          <span class="nav-label">{{ t('nav.finance') }}</span>
        </router-link>

        <router-link
          to="/reports"
          class="nav-link"
          :class="{ active: $route.path === '/reports' }"
          :aria-current="$route.path === '/reports' ? 'page' : null"
          @mouseenter="showTooltip($event, t('nav.reports'))"
          @mouseleave="hideTooltip"
          @focus="showTooltip($event, t('nav.reports'))"
          @blur="hideTooltip"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <path d="M7 3.5h6.5L19 9v11.5H7Z" />
            <path d="M13.5 3.5V9H19" />
            <path d="M9.5 13h5M9.5 16.5h5" />
          </svg>
          <span class="nav-label">{{ t('nav.reports') }}</span>
        </router-link>

        <button
          type="button"
          class="sidebar-collapse-toggle"
          :aria-label="isCollapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar')"
          :aria-expanded="!isCollapsed"
          @click="toggleCollapsed"
          @mouseenter="showTooltip($event, isCollapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar'))"
          @mouseleave="hideTooltip"
          @focus="showTooltip($event, isCollapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar'))"
          @blur="hideTooltip"
        >
          <svg class="nav-icon collapse-icon" :class="{ 'is-collapsed': isCollapsed }" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <path d="M15 5 9 12l6 7" />
          </svg>
          <span class="nav-label">{{ isCollapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar') }}</span>
        </button>
      </nav>

      <div class="sidebar-footer">
        <!--
          Theme toggle: a segmented control of real radio inputs (native
          arrow-key navigation + implicit aria-checked), visually styled as
          three compact buttons. See useTheme.js for the preference/
          resolvedTheme contract.
        -->
        <div class="theme-toggle" role="radiogroup" :aria-label="t('theme.label')">
          <label class="theme-option" :class="{ active: preference === 'light' }">
            <input
              type="radio"
              name="theme-preference"
              value="light"
              class="theme-radio"
              :checked="preference === 'light'"
              @change="setPreference('light')"
            />
            <svg class="theme-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round">
              <circle cx="10" cy="10" r="3.5" />
              <path d="M10 2.5v2M10 15.5v2M3.5 10h2M14.5 10h2M5.3 5.3l1.4 1.4M13.3 13.3l1.4 1.4M14.7 5.3l-1.4 1.4M6.7 13.3l-1.4 1.4" />
            </svg>
            <span class="theme-text">{{ t('theme.light') }}</span>
          </label>

          <label class="theme-option" :class="{ active: preference === 'dark' }">
            <input
              type="radio"
              name="theme-preference"
              value="dark"
              class="theme-radio"
              :checked="preference === 'dark'"
              @change="setPreference('dark')"
            />
            <svg class="theme-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
              <path d="M16 11.5A6.5 6.5 0 1 1 8.5 4a5 5 0 0 0 7.5 7.5Z" />
            </svg>
            <span class="theme-text">{{ t('theme.dark') }}</span>
          </label>

          <label class="theme-option" :class="{ active: preference === 'system' }">
            <input
              type="radio"
              name="theme-preference"
              value="system"
              class="theme-radio"
              :checked="preference === 'system'"
              @change="setPreference('system')"
            />
            <svg class="theme-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
              <rect x="2.5" y="4" width="15" height="10" rx="1.5" />
              <path d="M7 17h6M10 14v3" />
            </svg>
            <span class="theme-text">{{ t('theme.system') }}</span>
          </label>
        </div>

        <LanguageSwitcher />
        <ProfileMenu
          @show-profile-details="showProfileDetails = true"
          @show-tasks="showTasks = true"
        />
      </div>
    </aside>

    <div class="main-column">
      <header class="top-header">
        <button
          ref="menuButtonRef"
          type="button"
          class="menu-button"
          :aria-label="isSidebarOpen ? t('nav.closeMenu') : t('nav.openMenu')"
          @click="toggleSidebar"
        >
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
            <path d="M4 6h16M4 12h16M4 18h16" />
          </svg>
        </button>
        <div class="top-header-filters">
          <FilterBar />
        </div>
      </header>

      <main class="content-area">
        <div class="content-inner">
          <router-view />
        </div>
      </main>
    </div>

    <ProfileDetailsModal
      :is-open="showProfileDetails"
      @close="showProfileDetails = false"
    />

    <TasksModal
      :is-open="showTasks"
      :tasks="tasks"
      @close="showTasks = false"
      @add-task="addTask"
      @delete-task="deleteTask"
      @toggle-task="toggleTask"
    />

    <div
      v-if="tooltip.visible"
      class="nav-tooltip"
      role="tooltip"
      :style="{ top: tooltip.top + 'px', left: tooltip.left + 'px' }"
    >
      {{ tooltip.text }}
    </div>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, computed, watch } from 'vue'
import { useRoute } from 'vue-router'
import { api } from './api'
import { useAuth } from './composables/useAuth'
import { useI18n } from './composables/useI18n'
import { useTheme } from './composables/useTheme'
import { useSidebar } from './composables/useSidebar'
import FilterBar from './components/FilterBar.vue'
import ProfileMenu from './components/ProfileMenu.vue'
import ProfileDetailsModal from './components/ProfileDetailsModal.vue'
import TasksModal from './components/TasksModal.vue'
import LanguageSwitcher from './components/LanguageSwitcher.vue'

export default {
  name: 'App',
  components: {
    FilterBar,
    ProfileMenu,
    ProfileDetailsModal,
    TasksModal,
    LanguageSwitcher
  },
  setup() {
    const { currentUser } = useAuth()
    const { t } = useI18n()
    const { preference, setPreference } = useTheme()
    const { isCollapsed, toggleCollapsed } = useSidebar()
    const route = useRoute()

    const showProfileDetails = ref(false)
    const showTasks = ref(false)
    const apiTasks = ref([])

    // Off-canvas sidebar (mobile/tablet drawer)
    const isSidebarOpen = ref(false)
    const menuButtonRef = ref(null)

    const toggleSidebar = () => {
      isSidebarOpen.value = !isSidebarOpen.value
    }

    const closeSidebar = () => {
      if (!isSidebarOpen.value) return
      isSidebarOpen.value = false
      menuButtonRef.value?.focus()
    }

    // Tracks whether the viewport currently matches the desktop breakpoint
    // (>=1024px) at which the sidebar can collapse to an icon rail. The
    // mobile drawer always renders expanded regardless of `isCollapsed`, so
    // this gates both the nav-link tooltips below and is combined with
    // `isCollapsed` anywhere JS needs to know "is the rail actually narrow
    // right now" (CSS handles the equivalent gating via a min-width query).
    const desktopQuery = typeof window !== 'undefined' && window.matchMedia
      ? window.matchMedia('(min-width: 1024px)')
      : null
    const isDesktopViewport = ref(desktopQuery ? desktopQuery.matches : true)
    const updateIsDesktopViewport = (event) => {
      isDesktopViewport.value = event.matches
    }

    const isRailCollapsed = computed(() => isCollapsed.value && isDesktopViewport.value)

    // Checks whether a keydown originated inside a text input so the "["
    // shortcut below doesn't fire while the user is typing (e.g. a "["
    // character in a search box or task title).
    const isTypingTarget = (target) => {
      if (!target) return false
      const tag = target.tagName
      return tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || target.isContentEditable
    }

    const handleKeydown = (event) => {
      if (event.key === 'Escape' && isSidebarOpen.value) {
        closeSidebar()
        return
      }

      if (event.key === '[' && !event.metaKey && !event.ctrlKey && !event.altKey && !isTypingTarget(event.target)) {
        event.preventDefault()
        toggleCollapsed()
      }
    }

    // Single shared tooltip for collapsed-rail nav links/buttons, positioned
    // via `position: fixed` + a measured bounding rect rather than CSS
    // `position: absolute` + `left: 100%`. The nav list (`.sidebar-nav`) has
    // `overflow-y: auto` for small viewports, and per the CSS overflow spec
    // that forces the computed value of `overflow-x` to `auto` as well (you
    // cannot have one axis `visible` and the other non-`visible`), so an
    // absolutely-positioned tooltip popping out to the right would get
    // clipped at the sidebar's edge. `position: fixed` escapes that
    // ancestor's clipping (none of the ancestors use transform/filter, so
    // the containing block is the viewport), which keeps the tooltip fully
    // visible in the main content area.
    const tooltip = ref({ visible: false, text: '', top: 0, left: 0 })

    const showTooltip = (event, text) => {
      if (!isRailCollapsed.value) return
      const rect = event.currentTarget.getBoundingClientRect()
      tooltip.value = {
        visible: true,
        text,
        top: rect.top + rect.height / 2,
        left: rect.right + 8
      }
    }

    const hideTooltip = () => {
      tooltip.value.visible = false
    }

    // Compact 1-2 letter mark shown in the brand slot when the rail is
    // collapsed, derived from the (possibly translated) company name so it
    // stays correct if the name ever changes per locale.
    const brandMonogram = computed(() => {
      const initials = t('nav.companyName')
        .split(/\s+/)
        .filter(Boolean)
        .map((word) => word[0])
        .join('')
        .slice(0, 2)
        .toUpperCase()
      return initials || 'CC'
    })

    watch(
      () => route.path,
      () => {
        isSidebarOpen.value = false
      }
    )

    // Merge mock tasks from currentUser with API tasks
    const tasks = computed(() => {
      return [...currentUser.value.tasks, ...apiTasks.value]
    })

    const loadTasks = async () => {
      try {
        apiTasks.value = await api.getTasks()
      } catch (err) {
        console.error('Failed to load tasks:', err)
      }
    }

    const addTask = async (taskData) => {
      try {
        const newTask = await api.createTask(taskData)
        // Add new task to the beginning of the array
        apiTasks.value.unshift(newTask)
      } catch (err) {
        console.error('Failed to add task:', err)
      }
    }

    const deleteTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const isMockTask = currentUser.value.tasks.some(t => t.id === taskId)

        if (isMockTask) {
          // Remove from mock tasks
          const index = currentUser.value.tasks.findIndex(t => t.id === taskId)
          if (index !== -1) {
            currentUser.value.tasks.splice(index, 1)
          }
        } else {
          // Remove from API tasks
          await api.deleteTask(taskId)
          apiTasks.value = apiTasks.value.filter(t => t.id !== taskId)
        }
      } catch (err) {
        console.error('Failed to delete task:', err)
      }
    }

    const toggleTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const mockTask = currentUser.value.tasks.find(t => t.id === taskId)

        if (mockTask) {
          // Toggle mock task status
          mockTask.status = mockTask.status === 'pending' ? 'completed' : 'pending'
        } else {
          // Toggle API task
          const updatedTask = await api.toggleTask(taskId)
          const index = apiTasks.value.findIndex(t => t.id === taskId)
          if (index !== -1) {
            apiTasks.value[index] = updatedTask
          }
        }
      } catch (err) {
        console.error('Failed to toggle task:', err)
      }
    }

    onMounted(() => {
      loadTasks()
      window.addEventListener('keydown', handleKeydown)
      if (desktopQuery) {
        // addEventListener is the modern API; addListener is the Safari <14
        // fallback (same pattern as the system-theme listener in useTheme.js).
        if (desktopQuery.addEventListener) {
          desktopQuery.addEventListener('change', updateIsDesktopViewport)
        } else if (desktopQuery.addListener) {
          desktopQuery.addListener(updateIsDesktopViewport)
        }
      }
    })

    onUnmounted(() => {
      window.removeEventListener('keydown', handleKeydown)
      if (desktopQuery) {
        if (desktopQuery.removeEventListener) {
          desktopQuery.removeEventListener('change', updateIsDesktopViewport)
        } else if (desktopQuery.removeListener) {
          desktopQuery.removeListener(updateIsDesktopViewport)
        }
      }
    })

    return {
      t,
      preference,
      setPreference,
      isCollapsed,
      toggleCollapsed,
      tooltip,
      showTooltip,
      hideTooltip,
      brandMonogram,
      showProfileDetails,
      showTasks,
      tasks,
      addTask,
      deleteTask,
      toggleTask,
      isSidebarOpen,
      menuButtonRef,
      toggleSidebar,
      closeSidebar
    }
  }
}
</script>

<style>
/* ==========================================================================
   Design tokens — THE CONTRACT for light/dark theming.

   Light values live on :root. Dark values live on :root[data-theme="dark"]
   and override the same variable names. `resolvedTheme` from useTheme.js
   writes `data-theme` onto <html>; the inline script in index.html does the
   same thing synchronously before Vue mounts, so there is no flash.

   RULES FOR EVERY COMPONENT (views included):
   1. Never hard-code a hex/rgb color in a .vue file. Always reference one of
      the tokens below via var(--token-name). If you need a color that isn't
      covered, add a token here (in App.vue) rather than inlining a value --
      this file is the single source of truth so both themes stay in sync.
   2. In regular CSS (background, color, border, box-shadow, fill, stroke of
      an inline <svg> with fill="none" stroke="currentColor"), var() works
      everywhere: `background: var(--color-surface);`.
   3. SVG *presentation attributes* (fill="...", stroke="...") do NOT support
      CSS custom properties -- `fill="var(--chart-1)"` silently fails. Use
      inline `style` instead: `<rect style="fill: var(--chart-1)" />`, or
      apply the color via a CSS class in the component's <style> block
      (`.bar-1 { fill: var(--chart-1); }`) and put `class="bar-1"` on the
      element. The one exception is `stroke="currentColor"` on icons that
      inherit `color` from a parent with `color: var(--color-muted)` etc --
      that pattern is fine and already used throughout nav/filter icons.
   4. Status colors come in two forms:
        --color-{success,info,warning,danger}       (accent only -- borders,
          icons, decorative emphasis; NOT guaranteed readable as text on a
          light/white surface)
        --color-{success,info,warning,danger}-{bg,fg,border}  (the trio for
          badges/banners -- -fg on top of -bg always meets 4.5:1 contrast,
          in both themes. Use this trio for anything that renders text, e.g.
          `.badge.success { background: var(--color-success-bg); color: var(--color-success-fg); }`.
   5. Charts: use --chart-1..--chart-6 for data series (cycle through them),
      --chart-grid for axis/gridlines, --chart-label for axis text, and
      --chart-track for the empty/background portion of bars or progress
      meters. Keep the SAME chart-N index for the same series across re-
      renders/filters so colors don't swap when data changes.
   6. The sidebar is intentionally dark in BOTH themes (it is a fixed "chrome"
      element, not a content surface) -- use the --sidebar-* tokens for it,
      never --color-surface/--color-ink/etc, and never the reverse.
   7. --color-primary/--color-on-primary are for the one high-emphasis
      "primary button" pattern: `background: var(--color-primary); color:
      var(--color-on-primary);`. Primary inverts in dark mode (becomes a
      light slate button with dark text) by design -- don't hard-code which
      way round it goes.
   ========================================================================== */
:root {
  /* Spacing: 4px base. Use only these values for margin, padding, and gap */
  --space-1: 4px;  --space-2: 8px;  --space-3: 12px; --space-4: 16px;
  --space-5: 20px; --space-6: 24px; --space-8: 32px; --space-10: 40px;

  /* ---- Surfaces ---- */
  --color-canvas: #f8fafc;         /* page background behind cards */
  --color-surface: #ffffff;        /* cards */
  --color-surface-muted: #f1f5f9;  /* table header + hover rows, subtle fills */
  --color-surface-raised: #ffffff; /* dropdowns, modals, popovers */

  /* ---- Borders ---- */
  --color-border: #e2e8f0;         /* card and table borders */
  --color-border-strong: #cbd5e1;  /* input/select borders */

  /* ---- Text ---- */
  --color-ink: #0f172a;    /* headings, strong text */
  --color-text: #334155;   /* body text */
  --color-muted: #64748b;  /* secondary text, labels */
  --color-subtle: #94a3b8; /* placeholders, disabled text */

  /* ---- Status accents (decorative: borders, icons -- not guaranteed
     readable as text on a light surface; for text on a tinted background
     use the -bg/-fg/-border trio below instead) ---- */
  --color-success: #16a34a; --color-info: #2563eb;
  --color-warning: #ca8a04; --color-danger: #dc2626;

  /* ---- Status trios (bg/fg/border). fg on bg is >= 4.5:1 contrast. ---- */
  --color-success-bg: #dcfce7; --color-success-fg: #15803d; --color-success-border: #86efac;
  --color-info-bg:    #dbeafe; --color-info-fg:    #1d4ed8; --color-info-border:    #93c5fd;
  --color-warning-bg: #fef3c7; --color-warning-fg: #92400e; --color-warning-border: #fcd34d;
  --color-danger-bg:  #fee2e2; --color-danger-fg:  #b91c1c; --color-danger-border:  #fca5a5;

  /* ---- Accent / primary action / focus ---- */
  --color-primary: var(--color-ink);
  --color-on-primary: #ffffff;
  --focus-ring: rgba(37, 99, 235, 0.35);

  /* ---- Charts (custom SVG charts across views) ---- */
  --chart-1: #3b82f6; /* blue */
  --chart-2: #10b981; /* green */
  --chart-3: #f59e0b; /* amber */
  --chart-4: #ef4444; /* red */
  --chart-5: #8b5cf6; /* purple */
  --chart-6: #64748b; /* slate */
  --chart-grid: #e2e8f0;
  --chart-label: #64748b;
  --chart-track: #f1f5f9; /* empty bar / progress meter background */

  /* ---- Overlay + elevation ---- */
  --color-overlay: rgba(15, 23, 42, 0.4); /* modal/drawer backdrop */
  --shadow-card: 0 1px 2px rgba(15, 23, 42, 0.04), 0 1px 3px rgba(15, 23, 42, 0.06);
  --shadow-raised: 0 4px 12px rgba(15, 23, 42, 0.08);

  /* ---- Sidebar (always dark -- see rule 6 above) ---- */
  --sidebar-bg: #0f172a;
  --sidebar-text: #cbd5e1;
  --sidebar-text-active: #ffffff;
  --sidebar-hover: rgba(255, 255, 255, 0.06);
  --sidebar-active: rgba(255, 255, 255, 0.1);
  --sidebar-border: rgba(255, 255, 255, 0.08);

  /* ---- Dropdown chevron (select styling, see "Dropdown" rules below) ---- */
  --select-chevron: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 12 12' fill='none'%3E%3Cpath d='M3 4.5 6 7.5 9 4.5' stroke='%2364748b' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");

  color-scheme: light;

  --radius-sm: 6px; --radius-md: 10px; --radius-lg: 14px;

  --sidebar-width: 248px;
  --header-height: 64px;
  --content-max-width: 1440px;
}

:root[data-theme="dark"] {
  /* ---- Surfaces ---- */
  --color-canvas: #0f172a;
  --color-surface: #1e293b;
  --color-surface-muted: #273449;
  --color-surface-raised: #2a3b52;

  /* ---- Borders ---- */
  --color-border: #334155;
  --color-border-strong: #475569;

  /* ---- Text ---- */
  --color-ink: #f1f5f9;
  --color-text: #cbd5e1;
  --color-muted: #94a3b8;
  --color-subtle: #64748b;

  /* ---- Status accents: brightened so they stay legible on dark cards ---- */
  --color-success: #4ade80; --color-info: #60a5fa;
  --color-warning: #fbbf24; --color-danger: #f87171;

  /* ---- Status trios: dark tinted bg, bright fg, fg/bg still >= 4.5:1 ---- */
  --color-success-bg: #052e16; --color-success-fg: #4ade80; --color-success-border: #166534;
  --color-info-bg:    #172554; --color-info-fg:    #60a5fa; --color-info-border:    #1d4ed8;
  --color-warning-bg: #451a03; --color-warning-fg: #fbbf24; --color-warning-border: #92400e;
  --color-danger-bg:  #450a0a; --color-danger-fg:  #f87171; --color-danger-border:  #991b1b;

  /* ---- Accent / primary action / focus ----
     Primary inverts in dark mode: a light slate button with dark text,
     instead of the near-black button used in light mode. */
  --color-primary: #e2e8f0;
  --color-on-primary: #0f172a;
  --focus-ring: rgba(96, 165, 250, 0.45);

  /* ---- Charts: same hues as light mode, they read fine on dark too ---- */
  --chart-grid: #334155;
  --chart-label: #94a3b8;
  --chart-track: #1e293b;

  /* ---- Overlay + elevation: stronger shadows, borders do more work ---- */
  --color-overlay: rgba(0, 0, 0, 0.6);
  --shadow-card: 0 1px 2px rgba(0, 0, 0, 0.4), 0 1px 3px rgba(0, 0, 0, 0.5);
  --shadow-raised: 0 8px 24px rgba(0, 0, 0, 0.55);

  /* ---- Sidebar: a shade darker than canvas, with a visible right border
     since it's no longer the only dark element on the page ---- */
  --sidebar-bg: #0b1120;
  --sidebar-text: #cbd5e1;
  --sidebar-text-active: #f8fafc;
  --sidebar-hover: rgba(255, 255, 255, 0.06);
  --sidebar-active: rgba(255, 255, 255, 0.1);
  --sidebar-border: #1e293b;

  /* ---- Dropdown chevron: lighter stroke for dark surfaces ---- */
  --select-chevron: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 12 12' fill='none'%3E%3Cpath d='M3 4.5 6 7.5 9 4.5' stroke='%2394a3b8' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");

  color-scheme: dark;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html,
body {
  height: 100%;
}

body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
  background: var(--color-canvas);
  color: var(--color-text);
  font-size: 14px;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

#app {
  min-height: 100vh;
}

/* ==========================================================================
   Accessibility: focus ring
   ========================================================================== */
a:focus-visible,
button:focus-visible,
input:focus-visible,
select:focus-visible,
textarea:focus-visible,
[tabindex]:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px var(--focus-ring);
}

button {
  font-family: inherit;
  cursor: pointer;
}

input,
select,
textarea {
  font-family: inherit;
}

/* ==========================================================================
   Dropdown baseline: every <select> gets a themed custom chevron instead of
   the native OS arrow (which otherwise collides with the border/padding and
   doesn't follow the light/dark palette). Individual components (FilterBar,
   TasksModal) restate this with their own padding/sizing but reuse the same
   --select-chevron token so the chevron art itself stays in one place.
   ========================================================================== */
select {
  appearance: none;
  -webkit-appearance: none;
  -moz-appearance: none;
  background-color: var(--color-surface);
  background-image: var(--select-chevron);
  background-repeat: no-repeat;
  background-position: right 12px center;
  background-size: 12px;
  color: var(--color-ink);
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-sm);
  padding: 8px 36px 8px 12px;
}

select:hover {
  border-color: var(--color-muted);
}

/* ==========================================================================
   App shell: sidebar + main column
   ========================================================================== */
.app-shell {
  display: grid;
  grid-template-columns: var(--sidebar-width) 1fr;
  min-height: 100vh;
  /* Animates the rail width change (see --sidebar-width overrides in the
     collapsed media query below). Disabled under reduced-motion further
     down, and irrelevant on mobile since the collapsed override only
     applies at >=1024px. */
  transition: grid-template-columns 200ms ease;
}

.sidebar-backdrop {
  display: none;
}

.sidebar {
  position: sticky;
  top: 0;
  height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: var(--sidebar-bg);
  border-right: 1px solid var(--sidebar-border);
  z-index: 50;
}

.sidebar-brand {
  padding: var(--space-6);
  display: flex;
  align-items: center;
  gap: var(--space-3);
}

/* Compact monogram shown instead of the full name when the rail is
   collapsed (see .brand-mark sizing in the collapsed media query -- it
   stays in the DOM at full size here so it doesn't need to resize). */
.brand-mark {
  flex-shrink: 0;
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: var(--radius-sm);
  background: var(--sidebar-active);
  color: var(--sidebar-text-active);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.02em;
}

.brand-text {
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.brand-name {
  font-size: 16px;
  font-weight: 600;
  color: var(--sidebar-text-active);
  letter-spacing: -0.01em;
  white-space: nowrap;
}

.brand-subtitle {
  font-size: 12px;
  font-weight: 400;
  color: var(--sidebar-text);
  white-space: nowrap;
}

.sidebar-nav {
  flex: 1;
  min-height: 0;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  padding: var(--space-2) var(--space-3);
}

.nav-link {
  position: relative;
  display: flex;
  align-items: center;
  gap: var(--space-3);
  height: 40px;
  padding: 0 var(--space-3);
  border-radius: var(--radius-sm);
  color: var(--sidebar-text);
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.nav-link:hover {
  background: var(--sidebar-hover);
  color: var(--sidebar-text-active);
}

.nav-link.active {
  background: var(--sidebar-active);
  color: var(--sidebar-text-active);
}

.nav-link.active::before {
  content: '';
  position: absolute;
  left: 0;
  top: 4px;
  bottom: 4px;
  width: 3px;
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  background: var(--sidebar-text-active);
}

.nav-icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

/* Icon flips to point the opposite direction once collapsed (see
   .is-collapsed in the markup, toggled by `isCollapsed`). */
.collapse-icon {
  transition: transform 0.15s ease;
}

.collapse-icon.is-collapsed {
  transform: rotate(180deg);
}

.nav-label {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/* Section group labels between nav links (Operations/Planning/Finance).
   Collapse to a thin separator line -- see collapsed-rail overrides below. */
.nav-heading {
  display: block;
  padding: var(--space-3) var(--space-3) var(--space-1);
}

.nav-heading-text {
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--sidebar-text);
  opacity: 0.65;
}

/* The collapse/expand toggle sits at the bottom of the nav list, styled
   like a nav-link so it reads as part of the same control group. */
.sidebar-collapse-toggle {
  margin-top: auto;
  position: relative;
  display: flex;
  align-items: center;
  gap: var(--space-3);
  height: 40px;
  padding: 0 var(--space-3);
  border: none;
  border-radius: var(--radius-sm);
  background: none;
  color: var(--sidebar-text);
  font-size: 14px;
  font-weight: 500;
  font-family: inherit;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.sidebar-collapse-toggle:hover {
  background: var(--sidebar-hover);
  color: var(--sidebar-text-active);
}

/* Fixed-position tooltip for collapsed-rail nav links/buttons -- see the
   `showTooltip`/`hideTooltip` comment in App.vue's script for why this
   can't be `position: absolute` inside `.sidebar-nav`. */
.nav-tooltip {
  position: fixed;
  transform: translateY(-50%);
  background: var(--color-surface-raised);
  color: var(--color-ink);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-raised);
  padding: var(--space-2) var(--space-3);
  border-radius: var(--radius-sm);
  font-size: 13px;
  font-weight: 500;
  white-space: nowrap;
  pointer-events: none;
  z-index: 300;
}

.sidebar-footer {
  padding: var(--space-4) var(--space-3) var(--space-6);
  border-top: 1px solid var(--sidebar-border);
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

/* LanguageSwitcher / ProfileMenu sit full-width in the sidebar footer */
.sidebar-footer .language-switcher,
.sidebar-footer .profile-menu {
  width: 100%;
}

/*
 * NOTE for sweep agents: do NOT re-add `justify-content: space-between`
 * here. With 3 flex children (icon, label, chevron) space-between spreads
 * them evenly and visually centers the label between icon and chevron --
 * that was the reported "dropdown icon/label alignment" bug. The fix lives
 * in LanguageSwitcher.vue/ProfileMenu.vue: their trigger buttons keep the
 * default flex-start alignment (icon+label hug the left) and the chevron
 * gets `margin-left: auto` to push itself to the right edge instead.
 */
.sidebar-footer .language-button,
.sidebar-footer .profile-button {
  width: 100%;
}

/* ---- Theme toggle (segmented Light/Dark/System control) ---- */
.theme-toggle {
  display: flex;
  gap: 2px;
  padding: 2px;
  background: var(--sidebar-hover);
  border: 1px solid var(--sidebar-border);
  border-radius: var(--radius-sm);
}

.theme-option {
  position: relative;
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
  padding: var(--space-2) var(--space-1);
  border-radius: calc(var(--radius-sm) - 2px);
  color: var(--sidebar-text);
  cursor: pointer;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.theme-option:hover {
  background: var(--sidebar-hover);
  color: var(--sidebar-text-active);
}

.theme-option.active {
  background: var(--sidebar-active);
  color: var(--sidebar-text-active);
}

/* :focus-within (rather than styling the input directly) lets the whole
   pill show the focus ring when its visually-hidden radio is focused via
   keyboard, matching how the other sidebar controls look when focused. */
.theme-option:focus-within {
  box-shadow: 0 0 0 2px var(--focus-ring);
}

/* Visually hidden but still in the accessibility tree and still clickable
   via its <label>; native radios in the same name group already get
   arrow-key navigation for free, which is why this uses real inputs
   instead of a hand-rolled div-based radiogroup. */
.theme-radio {
  position: absolute;
  width: 1px;
  height: 1px;
  margin: 0;
  opacity: 0;
  pointer-events: none;
}

.theme-icon {
  width: 16px;
  height: 16px;
  flex-shrink: 0;
}

.theme-text {
  font-size: 10px;
  font-weight: 500;
  letter-spacing: 0.01em;
}

.main-column {
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.top-header {
  position: sticky;
  top: 0;
  z-index: 40;
  min-height: var(--header-height);
  display: flex;
  align-items: center;
  gap: var(--space-4);
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-border);
  padding: var(--space-2) var(--space-6);
}

.menu-button {
  display: none;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  flex-shrink: 0;
  border-radius: var(--radius-sm);
  border: 1px solid var(--color-border);
  background: var(--color-surface);
  color: var(--color-text);
}

.menu-button:hover {
  background: var(--color-surface-muted);
}

.menu-button svg {
  width: 20px;
  height: 20px;
}

.top-header-filters {
  flex: 1;
  min-width: 0;
}

.content-area {
  flex: 1;
  background: var(--color-canvas);
  padding: var(--space-8);
}

.content-inner {
  max-width: var(--content-max-width);
  margin: 0 auto;
}

@media (prefers-reduced-motion: reduce) {
  .sidebar {
    transition: none;
  }

  .app-shell {
    transition: none;
  }

  .collapse-icon {
    transition: none;
  }
}

/* ==========================================================================
   Collapsible desktop sidebar (icon rail). Everything here is scoped to
   >=1024px so the mobile/tablet off-canvas drawer below always renders the
   full expanded layout regardless of the persisted `isCollapsed` state.
   ========================================================================== */
@media (min-width: 1024px) {
  .app-shell.sidebar-collapsed {
    --sidebar-width: 72px;
  }

  /* Visually-hidden (not display:none) so every collapsed control keeps its
     accessible name -- screen readers still announce the label text even
     though sighted users only see the icon + tooltip. */
  .app-shell.sidebar-collapsed .nav-label,
  .app-shell.sidebar-collapsed .brand-text,
  .app-shell.sidebar-collapsed .nav-heading-text,
  .app-shell.sidebar-collapsed .theme-text,
  .app-shell.sidebar-collapsed .language-label,
  .app-shell.sidebar-collapsed .profile-name {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border: 0;
  }

  .app-shell.sidebar-collapsed .sidebar-brand {
    padding: var(--space-4) var(--space-3);
    justify-content: center;
  }

  .app-shell.sidebar-collapsed .nav-link,
  .app-shell.sidebar-collapsed .sidebar-collapse-toggle {
    justify-content: center;
    gap: 0;
    padding: 0;
  }

  /* Section headings collapse to a thin centered separator line instead of
     uppercase text. */
  .app-shell.sidebar-collapsed .nav-heading {
    display: flex;
    justify-content: center;
    padding: var(--space-3) 0 var(--space-2);
  }

  .app-shell.sidebar-collapsed .nav-heading::before {
    content: '';
    width: 28px;
    height: 1px;
    background: var(--sidebar-border);
  }

  /* Theme toggle: stack the three options vertically so each one reads as
     a single centered icon button instead of a cramped 3-up row. */
  .app-shell.sidebar-collapsed .theme-toggle {
    flex-direction: column;
  }

  .app-shell.sidebar-collapsed .theme-option {
    flex-direction: row;
    justify-content: center;
    padding: var(--space-2);
  }

  /* Language switcher / profile menu: icon-only trigger buttons. The
     chevron is purely decorative (its rotation conveys open/closed state
     visually only) so it's fully removed rather than visually hidden. */
  .app-shell.sidebar-collapsed .language-button,
  .app-shell.sidebar-collapsed .profile-button {
    justify-content: center;
    gap: 0;
    padding: var(--space-2);
  }

  .app-shell.sidebar-collapsed .language-button .chevron,
  .app-shell.sidebar-collapsed .profile-button .chevron {
    display: none;
  }

  /* Their dropdowns normally open upward anchored to the left edge of a
     248px-wide trigger. On the 72px rail that would overlap the icon
     itself, so pop them out to the right instead, vertically centered on
     the trigger. Neither .sidebar-footer nor .sidebar constrains overflow,
     so this isn't clipped. */
  .app-shell.sidebar-collapsed .dropdown-menu {
    bottom: auto;
    top: 50%;
    left: 100%;
    margin-left: var(--space-2);
    transform: translateY(-50%);
  }
}

@media (max-width: 1023px) {
  .app-shell {
    grid-template-columns: 1fr;
  }

  .sidebar {
    position: fixed;
    top: 0;
    left: 0;
    width: var(--sidebar-width);
    height: 100vh;
    transform: translateX(-100%);
    transition: transform 0.2s ease;
    z-index: 200;
  }

  .sidebar.is-open {
    transform: translateX(0);
  }

  .sidebar-backdrop {
    display: block;
    position: fixed;
    inset: 0;
    background: var(--color-overlay);
    z-index: 150;
  }

  .menu-button {
    display: inline-flex;
  }

  .top-header {
    padding: var(--space-2) var(--space-4);
  }

  .content-area {
    padding: var(--space-4);
  }
}

/* ==========================================================================
   Shared view primitives
   ========================================================================== */
.page-header {
  margin-bottom: var(--space-6);
}

.page-header h2 {
  font-size: 24px;
  font-weight: 600;
  color: var(--color-ink);
  margin-bottom: var(--space-1);
  letter-spacing: -0.01em;
}

.page-header p {
  color: var(--color-muted);
  font-size: 14px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: var(--space-4);
  margin-bottom: var(--space-6);
}

.stat-card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-top-width: 3px;
  border-top-color: var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-card);
  padding: var(--space-5);
  transition: box-shadow 0.15s ease, border-color 0.15s ease;
}

.stat-card:hover {
  box-shadow: var(--shadow-raised);
}

.stat-label {
  color: var(--color-muted);
  font-size: 13px;
  font-weight: 500;
  margin-bottom: var(--space-2);
}

.stat-value {
  font-size: 24px;
  font-weight: 600;
  color: var(--color-ink);
  letter-spacing: -0.01em;
  font-variant-numeric: tabular-nums;
}

.stat-card.warning { border-top-color: var(--color-warning); }
.stat-card.success { border-top-color: var(--color-success); }
.stat-card.danger  { border-top-color: var(--color-danger); }
.stat-card.info    { border-top-color: var(--color-info); }

.card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-card);
  padding: var(--space-6);
  margin-bottom: var(--space-6);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-4);
  padding-bottom: var(--space-4);
  border-bottom: 1px solid var(--color-border);
}

.card-title {
  font-size: 16px;
  font-weight: 600;
  color: var(--color-ink);
}

.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-variant-numeric: tabular-nums;
}

thead {
  background: var(--color-surface-muted);
  border-top: 1px solid var(--color-border);
  border-bottom: 1px solid var(--color-border);
}

th {
  text-align: left;
  padding: var(--space-3);
  font-weight: 600;
  color: var(--color-muted);
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

td {
  padding: var(--space-3);
  border-top: 1px solid var(--color-border);
  color: var(--color-text);
  font-size: 14px;
}

tbody tr {
  transition: background-color 0.15s ease;
}

tbody tr:hover {
  background: var(--color-surface-muted);
}

.badge {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.01em;
}

/* Badges render text on a tinted background, so they use the -bg/-fg trio
   (guaranteed >= 4.5:1 contrast) rather than the bare accent token. */
.badge.success,
.badge.increasing {
  background: var(--color-success-bg);
  color: var(--color-success-fg);
}

.badge.warning,
.badge.medium {
  background: var(--color-warning-bg);
  color: var(--color-warning-fg);
}

.badge.danger,
.badge.high,
.badge.decreasing {
  background: var(--color-danger-bg);
  color: var(--color-danger-fg);
}

.badge.info,
.badge.low {
  background: var(--color-info-bg);
  color: var(--color-info-fg);
}

.badge.stable {
  background: var(--color-surface-muted);
  color: var(--color-muted);
}

.loading {
  text-align: center;
  padding: var(--space-10) var(--space-6);
  color: var(--color-muted);
  font-size: 14px;
}

.error {
  background: var(--color-danger-bg);
  border: 1px solid var(--color-danger-border);
  color: var(--color-danger-fg);
  padding: var(--space-4);
  border-radius: var(--radius-sm);
  margin: var(--space-4) 0;
  font-size: 14px;
}
</style>
