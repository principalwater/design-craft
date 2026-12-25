# Chrome DevTools MCP Accessibility Snippets

Adapted from `ChromeDevTools/chrome-devtools-mcp` (`skills/a11y-debugging/references/a11y-snippets.md`, BSD-3-Clause) and cross-referenced with `web.dev/learn/design`.

## 1. Extract Failing Lighthouse Audits

Run against the `report.json` path returned by `lighthouse_audit` instead of loading the entire report:

```bash
node -e "const r=require('<path/to/report.json>'); Object.values(r.audits).filter(a=>a.score!==null && a.score<1).forEach(a=>console.log(JSON.stringify({id:a.id, title:a.title, items:a.details?.items})))"
```

## 2. Find Orphaned Form Inputs (`evaluate_script`)

```js
() =>
  Array.from(document.querySelectorAll('input, select, textarea'))
    .filter(i => {
      if (i.type === 'hidden') return false;
      const hasAria =
        i.getAttribute('aria-label') || i.getAttribute('aria-labelledby');
      return i.labels?.length === 0 && !hasAria;
    })
    .map(i => ({
      tag: i.tagName,
      id: i.id,
      name: i.name,
      placeholder: i.placeholder,
    }));
```

## 3. Measure Tap Target Size (`evaluate_script`)

Pass an element's `uid` from `take_snapshot` as the argument:

```js
el => {
  const rect = el.getBoundingClientRect();
  return {width: Math.round(rect.width), height: Math.round(rect.height)};
};
```

Targets: ≥48×48px ideal touch target (web.dev), ≥44×44px mobile floor, ≥24×24px desktop floor.

## 4. Check Color Contrast (`evaluate_script`)

Quick RGB luminance check (approximates opaque backgrounds only; use `take_screenshot` or `axe-core` over gradients, glass, or imagery):

```js
el => {
  function getRGB(str) {
    const m = str.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)/);
    return m ? [+m[1], +m[2], +m[3]] : [255, 255, 255];
  }
  function lum(r, g, b) {
    const a = [r, g, b].map(v => {
      v /= 255;
      return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    });
    return a[0] * 0.2126 + a[1] * 0.7152 + a[2] * 0.0722;
  }
  const s = window.getComputedStyle(el);
  const l1 = lum(...getRGB(s.color));
  const l2 = lum(...getRGB(s.backgroundColor));
  const ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  return {color: s.color, bg: s.backgroundColor, contrastRatio: ratio.toFixed(2)};
};
```

## 5. Global Page Checks (`evaluate_script`)

```js
() => ({
  lang: document.documentElement.lang || 'MISSING',
  title: document.title || 'MISSING',
  viewport: document.querySelector('meta[name="viewport"]')?.content || 'MISSING',
  reducedMotion: window.matchMedia('(prefers-reduced-motion: reduce)').matches
    ? 'Enabled'
    : 'Disabled',
});
```

## 6. Responsive A11y Cross-Check (`web.dev/learn/design`)

- Media features: test `prefers-reduced-motion`, `prefers-color-scheme`, `prefers-contrast`, and `forced-colors`.
- Interaction modes: never assume small screen = touch or large screen = mouse; check `pointer` / `hover` media features.
- Internationalization: preserve logical CSS properties (`margin-inline`, `padding-block`) and verify `dir="rtl"` resilience.
