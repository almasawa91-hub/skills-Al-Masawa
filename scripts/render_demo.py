#!/usr/bin/env python3
"""Render a short Arabic-first motion graphics demo with Pillow/FFmpeg."""
from __future__ import annotations
import argparse
import math
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, features

W, H, FPS, DURATION = 1080, 1920, 24, 20
BG = (244, 241, 232)  # warm editorial paper
WHITE = (16, 29, 45)    # ink
MUTED = (91, 104, 119)
CYAN = (34, 102, 190)   # cobalt
GOLD = (235, 111, 82)   # coral
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansArabic[wght].ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]

def run(args: list[str]) -> None:
    subprocess.run(args, check=True)

def ease(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="out/arabic-motion-demo.mp4")
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg is required")
    if not shutil.which("espeak-ng"):
        raise SystemExit("espeak-ng is required for the narrated demo")
    if not features.check("raqm"):
        raise SystemExit("Pillow was built without libraqm; Arabic shaping cannot be guaranteed")
    font_path = next((p for p in FONT_CANDIDATES if Path(p).exists()), None)
    if not font_path:
        raise SystemExit("Install fonts-noto-core (Noto Sans Arabic)")
    title_font = ImageFont.truetype(font_path, 76)
    body_font = ImageFont.truetype(font_path, 42)
    small_font = ImageFont.truetype(font_path, 30)
    latin_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    latin_font = ImageFont.truetype(latin_path if Path(latin_path).exists() else font_path, 27)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="masawa-motion-") as tmp:
        frame_dir = Path(tmp) / "frames"
        frame_dir.mkdir()
        total = FPS * DURATION
        nodes = [(190, 1050), (540, 1050), (890, 1050)]
        labels = ["يفهم", "ويبتكر", "وينجز"]
        for frame in range(total):
            t = frame / FPS
            im = Image.new("RGB", (W, H), BG)
            d = ImageDraw.Draw(im, "RGBA")
            # Subtle atmospheric grid and glows.
            for x in range(0, W, 90):
                d.line((x, 0, x, H), fill=(35, 60, 90, 12), width=1)
            for y in range(0, H, 90):
                d.line((0, y, W, y), fill=(35, 60, 90, 10), width=1)
            d.ellipse((W-420, 120, W+180, 720), fill=(34, 102, 190, 14))
            d.ellipse((-260, 1280, 360, 1900), fill=(235, 111, 82, 13))

            # Top label and headline reveal.
            d.rounded_rectangle((72, 90, 390, 145), radius=25, fill=(48, 214, 201, 32), outline=CYAN, width=2)
            d.text((365, 101), "AL MASAWA  /  MOTION LAB", font=latin_font, fill=CYAN, anchor="ra")
            reveal = ease((t - 0.25) / 0.9)
            headline = "الفكرة تتحوّل إلى حركة"
            d.text((W//2, 360 + (1-reveal)*35), headline, font=title_font, fill=WHITE,
                   anchor="mm", direction="rtl", language="ar", stroke_width=1, stroke_fill=(0,0,0,100))
            sub = "من المعرفة إلى الابتكار ثم الإنجاز"
            d.text((W//2, 465), sub, font=body_font, fill=MUTED,
                   anchor="mm", direction="rtl", language="ar")

            # Three connected cards. The cable is drawn progressively and remains attached.
            for idx, (cx, cy) in enumerate(nodes):
                start = max(0.0, min(1.0, (t - (1.4 + idx*0.7)) / 0.8))
                if idx < 2:
                    next_x = nodes[idx+1][0]
                    line_start = cx + 112
                    line_end = next_x - 112
                    progress = ease((t - (2.1 + idx*0.7)) / 0.85)
                    if progress > 0:
                        d.line((line_start, cy, line_start + (line_end-line_start)*progress, cy),
                               fill=(*CYAN, 255), width=9)
                        d.ellipse((line_start-8, cy-8, line_start+8, cy+8), fill=(*CYAN,255))
                scale = 0.92 + 0.08*ease((t-(1.35+idx*0.7))/0.65)
                rw, rh = int(218*scale), int(190*scale)
                box = (cx-rw//2, cy-rh//2, cx+rw//2, cy+rh//2)
                alpha = int(255*start)
                d.rounded_rectangle((box[0]+8, box[1]+18, box[2]+8, box[3]+18),
                                    radius=32, fill=(0,0,0,95))
                d.rounded_rectangle(box, radius=32, fill=(18, 37, 57, alpha),
                                    outline=(*((GOLD if idx==2 else CYAN)), alpha), width=4)
                d.text((cx, cy), labels[idx], font=body_font, fill=(245, 248, 252, alpha),
                       anchor="mm", direction="rtl", language="ar")
            # Simulated motion-editor interface: file tree, live diff, cursor and timeline.
            panel = (76, 1260, 1004, 1588)
            d.rounded_rectangle(panel, radius=28, fill=(16, 29, 45, 248), outline=(34, 102, 190, 255), width=3)
            d.text((112, 1296), "MOTION PROJECT  /  scene.tsx", font=latin_font, fill=(225, 234, 244, 255))
            d.line((100, 1335, 980, 1335), fill=(110, 135, 165, 120), width=2)
            d.line((330, 1336, 330, 1560), fill=(110, 135, 165, 100), width=2)
            # File explorer: expanding folders and selected scene.
            d.text((116, 1370), "▾ src", font=latin_font, fill=(160, 190, 220, 255))
            d.text((142, 1412), "▾ scenes", font=latin_font, fill=(160, 190, 220, 255))
            d.rounded_rectangle((126, 1430, 310, 1472), radius=8, fill=(34, 102, 190, 100))
            d.text((150, 1458), "● scene.tsx", font=latin_font, fill=(245, 248, 252, 255), anchor="lm")
            d.text((142, 1510), "◦ audio", font=latin_font, fill=(160, 190, 220, 255))
            # Live diff: sequential highlight, one stable cursor.
            d.text((366, 1370), "− const title = 'static';", font=latin_font, fill=(235, 125, 125, 255))
            diff_progress = ease((t - 7.0) / 5.0)
            d.rounded_rectangle((350, 1392, 956, 1438), radius=8,
                                fill=(34, 145, 105, int(190 * diff_progress)))
            d.text((366, 1420), "+ const title = 'in motion';", font=latin_font,
                   fill=(170, 245, 205, 255))
            d.text((366, 1472), "render(scene, timeline);", font=latin_font,
                   fill=(205, 218, 232, 255))
            cursor_x = 390 + int(500 * ease((t - 3.0) / 13.0))
            cursor_y = 1478 if t < 11 else 1420
            d.ellipse((cursor_x-10, cursor_y-10, cursor_x+10, cursor_y+10),
                      fill=(255, 190, 80, 255), outline=(255,255,255,255), width=2)
            # Timeline and a single advancing playhead.
            d.line((360, 1525, 960, 1525), fill=(120, 145, 175, 180), width=4)
            d.rounded_rectangle((370, 1538, 650, 1560), radius=7, fill=(34, 102, 190, 255))
            d.rounded_rectangle((660, 1538, 930, 1560), radius=7, fill=(235, 111, 82, 255))
            playhead_x = 360 + int(600 * (frame / (total - 1)))
            d.line((playhead_x, 1510, playhead_x, 1568), fill=(255, 255, 255, 255), width=4)
            # Closing statement and master progress.
            d.text((W//2, 1660), "من الفكرة إلى أثرٍ ملموس", font=body_font, fill=WHITE,
                   anchor="mm", direction="rtl", language="ar")
            d.rounded_rectangle((100, 1780, 980, 1792), radius=6, fill=(16, 29, 45, 28))
            d.rounded_rectangle((100, 1780, 100+int(880*(frame/(total-1))), 1792),
                                radius=6, fill=CYAN)
            im.save(frame_dir / f"frame_{frame:05d}.png", optimize=True)

        # Build a visual contact sheet before the temporary frame sequence is removed.
        sample_frames = [0, FPS * 5, FPS * 10, FPS * 15, FPS * 19]
        thumbs = []
        for sample in sample_frames:
            shot = Image.open(frame_dir / f"frame_{sample:05d}.png").convert("RGB")
            shot.thumbnail((270, 480))
            thumbs.append(shot.copy())
        sheet = Image.new("RGB", (270 * len(thumbs), 480), BG)
        for i, shot in enumerate(thumbs):
            sheet.paste(shot, (i * 270, 0))
        sheet.save(output.with_suffix(".contact-sheet.jpg"), quality=88)

        spoken = "الفكرة تبدأ بالمعرفة، ثم تتحول إلى ابتكار، وتنتهي بإنجاز."
        voice = Path(tmp) / "voice.mp3"
        captions = Path(tmp) / "voice.vtt"
        voice_backend = "espeak-ng-offline"
        if shutil.which("edge-tts"):
            try:
                subprocess.run(["edge-tts", "--voice", "ar-SA-ZariyahNeural", "--rate=+0%",
                                "--text", spoken, "--write-media", str(voice),
                                "--write-subtitles", str(captions)], check=True,
                               capture_output=True, text=True, timeout=90)
                voice_backend = "edge-tts-ar-SA-ZariyahNeural-online"
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
                voice.unlink(missing_ok=True)
                captions.unlink(missing_ok=True)
        if not voice.exists() or voice.stat().st_size < 1000:
            voice = Path(tmp) / "voice.wav"
            subprocess.run(["espeak-ng", "-v", "ar", "-s", "142", "-w", str(voice), spoken], check=True)
            voice_backend = "espeak-ng-offline-fallback"
        if not voice.exists() or voice.stat().st_size < 1000:
            raise SystemExit("Arabic narration generation failed")
        voice_duration = float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(voice)], text=True).strip())
        if voice_duration > DURATION - 1:
            raise SystemExit(f"Demo narration ({voice_duration:.2f}s) exceeds visual timeline; extend DURATION.")
        if captions.exists():
            caption_text = captions.read_text(encoding="utf-8")
            if not caption_text.lstrip().startswith("WEBVTT"):
                caption_text = "WEBVTT" + chr(10) * 2 + re.sub(
                    r"([0-9]{2}:[0-9]{2}:[0-9]{2}),([0-9]{3})",
                    lambda match: match.group(1) + "." + match.group(2), caption_text)
            output.with_suffix(".vtt").write_text(caption_text, encoding="utf-8")
        else:
            # Phrase-level fallback caption; timing is explicitly approximate.
            fallback_vtt = "WEBVTT" + chr(10) * 2 + "00:00:00.000 --> 00:00:%.3f" % voice_duration + chr(10) + spoken + chr(10)
            output.with_suffix(".vtt").write_text(fallback_vtt, encoding="utf-8")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
               "-i", str(frame_dir / "frame_%05d.png"), "-i", str(voice),
               "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
               "-filter_complex", "[1:a]volume=1.0[voice];[2:a]volume=0.02[bed];[voice][bed]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1:LRA=11[a]",
               "-map", "0:v:0", "-map", "[a]",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
               "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart",
               "-t", str(DURATION), "-c:a", "aac", "-b:a", "160k", str(output)]
        run(cmd)

    # Validate the output and write a compact report.
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration:stream=codec_name,width,height,r_frame_rate",
                            "-of", "default=noprint_wrappers=1", str(output)],
                           check=True, capture_output=True, text=True)
    if output.stat().st_size < 100_000:
        raise SystemExit("Rendered MP4 is unexpectedly small")
    report = output.with_suffix(".qa.txt")
    report_lines = [
        "Render: PASS",
        "Arabic shaping: PASS (Pillow libraqm)",
        "Duration target: 20 seconds",
        "Voice backend: " + voice_backend,
        "Caption file: " + output.with_suffix(".vtt").name,
        "Audio filter target: -14 LUFS / -1 dBTP",
        "Automated technical QA: PASS",
        "Text overlap/clipping inspection: NOT_AUTOMATED",
        "Manual visual/audio review: NOT_VERIFIED",
        "User creative approval: PENDING",
        "Output bytes: %d" % output.stat().st_size,
        probe.stdout.strip()
    ]
    report.write_text(chr(10).join(report_lines) + chr(10), encoding="utf-8")
    print(f"Rendered: {output}")
    print(probe.stdout)
    print(f"QA report: {report}")

if __name__ == "__main__":
    main()
