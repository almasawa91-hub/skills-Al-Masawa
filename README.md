# Al-Masawa Motion Studio

A single agent skill for planning, designing, rendering and quality-checking Arabic-first motion-graphics videos.

## Quick start

Ask your coding agent:

> Use `.agents/skills/arabic-motion-studio/SKILL.md` to create a polished Arabic motion-graphics video about [topic], 30 seconds, vertical 9:16. Research factual claims, write the storyboard, render the MP4, inspect frames and report quality checks.

Run the built-in demo locally (Python 3 + Pillow with libraqm + FFmpeg + Noto Arabic font + espeak-ng):

```bash
python3 scripts/render_demo.py --output out/arabic-motion-demo.mp4
```

The GitHub Actions workflow **Arabic Motion Demo** installs the free dependencies, renders the demo and uploads the MP4 plus a contact sheet as artifacts. Run it from Actions → Arabic Motion Demo → Run workflow.

## Skill

- Main skill: [.agents/skills/arabic-motion-studio/SKILL.md](.agents/skills/arabic-motion-studio/SKILL.md)
- Production pipeline: [references/production-pipeline.md](references/production-pipeline.md)
- Arabic RTL: [references/arabic-rtl.md](references/arabic-rtl.md)
- Demo renderer: [scripts/render_demo.py](scripts/render_demo.py)

## Design principles

- Story-first, one clear visual idea per scene.
- Motion communicates meaning; connected elements stay connected.
- Arabic is shaped by a real text-layout engine, never manually reversed.
- Deterministic frame-based animation and reproducible renders.
- Use only assets with verified reuse rights; keep a credits manifest.
- Render, inspect representative frames, probe the MP4 and fix defects before delivery.

## Licensing

The authored skill and demo code in this repository are released under MIT. Third-party tools retain their own licenses. Fonts, music, images, footage and other media must be checked separately before commercial use.
