#!/usr/bin/env python3
"""Future Lab: Arabic-first six-open-source-tools vertical motion film."""
from __future__ import annotations
import argparse, math, os, shutil, subprocess, tempfile, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, features

W,H,FPS=720,1280,24
BG=(7,9,25); WHITE=(244,246,255); CYAN=(55,217,255); VIOLET=(132,91,255); MINT=(107,255,199); AMBER=(255,184,107)
TOOLS=[
 ("Blender","عالم ثلاثي الأبعاد","مجسّمات • تحريك • مؤثرات","3D", "ar"),
 ("GIMP","حرّر الصورة","تنقيح • تركيب • تصميم","IMG","ar"),
 ("Inkscape","ارسم بلا حدود","شعارات • أيقونات • رسوم متجهية","SVG","ar"),
 ("OBS Studio","سجّل وابث","تسجيل الشاشة • البث المباشر","REC","ar"),
 ("Audacity","نقِّ الصوت","تسجيل • تنظيف • تحرير صوتي","WAV","ar"),
 ("Kdenlive","اصنع قصتك","مسارات • عناوين • انتقالات","EDIT","ar"),
]
NARRATION=("هل تحتاج أدوات احترافية لصناعة المحتوى، من دون أن تبدأ باشتراكات مكلفة؟ "
"تعرّف إلى ستة مشاريع مفتوحة المصدر، يمكن أن تشكّل معاً مختبراً إبداعياً متكاملاً. "
"أولاً، Blender. مساحة ثلاثية الأبعاد لصناعة المجسمات، والتحريك، والمؤثرات، وحتى المشاهد السينمائية. "
"ثانياً، GIMP. لتحرير الصور، وتنقيحها، وتركيب العناصر، وصناعة تصاميمك البصرية. "
"ثالثاً، Inkscape. عندما تحتاج شعارات ورسومات وأيقونات متجهية تبقى واضحة مهما كبر حجمها. "
"رابعاً، OBS Studio. سجّل الشاشة، وابنِ مشاهد البث المباشر، وامزج مصادر الصوت والصورة في مكان واحد. "
"خامساً، Audacity. سجّل صوتك، ونظّف الضوضاء، وعدّل المقاطع الصوتية والبودكاست. "
"وأخيراً، Kdenlive. اجمع المقاطع على مسارات متعددة، وأضف العناوين والانتقالات، واضبط الألوان والصوت. "
"الفكرة ليست أن تستخدمها كلها؛ بل أن تختار الأدوات التي تخدم عملك. ستة مشاريع، ومجالات مختلفة، "
"وحرية أكبر لتصنع بطريقتك. احفظ الفيديو، وابدأ باستكشاف الأداة الأقرب إلى فكرتك.")
def run(cmd): subprocess.run(cmd,check=True)
def ease(x):
 x=max(0.,min(1.,x)); return x*x*(3-2*x)
def font(path,size): return ImageFont.truetype(path,size)
def glow_layer(size, center, radius, color, alpha=70):
 layer=Image.new("RGBA",size,(0,0,0,0)); d=ImageDraw.Draw(layer)
 x,y=center; d.ellipse((x-radius,y-radius,x+radius,y+radius),fill=(*color,alpha))
 return layer.filter(ImageFilter.GaussianBlur(radius*.55))
def centered(d,xy,text,f,fill,**kw): d.text(xy,text,font=f,fill=fill,anchor="mm",direction="rtl",language="ar",**kw)
def draw_icon(d,kind,cx,cy,s,t,color):
 # Original abstract glyphs; never official logos.
 if kind=="3D":
  pts=[(cx,cy-s),(cx+s*.78,cy-s*.48),(cx+s*.78,cy+s*.45),(cx,cy+s),(cx-s*.78,cy+s*.45),(cx-s*.78,cy-s*.48)]
  d.line(pts+[pts[0]],fill=(*color,245),width=5,joint="curve")
  d.line((cx,cy-s,cx,cy+s),fill=(*color,210),width=4)
  d.line((cx-s*.78,cy-s*.48,cx,cy),fill=(*color,210),width=4)
  d.line((cx+s*.78,cy-s*.48,cx,cy),fill=(*color,210),width=4)
 elif kind=="IMG":
  d.rounded_rectangle((cx-s,cy-s*.7,cx+s,cy+s*.7),radius=22,outline=(*color,245),width=6)
  d.ellipse((cx+s*.35,cy-s*.38,cx+s*.58,cy-s*.15),outline=(*color,245),width=5)
  d.line((cx-s*.8,cy+s*.48,cx-s*.1,cy-s*.12,cx+s*.18,cy+s*.18,cx+s*.48,cy-s*.08,cx+s*.82,cy+s*.48),fill=(*color,245),width=6,joint="curve")
 elif kind=="SVG":
  d.line((cx-s,cy+s*.45,cx-s*.45,cy-s*.45,cx+s*.2,cy+s*.1,cx+s,cy-s*.55),fill=(*color,245),width=7)
  for x,y in [(cx-s,cy+s*.45),(cx-s*.45,cy-s*.45),(cx+s*.2,cy+s*.1),(cx+s,cy-s*.55)]:
   d.ellipse((x-10,y-10,x+10,y+10),fill=(*color,255))
 elif kind=="REC":
  d.rounded_rectangle((cx-s,cy-s*.65,cx+s,cy+s*.65),radius=24,outline=(*color,245),width=6)
  d.ellipse((cx-22,cy-22,cx+22,cy+22),fill=(255,92,120,255))
  d.arc((cx-s*.62,cy-s*.95,cx+s*.62,cy+s*.95),190,350,fill=(*color,230),width=5)
 elif kind=="WAV":
  pts=[]
  for i in range(101):
   x=cx-s+i*2*s/100; y=cy+math.sin(i*.38+t*5)*s*.42*(.3+.7*math.sin(i/100*math.pi))
   pts.append((x,y))
  d.line(pts,fill=(*color,255),width=7)
 elif kind=="EDIT":
  for j in range(3):
   y=cy-s*.55+j*s*.55
   x0=cx-s*.95+(j%2)*s*.18; x1=cx+s*.95-(j%2)*s*.18
   d.rounded_rectangle((x0,y,x1,y+s*.28),radius=10,outline=(*color,235),width=4)
  px=cx-s*.9+((t*90)%(s*1.8))
  d.line((px,cy-s*.9,px,cy+s*.9),fill=(255,255,255,245),width=4)
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--output",default="out/6-open-source-tools/6-open-source-tools-master.mp4"); a=ap.parse_args()
 if not shutil.which("ffmpeg") or not shutil.which("ffprobe"): raise SystemExit("FFmpeg and ffprobe required")
 if not features.check("raqm"): raise SystemExit("Pillow libraqm is required for Arabic shaping")
 fp=next((p for p in ["/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf","/usr/share/fonts/truetype/noto/NotoSansArabic[wght].ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"] if Path(p).exists()),None)
 if not fp: raise SystemExit("Noto Arabic font not found")
 latin="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; latin=latin if Path(latin).exists() else fp
 f_big=font(fp,55); f_mid=font(fp,37); f_small=font(fp,27); f_latin=font(latin,31); f_micro=font(latin,19)
 out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(prefix="future-lab-") as td:
  td=Path(td); voice=td/"voice.mp3"; vtt=td/"voice.vtt"; backend="espeak-ng-offline-fallback"
  if shutil.which("edge-tts"):
   try:
    run(["edge-tts","--voice","ar-SA-ZariyahNeural","--rate=+4%","--text",NARRATION,"--write-media",str(voice),"--write-subtitles",str(vtt)])
    backend="edge-tts-ar-SA-ZariyahNeural-online"
   except Exception:
    voice.unlink(missing_ok=True); vtt.unlink(missing_ok=True)
  if not voice.exists() or voice.stat().st_size<1000:
   if not shutil.which("espeak-ng"): raise SystemExit("Neither edge-tts nor espeak-ng is available")
   voice=td/"voice.wav"; run(["espeak-ng","-v","ar","-s","148","-w",str(voice),NARRATION])
  vd=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(voice)],text=True).strip())
  duration=vd+2.8; total=math.ceil(duration*FPS)
  # Timed scene windows follow the measured narration, not a forced duration.
  starts=[0.0,vd*.16,vd*.29,vd*.42,vd*.55,vd*.68,vd*.81,vd*.94]
  ends=[starts[i+1] for i in range(7)]+[duration]
  colors=[CYAN,VIOLET,MINT,AMBER,(255,112,164),(132,190,255)]
  frames=td/"frames"; frames.mkdir()
  for fi in range(total):
   t=fi/FPS
   scene=max(0,min(7,next((i for i,e in enumerate(ends) if t<e),7)))
   local=(t-starts[scene])/max(.01,ends[scene]-starts[scene]); reveal=ease(local/.42)
   im=Image.new("RGBA",(W,H),(*BG,255))
   # Atmospheric gradients and a deep starfield.
   im.alpha_composite(glow_layer((W,H),(W//2,350),520,VIOLET,70))
   im.alpha_composite(glow_layer((W,H),(150,980),360,CYAN,35))
   d=ImageDraw.Draw(im,"RGBA")
   for k in range(34):
    x=(k*197+fi* (1+(k%3)))%W; y=(k*313+int(math.sin(t*.7+k)*28))%H
    r=2+(k%3); d.ellipse((x-r,y-r,x+r,y+r),fill=(145,180,255,55+(k%4)*18))
   # Fine concentric orbital rings drift continuously.
   for rr in (245,305,370):
    d.arc((W/2-rr,H/2-rr,W/2+rr,H/2+rr),int(t*12)%360,int(t*12)%360+220,fill=(83,105,205,45),width=2)
   d.rounded_rectangle((48,54,310,99),radius=22,fill=(32,35,75,210),outline=(93,108,220,170),width=2)
   d.text((178,77),"FUTURE LAB  /  OPEN SOURCE",font=f_micro,fill=(190,208,255,255),anchor="mm")
   if scene==0:
    centered(d,(W//2,270),"مختبرك الإبداعي يبدأ هنا",f_big,WHITE)
    centered(d,(W//2,365),"ست أدوات مفتوحة المصدر",f_mid,CYAN)
    # portal with orbiting six glyph nodes
    cx,cy=W//2,740; d.ellipse((cx-235,cy-235,cx+235,cy+235),outline=(68,210,255,170),width=5)
    d.ellipse((cx-185,cy-185,cx+185,cy+185),outline=(139,93,255,150),width=3)
    for j in range(6):
     ang=t*.7+j*math.tau/6; x=cx+math.cos(ang)*210; y=cy+math.sin(ang)*210
     d.ellipse((x-34,y-34,x+34,y+34),fill=(*colors[j],230))
    centered(d,(cx,cy),"6",font(fp,118),WHITE)
    centered(d,(W//2,1055),"أدوات مختلفة… وحرية أكبر",f_mid,WHITE)
   elif scene<=6:
    idx=scene-1; name,headline,desc,kind,_=TOOLS[idx]; col=colors[idx]
    # Entrance ring grows, then settles behind the emblem.
    cx,cy=W//2,470; rr=130+int(85*reveal)
    d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=(*col,220),width=5)
    d.ellipse((cx-rr-28,cy-rr-28,cx+rr+28,cy+rr+28),outline=(*col,80),width=2)
    draw_icon(d,kind,cx,cy,95,t,col)
    # Tool number and name with clean Latin lockup.
    d.rounded_rectangle((62,680,160,734),radius=18,fill=(*col,38),outline=(*col,220),width=2)
    d.text((111,707),f"0{idx+1} / 06",font=f_micro,fill=(*col,255),anchor="mm")
    d.text((W//2,820),name,font=f_latin,fill=WHITE,anchor="mm")
    centered(d,(W//2,910),headline,f_big,col)
    centered(d,(W//2,1000),desc,f_small,(208,215,244,255))
    # Technical annotation lines and orbiting points.
    for j in range(5):
     yy=1080+j*18; x1=120+j*22; x2=600-j*18
     d.line((x1,yy,x2,yy),fill=(*col,22+j*9),width=2)
    d.ellipse((W//2-8,1160-8,W//2+8,1160+8),fill=(*col,255))
   else:
    centered(d,(W//2,310),"اختر ما يخدم فكرتك",f_big,WHITE)
    centered(d,(W//2,405),"ستة مشاريع… ومجالات مختلفة",f_mid,CYAN)
    # Six tools form a connected constellation.
    pts=[]
    for j in range(6):
     ang=-math.pi/2+j*math.tau/6; x=W/2+math.cos(ang)*220; y=720+math.sin(ang)*220; pts.append((x,y))
    for j in range(6):
     p=pts[j]; q=pts[(j+1)%6]; prog=ease((local-j*.07)/.55)
     d.line((p[0],p[1],p[0]+(q[0]-p[0])*prog,p[1]+(q[1]-p[1])*prog),fill=(72,220,255,180),width=4)
    for j,(x,y) in enumerate(pts):
     d.ellipse((x-27,y-27,x+27,y+27),fill=(*colors[j],255),outline=(255,255,255,210),width=2)
    centered(d,(W//2,1080),"استكشف • جرّب • ابتكر",f_mid,MINT)
    centered(d,(W//2,1160),"احفظ الفيديو وابدأ من الأداة الأقرب لك",f_small,WHITE)
   # Stable lower caption-safe strip and progress line.
   d.rounded_rectangle((54,H-108,W-54,H-54),radius=18,fill=(3,5,16,180),outline=(91,108,170,90),width=1)
   d.rounded_rectangle((54,H-24, W-54,H-18),radius=3,fill=(50,60,105,150))
   d.rounded_rectangle((54,H-24,54+int((W-108)*fi/max(1,total-1)),H-18),radius=3,fill=CYAN)
   im.convert("RGB").save(frames/f"f{fi:05d}.jpg",quality=91,optimize=True)
  # Keep generated neural captions when present; normalize SRT timestamps to WebVTT.
  if vtt.exists():
   cap=vtt.read_text(encoding="utf-8",errors="replace")
   if not cap.lstrip().startswith("WEBVTT"): cap="WEBVTT\n\n"+re.sub(r"(\d{2}:\d{2}:\d{2}),(\d{3})",r"\1.\2",cap)
   out.with_suffix(".vtt").write_text(cap,encoding="utf-8")
  else:
   out.with_suffix(".vtt").write_text("WEBVTT\n\n00:00:00.000 --> 00:00:"+f"{vd:06.3f}".replace(".", ".")+"\n"+NARRATION+"\n",encoding="utf-8")
  cmd=["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",str(frames/"f%05d.jpg"),"-i",str(voice),"-f","lavfi","-i","anullsrc=channel_layout=stereo:sample_rate=48000","-filter_complex","[1:a]volume=1.0[v];[2:a]volume=0.018[b];[v][b]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1:LRA=11[a]","-map","0:v:0","-map","[a]","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-r",str(FPS),"-movflags","+faststart","-t",f"{duration:.3f}","-c:a","aac","-b:a","160k",str(out)]
  run(cmd)
  # Contact sheet: opening, each tool segment, closing.
  samples=[int(min(total-1,max(0,(starts[i]+ends[i])/2*FPS))) for i in range(8)]
  thumbs=[]
  for n in samples:
   shot=Image.open(frames/f"f{n:05d}.jpg").convert("RGB"); shot.thumbnail((180,320)); thumbs.append(shot.copy())
  sheet=Image.new("RGB",(180*4,320*2),BG)
  for i,shot in enumerate(thumbs): sheet.paste(shot,((i%4)*180,(i//4)*320))
  sheet.save(out.with_suffix(".contact-sheet.jpg"),quality=90)
  probe=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_name,width,height,r_frame_rate","-of","default=noprint_wrappers=1",str(out)],check=True,capture_output=True,text=True)
  run(["ffmpeg","-v","error","-i",str(out),"-f","null","-"])
  loud=subprocess.run(["ffmpeg","-hide_banner","-i",str(out),"-af","loudnorm=I=-14:TP=-1:LRA=11:print_format=summary","-f","null","-"],capture_output=True,text=True).stderr
  (out.with_suffix(".loudness.txt")).write_text(loud,encoding="utf-8")
  qa=["Render: PASS","Full decode: PASS","Arabic shaping: PASS (Pillow libraqm)","Voice backend: "+backend,f"Measured narration: {vd:.2f}s",f"Video duration: {duration:.2f}s","Caption timing: "+("neural VTT supplied by edge-tts; verify by listening" if vtt.exists() else "single approximate phrase caption"),"Visual/manual review: NOT_VERIFIED","Pronunciation/listening review: NOT_VERIFIED","User creative approval: PENDING","Target: 720x1280, 24fps, H.264/AAC","",probe.stdout.strip()]
  out.with_suffix(".qa.txt").write_text("\n".join(qa)+"\n",encoding="utf-8")
  print("Rendered:",out); print(probe.stdout); print("Voice backend:",backend); print("QA:",out.with_suffix(".qa.txt"))
if __name__=="__main__": main()
