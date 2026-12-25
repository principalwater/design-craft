---
name: visual-storytelling
description: Subtractive research visuals, editorial pacing, native HTML/Markdown tables, crisp inline SVG charts/timelines/flows, direct labeling, and rigorous visual QA.
---

# Visual Storytelling

Synthesized from `google-gemini/demolab` (`research-visuals` and `gemini-frontend-design`). Turn verified facts and data into calm, high-signal visuals by **starting unboxed at full scale** and removing every mark that does not carry meaning.

See [references/chart-and-diagram-rules.md](references/chart-and-diagram-rules.md) for SVG/HTML craft rules and audit checks.

## 1. Choose the Right Medium

- **Tables and spec matrices:** Always use native HTML or Markdown tables—never rasterized PNGs.
- **Exact charts, timelines, architecture & lineage flows:** Author clean HTML with inline CSS/SVG (self-contained, no external CDN URLs). Render at 2× when PNG export is needed.
- **Spatial/editorial storytelling:** Use 0 visuals on prose-only answers; add visuals only where comparison, structure, or trend is genuinely faster to read visually than in text.
- **Never duplicate:** Do not plot the exact same tiny dataset twice in adjacent table + chart unless the visual reveals shape, trend, or anomaly that raw rows hide.

## 2. Subtractive Surface & Palette

- One uniform flat ground across visuals and page (`#FFFFFF` light, `#F5F5F7` soft neutral, or matte `#0B0D11` dark keynote). Avoid warm beige/cream washes.
- Neutral grays carry supporting structure; **one restrained accent** highlights the focal takeaway (add a second hue only when multi-series comparison genuinely requires it, checking color-blind distinctness).
- Separate groups with whitespace or quiet 1px hairlines (`#D8DCE0` light / subtle low-alpha white dark). Cut card boxes, tinted trays, drop shadows, gradients, subtitles, all-caps kickers, decorative pills, and figure-number chrome.

## 3. Typography & Direct Labeling

- Plain sans-serif with `font-variant-numeric: tabular-nums` on every axis tick, bar value, and table number; monospace strictly for literal code/identifiers.
- At most one concise, declarative sentence-case title describing the takeaway—not a vague topic label.
- Label bars, lines, endpoints, and graph nodes **directly**; avoid detached legends when direct labels fit. Put a thin solid ground halo behind text that crosses a gridline or connector.
- Use aligned small multiples instead of misleading dual Y-axes. Keep axis ticks uniform unless explicitly labeled log or broken.
- Pair raw numbers beside multipliers (`2.4× (14 ms vs 34 ms)`), avoid buzzwords, raw slugs, and em-dash clutter.

## 4. Visual QA Pass

1. Run a subtraction pass: delete redundant lines, borders, ticks, and legends; enlarge the subject.
2. Verify spelling, units, arrow directions, endpoint labels, clipping, contrast, and exact numeric match to source data.
3. Verify both Light and Dark themes (and mobile scaling where responsive).

## Cross-References

- **`generative-media`** — Nano Banana 3 cutouts/layer decomposition/editable SVGs, Veo 3.1 video transitions, and 2.5D parallax scenes when bespoke art genuinely beats plain SVG/tables
- **`design-systems`** — exact `DESIGN.md` HEX tokens, hue-shifted accents, and consistent silhouette/contour geometry
