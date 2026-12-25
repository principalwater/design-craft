# M3 Breakpoint & Adaptive PWA Matrix

Attribution: Material Design 3 layout documentation by Google LLC (CC BY 4.0).  
Canonical source: `https://m3.material.io/foundations/layout/canonical-examples/overview`

## Pragmatic Web / PWA Mapping

| Viewport Tier | Width Range | Navigation Pattern | Drawer / Inspector Behavior | Touch Target Floor |
| --- | --- | --- | --- | --- |
| Mobile (Compact) | `< 768px` | Bottom Tab Bar (≤5 primary items + overflow sheet) + compact sticky top bar | Slide-up bottom sheet (`max-height: 85dvh`, backdrop + Escape + drag handle) | `44×44px` |
| Tablet (Medium) | `768px – 1023px` | Compact Navigation Rail or collapsible drawer | Slide-over side sheet or 2-pane List-Detail where concise | `44×44px` |
| Desktop (Expanded+) | `>= 1024px` | Fixed sidebar (`240–260px`, 1px border-right) | Persistent side-by-side Supporting Pane / Detail Inspector | `28–36px` |

## CSS Skeleton

```css
/* Mobile-first default (Compact) */
.app-shell {
  display: grid;
  grid-template-rows: auto 1fr auto;
  min-height: 100dvh;
  padding-bottom: env(safe-area-inset-bottom);
}

.workspace-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 16px;
  padding: 16px;
}

.bottom-nav {
  position: sticky;
  bottom: 0;
  padding: 6px 8px calc(6px + env(safe-area-inset-bottom));
}

/* Tablet (Medium) */
@media (min-width: 768px) {
  .workspace-grid {
    gap: 24px;
    padding: 24px;
  }
}

/* Desktop (Expanded+) */
@media (min-width: 1024px) {
  .app-shell {
    grid-template-columns: 248px minmax(0, 1fr);
    grid-template-rows: 1fr;
    padding-bottom: 0;
  }

  .bottom-nav {
    display: none;
  }

  .supporting-pane-layout {
    display: grid;
    grid-template-columns: minmax(0, 1fr) 340px;
    gap: 24px;
  }
}
```
