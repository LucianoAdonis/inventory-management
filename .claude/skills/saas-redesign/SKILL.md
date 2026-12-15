---
name: saas-redesign
description: Redesign a Vue 3 application's shell into a modern SaaS-style interface - a fixed vertical navigation sidebar on the left instead of a top nav bar, a consistent spacing scale, and polished card, table, and stat styles. Use when asked to move navigation to a sidebar, give the app a SaaS or dashboard look, modernize the layout, or unify spacing and card styling across views.
---

# SaaS Redesign for Vue 3 Apps

Turn a top-nav Vue 3 app into a sidebar-based SaaS layout without changing what any view does. The work is concentrated in the app shell (`App.vue` or the root layout) and the global stylesheet. Views inherit the new look through shared classes and tokens.

Pair this skill with the **impeccable** skill for design judgment (hierarchy, typography, contrast). This skill supplies the concrete layout spec. In this repository, all `.vue` edits must be delegated to the **vue-expert** subagent, per CLAUDE.md.

## Ground rules

- **Behavior is frozen.** Do not change routes, API calls, data flow, i18n keys, or component props/emits. A redesign that breaks a filter or a modal is a regression.
- **Respect the existing design system.** Read the project's CLAUDE.md first. If it defines a palette (this repo: slate `#0f172a` / `#64748b` / `#e2e8f0`, green/blue/yellow/red status), build on it rather than inventing a new one.
- **No emojis in UI.** Use inline SVG icons (24x24 viewBox, `stroke="currentColor"`, `stroke-width="1.75"`, no fill) so they inherit color.
- **Tokens before pixels.** Introduce CSS custom properties once, then replace hard-coded values. Never add a new magic number when a token fits.
- **Keep global class names.** If views use `.card`, `.stat-card`, `.badge`, `.page-header`, restyle those classes rather than renaming them, so views update without edits.

## Process

1. **Audit the shell.** Read the root component and global styles. List the following:
   - What is in the current header: brand, nav, filters, profile, language switcher, and anything else.
   - Every global class that views depend on. Grep `class="` across `views/`.
   - The hard-coded spacing, radius, and shadow values in use.
2. **Define tokens.** Add a `:root` block (see Tokens) at the top of the global stylesheet.
3. **Build the shell.** Restructure the root template into sidebar plus main (see Layout). Move the existing elements; do not rewrite their logic.
4. **Restyle shared primitives.** Update cards, stat cards, tables, badges, buttons, inputs, and the page header to use tokens (see Primitives).
5. **Sweep views lightly.** Fix only what the new shell breaks: overflow, fixed widths that assumed a full-width page, and duplicated spacing. Leave per-view redesign out of scope unless asked.
6. **Verify** (see Verification).

## Tokens

```css
:root {
  /* Spacing: 4px base. Use only these values for margin, padding, and gap */
  --space-1: 4px;  --space-2: 8px;  --space-3: 12px; --space-4: 16px;
  --space-5: 20px; --space-6: 24px; --space-8: 32px; --space-10: 40px;

  /* Neutrals (slate) */
  --color-ink: #0f172a;      /* headings, primary text, sidebar background */
  --color-text: #334155;     /* body text */
  --color-muted: #64748b;    /* secondary text, labels */
  --color-border: #e2e8f0;   /* card and table borders */
  --color-surface: #ffffff;  /* cards */
  --color-canvas: #f8fafc;   /* page background behind cards */

  /* Status */
  --color-success: #16a34a; --color-info: #2563eb;
  --color-warning: #ca8a04; --color-danger: #dc2626;

  --radius-sm: 6px; --radius-md: 10px; --radius-lg: 14px;
  --shadow-card: 0 1px 2px rgba(15, 23, 42, 0.04), 0 1px 3px rgba(15, 23, 42, 0.06);
  --shadow-raised: 0 4px 12px rgba(15, 23, 42, 0.08);

  --sidebar-width: 248px;
  --header-height: 64px;
  --content-max-width: 1440px;
}
```

Type scale: 12 / 13 / 14 (body) / 16 / 20 / 24 (page title). Use weights 400, 500, and 600 only. Use `font-variant-numeric: tabular-nums` on every number column and KPI value.

## Layout

```
+------------------+--------------------------------------------+
|  Brand           |  Header: page context + global filters      |
|                  +--------------------------------------------+
|  Nav item        |                                            |
|  Nav item (on)   |   Page header (title + description)        |
|  Nav item        |   Stat cards row                           |
|  ...             |   Cards / tables                           |
|                  |                                            |
|  --------------  |                                            |
|  Language        |                                            |
|  Profile         |                                            |
+------------------+--------------------------------------------+
```

- Root: `display: grid; grid-template-columns: var(--sidebar-width) 1fr; min-height: 100vh`.
- Sidebar: `position: sticky; top: 0; height: 100vh`. Dark `--color-ink` background, with flex column and `justify-content: space-between`.
  - Brand block at top: name plus subtitle, `--space-6` padding.
  - Nav as a `<nav aria-label="Main">` list. Each item is a `router-link` with icon plus label, 40px tall, `--radius-sm`, `--space-3` horizontal padding, and a `--space-1` gap between items.
  - Item colors: default text `#cbd5e1`, hover background `rgba(255,255,255,0.06)`, active background `rgba(255,255,255,0.10)` with white text and a 3px left accent bar.
  - Set `aria-current="page"` on the active item. `router-link` sets it automatically when exact-active.
  - Footer block holds utilities such as the language switcher and profile menu, separated by a 1px `rgba(255,255,255,0.08)` rule.
- Main column has three parts:
  - A sticky header: `--header-height`, white, bottom border, holding the global filters and any page-level actions.
  - The content area: `--color-canvas` background, `--space-8` padding.
  - An inner wrapper: `max-width: var(--content-max-width)`, `margin: 0 auto`.
- Dropdowns and popovers anchored in the sidebar footer must open upward or to the right, and must not be clipped. Check `overflow` on the sidebar.
- **Responsive, below 1024px:** the sidebar becomes an off-canvas drawer (`transform: translateX(-100%)`), opened by a menu button in the header.
  - Close it on route change, Escape, and backdrop click.
  - Trap nothing, but return focus to the menu button on close.
  - Drop content padding to `--space-4`.

## Primitives

| Class | Spec |
|---|---|
| `.page-header` | Title 24/600 `--color-ink`, description 14 `--color-muted`, `--space-6` bottom margin |
| `.card` | `--color-surface`, 1px `--color-border`, `--radius-md`, `--shadow-card`, `--space-6` padding, `--space-6` gap between stacked cards |
| `.card-header` / `.card-title` | Flex row, space-between, `--space-4` bottom margin; title 16/600 |
| `.stats-grid` | `grid-template-columns: repeat(auto-fit, minmax(220px, 1fr))`, gap `--space-4` |
| `.stat-card` | Same surface as `.card`. Label 13/500 muted; value 24/600 tabular. Status variants show as a 3px top border in the status color, not a full tint |
| `table` | Full width, header 12/600 uppercase muted with 0.04em tracking, row height about 44px, 1px row borders, hover row `--color-canvas`, numbers right-aligned |
| `.badge` | Pill, 12/500, `2px 8px`, tinted background (status color at about 10% opacity) with status-colored text |
| Buttons | 36px tall, `--radius-sm`. Primary is `--color-ink` background with white text; secondary is white with a border. Visible `:focus-visible` ring `0 0 0 3px rgba(37,99,235,0.35)` |
| Inputs / selects | 36px tall, 1px border, `--radius-sm`, same focus ring |

## Accessibility checklist

- Text contrast is at least 4.5:1, including sidebar text on `--color-ink` and muted labels on white.
- Every interactive element is keyboard reachable and shows a `:focus-visible` style.
- Icon-only controls (the menu button, collapsed states) have an `aria-label`.
- Honor `prefers-reduced-motion` by disabling the drawer slide transition.

## Verification

1. Build passes (`npx vite build` to a temp outDir) with no new console warnings.
2. Visit every route. Navigation works, and the active item highlights, including on a hard refresh of a deep link.
3. Global filters still change data on every view that uses them.
4. Modals, dropdowns, and the profile and language menus open, close, and aren't clipped.
5. Switch the locale (if the app has i18n). Longer labels don't overflow the sidebar or header.
6. Check at 1440px, 1024px, and 390px. There's no horizontal page scroll, and wide tables scroll inside `.table-container`.
7. If browser automation (Playwright MCP) is available, take before and after screenshots of each route. Otherwise, say that visual checks were manual.
8. Report what changed, what was intentionally left alone, and any view that needs follow-up polish.
