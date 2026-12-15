---
name: vue-component-audit
description: Analyze the structure of Vue 3 components and suggest performance and code-reuse optimizations, without applying them. Runs a bundled analyzer that measures every .vue file (size, reactive state, watchers, v-for keys, inline handlers, duplicated helpers across files), then reviews the hot spots and returns a ranked list of concrete suggestions with file:line evidence. Use when asked to review Vue component structure, find why a view is slow or re-renders too much, find duplicated logic that should become a composable or shared component, or decide which components to split. Not for applying a broad cleanup (use /optimize) or for styling and visual design (use impeccable or saas-redesign).
---

# Vue Component Audit

Measure first, then judge. The analyzer gives objective signals; your review turns them into a few high-value, low-risk suggestions. **This skill only recommends.** Don't edit components unless the user asks you to apply a specific suggestion (in this repo, `.vue` edits go to the vue-expert subagent).

## 1. Run the analyzer

```bash
python3 .claude/skills/vue-component-audit/scripts/analyze_vue.py client/src
# or, for machine-readable output:
python3 .claude/skills/vue-component-audit/scripts/analyze_vue.py client/src --json
```

It reports:
- **Per component:** total, template, script, and style lines; `ref` / `reactive` / `computed` / `watch` counts; methods; `v-for` without `:key`; `v-for` keyed by index; inline arrow handlers inside `v-for`; deep watchers; and child components used.
- **Cross-file duplication:** functions with the same name defined in two or more components (e.g. `formatDate`, `translateCategory`). These are the strongest composable or utility candidates.
- **Flags:** components over 400 lines, over 150 template lines, or with more than 10 reactive sources.

## 2. Review the hot spots

Open the flagged files and check each signal in context before suggesting anything. A long file that is mostly static CSS is not a problem.

### Performance
| Signal | Check | Typical suggestion |
|---|---|---|
| `v-for` keyed by index, or with no key | Does the list reorder, filter, or insert? | Key by a stable id (`sku`, `id`, `month`). If ids can repeat within a list, use a composite key. |
| A method called in the template on every render (`{{ format(x) }}` in a big `v-for`) | Is it pure and expensive, and does the list re-render often? | Precompute in a `computed` that maps the list once. |
| `watch(..., { deep: true })` on large arrays | Is a narrower source enough? | Watch a specific property or a computed key. |
| Large read-only API data in `ref` | Is it ever mutated in place? | `shallowRef`, replacing the value on reload. |
| Heavy views imported eagerly in the router | Is the view off the landing route? | `component: () => import('./views/X.vue')`. |
| Always-mounted modals with `v-if` toggled often | How expensive is mounting? | `v-show` for frequent toggles, `v-if` for rare ones. |
| Static subtrees inside reactive templates | Does the content never change? | `v-once`, or `v-memo` for a row that depends on few values. |
| Listeners or timers added in `onMounted` | Are they removed? | Clean up in `onUnmounted`. |

### Code reuse
| Signal | Suggestion |
|---|---|
| The same helper (date, currency, or label translation) in more than one file | Move it to `client/src/utils/` or a composable. Name the files that would import it. |
| The same fetch + loading/error pattern in many views | A `useAsyncData(fetcher, deps)` composable. |
| Repeated markup blocks (stat cards, status badges, detail tables) | A small presentational component with props. Show the props interface. |
| Component over 400 lines with several independent sections | Split by section (e.g. `Dashboard/KpiRow.vue`, `Dashboard/OrderHealth.vue`). Say what state each child needs. |
| Prop drilling more than 2 levels deep | `provide` / `inject` or an existing composable. |

Respect the project's conventions (Composition API with `setup()`, global tokens in `App.vue`, i18n via `useI18n`). Don't suggest new dependencies (Pinia, VueUse) unless the gain clearly justifies it, and say so if you do.

## 3. Report

Return at most 10 suggestions, ranked by impact divided by effort:

```
1. [perf|reuse] <title>, impact: high/med/low, effort: S/M/L
   Evidence: file:line (+ analyzer metric)
   Change: what to do, concretely (a short code sketch if it helps)
   Risk: what could break, and how to verify (build, page check, test)
```

Finish with:
- A table of the analyzer's top 5 largest components.
- A list of duplicated helpers with every file they appear in.
- Anything you checked and decided was *not* worth changing, so the next reviewer doesn't re-flag it.
