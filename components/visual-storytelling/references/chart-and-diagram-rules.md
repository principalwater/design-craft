# Chart, Diagram & Research Visual Rules

Synthesized from `google-gemini/demolab` (Apache-2.0).

## Inline SVG Precision Rules

- Always declare explicit `viewBox` and preserve aspect ratio (`width: 100%; height: auto;` inside responsive wrappers).
- Match stroke weights consistently across nodes, connectors, and arrowheads; keep arrows pointed unambiguously toward data flow direction.
- Use `<text>` with `font-variant-numeric: tabular-nums`, proper Unicode subscripts/superscripts, and `paint-order: stroke; stroke: var(--bg); stroke-width: 4px;` for crisp halos wherever labels cross lines.
- Ensure keyboard/screen-reader accessibility: `role="img"`, concise `aria-label` summarizing the takeaway, and `<title>` on meaningful standalone charts; `aria-hidden="true"` on purely decorative icons.

## Data Visualization Guardrails

| Anti-Pattern | Better Choice |
| --- | --- |
| Dual Y-axes with mismatched scales | Aligned small multiples sharing a common X-axis |
| 3D bars, exploded pies, heavy shadows | Flat horizontal bars or dot plots sorted by value |
| Detached legend forcing eye ping-pong | Direct end-of-line or end-of-bar labels |
| Rainbow series palette | Neutral gray peers + 1 focal accent (or color-blind-safe Okabe-Ito pair) |
| Truncated bar chart baseline | Start bar lengths at `0` (mark explicit broken/zoomed axis on line charts if needed) |
| Clipped long category labels on X-axis | Switch to horizontal bars so labels read naturally left-to-right |
| Screenshot/PNG table | Native semantic `<table>` with `<th>` scope, right-aligned `tabular-nums` |

## Interactive Graph / Lineage Canvas Ergonomics

- Provide explicit **Zoom In / Zoom Out / Reset View / Fit** buttons alongside pointer/touch pan & pinch-zoom.
- On mobile, avoid trapping vertical page scroll unless the canvas is intentionally active or expanded; show a concise hint or focus toggle.
- Clicking or tapping a node opens a lightweight detail sheet/inspector rather than cramming paragraphs inside tiny SVG boxes.
