---
name: design-systems
description: Design system architecture, plain-text DESIGN.md authoring, semantic CSS custom property tokens, accessible Light/Dark color pairing, type scales, spacing systems, and component state completeness.
---

# Design Systems

Turn visual intent into a small, deterministic token system that stays coherent across every screen, viewport, and theme. See [references/token-template.md](references/token-template.md) for a neutral Light & Dark starter.

## 1. Plain-Text `DESIGN.md` Pattern

Synthesized from `VoltAgent/awesome-design-md`:
- Keep one concise `DESIGN.md` at project root capturing concrete **color tokens, type scale, spacing, radii, elevation, and component anatomy** rather than vague mood words.
- Pick **one coherent visual archetype** adapted to the product domain. Never mash together conflicting brand styles.
- Encode real contrast pairings and surface roles so agents reuse tokens instead of inventing ad-hoc hex values.

## 2. Master + Overrides Token Architecture

Synthesized from `ui-ux-pro-max-skill` and `affectui`:
- Define **semantic roles**, never raw palette names, inside components:
  - Grounds & surfaces: `--bg`, `--surface`, `--surface-elevated`, `--surface-sunken`
  - Chrome (floating only): `--glass-bg`, `--glass-border`
  - Ink: `--text`, `--text-secondary`, `--text-muted`
  - Lines: `--border`, `--border-strong`
  - Accent: single `--accent`, `--accent-hover`, `--accent-subtle`, `--accent-contrast`
  - Status (semantic only): `--ok`, `--warn`, `--danger` with tinted surfaces and accessible text contrast
- Honor an explicit user theme choice (`Light` / `Dark` / `System`) over `prefers-color-scheme`; default to system preference when unset.

## 3. Typography, Spacing & Geometry Scales

- **Font families:** 1 primary sans family (`system-ui` or a deliberately loaded sans) + 1 monospace family strictly for code, SQL, IDs, and tabular telemetry.
- **Type scale:** 3 primary body/UI steps (differentiate with weight and color) plus optional 4th compact step for dense data tables. Keep primary above-the-fold text ≥13px (`14–16px` body; `≥16px` on mobile form inputs).
- **Spacing grid:** strict `4 / 8 / 12 / 16 / 24 / 32px` scale (`8dp` baseline).
- **Radii:** concentric (`child ≤ parent`). Controls `6–10px`, cards/panels `8–12px`, floating sheets `16–20px` top corners, modals `14–16px`.
- **Elevation:** crisp 1px semi-transparent borders paired with soft offset shadows (`0 2px 8px` low, `0 12px 32px` floating). Zero-offset colored glows banned.

## 4. State Completeness Contract

Every reusable component defines explicit styling and behavior for:
- Default, hover (pointer devices only), active (`scale(0.97)` on buttons), `:focus-visible`, disabled
- Loading (layout-matched skeleton or calm spinner), empty (clear next action), running, error (concrete recovery), and dark/light parity
