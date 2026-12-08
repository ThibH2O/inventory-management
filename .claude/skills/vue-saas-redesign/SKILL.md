---
name: vue-saas-redesign
description: Redesign a Vue 3 app's UI into a modern SaaS-style interface - a fixed left sidebar replacing the top nav bar, a slim top bar with the page title and global controls, design tokens (CSS variables) for consistent spacing and type, light/dark themes, and a polished, professional finish, while keeping the app's existing palette, routes and behaviour. Use this skill whenever someone wants to modernise, re-skin, restyle or "make professional" a Vue 3 / Vite frontend, move navigation into a sidebar, add a dashboard-style app shell, add dark mode via theme tokens, or clean up inconsistent spacing across views, even if they don't say "SaaS" or "redesign".
---

# Vue 3 SaaS redesign

Turn an existing Vue 3 app into a modern SaaS-style product UI without changing what it does. The finished result has:

- **An app shell.** A fixed left sidebar (brand, grouped nav with icons) and a slim sticky top bar (page title, global controls such as filters, language and profile), with the routed content beside them.
- **Design tokens.** One `tokens.css` of CSS custom properties for color, spacing, radius, type, shadow and z-index. Components read only tokens, so spacing and color stay consistent everywhere.
- **Light and dark themes.** Both are derived from the app's **existing palette**, switched with `data-theme` on `<html>`, defaulting to the OS preference and remembered across reloads.
- **A polish pass over every view.** Consistent page headers, cards, tables, forms, buttons, badges, empty states and focus states.

**Out of scope:** a collapsible or icon-only sidebar, and off-canvas drawers for small screens. Keep the sidebar a fixed width and don't add collapse toggles, collapsed state or a hamburger menu, even though many SaaS apps have them. Those are a separate follow-up step that the user asks for explicitly, and building them here would leave that step with nothing to do. Build the shell so they're easy to add later: the sidebar width comes from one token (`--sidebar-width`), and every nav item already has an icon and a text label.

The redesign is a re-skin and re-layout. Treat behaviour as frozen: the same routes, data fetching, filters, i18n keys, emitted events and component props. A redesign that breaks a feature is worse than no redesign. Changing several things at once makes it hard to see what broke.

## Before you start

1. **Read the project's own rules first** (`CLAUDE.md`, `client/CLAUDE.md`, a design-system section, lint config). They override this skill on conflicts. For example, if the project says "no emojis", icons must be inline SVG. If it says `.vue` changes must go to a particular subagent, delegate the component work to that subagent and give it this skill's references.
2. **Work on a branch** if the repo uses git and the user hasn't said otherwise. The redesign touches many files, so it should be easy to review and revert.
3. **Don't add dependencies** (UI kits, Tailwind, icon packs) unless the user asks. Everything here is plain CSS and SFCs. A new framework would turn a re-skin into a migration.

## Workflow

### 1. Audit (read-only)

Build a short inventory before changing anything. Keep it in your head or a scratch note, not in the repo:

- **Entry and shell:** `main.js` / `main.ts`, the router (routes, `meta`, history mode) and `App.vue`. Note where the nav, global bars and modals live.
- **Styling approach:** where global styles live (often the unscoped `<style>` in `App.vue`), whether components use scoped styles, whether a CSS preprocessor is present, and whether any CSS variables already exist.
- **The existing palette:** grep for hex/rgb/hsl values and rank them by frequency. The most common neutrals become the gray scale, the main accent becomes `--color-primary`, and status colors stay status colors. This is how you keep the palette instead of inventing one.
- **Spacing and type drift:** collect the padding, margin, gap and font-size values in use. Expect many near-duplicates (14px, 15px, 0.9rem...). These get snapped to the scale.
- **Every view and shared component**, with the class names it uses (`.card`, `.stat-card`, `.page-header`, tables, badges...).
- **i18n:** if the app uses an i18n helper, every new visible string needs keys in all locales, in the real language.

### 2. Tokens and themes

Create `src/styles/tokens.css` (and import it once from `main.js`) using `references/tokens.md`. Map the audited palette to the semantic tokens there, then derive the dark theme as that file explains. Snap the spacing and type values you found to the scale.

Add a tiny `useTheme` composable. It reads `localStorage`, falls back to `prefers-color-scheme`, sets `document.documentElement.dataset.theme`, and exposes `theme` and `toggleTheme`. Apply the theme **before mount** in `main.js` so there's no flash of the wrong theme.

### 3. App shell

Build `AppSidebar.vue`, `AppTopbar.vue` and a restructured `App.vue` using `references/layout-shell.md`, which has the skeletons, CSS grid and accessibility details. Key points:

- **Drive the nav from data:** a `navItems` array, or the router's `meta` (title, icon, group). Then the sidebar, top-bar title and `document.title` can't drift apart.
- **Show the active state with `router-link-active` / `exact-active` classes** rather than hand-written `$route.path ===` checks.
- **Keep existing global components** (filter bars, language switchers, profile menus, modals), but move them where they belong, usually the top bar. Keep any conditional rendering they had, such as a filter bar hidden on certain routes. Don't rewrite their internals, just restyle them through tokens.

### 4. Restyle views and shared components

Go file by file. For each one, swap hard-coded colors and spacing for tokens and align it with the shared patterns:

- **Page header:** the title now lives in the top bar, so the in-page header holds only a short description and page-level actions. Don't show the same title twice.
- **Cards:** `--surface` background, 1px `--border`, `--radius-lg`, `--space-5` or `--space-6` padding, and at most `--shadow-sm`.
- **Stat/KPI tiles:** the label in small muted text above the value, the value in a large semibold tabular-numeric font, and an optional delta badge.
- **Tables:** sticky muted header, comfortable row height (about 44px), numbers right-aligned with `font-variant-numeric: tabular-nums`, subtle row hover, and horizontal scroll inside the card on small screens.
- **Forms and buttons:** 36px control height, one primary style, plus secondary and ghost styles. Every interactive element gets a visible `:focus-visible` ring.
- **Badges:** status colors at about 12% tint background with the full-strength color for text. Use the token pairs so they work in both themes.
- **Charts (custom SVG):** replace fills and strokes with `var(--...)` so they follow the theme. Gridlines use `--border`, labels use `--text-muted`.

Remove CSS made dead by the move: the old `.top-nav` rules and duplicate card styles.

### 5. Verify

Work through `references/checklist.md`. At minimum:

- The production build passes.
- Every route renders.
- Nav, filters, modals and forms still work.
- Light and dark both have readable contrast.
- Narrow windows don't break the page: content can scroll sideways, but nothing overlaps.
- No hard-coded colors are left in components, apart from documented exceptions.

If browser automation is available, screenshot each route in both themes at desktop and mobile widths. If it isn't, say so plainly and don't claim visual verification.

## Report back

Finish with a short summary covering:

- the files added and changed
- how the palette was mapped to tokens
- anything deliberately left alone, and why
- how you verified it, including what couldn't be verified
