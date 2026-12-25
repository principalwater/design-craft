---
name: material-layouts
description: Material Design 3 canonical layouts (List-Detail, Supporting Pane, Feed), five window width breakpoints, adaptive navigation switching (Bottom Bar, Rail, Drawer), and PWA phone/tablet/desktop layout recipes.
---

# Material 3 Canonical Layouts

Synthesized from Google Material Design 3 canonical layout guidance (CC BY 4.0). See [references/breakpoint-matrix.md](references/breakpoint-matrix.md) for CSS media-query and PWA recipes.

## 1. Five Window Width Breakpoints

| Class | Width (px/dp) | Panes | Navigation Chrome | Margin / Gutter |
| --- | --- | --- | --- | --- |
| **Compact** | `< 600` | 1 pane | Bottom Navigation Bar (or modal drawer) | `16px` / `16px` |
| **Medium** | `600–839` | 1 pane (opt. 2 low-density) | Collapsed Navigation Rail | `24px` / `24px` |
| **Expanded** | `840–1199` | 1–2 panes | Navigation Rail or Standard Drawer | `24px` / `24px` |
| **Large** | `1200–1599` | 1–2 panes | Expanded Rail / Standard Drawer | `24px` / `24px` |
| **Extra-large** | `>= 1600` | 1–3 panes | Standard Drawer + multi-pane | `24px` / `24px` |

When pairing with pragmatic web breakpoints (Mobile `<768px`, Tablet `768–1023px`, Desktop `≥1024px`), preserve the exact same pane-collapse progression: bottom bar → rail/drawer → persistent sidebar + dual pane.

## 2. Three Canonical Layouts

### List-Detail
Use for collections paired with an inspector or reader (assets + detail, pipelines + run logs, memory list + document).
- **Compact:** 1 pane at a time. Selection opens detail view or slide-up sheet with explicit back/close control.
- **Medium:** 1 pane by default; optional 2-pane only for compact, scannable lists.
- **Expanded+:** Simultaneous side-by-side list (fixed ~320–412px) and flexible detail pane.

### Supporting Pane
Use for a primary workspace plus contextual helper (SQL editor + schema browser, lineage canvas + node inspector, document + outline).
- **Compact / Medium:** Move supporting pane into a toggleable bottom sheet or drawer so the primary workspace keeps full width.
- **Expanded+:** Anchor supporting pane beside primary canvas (fixed ~280–400px or resizable via divider).

### Feed
Use for browsable overview tiles or dashboards.
- **Compact:** 1 column (or tight 2-column for compact visual tiles).
- **Medium–XL:** Responsive grid (`repeat(auto-fit, minmax(..., 1fr))`) scaling column count while keeping readable card measure.

## 3. Adaptive State & Spacing Rules

- Build spacing on an `8dp` grid (`4dp` half-step for tight internal alignment).
- Preserve active selection, filters, scroll position, and unsaved editor text when resizing across breakpoints.
- Never hide core navigation or primary actions behind gesture-only triggers—always provide visible buttons and keyboard shortcuts.
