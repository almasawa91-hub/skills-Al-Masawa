# Al-Masawa Motion Studio

Arabic-first agent skill and reproducible motion-graphics demo pipeline.

## One-command demo

```bash
python3 scripts/studio.py --demo
```

The demo writes a 20-second 1080×1920 MP4, VTT captions, contact sheet and QA report under `out/`. It prefers edge-tts with an Arabic neural voice when network access is available and falls back to espeak-ng offline. The QA report clearly separates automated checks from manual review and user creative approval.

## Use the skill for a new video

Ask your coding agent:

> استخدم مهارة Arabic Motion Studio لإنشاء فيديو عربي احترافي عن [الموضوع] مدته 30 ثانية بنسبة 9:16. اعرض عليّ ثلاثة مفاهيم بصرية مختلفة أولاً وانتظر اختياري، ثم نفّذ السيناريو والمشاهد والصوت والرندر وفحص الجودة وسلّمني الملفات.

The skill must stop after presenting three distinct visual concepts and wait for the user's selection before coding scenes. The repository CI demo is the only exception.

## Repository map

- `AGENTS.md` — repository-wide agent instructions and one-command workflow.
- `.agents/skills/arabic-motion-studio/SKILL.md` — complete end-to-end skill.
- `.agents/skills/arabic-motion-studio/references/` — creative direction, Arabic RTL, motion/UI, audio/QA and engine selection.
- `production/templates/` — brief, storyboard, style guide and media credits templates.
- `production/style-ledger.json` — prevents repeated visual combinations between consecutive videos.
- `scripts/studio.py` — single-command entry point.
- `scripts/render_demo.py` — deterministic Arabic demo renderer.
- `assets/` — logos, fonts and audio workspaces.
- `production/projects/` — per-video source projects.
- `out/` — render outputs.
- `SOURCES.md` — source, license and asset provenance ledger.
- `DECISIONS.md` — architecture and workflow decisions.

## Demo dependencies

Python 3, Pillow built with libraqm, FFmpeg/ffprobe, Noto Arabic fonts and espeak-ng. edge-tts is optional locally and preferred when installed (requires internet). GitHub Actions installs these dependencies and renders the demo automatically.

## Legal and creative approval

Original skill and demo code are MIT. Third-party tools keep their own licenses; Remotion is not OSI open source and has eligibility-limited free terms. Every font, logo, music track, SFX and media asset must be individually licensed and credited. Passing automated QA is not user creative approval.