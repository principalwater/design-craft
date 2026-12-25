---
name: design-taste
description: Core UI/UX router and house taste doctrine synthesizing 23 curated design, typography, anti-slop, motion, design-system, Apple HIG, Material 3, visual-storytelling, a11y-debugging, and generative-media upstreams. Use first for any UI, UX, layout, CSS, redesign, or visual review task.
---

# Design Taste

Start here for any visible interface work. Classify the surface, enforce the house taste floor, and load only the specialist skill(s) the task needs.

## 1. Classify the Surface Mode

| Mode | Goal | Primary Standard |
| --- | --- | --- |
| **Operate** | Tools, dashboards, editors, admin panels, data workflows | Precision, scanability, consistency, restrained chrome, direct manipulation |
| **Read** | Docs, reports, articles, knowledge readers | Comprehension, clean typographic rhythm, 65–75ch measure, zero visual clutter |
| **Persuade** | Landing pages, launches, editorial showcases | Clear offer in 3 seconds, one distinctive focal idea, real product proof |

If refining an existing product, preserve its working behavior, domain language, and security invariants. If redesigning, replace weak visual defaults while keeping real product truth.

## 2. Route to Specialist Skills

Load only what applies (see [references/routing-matrix.md](references/routing-matrix.md)):

- **`web-guidelines`** — semantic HTML, Baseline modern web APIs, keyboard/focus, forms, safe areas, touch targets, dark mode, `Intl.*`, UI copy
- **`a11y-debugging`** — Chrome DevTools MCP audits, Lighthouse triage, accessibility tree checks, tap targets, contrast, and keyboard-trap testing
- **`anti-slop`** — auditing or preventing generic AI defaults across conceptual, structural, and visual layers
- **`motion-craft`** — transitions, easing, compositor-only perf, gestures/sheets, AI run states, `prefers-reduced-motion`
- **`design-systems`** — `DESIGN.md` spec & extraction, hue-shifted tokens, semantic CSS variables, palettes, type scales, spacing, visual identity
- **`apple-hig`** — Liquid Glass layer rules, Apple HIG spacing/ergonomics, size classes, Dynamic Type, macOS/iOS craft
- **`material-layouts`** — M3 width breakpoints, canonical layouts (List-Detail, Supporting Pane, Feed), PWA adaptation
- **`visual-storytelling`** — subtractive charts, diagrams, inline SVG visuals, native tables, editorial data pacing
- **`generative-media`** — structured Nano Banana 3 image/cutout/layer/SVG prompts, Veo 3.1 video + audio, and Stitch `enhance-prompt`

## 3. Non-Negotiable House Taste Rules

1. **Specificity beats clichés.** Ground palette, type, and layout in the product's actual domain and materials—not generic SaaS templates, dark neon glows, or default warm beige/cream + terracotta washes (`gemini-frontend-design`).
2. **Match opening format to purpose.** Dashboards, docs, news, and utility tools open directly into live content—never behind a `100vh` hero banner. When a hero is earned, abandon cramped `50/50` split boxes in favor of full-width/full-bleed scale bleeding to `y = 0`, `≤25` supporting words, one primary CTA, and no bottom KPI strip.
3. **Liquid Glass belongs only in floating chrome.** Reserve translucency/blur for tab bars, sidebars, toolbars, and floating sheets. Keep content layers crisp, high-contrast, and opaque or standard-tinted.
4. **One accent, neutral surfaces.** Use neutral Light & Dark ground/surface steps with one disciplined accent color; reserve red/amber/green strictly for genuine semantic state.
5. **Type & measure carry hierarchy.** At most 2 font families (sans + mono for code/data; otherwise `tabular-nums` on body sans), 3 body font-size steps below the hero (allow a 4th only for dense dashboards/tables), sentence case UI labels, `65–75ch` prose measure, no eyebrow kickers above headings, and zero `<13px` text above the fold.
6. **No nested cards or decorative fluff.** Separate groups with whitespace and quiet 1px hairlines before adding borders or shadows. Avoid decorative chips/badges, `01`/`02` heading prefixes, and fake telemetry/stats.
7. **Accessible by construction.** Body/placeholder contrast ≥4.5:1 (large ≥3:1), visible `:focus-visible` rings, ≥44px mobile touch targets (48px ideal), `env(safe-area-inset-*)`, zoom never disabled, `color-scheme` + `theme-color` matched to theme.
8. **Motion explains change.** Animate `transform`/`opacity`/`clip-path` only, keep transitions fast and interruptible, never `transition: all`, honor `prefers-reduced-motion`.
9. **Real states everywhere.** Design empty, loading, running, error, disabled, and sparse/dense states alongside the happy path. Active-voice copy with concrete recovery actions.

## 4. Conflict Resolution

- Product requirements, security, accessibility, and data accuracy always override aesthetic preferences.
- When operational restraint (`no-slop-ui`) meets optical depth (`apple-hig`), keep **content flat and quiet** while letting **floating navigation/control chrome** adopt subtle translucent separation.
- Avoid brittle banlists: if a brief explicitly requests a style, execute it with precision.

## 5. Pre-Ship Verification Gate

- Verified in Light and Dark modes (or explicitly requested mode) across Desktop, Tablet, and Mobile viewports.
- Zero horizontal overflow, zero obscured focus targets, zero clipped safe areas.
- Interactive controls work with mouse, touch, and keyboard (`Escape` closes sheets/dialogs, focus returns).
- Copy matches product vocabulary, uses proper ellipsis (`…`), avoids em-dash/middle-dot separator clutter, and names real states.
