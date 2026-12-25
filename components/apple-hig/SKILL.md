---
name: apple-hig
description: Apple Human Interface Guidelines layout, Liquid Glass material separation, safe areas, Dynamic Type, native macOS/iOS/iPadOS ergonomics, SF Symbols weight harmony, and Xcode documentation pointers.
---

# Apple HIG & Liquid Glass

Distilled engineering principles from Apple's Human Interface Guidelines (`layout`, `materials`, `motion`, `typography`, `color`, `accessibility`), Apple Design resources, and local Xcode `AdditionalDocumentation`. Reference links and local paths live in [references/liquid-glass-and-ergonomics.md](references/liquid-glass-and-ergonomics.md).

## 1. Liquid Glass Layer Rule (Critical)

- **Controls & navigation ONLY:** Apply Liquid Glass (translucent blur + subtle specular edge + luminosity adjustment) exclusively to the floating functional layer—tab bars, sidebars, toolbars, floating action controls, and transient sheets/popovers.
- **NEVER in the content layer:** Do not place glassmorphic cards across scrolling content, tables, articles, or dashboard data panels. Use crisp opaque surfaces or standard subtle fills beneath the chrome so text stays sharp and hierarchy stays unambiguous.
- **Two variants:**
  - `regular` (default): frosted blur + adaptive luminosity for controls/bars with text or busy content underneath.
  - `clear`: high translucency only over rich media (photos/video); add a dark dimming layer (~35% opacity) if underlying media is bright.
- **Accessibility fallback:** Always support `prefers-reduced-transparency` / Reduce Transparency and Increase Contrast by degrading translucent chrome to solid opaque surfaces with crisp hairline borders.

## 2. Hierarchy, Grouping & Layout Guides

- Place primary context and actions near the top and leading edge; align edges strictly for scannability.
- Group related items with generous negative space before adding separators or container boxes.
- Indentation communicates subordination; progressive disclosure keeps primary screens calm and focused.
- Respect readable width guides for prose (65–75ch) even on wide desktops.

## 3. Size Classes, Safe Areas & Ergonomics

- Design around **compact** vs **regular** horizontal and vertical size classes, split-screen multitasking, window resizing, and RTL mirroring.
- Honor all safe areas: Dynamic Island, status bar, home indicator, toolbars, tab bars (`env(safe-area-inset-*)` + `viewport-fit=cover` on web/PWA).
- **Touch targets:** minimum `44×44pt/px` on iOS/iPadOS/mobile web; generous spacing between destructive and primary controls.
- **macOS ergonomics:** avoid anchoring critical primary controls strictly at the very bottom window edge where they can drift out of view; keep top content clear of camera housings.
- **Typography & Dynamic Type:** scale smoothly with system text size settings, maintain optical weight harmony between icons/SF Symbols and adjacent text, and test with longest/widest labels.

## 4. Platform-Native Interaction Feel

- Direct 1:1 manipulation during drag/pan/pinch; smooth interruptible deceleration on release.
- Clear visual separation between actionable controls and static labels.
- Consistent light & dark appearance with adaptive semantic colors rather than hardcoded black/white.
- Layered app icons with clean ~10% safe padding and sharp silhouette contrast at small home-screen sizes.
