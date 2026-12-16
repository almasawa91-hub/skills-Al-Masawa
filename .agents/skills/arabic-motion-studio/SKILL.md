---
name: arabic-motion-studio
description: Complete Arabic-first motion-graphics production skill. Use for planning, scripting, designing, animating, narrating, rendering, editing and quality-checking social videos, explainers, product demos and branded films from one brief to final exports.
license: MIT
compatibility: Works with coding agents that can inspect and edit a repository, run shell commands and render media. Requires a suitable renderer and FFmpeg for video output.
---

# Arabic Motion Studio

## Non-negotiable interaction contract

### Three-concept creative gate
For every new user-requested video:
1. Read this skill, references and the current style ledger.
2. Understand topic, audience and desired outcome from the request. Fill nonessential gaps with documented defaults.
3. Propose exactly **three materially different visual concepts**. Each concept must differ in visual metaphor, composition, palette and motion language—not merely recolor the same template.
4. For each concept provide: title, one-sentence thesis, art direction, palette, scene grammar, transitions, typography treatment, sound direction, strengths and risks.
5. Recommend one concept with a reason, then **stop and wait for the user's selection**. Do not write scene code, generate a full storyboard, or start rendering before selection.
6. After selection, record the chosen concept in `production/projects/<slug>/brief.md`, then proceed.
7. Do not ask for approval at every technical step. The concept choice is the creative checkpoint; make implementation decisions autonomously and record them.

**CI/demo exception:** The repository's own technical demo is not a user-requested video. Select the most distant concept from the style ledger automatically, record it in `DECISIONS.md` and the ledger, and continue without waiting.

### User approval is not automated QA
Every QA report must have two distinct fields:
- `automated_qa: PASS|FAIL|PARTIAL`
- `user_creative_approval: PENDING|APPROVED|CHANGES_REQUESTED`

Never set user approval to APPROVED based on a successful render, tool output, agent judgement or CI status. The final creative approval belongs to the user.

## Mission and one-command contract

Turn a selected creative direction into a complete, sourced, polished Arabic-first video: brief → research → script → storyboard → art direction → scene construction → narration → synchronization → render → QA → platform exports.

The agent performs the workflow after the concept is selected. Prefer a single invocation in the user's agent environment, e.g. "Use Arabic Motion Studio to make a 30-second vertical video about [topic]". Do not stop at a plan when a rendered video was requested.

## Repository bootstrap

Inspect before changing anything:
- `AGENTS.md`, README, package manifests and installed skills.
- Existing renderer, render commands, workflows, assets and fonts.
- Current `production/style-ledger.json`.
- Existing project-specific conventions.

Preserve working tools. Do not replace a functioning engine without a documented reason. Default lightweight demo: Python + Pillow/libraqm + FFmpeg. For advanced interactive UI scenes consider HyperFrames (Apache-2.0) or Motion Canvas (MIT). Remotion is source-available under a proprietary license; verify eligibility before use. Blender is appropriate for real 3D. Never describe a 2D fake as real 3D or a recreated interface as a live application.

## Stage 1 — Brief and research

Create `production/projects/<slug>/brief.md` from `production/templates/brief.md`.
Capture:
- Topic, audience, prior knowledge, desired action and one key takeaway.
- Target duration and platform; 9:16 social by default, 16:9 long-form where appropriate.
- Language/dialect, narration persona, pronunciation dictionary and accessibility needs.
- Brand/logo/font assets and usage rights.
- Claims requiring verification, primary sources and publication dates.
- Chosen creative concept and approval status.

Research current factual claims from primary sources. Keep exact source URLs and the claim each source supports in `sources.md`. Distinguish facts, interpretation and illustrative fiction. Do not fabricate statistics, product capabilities, UI screenshots, testimonials or quotes.

## Stage 2 — Script and storyboard

Create separate files:
- `script.md`: spoken narration only, with pronunciation notes and pauses.
- `on-screen-copy.md`: concise visual text, headlines, labels and captions.
- `storyboard.md`: scene-by-scene timing and visual plan.

Storyboard columns:
| Scene | Start/end | Voice line | On-screen copy | Visual action | Camera/motion | Transition | SFX/music | Source/QA |
|---|---|---|---|---|---|---|---|---|

Write for the ear: short phrases, varied sentence lengths, clear pauses and one idea per beat. Do not use the full narration as on-screen text. Hook early, explain progressively, land a memorable payoff and end with a clear CTA. Scene duration follows the measured voice track, not equal slide durations.

## Stage 3 — Style system and variation

Create `style-guide.md` from the template. Define:
- Palette, background, contrast, lighting direction and color semantics.
- Arabic/Latin font families, weights, minimum sizes and line spacing.
- Grid, phone-safe margins, caption region and composition.
- Foreground/subject/background layers, depth, blur, shadows and grain.
- Easing curves, spring damping, animation staging and transition vocabulary.
- Sound palette and mix targets.

### Non-repetition ledger
Before designing, compare the selected concept to the latest entry in `production/style-ledger.json`. Change at least three of: palette, composition, transition family, pacing, texture, visual motif. At least one change must be palette, composition or transition family. Do not merely recolor a repeated layout. After every finished video append an entry recording all dimensions, renderer, output format and QA status. Do not mark a video approved unless the user explicitly approves it.

## Stage 4 — Arabic typography and RTL

- Use a suitable Arabic font (Noto Sans Arabic, Noto Kufi Arabic or another verified Arabic family).
- Use a real shaping/bidi stack: HarfBuzz + FriBiDi via libraqm/Pango, or a browser engine with proper shaping.
- Set paragraph direction to RTL and language to Arabic. Keep mixed Latin product names, numerals, punctuation and parentheses tested in context.
- Never reverse Unicode strings manually; never substitute Arabic presentation forms as a workaround.
- Test connected letters, ligatures, diacritics, kashida, punctuation, numerals and line breaks.
- Keep Arabic words intact during reveal; animate opacity, masks or a stable clipping boundary rather than changing glyph geometry frame-to-frame.
- Do not animate individual glyphs if it causes disconnected shaping or unstable baselines.
- Use phone-first sizes: for 1080×1920, headline normally 64–104 px, body 42–56 px, labels 30–38 px, captions 30–40 px. Never go below 28 px for essential text without a deliberate accessibility reason.
- Maintain at least 8% horizontal safe margins and reserve bottom 18% for platform controls/captions; adjust for the target platform.

## Stage 5 — Real visual depth and motion

Build scenes as coherent compositions, not a succession of static cards:
- Multi-plane depth: foreground accents, subject plane and atmospheric background.
- Radial/key lighting, restrained volumetric beams, soft background blur, subtle particles and controlled grain. Keep contrast and text legibility above decoration.
- Real logos/icons only from official or licensed assets (SVG/PNG). Record their provenance. Do not fabricate logos.
- For software explanations, create an honest interactive simulation: file tree with expanding folders, a live diff with one stable cursor, a timeline with a moving playhead, mouse pointer motion and UI state changes. Label recreated UI as a simulation. Use real screenshots only when supplied or licensed.
- Animate connectors from anchor to anchor. A cable/line that is meant to connect nodes must remain attached throughout movement and remain visible after drawing.
- Use natural easing: cubic Bezier, smoothstep, or spring with controlled damping. Stage anticipation → action → settle → hold. Avoid default linear motion, uncontrolled bounce and random camera shake.
- Use light sweeps, parallax, match cuts, shape wipes and motivated camera moves. Remove transition residue; each scene must settle cleanly.
- Animate text with stable layout and reveal masks. Avoid jitter caused by reflow, font changes or changing bounding boxes.
- Respect reduced-motion and flashing-safety principles. No rapid flashing.

## Stage 6 — Audio and synchronization

- Keep `script.md` (spoken narration) separate from `on-screen-copy.md`.
- Prefer a reviewed human Arabic voice. If using neural TTS, choose a suitable Arabic voice and verify the actual pronunciation by listening.
- edge-tts can provide neural voices without a user API key but is an online service; do not claim it is offline or guaranteed. Keep a documented offline fallback such as espeak-ng, and disclose its quality limitations.
- Generate or receive the full voice track before locking scene durations. Measure its real duration with ffprobe. Extend the timeline to cover every spoken word plus a natural visual tail. Never trim speech to fit a fixed template.
- Prefer word-level subtitle timings from a real alignment/VTT source. If unavailable, use phrase-level captions and mark timing as approximate; do not pretend word timing is exact.
- Highlight only the active word or meaningful keyword; keep captions low, compact, readable and within safe margins.
- If the voice is externally supplied, build an SFX cue sheet with exact timestamps and mix cues.
- Music and SFX must be original or explicitly licensed for the intended commercial/platform use. Log exact URL, creator, license version and attribution in `credits.md`. No unlicensed downloads.
- Target integrated loudness near -14 LUFS for social delivery, with true peak at or below -1 dBTP. Use FFmpeg loudnorm (prefer two-pass for final masters), listen for clipping and ensure voice remains intelligible.

## Stage 7 — Rendering and platform exports

- Use the existing engine if it meets the visual brief. Pin dependency versions and keep frame-time deterministic.
- Master: H.264 MP4, yuv420p, AAC audio; 1080×1920 9:16 for vertical social, or 1920×1080 for horizontal; 24/30 fps.
- Keep a higher-quality intermediate where feasible; create platform variants from the checked master.
- Export SRT/WebVTT captions separately and burn-in only when requested or needed.
- Use meaningful filenames: `out/<slug>/<slug>-master.mp4`, `<slug>-vertical.mp4`, `<slug>.srt`, `<slug>-contact-sheet.jpg`, `<slug>-qa.json`.
- Keep project source, brief, script, storyboard, style guide, sources and credits with the job.

## Stage 8 — Post-render QA

Generate a contact sheet covering **beginning, middle and end of every scene** (at minimum scene start + 1 second, midpoint and scene end − 1 second). Save it beside the output.

Run checks:
1. File exists and nonzero size.
2. ffprobe confirms codec, resolution, fps, duration and audio stream.
3. Full decode test completes with no errors.
4. Audio integrated loudness and true peak are measured; no clipped peaks or cut-off speech.
5. Captions cover the voice track and do not exceed safe areas.
6. Arabic shaping test confirms connected glyphs and no tofu/missing glyphs.
7. Text bounds remain within safe margins; no scene-level overlap or clipping.
8. Contact sheet is inspected for visual rhythm, layout consistency, transition residue and scene coverage.
9. Listen to the full audio; automated waveform checks do not replace listening.
10. Confirm asset license ledger is complete.

Automated geometry checks can detect declared text bounding boxes, but visual overlap, taste, cultural appropriateness, pronunciation nuance and brand quality may require human review. Mark those items `NOT_VERIFIED` when not actually inspected. Report failures honestly and rerender until all automatable gates pass.

Write QA output with separate statuses:
- `automated_qa`: PASS / FAIL / PARTIAL
- `manual_review`: VERIFIED / NOT_VERIFIED
- `user_creative_approval`: PENDING / APPROVED / CHANGES_REQUESTED

A passing technical QA is not final creative approval.

## Delivery checklist

- [ ] MP4 master and requested platform exports
- [ ] Source project / scene source
- [ ] Spoken script and on-screen copy
- [ ] Storyboard and style guide
- [ ] Sources and media credits
- [ ] Contact sheet covering each scene
- [ ] QA report with automated/manual/user statuses
- [ ] Style ledger updated
- [ ] No unlicensed assets
- [ ] No false claim that technical QA equals user approval

## Repository demo
The demo is a CI proof, not a final branded video. It may automatically choose a concept that differs from the last ledger entry, render without a concept-selection pause, and record that decision. Use:
`python3 scripts/studio.py --demo`

## Companion references
- `references/creative-direction.md`
- `references/arabic-rtl-and-type.md`
- `references/motion-and-ui.md`
- `references/audio-and-qa.md`
- `references/engine-selection.md`
- `assets/templates/` for starter project templates
