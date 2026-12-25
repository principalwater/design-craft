# Motion & Performance Cheatsheet

Synthesized from `emilkowalski/skills`, `affectui`, and Apple motion documentation.

## CSS Tokens (Drop-In Baseline)

```css
:root {
  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --ease-sheet: cubic-bezier(0.32, 0.72, 0, 1);
  --dur-fast: 120ms;
  --dur-base: 180ms;
  --dur-sheet: 260ms;
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

## Quick Fixes Table

| Symptom | Fix |
| --- | --- |
| Dropdown/sheet feels sluggish | Use `var(--ease-out)` or `var(--ease-sheet)` under 300ms; never `ease-in` |
| Popover grows from wrong corner | Set `transform-origin` at the trigger; modals stay centered |
| Button feels dead on tap | Add `:active { transform: scale(0.97); }` with `transition: transform 100ms var(--ease-out)` |
| Animation stutters on mobile | Animate `transform` / `opacity` only; remove `transition: all` |
| Numeric badge/timer jitters | `font-variant-numeric: tabular-nums` |
| Gradient fade shows hard seam | Use eased multi-stop gradient stops |
| Blur lags scrolling | Cap animated `blur()` <20px; isolate blur to static floating chrome |
| Abrupt content swap | Optional brief opacity fade or `filter: blur(2px)` (skipped under reduced motion) |
| Long list drops frames | Virtualize or paginate (>50 items) |
| Element shifts 1px on start | Add `will-change: transform` only on the moving layer |
| Stuck hover on touch screen | Gate hover rules behind `@media (hover: hover) and (pointer: fine)` |
