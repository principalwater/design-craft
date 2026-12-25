---
name: anti-slop
description: Detect and eliminate generic AI design slop across conceptual, structural, and visual layers while respecting real domain truth and existing design systems. Use for new briefs, UI critiques, or polish passes.
---

# Anti-Slop

AI slop is statistical convergence toward average templates—not a single bad color. Fix the **deepest broken layer first**, and replace generic defaults with specific product truth rather than a knee-jerk banlist.

See [references/slop-taxonomy.md](references/slop-taxonomy.md) for pattern IDs and remediations.

## 1. Choose the Right Mode

- **Mode A — Pre-Generation Brief:** Before coding a new UI without a style brief, pin down 5 concrete specifics (subject/audience, surface mode, core claim/task, color/type anchor, and what to avoid). For internal tools, focus mainly on task clarity and real data assets.
- **Mode B — Post-Generation Audit:** When reviewing an existing UI, screenshot, or code file, scan Conceptual → Structural → Visual layers and report only genuine hits. A clean audit is a valid outcome.
- **Mode C — Iterative Polish:** When structure is accepted, inventory assets and upgrade weak/data-poor elements to real, high-signal detail. Do not pad with decorative borders, badges, or shadows.

## 2. Fix Deepest Layer First

1. **Conceptual (Layer 3):** Hollow claims, verb slop (`seamlessly`, `unlock`, `supercharge`, `empower`), invented metrics, abstract fake demos, missing empty/error states. *If Layer 3 fails, restyling is cosmetic.*
2. **Structural (Layer 2):** Reflexive SaaS hero + 3-box feature grid + logo soup + bento filler + 4-KPI-card row inside operational tools. Fix composition before repainting.
3. **Visual (Layer 1):** Default purple/indigo gradient washes, gradient headline fills, `rounded-2xl` everywhere, ubiquitous glow shadows, decorative blobs, floating glass cards in content, Unicode emoji replacing real icons.

## 3. Operational UI Restraint Defaults

Apply when the brief leaves an axis open:
- Solid, quiet navigation chrome (fixed sidebar ~240–260px with 1px border on desktop; rail on tablet; bottom bar on phone).
- Content containers: subtle 1px border, restrained radius (8–12px), minimal offset shadow (`0 2px 8px`), never nested cards inside cards.
- Controls: 6–10px radius, solid fills or clean hairline borders—no pill spam, no gradient buttons.
- Strict 4/8/12/16/24/32px spacing scale; single clean sans family + mono for data/code only.
- Delete before rewriting: remove redundant subtitles, repeated counts (`All 8`), eyebrow `<small>` labels above headings, one-sided colored accent bars on rounded boxes, and decorative `::before` status dots.
- No hover `translateX` on nav items, no hover `scale` on cards, no zero-offset colored halos.

## 4. Specificity Over Negation

Banning one default just shifts convergence to another (ban Inter → Space Grotesk; ban cream+terracotta → black+acid-green). Always state **what replaces it and why** in terms of the user's real task and data.
