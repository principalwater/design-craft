---
name: web-guidelines
description: Web interface engineering guidelines covering semantic HTML, keyboard/focus management, forms, touch/safe-area support, dark mode, Intl formatting, layout resilience, and clear UI copywriting.
---

# Web Guidelines

Build interfaces that are accessible, keyboard-first, layout-resilient, and clear in every state. Use [references/interface-checklist.md](references/interface-checklist.md) during reviews.

## Core Standards

### Semantics, Keyboard & Focus
- Prefer native elements (`<button>`, `<a>`, `<label>`, `<table>`) before ARIA. Never use `<div onClick>` for navigation or actions.
- Icon-only buttons require descriptive `aria-label`; decorative SVGs/icons require `aria-hidden="true"`.
- Maintain visible `:focus-visible` rings; never use `outline: none` without a higher-contrast replacement.
- Sticky headers, floating bars, and bottom sheets must never obscure focused elements (`scroll-margin-top` / `scroll-padding-bottom`).
- Trap focus inside modal dialogs/drawers, close on `Escape`, and restore focus to the trigger on close.

### Targets, Touch & Mobile Web
- Hit targets: ≥24px desktop, ≥44px on touch/mobile. Expand invisible hit area if the icon glyph is smaller.
- Set `touch-action: manipulation` on interactive controls to remove double-tap delay.
- Set mobile `<input>`/`<textarea>`/`<select>` `font-size` to ≥16px to prevent iOS auto-zoom.
- Never disable zoom (no `user-scalable=no` or `maximum-scale=1`).
- Use `dvh` instead of fragile `100vh`; honor `env(safe-area-inset-*)` with `viewport-fit=cover`.
- Contain drawer/modal scroll with `overscroll-behavior: contain`.

### Forms & State
- Explicit `<label>` linked to control; proper `type`, `inputmode`, `autocomplete`, and `name`.
- Never block paste. Disable spellcheck on emails, tokens, SQL, and identifiers.
- Submit with Enter in single-line inputs and `⌘/Ctrl+Enter` in editors/textareas.
- Show inline validation next to fields; focus first invalid field on submit; keep loading button label intact with spinner.
- Reflect filters, tabs, and selection in URL when practical; warn on unsaved edits; confirm destructive actions or offer Undo.

### Layout, Type & Theme
- Flex/grid children holding truncatable text need `min-w-0`. Prevent accidental horizontal scrollbars.
- Use `font-variant-numeric: tabular-nums` on numeric tables, timers, KPIs, and counters.
- Use proper Unicode ellipsis (`…`), curly quotes in prose, non-breaking spaces in units/shortcuts (`10&nbsp;MB`, `⌘&nbsp;K`), and `text-wrap: balance` on headings.
- Use `Intl.DateTimeFormat`, `Intl.NumberFormat`, and `Intl.PluralRules` instead of brittle string concatenation.
- Set `color-scheme: light dark` (or explicit theme value) on `<html>`, match `<meta name="theme-color">` to the active page ground, and style native `<select>` explicitly for cross-OS contrast.

### UI Copywriting
- Active voice, sentence case, user-facing terms (never internal implementation jargon).
- Consistent action verbs from button to toast (`Save` → `Saved`).
- Errors state what failed and how to recover without apologizing. Empty states offer a concrete next action.
- Separate groups with whitespace/alignment rather than middle-dot or em-dash clutter.

### Modern Web Platform & Responsive Craft
Synthesized from `GoogleChrome/modern-web-guidance` (Apache-2.0), `web.dev/learn/design` (CC-BY-4.0), and `google-gemini/demolab` (`gemini-frontend-design`, Apache-2.0):
- **Check Baseline platform primitives first.** Prefer native `<dialog>`, Popover API, CSS Container Queries, `:has()`, `scroll-driven` / View Transitions, `text-wrap: balance`, and CSS logical properties (`margin-inline`, `padding-block`) over JS polyfills or brittle libraries. Pair newly available features with lightweight graceful fallbacks unless a custom browser-support policy says otherwise.
- **Macro & micro layout resilience (`web.dev/learn/design`).** Combine page-level grids (macro) with intrinsic/container-aware components (micro). Query user/device capabilities via `prefers-color-scheme`, `prefers-reduced-motion`, `prefers-contrast`, `pointer`, and `hover`—never equate small screen = touch or large screen = mouse.
- **3-size body discipline & format-fit openings (`gemini-frontend-design`).** Use ≤2 font families (rely on `tabular-nums` before adding a 3rd monospace font) and ≤3 body font-size steps below the hero (4th allowed for dense tables/dashboards). Open workspaces/docs/feeds directly into live content; when a hero is earned, use full-width/full-bleed composition with ≤25 words, one primary CTA, and no bottom KPI strip.
- **Live accessibility verification.** Pair these preventive rules with **`a11y-debugging`** for Chrome DevTools MCP audits, Lighthouse triage, accessibility tree inspection, tap-target sizing, and keyboard-trap checks.
