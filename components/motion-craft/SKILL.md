---
name: motion-craft
description: High-craft interaction motion, spring/easing rules, compositor-only performance, gestures and bottom sheets, AI/agent run UI states, and prefers-reduced-motion handling.
---

# Motion Craft

Motion should clarify spatial cause-and-effect, acknowledge input immediately, and stay invisible when idle. See [references/motion-cheatsheet.md](references/motion-cheatsheet.md) for curves and perf checks.

## 1. Timing & Easing Principles

- **Operational micro-transitions:** 100–200ms `ease-out` on `opacity`/`color`/`background-color`/`border-color`.
- **Popovers, menus, drawers, sheets:** `ease-out` under 300ms (never `ease-in` on entrances—it feels sluggish). Set `transform-origin` at the trigger for popovers; center for modals.
- **Tactile press feedback:** subtle `transform: scale(0.97)` on `:active` for buttons/chips; avoid hover `scale` or hover `translateX` on dense operational cards/nav rows.
- **Interruptible:** transitions must respond cleanly mid-flight when a user reverses direction, clicks again, or presses `Escape`.

## 2. Compositor-Only Performance

- Animate `transform` and `opacity` only (never `width`, `height`, `top`, `left`, `margin`, or `padding`).
- Never write `transition: all` — list exact properties explicitly.
- Keep animated `blur()` under 20px and avoid layering large `backdrop-filter` animations on scrolling lists.
- Apply `will-change: transform` only to elements confirmed to shift/stutter during active motion.
- Use `flex-shrink: 0` on icons/avatars and explicit dimensions on media so transitions never trigger layout shift.

## 3. Gestures, Sheets & Touch Pan/Zoom

- Track pointer drag 1:1 while dragging; disable text selection during drag.
- Bottom sheets and drawers: slide on `transform: translateY(...)`, contain scroll with `overscroll-behavior: contain`, trap focus, dismiss on backdrop tap or `Escape`, and provide visible close/reset buttons alongside swipe/pinch gestures.
- Keep one smooth spring/deceleration curve on release; respect `prefers-reduced-motion: reduce` by jumping directly to end state or using a brief opacity crossfade.

## 4. AI & Agent Run State Motion

Synthesized from `affectui`:
- **One animated element per visual region.** Never run competing shimmer/pulse/spinner animations side by side.
- Sub-1s or optimistic updates: animate nothing.
- Waiting with no steps: calm single rolling indicator.
- Waiting with known layout: layout-matching skeleton (`shimmer`) rather than generic spinner.
- Active runs/traces: highlight real running step state cleanly; stop motion immediately on complete/error/cancel.
- Zero decorative ambient halos, pulsing dots, or idle bounce loops.

## 5. Mobile-Native Web Ergonomics

- Eliminate sticky `:hover` states with `@media (hover: hover)`.
- Set `-webkit-tap-highlight-color: transparent` and provide deliberate `:active` visual feedback.
- Handle viewport height cleanly with `dvh` and safe areas (`env(safe-area-inset-*)`).
- Prevent scroll chaining and pull-to-refresh glitches inside full-screen interactive canvases (pan/zoom lineage/graphs) using scoped `touch-action: none` with explicit zoom/reset controls.
