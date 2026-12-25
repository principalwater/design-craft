# Web Interface Audit Checklist

Derived from `vercel-labs/web-interface-guidelines`, `anthropics/skills` (`frontend-design`), `pbakaus/impeccable`, `ui-ux-pro-max-skill`, and `google-gemini/demolab`.

## Pass 1 — Structure & Accessibility
- [ ] Single `<h1>` and hierarchical `<h2>`–`<h6>`; skip-to-content link present where nav is complex.
- [ ] All interactive controls are native `<button>`/`<a>`/`<input>` elements with accessible names.
- [ ] Tab order matches visual order; `:focus-visible` ring is high-contrast and never clipped.
- [ ] Drag, pinch, or swipe interactions have tap/click and keyboard alternatives.
- [ ] Polite `aria-live` region announces async status, toast feedback, and inline form errors.
- [ ] Redundant status cues: never communicate health/error by color alone.

## Pass 2 — Layout & Resilience
- [ ] Checked at Mobile (~390px), Tablet (~768–820px), Desktop (~1280–1440px), and wide zoom.
- [ ] Long unbroken strings, empty arrays, and dense tables do not break card/row geometry.
- [ ] No nested scroll traps; `min-w-0` on flex/grid text containers.
- [ ] Images and media reserve explicit dimensions to prevent CLS.
- [ ] Body measure capped around 65–75ch; no `<13px` primary text above the fold.

## Pass 3 — Theme & Browser Surfaces
- [ ] `color-scheme` matches active Light/Dark theme; `<meta name="theme-color">` updated dynamically.
- [ ] `::selection`, `caret-color`, scrollbars, underline offsets, and focus rings match palette.
- [ ] Contrast verified ≥4.5:1 for body/placeholder text, ≥3:1 for large headings and UI boundaries.
- [ ] `translate="no"` on brand names, SQL/code tokens, and literal identifiers.

## Pass 4 — Content & Performance
- [ ] Copy uses active voice, sentence case, proper `…`, and concrete recovery steps.
- [ ] Relative timestamps switch to absolute dates after ~7 days.
- [ ] Large lists (>50 rows) virtualized or paginated; critical styles avoid unnecessary reflows.
- [ ] Security-sensitive endpoints/data are never cached or echoed into raw `innerHTML`.
