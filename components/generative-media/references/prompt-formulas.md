# Generative Media Prompt Formulas & Quick Fixes

Reference sheet synthesized from Google Cloud **Nano Banana 3** & **Veo 3.1** guides (reference-only summaries), `stitch-skills/enhance-prompt` (Apache-2.0), and `google-gemini/demolab` (`nano-banana-parallax`, Apache-2.0).

## Nano Banana 3 Formulas

| Workflow | Formula |
| --- | --- |
| New scene | `[Subject] + [Action] + [Location/context] + [Composition with copy space] + [Style/camera/specs]` |
| Prompt edit | `[Change] + [Target] + [Material/HEX/finish] + [Keep clause]` |
| Sketch edit | `[Annotated image] + [Meaning of each colored mark] + "Remove all drawn marks" + [Keep clause]` |
| Mask edit | `[Base image ≤2K] + [Mask covering object + shadow/reflection margin] + [Reference] + [Replacement] + [Keep clause]` |
| Transparent cutout | `[Subject/sticker] + "isolated on a transparent background" + [Border/margin/gaps] + [Shadow rule]` |
| Layer decomposition | `"Decompose into N aligned layers" + [Clean inpainted background] + [Named object layers] + [Restore hidden parts] + "Keep exact original positions and scale"` (`high` thinking) |
| Layered editable SVG | `"Layered SVG with live editable text" + [Quoted strings + roles] + [Web fonts + HEX] + [Clean image plate]` |
| Grounded infographic | `[Source: web search / PDF / MP4] + [Exact facts to pull] + [Aspect ratio + visual layout + HEX]` |

## Nano Banana 3 Troubleshooting

| Symptom | Fix |
| --- | --- |
| Untouched areas drifted | Add explicit keep clause; escalate to circle annotation or mask |
| Old shadow/remnant remains | Expand mask slightly past silhouette, cast shadow, and reflection |
| Layer/cutout shifted or enlarged | Keep original aspect ratio, require `"exact original position and size"`, use `high` thinking |
| Plastic/pasted skin | Name natural skin/fabric imperfections, light bounce on skin/hair/eyes, and real film stock |
| Phantom lights or logos | Name every light source explicitly; add `"no logos, no extra text"` |
| Softness after long edits | Branch variants in 1–2 hops from one sharp 1K–2K master; upscale last (4K/8K) |

## Veo 3.1 Formulas

- **Single clip (4 / 6 / 8s, 16:9 or 9:16):** `[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance] + [Dialogue / SFX / Ambient noise]`
- **First & Last Frame:** Generate anchor start/end frames in Nano Banana → describe camera path between them + synced audio in Veo 3.1.
- **Ingredients to Video:** Supply character/prop/setting reference stills → compose multi-shot dialogue with consistent identity.
- **Timestamp Prompting:** Split one clip into timed beats (`[00:00-00:02] ... [00:02-00:04] ... [00:04-00:06] ... [00:06-00:08] ...`) with `SFX:` cues.

## 2.5D Parallax Assets (`nano-banana-parallax`)

- Plan 3 aligned depth planes per scene (`z-scene` background, `z-mid` grounded midground bled off edge, `z-near` foreground frame/aperture drifting 2–3× faster).
- Reserve calm negative-space copy pockets that stay readable at both `16:9` and `16:10`.
- When wiping behind a moving foreground element, mask the incoming plate with `clip-path` inside the opaque spine rather than cross-fading opacity.
- Pair generated art with SynthID / C2PA provenance awareness; always fact-check grounded stats/dates before publishing.

## Stitch `enhance-prompt` Output Structure

```markdown
[One-line page purpose and mood]

**DESIGN SYSTEM (REQUIRED):**
- Platform: [Web/Mobile], [Desktop/Mobile]-first
- Theme: [Light/Dark], [style descriptors]
- Colors: [Descriptive Name (#hex) for role]
- Typography: [Families and hierarchy]

**Page Structure:**
1. **[Section]:** [Concrete UI components and content]
2. **[Section]:** [Concrete UI components and content]
```
