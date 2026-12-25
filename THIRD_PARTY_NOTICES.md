# Third-Party Notices

`design-craft` itself is licensed under the MIT License (see [LICENSE](LICENSE)). The distilled skills and reference guides synthesize design principles from the following 23 upstream source entries. Exact pinned commits and content hashes are recorded in [UPSTREAM_LOCK.json](UPSTREAM_LOCK.json).

No proprietary documentation or editorial articles are redistributed verbatim; reference-only sources are summarized strictly as original engineering guidance with links to the official source.

## Open-Source Git Upstreams

| ID | Repository | License | Attribution / Notes |
| --- | --- | --- | --- |
| `vercel-web-interface-guidelines` | https://github.com/vercel-labs/web-interface-guidelines | MIT | Copyright (c) 2025 Vercel Labs |
| `voltagent-awesome-design-md` | https://github.com/VoltAgent/awesome-design-md | MIT | Copyright (c) 2026 VoltAgent |
| `flohoeller-affectui` | https://github.com/flohoeller/affectui | MIT | Copyright (c) 2026 Florian Höller (adfects) |
| `prathameshagrawal-design-anti-slop` | https://github.com/prathameshagrawal/design-anti-slop | MIT | Copyright prathameshagrawal (MIT stated in upstream `README.md`; no standalone `LICENSE` file) |
| `pbakaus-impeccable` | https://github.com/pbakaus/impeccable | Apache-2.0 | Copyright pbakaus / Impeccable (see upstream `NOTICE.md` for extension dependency credits) |
| `nextlevelbuilder-ui-ux-pro-max-skill` | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | MIT | Copyright (c) 2024 Next Level Builder |
| `leonxlnx-taste-skill` | https://github.com/Leonxlnx/taste-skill | MIT | Copyright (c) 2026 Leonxlnx |
| `leostehlik-no-slop-ui` | https://github.com/LeoStehlik/no-slop-ui | MIT | Copyright (c) 2026 Leo Stehlik |
| `anthropics-skills-frontend-design` | https://github.com/anthropics/skills | Apache-2.0 | Anthropic (`skills/frontend-design/LICENSE.txt`; see upstream `THIRD_PARTY_NOTICES.md`) |
| `emilkowalski-skills` | https://github.com/emilkowalski/skills | MIT | Copyright (c) 2026 Emil Kowalski |
| `google-gemini-demolab` | https://github.com/google-gemini/demolab | Apache-2.0 | Copyright Google Gemini (`gemini-frontend-design`, `research-visuals`, `deep-research`, `nano-banana-parallax`) |
| `google-labs-code-design-md` | https://github.com/google-labs-code/design.md | Apache-2.0 | Copyright Google Labs (`docs/spec.md`, `PHILOSOPHY.md`, `examples/atmospheric-glass/DESIGN.md`) |
| `google-labs-code-stitch-extract-design-md` | https://github.com/google-labs-code/stitch-skills | Apache-2.0 | Copyright Google Labs (`plugins/stitch-design/skills/extract-design-md`) |
| `google-labs-code-stitch-enhance-prompt` | https://github.com/google-labs-code/stitch-skills | Apache-2.0 | Copyright Google Labs (`plugins/stitch-utilities/skills/enhance-prompt`) |
| `google-chrome-modern-web-guidance` | https://github.com/GoogleChrome/modern-web-guidance | Apache-2.0 | Copyright Google Chrome (`skills/modern-web-guidance`) |
| `chrome-devtools-mcp-a11y-debugging` | https://github.com/ChromeDevTools/chrome-devtools-mcp | BSD-3-Clause | Copyright 2026 The Chromium Authors (`skills/a11y-debugging`) |

## Official Documentation & Reference-Only Sources

| ID | Source | License | Attribution / Notes |
| --- | --- | --- | --- |
| `apple-hig-layout` | https://developer.apple.com/design/human-interface-guidelines/layout | Proprietary (Reference Only) | Copyright Apple Inc. Summarized principles only; linked official `.md` alternate used for local drift checks. |
| `apple-design-and-xcode-docs` | https://developer.apple.com/design/ | Proprietary (Reference Only) | Copyright Apple Inc. Summarized principles only; references local Xcode `AdditionalDocumentation`. |
| `material-3-canonical-layouts` | https://m3.material.io/foundations/layout/canonical-examples/overview | CC-BY-4.0 | Copyright Google LLC. Material Design 3 canonical layout guidance adapted and attributed under CC BY 4.0. |
| `web-dev-learn-design` | https://web.dev/learn/design | CC-BY-4.0 | Copyright Google LLC / web.dev contributors. Responsive design syllabus overview (`welcome.md.txt` tracked for drift checks); summarized principles only. |
| `google-cloud-nano-banana-guide` | https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana | Proprietary (Reference Only) | Copyright Google LLC. Summarized prompting frameworks only; no verbatim redistribution. |
| `google-cloud-veo-3-1-guide` | https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 | Proprietary (Reference Only) | Copyright Google LLC. Summarized prompting frameworks only; no verbatim redistribution. |
| `google-design-ai-era-identity` | https://design.google/library/google-ai-era-visual-identity | Proprietary (Reference Only) | Copyright Google LLC. Summarized visual-identity principles only; no verbatim redistribution. |

## License Compliance Notes

- **Apache-2.0:** Modifications to ideas from `pbakaus/impeccable`, `anthropics/skills` (`frontend-design`), `google-gemini/demolab`, `google-labs-code/design.md`, `google-labs-code/stitch-skills`, and `GoogleChrome/modern-web-guidance` consist of synthesis and condensation into concise, original Markdown guides tailored for multi-harness agent context budgets.
- **BSD-3-Clause:** `ChromeDevTools/chrome-devtools-mcp` (`skills/a11y-debugging`) retains the Chromium Authors copyright notice above; no endorsement is implied.
- **CC-BY-4.0:** Google Material Design 3 canonical layout documentation and `web.dev/learn/design` are attributed under CC BY 4.0 with no claim of endorsement.
- **MIT:** Upstream MIT copyright notices are preserved above.
- **Proprietary (Reference Only):** Apple HIG/Xcode documentation, Google Cloud Blog guides, and the Google Design article are linked and distilled strictly as high-level original summaries.
