# Sources, licenses and reuse ledger

Research checked: 2026-12-16. Links below are upstream documentation or project repositories. No third-party source code, skill file, media asset or template was copied into this repository; the implementation is original and the sources informed architecture and production practices only.

| Source | Link | License / terms | Why selected | What was used |
|---|---|---|---|---|
| Agent Skills specification | https://agentskills.io/specification | Specification/docs project: Apache-2.0 repository; the format itself is a public convention | Portable skill packaging with YAML frontmatter, one entry point and supporting references/scripts | Skill folder structure and metadata pattern; original instructions written here |
| Agent Skills reference repository | https://github.com/agentskills/agentskills | Apache-2.0 | Canonical implementation/docs and interoperable agent-skill conventions | Discovery and packaging pattern only |
| Motion Canvas | https://github.com/motion-canvas/motion-canvas | MIT | Open-source TypeScript animation framework; generators and voice-over synchronized timelines | Compared as a future scene-authoring engine; no code copied |
| HyperFrames | https://github.com/hyperframes/hyperframes | Apache-2.0 | Agent-native HTML/CSS/JS to deterministic MP4 workflow | Evaluated as browser-render option for real UI mockups and timeline scenes; no code copied |
| Remotion licensing | https://www.remotion.dev/docs/license/faq | Proprietary source-available license; free eligibility limited to individuals, teams up to 3, nonprofits and evaluation under current terms | Powerful React video renderer, but not OSI open source and use is eligibility/terms dependent | Documented as conditional alternative only; no code copied |
| Remotion license/pricing | https://www.remotion.dev/docs/license/pricing | Proprietary Remotion License; current free tier/paid models apply | Prevents incorrectly describing Remotion as universally open source/free | License caveat only |
| edge-tts | https://github.com/rany2/edge-tts | PyPI metadata reports LGPL-3.0-only AND MIT expression; inspect exact release metadata before redistribution | Neural voice synthesis without a user API key, Arabic neural voices and subtitle export; online service dependency | Optional narration backend; package installed at runtime, no source copied |
| FFmpeg filters | https://ffmpeg.org/ffmpeg-filters.html | FFmpeg license depends on build configuration (LGPL/GPL); verify distro build | Reliable muxing, resampling, loudness normalization and encode/decode validation | Command-line processing concepts; no source copied |
| Pillow | https://github.com/python-pillow/Pillow | HPND/Pillow license; see upstream license file | Lightweight frame generation and image QA | Demo renderer uses Pillow APIs; no vendored code |
| Pillow libraqm documentation | https://pillow.readthedocs.io/en/stable/installation/building-from-source.html | Documentation for Pillow; underlying dependencies retain their own licenses | Confirms libraqm provides bidi, shaping and script itemization through FriBiDi/HarfBuzz | Arabic rendering architecture and explicit runtime gate |
| HarfBuzz | https://harfbuzz.github.io/what-does-harfbuzz-do.html | MIT | OpenType shaping for Arabic and other complex scripts | Arabic shaping design principle only |
| Noto Arabic fonts | https://github.com/notofonts/arabic | SIL Open Font License 1.1 | Readable Arabic font families and reliable glyph coverage | CI installs distro Noto fonts; no font binaries redistributed in repository |
| Motion design skill collection | https://github.com/iart-ai/motion-design-skills | MIT (upstream repository) | Art direction, typography, rhythm, easing, composition and visual-system thinking | General production-practice inspiration only; no files copied |
| Motion workflow skill collection | https://github.com/iart-ai/motion-skills | MIT (upstream repository) | Storyboarding, captions, render checks and end-to-end motion workflow | General workflow inspiration only; no files copied |

## Asset policy
- No external music, SFX, footage, photos, logos or third-party screenshots are bundled in the demo.
- Demo audio uses generated speech; its voice provider and voice model terms must be checked for the intended distribution/use.
- Noto Arabic fonts are installed from Ubuntu packages in CI; the font family is SIL OFL 1.1. Keep copyright and OFL notices if font files are ever bundled.
- Never infer a license from a download page or a search snippet. Record the exact asset URL, creator, license version, attribution text and commercial-use constraints per project.

## Unverified / unavailable
- No reliable, universally reusable source was found that grants rights to arbitrary commercial music/SFX or product logos. Each asset must be separately cleared.
- edge-tts is a client for Microsoft's online speech service, not an offline TTS engine; availability, voice catalog and service terms can change. Offline fallback is not equivalent in naturalness.
- Remotion is not OSI open source; it is source-available under a proprietary license with eligibility conditions. It is not the default engine for this open-source repository.
