# App shell: sidebar, top bar, layout

Skeletons to adapt, not paste blindly. Match the project's script style (`<script setup>` or `export default { setup() }`), its i18n helper, and its existing global components.

## Navigation as data

Put the nav model in one place so the sidebar, the top-bar title and `document.title` share it. Route `meta` works well:

```js
// router: add meta to existing routes; don't change their paths or components
{ path: '/', component: Dashboard, meta: { titleKey: 'nav.overview', icon: 'home', group: 'main' } },
{ path: '/inventory', component: Inventory, meta: { titleKey: 'nav.inventory', icon: 'box', group: 'main' } },
// ...
router.afterEach(to => { document.title = `${t(to.meta.titleKey)} - ${t('nav.companyName')}` })
```

If the app has no i18n, use `title` instead of `titleKey`. The sidebar builds its items with `router.getRoutes().filter(r => r.meta?.icon)`, or from an explicit `navItems` array when route order matters. Arrays are more predictable, so prefer one.

Groups such as "Operations" and "Finance" help once there are more than about 6 items. Keep group labels short.

## Icons

Use inline SVG on a 20x20 grid with `stroke="currentColor"`, `stroke-width="1.75"` and `fill="none"`, so icons take the text color in every theme. A small `AppIcon.vue` holding a name-to-path map keeps the templates clean. Don't use emoji, and don't add an icon package without permission.

```vue
<template>
  <svg class="icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor"
       stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path v-for="d in paths[name] || []" :key="d" :d="d" />
  </svg>
</template>
<script setup>
defineProps({ name: { type: String, required: true } })
const paths = {
  home: ['M3 10.5 12 3l9 7.5', 'M5 9.5V21h14V9.5'],
  box: ['M21 8 12 3 3 8v8l9 5 9-5V8Z', 'M3 8l9 5 9-5', 'M12 13v8'],
  // add one entry per nav item; keep the paths simple
}
</script>
```

## Layout grid (App.vue)

```vue
<template>
  <div class="shell">
    <AppSidebar />
    <div class="shell-main">
      <AppTopbar />
      <!-- existing global bars (e.g. filters) keep their own v-if conditions -->
      <main id="main" class="shell-content"><router-view /></main>
    </div>
    <!-- existing modals stay here, unchanged -->
  </div>
</template>
```

```css
.shell { display: grid; grid-template-columns: var(--sidebar-width) 1fr; min-height: 100vh; }
.shell-main { min-width: 0; display: flex; flex-direction: column; }  /* min-width:0 stops wide tables from stretching the grid */
.shell-content { width: 100%; max-width: var(--content-max-width); margin: 0 auto;
  padding: var(--space-6) var(--space-8) var(--space-12); }
```

The sidebar width is fixed. No collapse toggle, collapsed state, hamburger or mobile drawer: those are a separate follow-up (see SKILL.md, "Out of scope"). Keep the column width in `--sidebar-width` only, so a later collapse step changes just that one value. Narrow windows may scroll sideways, and that's acceptable for this pass.

## AppSidebar.vue

Structure: brand block (logo mark plus name), a `<nav aria-label="Main">` holding grouped `<router-link>`s that each have an icon and a separate `<span class="nav-label">` text, and an optional footer (theme toggle, version or help). Keeping the label in its own span means an icon-only mode can hide it later without a template rewrite.

```css
.sidebar { position: sticky; top: 0; height: 100vh; overflow-y: auto; overflow-x: hidden;
  background: var(--sidebar-bg); color: var(--sidebar-text); z-index: var(--z-sidebar);
  display: flex; flex-direction: column; padding: var(--space-4) var(--space-3); gap: var(--space-6); }
.nav-item { display: flex; align-items: center; gap: var(--space-3); height: 40px;
  padding: 0 var(--space-3); border-radius: var(--radius-md); color: inherit; text-decoration: none;
  font-weight: var(--weight-medium); white-space: nowrap; }
.nav-item:hover { background: var(--sidebar-item-active); color: var(--sidebar-text-active); }
.nav-item.router-link-exact-active { background: var(--sidebar-item-active); color: var(--sidebar-text-active);
  box-shadow: inset 3px 0 0 var(--primary); }
```

The root path `/` needs `router-link-exact-active`. Otherwise "Overview" stays highlighted on every page. For the other items use `router-link-active`, so nested routes keep their parent highlighted.

Accessibility:
- Icons are decorative (`aria-hidden="true"`), and the text label gives each link its name.
- Mark the active link with `aria-current="page"` (router-link does this for exact matches).

## AppTopbar.vue

Left side: the page title from `route.meta`, plus an optional one-line description or breadcrumb. Right side: the existing global controls in their existing order (filters if they are compact, language switcher, theme toggle, profile menu).

```css
.topbar { position: sticky; top: 0; z-index: var(--z-topbar); height: var(--topbar-height);
  display: flex; align-items: center; gap: var(--space-4); padding: 0 var(--space-8);
  background: color-mix(in srgb, var(--surface) 85%, transparent); backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--border); }
.topbar-title { font-size: var(--text-lg); font-weight: var(--weight-semibold); margin: 0; }
.topbar-actions { margin-left: auto; display: flex; align-items: center; gap: var(--space-2); }
```

If the app has a wide filter bar with several selects, don't squeeze it into the top bar. Put it in a sub-bar under the top bar instead: sticky at `top: var(--topbar-height)`, styled as a quiet `--surface` strip with a bottom border, with the controls wrapping on small screens.

## Theme toggle

A ghost icon button (sun or moon) that calls `toggleTheme()`, with `aria-label` "Switch to dark theme" or "Switch to light theme" (localised).

```js
// composables/useTheme.js
const theme = ref(document.documentElement.dataset.theme || 'light')
export function initTheme() {
  const saved = localStorage.getItem('theme')
  const t = saved || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')
  document.documentElement.dataset.theme = t
  theme.value = t
}
export function useTheme() {
  const toggleTheme = () => {
    theme.value = theme.value === 'dark' ? 'light' : 'dark'
    document.documentElement.dataset.theme = theme.value
    localStorage.setItem('theme', theme.value)
  }
  return { theme, toggleTheme }
}
// main.js: call initTheme() before app.mount('#app')
```

## Modals and overlays

Existing modals keep their logic. Restyle them: backdrop `rgb(0 0 0 / .5)`, panel on `--surface` with `--radius-lg` and `--shadow-lg`, and `z-index: var(--z-modal)` so they sit above the sidebar and the top bar.
