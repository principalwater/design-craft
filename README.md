# design-craft

A modular, MIT-licensed, multi-harness UI/UX design plugin synthesizing 14 curated upstream sources into 8 lean, individually toggleable skills.

Works natively across **Antigravity (AGY)**, **Claude Code**, **Codex**, and **Pi** from a single repository.

## Components

| Component | Purpose |
| --- | --- |
| `design-taste` | Core router, house taste doctrine, hierarchy, restraint, and review checklist |
| `web-guidelines` | Web interface guidelines, semantics, forms, keyboard/focus, and layout craft |
| `anti-slop` | Eliminating generic AI visual clichés, neon gradients, and cluttered card grids |
| `motion-craft` | Spring physics, transitions, micro-interactions, and `prefers-reduced-motion` |
| `design-systems` | Token architecture, palettes, typography scales, and reusable UI recipes |
| `apple-hig` | Apple HIG layout, Liquid Glass materials, spacing, and native ergonomics |
| `material-layouts` | Material 3 canonical layouts and adaptive phone/tablet/desktop breakpoints |
| `visual-storytelling` | Data narratives, editorial pacing, diagrams, and research visuals |

Active skills live in `skills/<component>` as relative symlinks pointing to `../components/<component>`.

## Install

```bash
./bin/design-craft install
```

Select specific harnesses:

```bash
./bin/design-craft install --harnesses agy,codex,claude,pi
```

- **Antigravity**: symlinks `~/.gemini/config/plugins/design-craft` to this repository (never edits `~/.gemini/config/config.json`).
- **Pi**: adds this repository path to `~/.pi/profiles/personal/settings.json` under `"packages"` without altering unrelated packages.
- **Claude Code**: registers the repository marketplace and installs `design-craft@design-craft` via `claude plugin`.
- **Codex**: registers the repository marketplace and installs `design-craft@design-craft` via `codex plugin`.

## Enable / Disable Components

```bash
./bin/design-craft list
./bin/design-craft disable visual-storytelling
./bin/design-craft enable visual-storytelling
```

Local toggle state is stored in gitignored `config.local.json`. For harnesses that symlink or reference the repo directly (Antigravity, Pi), toggles take effect on the next discovery cycle. For harnesses that snapshot into a plugin cache (Claude Code, Codex), re-run `./bin/design-craft install --harnesses claude,codex` after changing enabled components or syncing references.

## Upstream Sync & Drift Checks

All 14 upstream sources are declared in `upstream.json` and pinned in `UPSTREAM_LOCK.json`.

```bash
# Check lockfile drift without modifying files
./bin/design-craft sync --check

# Update git caches, re-fetch web docs, and refresh UPSTREAM_LOCK.json
./bin/design-craft sync

# Scope to one component
./bin/design-craft sync --component motion-craft --check
```

Override the local upstream cache directory with `DESIGN_CRAFT_CACHE_DIR` (defaults to `/Volumes/t7_ssd/build-cache/design-craft-upstreams`).

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE). Upstream attributions and licenses are documented in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
