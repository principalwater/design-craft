# Slop Taxonomy & Remediation Guide

Synthesized from `design-anti-slop`, `no-slop-ui`, `taste-skill`, and `impeccable`.

## Layer 3 — Conceptual (Fix First)

| Pattern | Signal | Remediation |
| --- | --- | --- |
| Empty headline / filler copy | "Operational clarity without the clutter", "Build the future of…" | Name the exact task, entity, or result in plain language. |
| Verb slop | `seamlessly`, `empower`, `unlock`, `elevate`, `supercharge` | Use concrete verbs (`query`, `inspect`, `approve`, `compare`). |
| Invented stats / demo theater | Fake charts, placeholder `99.98%`, lorem ipsum metrics | Wire real data or show an honest empty/setup state. |
| Missing functional states | Happy path only | Add loading, empty, sparse, error-with-recovery, and disabled states. |

## Layer 2 — Structural (Fix Second)

| Pattern | Signal | Remediation |
| --- | --- | --- |
| Marketing scaffold inside a tool | Hero banner + 3-box grid on an operational app | Open directly inside the working view/task with controls beside results. |
| Default 4-KPI-card row | Four equal boxes with big number + tiny label | Group metrics inline at reading size; keep KPI tiles only when each drives a decision. |
| Nested cards | Bordered card inside bordered card inside tinted tray | Flatten to one container level; use spacing and hairline dividers inside. |
| Identical desktop-shrunk mobile | 4 columns squeezed into 390px with tiny hit targets | Recompose into M3/HIG mobile layout: bottom bar, single pane, slide-up sheets. |
| Unnecessary modals | Modal for info that fits inline | Use inline expansion or non-blocking inspector pane; reserve modals for protected focus. |

## Layer 1 — Visual (Fix Last)

| Pattern | Signal | Remediation |
| --- | --- | --- |
| Gradient / neon defaults | Purple/indigo washes, gradient text, glowing halos | Neutral flat ground + single restrained accent + crisp contrast. |
| Uniform rounded-2xl | Same large radius on outer panels, cards, badges, buttons | Concentric radii: `child ≤ parent`; 8–12px cards, 6–10px controls. |
| Eyebrow / kicker labels | Tracked ALL-CAPS `<small>` above headings | Delete the kicker; let the heading and spacing carry hierarchy. |
| One-sided accent bars | Thick colored left border on rounded card | Use full hairline border, subtle tint, or leading icon/status badge. |
| Fake iconography | Emoji/Unicode symbols (`🚀`, `⚡`, `✓`) as UI icons | Author uniform-stroke inline SVGs or a single icon set (`aria-hidden="true"`). |
| Decorative separators | `A · B · C` or spaced `WORD — fragment` everywhere | Group with whitespace, alignment, or concise label-value pairs. |
