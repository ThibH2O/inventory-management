# Design tokens

Put these in `src/styles/tokens.css` and import it once from `main.js` (`import './styles/tokens.css'`), before any component styles.

## Mapping the existing palette

Fill the semantic tokens from what the audit found, not from the example values below. The examples use a slate palette only to show the shape.

| Semantic token | Take it from |
|---|---|
| `--gray-50 ... --gray-900` | The app's neutral family. If it uses Tailwind-like slate or gray hexes, reuse that family exactly. If it uses scattered grays, pick the closest standard ramp and snap to it. |
| `--color-primary` | The accent used on active nav, primary buttons and links. |
| `--color-success / -info / -warning / -danger` | The existing status colors (delivered, in transit, low stock, error...). |
| `--chart-1 ... --chart-6` | The current chart series colors, in the same order, so charts look familiar. |

Snap near-duplicate values: 14px and 0.9rem both become `--text-sm`, and 15px and 18px paddings become `--space-4` and `--space-5`. Keep a note of any value you kept on purpose.

## Template

```css
:root {
  /* Spacing: 4px base. Use only these values for padding, margin and gap. */
  --space-1: 4px;  --space-2: 8px;  --space-3: 12px; --space-4: 16px;
  --space-5: 20px; --space-6: 24px; --space-8: 32px; --space-10: 40px; --space-12: 48px;

  /* Radius */
  --radius-sm: 6px; --radius-md: 8px; --radius-lg: 12px; --radius-full: 999px;

  /* Type */
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --text-xs: 12px; --text-sm: 13px; --text-base: 14px; --text-md: 16px;
  --text-lg: 18px; --text-xl: 22px; --text-2xl: 28px;
  --leading-tight: 1.25; --leading-normal: 1.5;
  --weight-regular: 400; --weight-medium: 500; --weight-semibold: 600;

  /* Layout */
  --sidebar-width: 248px;
  --topbar-height: 60px;
  --content-max-width: 1440px;

  /* Motion */
  --ease: cubic-bezier(.2, .8, .2, 1);
  --duration: 180ms;

  /* Layers */
  --z-sidebar: 40; --z-topbar: 30; --z-modal: 100;

  /* Palette: replace with the audited values */
  --gray-50: #f8fafc;  --gray-100: #f1f5f9; --gray-200: #e2e8f0; --gray-300: #cbd5e1;
  --gray-400: #94a3b8; --gray-500: #64748b; --gray-600: #475569; --gray-700: #334155;
  --gray-800: #1e293b; --gray-900: #0f172a; --gray-950: #020617;
  --color-primary: #2563eb;
  --color-success: #16a34a;
  --color-info:    #2563eb;
  --color-warning: #d97706;
  --color-danger:  #dc2626;
}

/* Light theme (the default) */
:root,
[data-theme='light'] {
  color-scheme: light;
  --bg: var(--gray-50);              /* page background behind cards */
  --surface: #ffffff;                /* cards, top bar, modals */
  --surface-muted: var(--gray-100);  /* table headers, hovered rows, inputs */
  --sidebar-bg: var(--gray-900);     /* a dark sidebar reads as "app"; a light one is fine too */
  --sidebar-text: var(--gray-300);
  --sidebar-text-active: #ffffff;
  --sidebar-item-active: rgb(255 255 255 / 0.08);
  --border: var(--gray-200);
  --border-strong: var(--gray-300);
  --text: var(--gray-900);
  --text-muted: var(--gray-500);
  --text-subtle: var(--gray-400);
  --primary: var(--color-primary);
  --primary-contrast: #ffffff;
  --primary-soft: color-mix(in srgb, var(--color-primary) 12%, transparent);
  --success-soft: color-mix(in srgb, var(--color-success) 12%, transparent);
  --info-soft:    color-mix(in srgb, var(--color-info) 12%, transparent);
  --warning-soft: color-mix(in srgb, var(--color-warning) 14%, transparent);
  --danger-soft:  color-mix(in srgb, var(--color-danger) 12%, transparent);
  --focus-ring: 0 0 0 3px color-mix(in srgb, var(--color-primary) 35%, transparent);
  --shadow-sm: 0 1px 2px rgb(15 23 42 / 0.06);
  --shadow-md: 0 4px 12px rgb(15 23 42 / 0.08);
  --shadow-lg: 0 12px 32px rgb(15 23 42 / 0.16);
}

/* Dark theme: built from the same ramp, not from new hues */
[data-theme='dark'] {
  color-scheme: dark;
  --bg: var(--gray-950);
  --surface: var(--gray-900);
  --surface-muted: var(--gray-800);
  --sidebar-bg: #0b1120;             /* a touch darker than --bg, so the shell still separates */
  --sidebar-text: var(--gray-400);
  --sidebar-text-active: #ffffff;
  --sidebar-item-active: rgb(255 255 255 / 0.06);
  --border: var(--gray-800);
  --border-strong: var(--gray-700);
  --text: var(--gray-100);
  --text-muted: var(--gray-400);
  --text-subtle: var(--gray-500);
  --primary: color-mix(in srgb, var(--color-primary) 80%, white);  /* lift the accent for contrast on dark */
  --primary-contrast: var(--gray-950);
  --primary-soft: color-mix(in srgb, var(--color-primary) 22%, transparent);
  --success-soft: color-mix(in srgb, var(--color-success) 22%, transparent);
  --info-soft:    color-mix(in srgb, var(--color-info) 22%, transparent);
  --warning-soft: color-mix(in srgb, var(--color-warning) 24%, transparent);
  --danger-soft:  color-mix(in srgb, var(--color-danger) 22%, transparent);
  --focus-ring: 0 0 0 3px color-mix(in srgb, var(--color-primary) 50%, transparent);
  --shadow-sm: 0 1px 2px rgb(0 0 0 / 0.4);
  --shadow-md: 0 4px 12px rgb(0 0 0 / 0.45);
  --shadow-lg: 0 12px 32px rgb(0 0 0 / 0.6);
}

html, body { background: var(--bg); color: var(--text); font-family: var(--font-sans);
  font-size: var(--text-base); line-height: var(--leading-normal); }
:focus-visible { outline: none; box-shadow: var(--focus-ring); border-radius: var(--radius-sm); }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; animation: none !important; } }
```

## Why the dark theme is derived like this

- **Surfaces step up the same gray ramp.** `--bg` is darker than `--surface`, which is darker than `--surface-muted`, so elevation reads the same way it does in light mode. Using a different hue family for dark mode is what makes a dark theme look like a different product.
- **Accent and status colors stay the same hues.** Only the soft tints get stronger (22% instead of 12%), because a 12% tint vanishes on a dark surface.
- **Shadows barely show on dark backgrounds.** Borders do the separating work there, so keep `--border` visible.
- **Check text contrast.** `--text-muted` on `--surface` should reach at least 4.5:1 for body-size text. If it doesn't, move one step lighter on the ramp.

`color-mix()` works in all current evergreen browsers. If the project must support older browsers, precompute the tints as hex values.

## Using tokens in components

```css
.card { background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-lg); padding: var(--space-6); box-shadow: var(--shadow-sm); }
.badge--success { background: var(--success-soft); color: var(--color-success); }
```

A component should contain no raw hex values. The exceptions are SVG `<defs>` gradients that can't take `var()` in some attributes; use `style="stop-color: var(--...)"` there instead.
