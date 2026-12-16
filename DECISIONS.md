# Architecture and production decisions

## 2026-12-16 — Baseline build-out

### 1. Default renderer: keep Python + Pillow/libraqm + FFmpeg
- **Decision:** Retain the working lightweight renderer as the bootstrap/demo engine; define browser/React/3D engines as optional project-specific upgrades.
- **Alternatives:** Remotion, Motion Canvas, HyperFrames, Blender.
- **Reason:** The repository already has a successfully verified Pillow/FFmpeg pipeline. Replacing it before there is a concrete project requirement would add Node/browser/renderer dependencies and make the single-command demo more fragile. Motion Canvas (MIT) and HyperFrames (Apache-2.0) remain preferred open-source candidates for future complex scene authoring.
- **Trade-off:** Pillow is a 2D frame renderer, not a substitute for full 3D or a live browser simulation. The skill requires selecting a richer engine when the brief needs genuine 3D, complex UI interactions or deep parallax.

### 2. Remotion is conditional, not the default
- **Decision:** Document Remotion as an optional renderer subject to the current Remotion License.
- **Alternatives:** Treat Remotion as universally free/open source.
- **Reason:** Current Remotion terms say it is source-available, not OSI open source, and its free use is limited by user/entity eligibility. This conflicts with an unconditional open-source default.

### 3. Neural Arabic voice is optional and network-dependent
- **Decision:** Prefer edge-tts neural Arabic voices when installed and reachable; retain espeak-ng as an offline CI fallback, and report which backend was used.
- **Alternatives:** Require online TTS, or rely only on espeak-ng.
- **Reason:** edge-tts can produce more natural Arabic without an API key but relies on an external service and internet; espeak-ng is reproducible/offline but less natural. Neither is claimed to equal a reviewed human voice.

### 4. Timeline follows actual narration duration
- **Decision:** Measure narration duration using ffprobe and extend the video timeline to the voice length plus a controlled visual tail; never truncate narration to a fixed demo duration.
- **Alternatives:** Force narration into a fixed number of seconds.
- **Reason:** A complete spoken sentence is more important than a preset runtime. Social export targets are checked after duration is known.

### 5. Creative concept gate
- **Decision:** For each user-requested new video, show three materially different visual directions and wait for the user's choice before scene-code generation.
- **Alternatives:** Automatically choose one for all projects.
- **Reason:** This is an explicit creative approval checkpoint. The repository demo/CI is exempt and chooses a style different from the current ledger.

### 6. Style ledger and variation
- **Decision:** Store palette, layout, transition family, pacing, texture and motif in a machine-readable JSON ledger; compare with the previous entry before choosing a new look.
- **Alternatives:** Reuse one branded template for all videos.
- **Reason:** A recognisable studio quality system should not become a repetitive fixed template.

### 7. QA and creative approval are separate
- **Decision:** Automated checks report technical/editorial signals only. User approval remains a separate status and must never be inferred from a successful CI run.
- **Alternatives:** Mark the video "approved" when the render passes.
- **Reason:** Automated checks cannot judge all taste, storytelling, cultural context, pronunciation nuance or brand suitability.

### 8. No bundled stock assets
- **Decision:** Demo uses generated visuals and speech only; no external music/SFX/brand logos are embedded.
- **Alternatives:** Download arbitrary "free" stock media.
- **Reason:** Asset rights vary and are often unclear. Every future asset needs a source and license record.

### 9. Frame rate and master format
- **Decision:** Demo is vertical 1080×1920, 24 fps, H.264/AAC MP4, with contact sheet and machine-readable QA report.
- **Alternatives:** 4K or multiple formats for the demo.
- **Reason:** 1080×1920 is a practical social master; platform-specific exports can be derived after master QA.
