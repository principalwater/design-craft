---
name: generative-media
description: Structured prompting workflows for generative imagery (Nano Banana 3), video with synchronous audio (Veo 3.1), UI prompt enhancement (Stitch enhance-prompt), transparent cutouts, layer decomposition, and editable SVGs.
---

# Generative Media

Synthesized from Google Cloud's **Nano Banana 3** and **Veo 3.1** prompting guides (reference-only summaries), `google-labs-code/stitch-skills` (`enhance-prompt`, Apache-2.0), and `google-gemini/demolab` (`gemini-frontend-design` and `nano-banana-parallax`, Apache-2.0).

See [references/prompt-formulas.md](references/prompt-formulas.md) for reusable templates and troubleshooting.

## 1. Nano Banana 3 (Image, Cutouts, Layers & Editable SVG)

### Five Core Prompting Basics
1. **Write a narrative scene, not keywords:** `[Subject] + [Action] + [Location/context] + [Composition] + [Style/specs]`.
2. **Use a photographer's brief for realism:** Name camera, lens, film stock, light source, and natural surface imperfections (pores, weave, grain) plus a short avoid list (`no airbrushed skin, HDR, or CGI sheen`).
3. **Direct lighting and mood intentionally:** Shift mood across variants using light, surface, and film cues while keeping subject geometry fixed.
4. **Separate optics from art style:** Lock an anchor subject first, then shift focal length (24mm wide vs 85mm shallow DOF) or medium (risograph, editorial print) independently.
5. **Favor positive framing:** Describe what *is* there (`"empty cobblestone street"`) rather than negatives; reserve negatives for strict exclusions (`"no logos, no watermarks"`) and removals.

### Four Reliability Habits
- **End every edit with a keep clause** naming everything that must remain unchanged.
- **Target one unambiguous element** via position, reference index (`image 2`), sketch annotation (circle/arrow + `"remove all drawn marks"`), or a tight mask covering object + shadow + reflection margin.
- **Enable dedicated modes alongside text:** Turn on native transparency, editable SVG, or upscaling options in the tool and reinforce in the prompt.
- **Draft at 1K–2K, branch in 1–2 hops, upscale last** (to 4K/8K with no generative edits). Use `minimal` thinking for fast drafts/masks, `medium` for everyday work, and `high` for dense text, curved packaging, localization, and coordinate-aligned layer decomposition.

### High-Value Workflows
- **Transparent cutouts & stickers:** Specify `"isolated on a transparent background"`, explicit contour/margin for die-cuts, `"keep interior gaps transparent"`, and either `"no cast shadow"` or `"soft, semi-transparent contact shadow"`. Avoid floor/plinth words.
- **Layer decomposition:** Name every object/depth plane explicitly, instruct to restore occluded text/background behind foreground subjects, keep exact original canvas positions/scale, and use `high` thinking.
- **Layered SVG with editable text:** State `"layered"` and `"editable text"`, quote every exact string with its role (headline, stat, CTA), and specify HEX colors plus web-available fonts.
- **Brand control:** Replace vague color adjectives with exact HEX values, quote every label/dieline/translation string verbatim, and label multiple reference images by role (and what *not* to copy).

## 2. Veo 3.1 (Video & Synchronous Audio)

- **Five-part formula:** `[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]`.
- **Cinematography & lens:** Lead with camera movement (`dolly`, `tracking`, `crane`, `aerial`, `slow pan`, `POV`), framing (`wide`, `close-up`, `low angle`), and lens/DOF cues.
- **Soundstage:** Quote exact dialogue (`"..."`), prefix effects (`SFX: ...`), and specify background ambience (`Ambient noise: ...`).
- **Multi-step control:** Pair Nano Banana anchor frames with Veo 3.1 **First & Last Frame** transitions, **Ingredients to Video** for cross-shot character/object consistency with audio, or **Timestamp Prompting** (`[00:00-00:02] ...`) for paced multi-shot clips (4/6/8s, 16:9 or 9:16).

## 3. Stitch UI Prompt Enhancement (`enhance-prompt`)

1. **Assess gaps:** Platform, page type, numbered structure, mood/vibe, color roles, and concrete UI terms (`"card grid"`, `"navigation bar"`, not `"list"`/`"menu"`).
2. **Inject `DESIGN.md`:** When present, extract tokens into a `DESIGN SYSTEM (REQUIRED)` block formatted as `Descriptive Name (#hex) for role`.
3. **Structure clearly:** One-line purpose/vibe → `DESIGN SYSTEM (REQUIRED)` → numbered **Page Structure**. Keep targeted edits scoped to one change at a time.

## Cross-References

- **`design-systems`** — supply exact `DESIGN.md` tokens, HEX values, and Google AI-era visual identity principles (dominant hue, silhouette clarity)
- **`visual-storytelling`** — decide when custom imagery or 2.5D parallax beats plain SVG/tables (keep prose/workspace screens free of decorative clutter)
- **`web-guidelines`** — match generated aspect ratios to CSS containers and optimize image loading/dimensions to prevent CLS
