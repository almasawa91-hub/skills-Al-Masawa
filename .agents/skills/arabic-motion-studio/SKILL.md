---
name: arabic-motion-studio
description: End-to-end Arabic-first motion graphics production. Use when asked to create, plan, animate, narrate, render, edit or quality-check an explainer, social video, launch film, kinetic-typography piece or branded motion graphic. Produces a complete storyboard and a verified MP4 using the repository's existing tools.
license: MIT
---

# Arabic Motion Studio

## Mission

Turn one brief into a finished, polished, fact-checked video with a coherent visual system, purposeful motion, Arabic RTL typography, narration, sound design, platform exports and a documented quality report. Do not stop at a script or storyboard when the user asked for a video.

## One-command agent contract

When the user says "أنشئ فيديو عن ..." or requests a finished video:

1. Read this skill and both references before editing.
2. Inspect the repository: `AGENTS.md`, README, package manifests, installed skills, render scripts, fonts, media, workflows and existing engine. Preserve working tools and conventions. Never replace a working engine just to follow this skill.
3. Resolve only essential brief gaps with sensible defaults: audience, goal, duration, tone, platform/aspect ratio, language, brand assets and CTA. Defaults: Arabic MSA, 30–45 seconds, 9:16 for social, 16:9 for YouTube, 24/30 fps, concise informative tone.
4. Research factual claims when the topic needs current or verifiable facts. Keep a source ledger; never fabricate statistics, quotes, UI screenshots or product capabilities.
5. Write the narration and storyboard before rendering. Each scene must have a purpose, duration, voice line, visual metaphor, on-screen copy, transition and sound cue.
6. Create a style frame and motion rules. Use a distinctive palette tied to the subject, not a generic template. Establish type scale, grid, safe areas, lighting, depth, texture, shadows and camera language.
7. Build the scenes using the repository's native engine. Prefer editable vector/HTML/React/3D elements over static slides. Use deterministic frame time, not wall-clock animation.
8. Record or synthesize narration with an available local/open tool. Verify pronunciation and timing. Music and effects must be licensed for the intended use; generate a restrained original bed when suitable.
9. Render a review version, inspect a contact sheet and representative frames, listen to the audio, probe technical metadata, fix defects, then render final deliverables.
10. Deliver MP4, script, storyboard, credits/sources, and a concise QA report. Never claim a successful render unless the output exists and has been checked.

## Production stages

### A. Brief and creative strategy

Create `production/brief.md` with:
- Topic, audience, viewer knowledge and desired action.
- Single-sentence promise and one main takeaway.
- Duration, platform, aspect ratio, resolution and frame rate.
- Tone, language/dialect, voice identity and pronunciation notes.
- Brand colors, logo, fonts and supplied assets.
- Factual claims requiring sources and restrictions.

Choose one visual thesis. Avoid trying to explain several unrelated ideas in one short video.

### B. Script and storyboard

Create `production/script.md` and `production/storyboard.md`. Write for the ear, not like an essay. Use short spoken phrases, natural pauses and clear transitions. Do not make captions a verbatim wall of text.

Storyboard table fields:
| Scene | Time | Narration | On-screen text | Visual action | Camera/motion | Transition | Audio |
|---|---|---|---|---|---|---|---|

Pacing guide: hook immediately; establish context; explain in visual steps; build to a memorable payoff; finish with a specific CTA. Durations follow meaning and speech, not equal-length slides.

### C. Art direction and typography

Define tokens in `production/style-guide.md`: palette, typography, spacing, corner radii, stroke weights, shadows, glow, grain, lighting direction, depth layers, easing curves and transition vocabulary.

- Use no more than 2 font families and 3 main weights.
- Use a strong headline, concise supporting copy and consistent captions.
- Keep important content inside platform safe areas.
- Use contrast and hierarchy; avoid excessive glow, random particles and gratuitous camera shake.
- Use Arabic-capable fonts such as Noto Sans Arabic, Noto Kufi Arabic or IBM Plex Sans Arabic, subject to font license.
- Apply real shaping and bidi layout (Pango/HarfBuzz or Pillow/libraqm). Set direction to RTL and language to Arabic. Never reverse Arabic strings manually and never use presentation-form substitutions as a workaround.
- Keep punctuation, numerals, Latin product names and mixed-direction strings tested in context.

### D. Scene construction and motion

Use a visual grammar that serves the explanation:
- Kinetic type: reveal by phrase or word, with readable hold time.
- Diagrams: nodes, labels and connectors; draw connectors from node center to node center and keep them attached as elements move.
- Data: animate from truthful baseline to truthful endpoint; label units and sources.
- Product/UI: use real screenshots or accurately recreated UI; do not invent interfaces.
- Depth: separate foreground, subject and background; use restrained parallax, soft contact shadows, ambient occlusion cues and consistent light direction.
- Camera: intentional push, pan or orbit with eased acceleration/deceleration; avoid arbitrary zooms.
- Transitions: motivated match cuts, shape wipes, continuous camera moves, masks or graphic bridges. Maintain spatial continuity when the idea continues across scenes.

Use frame-based timing and easing (smoothstep, cubic Bezier or spring with controlled damping). Avoid linear starts/stops unless intentional. Animate anticipation, action, settle and hold. Respect motion accessibility; avoid rapid flashing.

### E. Voice, music and synchronization

- Prefer the existing voice pipeline; otherwise use an installed offline TTS/recording tool.
- Preserve the exact approved script. Add pronunciation dictionary entries for names and difficult terms.
- Listen to the complete voice track. Fix wrong words, unnatural pauses, clipping and inconsistent loudness.
- Align scene changes and kinetic words to measured speech timestamps, not guessed character counts.
- Keep music below narration; duck it under speech. Add only purposeful whooshes, impacts and interface sounds.
- Verify every audio asset's license and attribution requirements. Never assume a file found online is royalty-free.
- If no suitable Arabic voice is available, request/record a human voice rather than presenting poor synthetic pronunciation as professional.

### F. Render and delivery

- Use the repository's established renderer and build scripts.
- Default master: H.264 MP4, yuv420p, AAC audio, 1080p, 24/30 fps. Export platform-specific crops only after the master passes QA.
- Use high-quality scaling, sensible bitrate/CRF and fast-start metadata. Keep a lossless/intermediate master when practical.
- Export captions as SRT or WebVTT and optionally burn them in with correct RTL shaping.
- Save source project, brief, script, storyboard, style guide, source ledger and media credits beside the output.
- Use predictable paths: `out/<slug>-master.mp4`, `out/<slug>-vertical.mp4`, `out/<slug>.srt`, `production/`.

## Quality gates (all must pass)

### Editorial
- The hook communicates a real promise in the opening seconds.
- One clear takeaway; no unsupported claims or filler.
- Narration is natural, correctly pronounced and matches the visuals.
- CTA and branding are intentional, not obstructive.

### Visual
- Arabic joins correctly, reads RTL, and has no missing glyphs, clipped diacritics or broken punctuation.
- Text is readable on a phone; captions are synchronized and not oversized.
- Motion is smooth, eased and purposeful; connectors remain attached.
- No unintended jumps, flicker, clipping, overlap, layout shifts or black frames.
- Shadows, lighting, perspective and depth are consistent.
- Scene transitions preserve continuity and rhythm.

### Audio
- No clipping, clicks, abrupt cutoffs or silence gaps.
- Voice is intelligible and dominant; music/effects do not mask speech.
- Audio/video duration and synchronization are correct.

### Technical
- Render exits successfully; output file exists and is non-empty.
- Probe confirms expected codec, dimensions, frame rate, duration and audio stream.
- Decode test completes without errors.
- Inspect opening, middle, ending and a contact sheet; listen to the full mix.
- Confirm licenses/credits and clean output paths.

If any gate fails, fix and rerender. If a gate cannot be tested, report it as unverified rather than passing it.

## Example invocation

"Use Arabic Motion Studio to make a 35-second 9:16 Arabic explainer about passkeys for non-technical viewers. Use a cinematic navy/teal palette, a natural Arabic voice, connected animated diagrams and subtle sound design. Research claims, render the MP4, inspect frames and audio, and deliver the project plus QA report."

## Repository integration rule

The skill is an orchestration layer, not a competing renderer. If the repo already has Remotion, HyperFrames, After Effects project automation, Blender, Manim or FFmpeg pipelines, inspect their actual state and use the best existing path. Do not install a second renderer unless a concrete missing capability requires it. For Remotion, verify current licensing eligibility before commercial or organizational use. For all engines, pin versions and keep rendering deterministic.
