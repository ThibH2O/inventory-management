# Verification checklist

Run through this before reporting the redesign as done. Report anything you couldn't check as unchecked, not as passed.

## Build and behaviour
- [ ] The production build passes (`npm run build` or the project's equivalent) with no new warnings about missing imports.
- [ ] Every route in the router renders without console errors.
- [ ] Data still loads on every view (same API calls, same filters).
- [ ] Global filters (if any) still change the data, and still hide on the routes where they used to hide.
- [ ] Modals, menus, forms and buttons that existed still open, submit and close.
- [ ] i18n: switch every locale. New strings are translated, and nothing shows a raw key.

## Shell
- [ ] The sidebar lists every route that was in the old nav, in a sensible order. None are missing.
- [ ] The active item is correct on each route, and the root route isn't highlighted everywhere.
- [ ] The sidebar has a fixed width from `--sidebar-width`, with no collapse toggle or drawer (those are out of scope).
- [ ] The top bar shows the right page title on each route, and `document.title` updates.
- [ ] Wide tables scroll inside their card and don't widen the page.

## Consistency
- [ ] `grep -rnE '#[0-9a-fA-F]{3,8}\b|rgba?\(' src --include=*.vue` matches only documented exceptions. Colors come from tokens.
- [ ] Padding, margin and gap values come from the `--space-*` scale.
- [ ] One card style, one table style, one button set and one badge set are shared across all views.
- [ ] The page title isn't shown twice (in the top bar and again in the page header).
- [ ] The old top-nav CSS and other dead styles are removed.

## Themes and accessibility
- [ ] Light and dark both render every view, including charts, badges, modals and inputs.
- [ ] Text contrast is at least 4.5:1 for body text in both themes, including muted text on surfaces.
- [ ] The theme follows the OS on first visit, the toggle persists the choice, and there's no flash of the wrong theme on load.
- [ ] Every interactive element shows a visible `:focus-visible` ring. Tab order runs sidebar, top bar, content.
- [ ] `prefers-reduced-motion` disables the transitions.

## Visual check (if browser automation is available)
Screenshot each route in light and dark at 1440px and 1024px wide. Look for overflow, clipped text, misaligned cards and unreadable charts. If no browser tool is available, say so in the report.
