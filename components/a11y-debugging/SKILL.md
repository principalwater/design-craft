---
name: a11y-debugging
description: Accessibility debugging and auditing workflows using Chrome DevTools MCP, accessibility tree snapshots, Lighthouse audits, keyboard/focus traps, tap targets, contrast checks, and web.dev responsive a11y guidance.
---

# Accessibility Debugging

Synthesized from `ChromeDevTools/chrome-devtools-mcp` (`skills/a11y-debugging`, BSD-3-Clause) and cross-referenced with `web.dev/learn/design` (CC-BY-4.0) and `GoogleChrome/modern-web-guidance` (Apache-2.0).

Use [references/devtools-snippets.md](references/devtools-snippets.md) for ready-to-run `evaluate_script` audit snippets.

## Core Principles

- **Accessibility tree is truth.** Visually hiding (`opacity: 0`) leaves elements exposed to assistive tech, whereas `display: none` or `aria-hidden="true"` removes them. Always inspect the accessibility tree snapshot (`take_snapshot`) alongside the DOM.
- **Page targeting.** Page-scoped Chrome DevTools MCP tools (`take_snapshot`, `list_console_messages`, `evaluate_script`, `press_key`, `take_screenshot`, `lighthouse_audit`) require a `pageId` from `list_pages` or `new_page`.
- **Lean reference lookup.** For deep web.dev guidance, append `.md.txt` to article URLs (e.g. `https://web.dev/articles/accessible-tap-targets.md.txt`) to read clean Markdown.

## 8-Step Audit Workflow

1. **Automated baseline (`lighthouse_audit`).** Run with `mode: "navigation"`. Never read the entire `report.json` line-by-line; filter only failing audits (`score !== null && score < 1`) with `jq` or Node to extract `id`, `title`, `selector`, and `snippet`.
2. **Browser native issues.** Call `list_console_messages` with `types: ["issue"]` and `includePreservedMessages: true` to catch missing labels, invalid ARIA, and load-time violations immediately.
3. **Semantics & heading order.** Inspect `take_snapshot` for logical `h1`–`h6` hierarchy, landmarks, and DOM-to-visual reading order (compare against `take_screenshot` for CSS reorder/float/absolute traps).
4. **Labels, forms & text alternatives.** Confirm every interactive element has an accessible name (no unlabeled icon buttons), every `<img>` has meaningful `alt` (or `alt=""` if decorative), and run the orphaned-input snippet.
5. **Focus & keyboard navigation.** Step with `press_key` (`"Tab"` / `"Shift+Tab"`), re-run `take_snapshot`, and confirm the focused node matches expectations. Verify modals trap focus, close on `Escape`, and restore focus to their trigger.
6. **Tap targets & pointer independence.** Measure bounding boxes with the tap-target snippet: aim for **≥48×48px** with spacing per web.dev mobile/touch guidance (≥44px hard floor, ≥24px desktop minimum). Ensure pointer/hover/drag actions have touch and keyboard equivalents (`web.dev/learn/design` interaction module).
7. **Color contrast.** Run the contrast snippet for WCAG AA (**≥4.5:1** normal text, **≥3:1** large text/UI boundaries). On gradients, glass layers, or photography, verify visually via `take_screenshot` or inject `axe-core` for full composited checks.
8. **Global document checks.** Verify `<html lang>`, `<title>`, viewport meta (never disable zoom with `user-scalable=no` or `maximum-scale=1`), and `prefers-reduced-motion` handling.

## Cross-References

- **`web-guidelines`** — preventive semantic HTML, forms, safe areas, focus styles, and `modern-web-guidance` Baseline checks
- **`design-systems`** — semantic contrast pairings and Light/Dark token parity
- **`motion-craft`** — honoring `prefers-reduced-motion` without breaking state feedback
