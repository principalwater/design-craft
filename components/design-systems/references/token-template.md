# Neutral Light & Dark Token Template

Adapted from `VoltAgent/awesome-design-md`, `ui-ux-pro-max-skill`, `affectui`, and Apple HIG neutral surface hierarchy. Uses a single restrained lavender-indigo accent and WCAG AA+ text contrast.

```css
:root {
  color-scheme: light;
  /* Surfaces (opaque content layer) */
  --bg: #f6f6f8;
  --surface: #ffffff;
  --surface-elevated: #ffffff;
  --surface-sunken: #eeeff3;

  /* Floating chrome layer only (tab bars, toolbars, sidebars, sheets) */
  --glass-bg: rgba(250, 250, 252, 0.78);
  --glass-border: rgba(17, 17, 24, 0.08);
  --glass-blur: 18px;

  /* Ink & borders */
  --text: #141418;
  --text-secondary: #4b4e5a;
  --text-muted: #666a78;
  --border: rgba(17, 17, 24, 0.1);
  --border-strong: rgba(17, 17, 24, 0.18);

  /* Single accent */
  --accent: #5b5bd6;
  --accent-hover: #4f4ec7;
  --accent-subtle: rgba(91, 91, 214, 0.1);
  --accent-contrast: #ffffff;

  /* Semantic status */
  --ok: #15803d;
  --warn: #b45309;
  --danger: #b91c1c;

  /* Scale */
  --radius-control: 8px;
  --radius-card: 12px;
  --radius-sheet: 18px;
  --shadow-sm: 0 1px 2px rgba(17, 17, 24, 0.05), 0 2px 8px rgba(17, 17, 24, 0.04);
  --shadow-float: 0 12px 32px rgba(17, 17, 24, 0.14);
}

:root[data-theme="dark"] {
  color-scheme: dark;
  --bg: #0f1014;
  --surface: #17181f;
  --surface-elevated: #1e2029;
  --surface-sunken: #121318;

  --glass-bg: rgba(23, 24, 31, 0.78);
  --glass-border: rgba(255, 255, 255, 0.1);

  --text: #f3f4f7;
  --text-secondary: #b4b8c5;
  --text-muted: #8b90a0;
  --border: rgba(255, 255, 255, 0.09);
  --border-strong: rgba(255, 255, 255, 0.16);

  --accent: #818cf8;
  --accent-hover: #98a1fa;
  --accent-subtle: rgba(129, 140, 248, 0.14);
  --accent-contrast: #0f1014;

  --ok: #4ade80;
  --warn: #fbbf24;
  --danger: #f87171;
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.3), 0 4px 12px rgba(0, 0, 0, 0.22);
  --shadow-float: 0 16px 40px rgba(0, 0, 0, 0.5);
}
```

## `DESIGN.md` Outline

1. **Archetype & Surface Mode** — one sentence (`Operate` / `Read` / `Persuade`)
2. **Color Tokens** — ground, surfaces, floating glass chrome, ink, single accent, semantic status
3. **Typography** — families, size/weight/line-height scale, measure, `tabular-nums`
4. **Layout & Breakpoints** — spacing scale, margins, gutters, navigation adaptation
5. **Component Anatomy** — buttons, inputs, tables, drawers, empty/loading/error states
6. **Do / Don't Rules** — 5 concrete guardrails specific to the product
