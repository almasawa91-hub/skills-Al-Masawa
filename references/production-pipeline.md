# Production pipeline and source evaluation

This reference records the selected patterns and why they were chosen. Re-check upstream documentation and license terms before upgrading or copying code.

## Selected sources

| Source | URL | Reuse/license | Why selected / how used |
|---|---|---|---|
| iart-ai/motion-skills | https://github.com/iart-ai/motion-skills | MIT (repository README) | Broad agent-oriented video workflow: explainers, kinetic type, charts, captions, narration and render QA. Adopt the workflow categories and self-review loop; do not vendor its code. |
| iart-ai/motion-design-skills | https://github.com/iart-ai/motion-design-skills | MIT | Focused art direction, animation principles, color, composition and pacing. Use as design checklist; avoid installing a redundant collection of sub-skills. |
| HeyGen HyperFrames | https://github.com/heygen-com/hyperframes | Apache-2.0 | Agent-first HTML/CSS/JS timeline, deterministic MP4 rendering, CLI and reusable blocks. Candidate engine only when repo has no established renderer or needs HTML timeline authoring. |
| HyperFrames skills guide | https://hyperframes.heygen.com/guides/skills | Documentation; follow linked project license for code | Useful division between authoring contract, CLI, block registry, media use, story, look, sound and review. Consolidated here into one skill rather than copied as multiple skills. |
| Remotion docs | https://www.remotion.dev/docs/ | Remotion License; free license eligibility is limited to individuals/companies up to 3 people, subject to terms | Strong frame-accurate React composition model and mature agent documentation. Do not assume it is MIT or universally free; use only when already present and licensing is valid. |
| FFmpeg docs | https://ffmpeg.org/documentation.html | LGPL/GPL depending on build/configuration; review exact build | Standard encoding, muxing, filters and media inspection. Prefer existing FFmpeg installation for final encode and validation. |
| Pillow text layout | https://pillow.readthedocs.io/en/stable/reference/ImageFont.html | HPND (Pillow); check bundled dependencies | Supports RTL direction and language-aware text layout when built with libraqm. Used by the repository demo as a small independent render test, not as a replacement for an existing production engine. |
| HarfBuzz manual | https://harfbuzz.github.io/ | MIT | Explains script shaping, joining, substitutions and glyph positioning. Basis for the Arabic typography requirements. |

## Evaluation and exclusions

- **Selected as workflow references:** iart motion-skills and motion-design-skills (MIT). Their broad agent workflows and design principles are complementary; only the relevant methods are consolidated.
- **Selected as optional engine candidate:** HyperFrames (Apache-2.0). It offers an agent-oriented HTML-to-video path and no per-render fee according to its project README. It is not installed here by default because a repository's established engine must take precedence.
- **Conditional:** Remotion. Technically strong, but its licensing is not MIT and free use is eligibility-limited. Never copy its code or imply it is universally free.
- **Selected for Arabic implementation:** Pillow/libraqm and HarfBuzz documentation. Correct shaping requires a shaping engine; simple RTL string reversal is incorrect.
- **Not vendored:** third-party SKILL.md files, templates, media, music, footage or code. The repository contains an original synthesis, not a copy of upstream assets.
- **Not selected:** tools that require paid hosted APIs or API keys for the baseline workflow, overlapping renderer frameworks, and any asset with unclear reuse rights.

## Recommended decision order

1. Existing project renderer and its installed versions.
2. Existing local/open-source voice and media tools.
3. FFmpeg for final encoding and technical checks where already available.
4. Optional HyperFrames for a new HTML timeline project, after evaluating dependencies.
5. Remotion only after confirming current license eligibility.

## Repeatable quality review

1. Render a low-cost draft.
2. Create a contact sheet at scene boundaries and representative motion moments.
3. Inspect opening, middle and ending at full resolution.
4. Listen to the complete audio and verify pronunciation.
5. Probe streams and decode the entire MP4.
6. Correct defects and rerender final; preserve logs and QA results.
