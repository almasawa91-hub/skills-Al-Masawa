#!/usr/bin/env python3
"""Future Lab v2 — cinematic, Arabic-first product-demo motion graphics."""
from __future__ import annotations
import argparse, math, re, shutil, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, features

W,H,FPS=720,1280,24
ARABIC_FONT=None
BG=(6,8,22); WHITE=(245,247,255); MUTED=(164,177,211)
CYAN=(67,220,255); VIOLET=(151,112,255); MINT=(99,245,190)
ACCENTS=[(80,220,255),(171,127,255),(111,245,188),(255,105,126),(255,190,100),(102,164,255)]
TOOLS=[
 {"name":"Blender","tag":"استوديو ثلاثي الأبعاد","desc":"نمذجة • تحريك • مؤثرات بصرية","caption":"حوّل الفكرة إلى عالم ثلاثي الأبعاد.","voice":"أولاً، Blender. أنشئ المجسمات، وحرّكها، وابنِ مشاهد ومؤثرات ثلاثية الأبعاد."},
 {"name":"GIMP","tag":"تحرير الصور","desc":"تنقيح • طبقات • تركيب بصري","caption":"حرّر الصور وابنِ تكوينك بطبقات.","voice":"ثانياً، GIMP. حرّر الصور، ونقّح التفاصيل، وادمج الطبقات لصناعة تكوينك البصري."},
 {"name":"Inkscape","tag":"الرسم المتجهي","desc":"شعارات • أيقونات • مسارات","caption":"ارسم شعارات ورسومات قابلة للتكبير.","voice":"ثالثاً، Inkscape. ارسم الشعارات والأيقونات والمسارات المتجهية التي تبقى حادة عند أي حجم."},
 {"name":"OBS Studio","tag":"التسجيل والبث","desc":"مشاهد • مصادر • بث مباشر","caption":"اجمع الكاميرا والشاشة والصوت في مشهد.","voice":"رابعاً، OBS Studio. اجمع مصادر الشاشة والكاميرا والصوت، وسجّل أو ابث مشاهدك مباشرة."},
 {"name":"Audacity","tag":"تحرير الصوت","desc":"تسجيل • تنظيف • موجات صوتية","caption":"نظّف الصوت وشكّل إيقاع قصتك.","voice":"خامساً، Audacity. سجّل صوتك، ونظّف الضوضاء، وقصّ المقاطع الصوتية للبودكاست والفيديو."},
 {"name":"Kdenlive","tag":"مونتاج الفيديو","desc":"مسارات • عناوين • انتقالات","caption":"ركّب اللقطات وصمّم الإيقاع النهائي.","voice":"وأخيراً، Kdenlive. رتّب المقاطع على مسارات متعددة، وأضف العناوين والانتقالات، واضبط الصوت."},
]
INTRO="ست أدوات مفتوحة المصدر لصناعة المحتوى"
OUTRO="ابدأ بالأداة التي تخدم فكرتك"
NARRATION=("هل تريد أدوات قوية لصناعة المحتوى من دون اشتراكات مكلفة؟ إليك ستة مشاريع مفتوحة المصدر، لكل منها دور حقيقي في سير عملك. "
+ " ".join(x["voice"] for x in TOOLS)
+" لا تحتاج إلى استخدامها كلها. اختر ما يناسب مشروعك، وابدأ بالتجربة. الأدوات مفتوحة المصدر، والإبداع يبدأ منك.")

def run(c): subprocess.run(c,check=True)

def parse_vtt(path):
 text=path.read_text(encoding="utf-8",errors="replace")
 pattern=r"(\d{2}:\d{2}:\d{2}[.,]\d{3})\s+-->\s+(\d{2}:\d{2}:\d{2}[.,]\d{3})[^\n]*\n(.*?)(?=\n\s*\n|\Z)"
 def seconds(value):
  h,m,rest=value.replace(",",".").split(":"); return int(h)*3600+int(m)*60+float(rest)
 cues=[]
 for start,end,body in re.findall(pattern,text,re.S):
  body=re.sub(r"<[^>]+>","",body).strip().replace("\n"," ")
  if body: cues.append((seconds(start),seconds(end),body))
 return cues

def scene_boundaries(cues,duration):
 tokens=[]
 for start,end,caption in cues:
  for token in re.findall(r"[^\\W_]+",caption.casefold(),re.UNICODE):
   tokens.append((token,start))
 def locate(phrase):
  wanted=re.findall(r"[^\\W_]+",phrase.casefold(),re.UNICODE)
  if not wanted: return None
  words=[item[0] for item in tokens]
  for i in range(len(words)-len(wanted)+1):
   if words[i:i+len(wanted)]==wanted: return tokens[i][1]
  return None
 starts=[locate(tool["name"]) for tool in TOOLS]
 outro=locate("لا تحتاج إلى استخدامها")
 if all(x is not None for x in starts) and outro is not None:
  points=[0.0]+starts+[outro,duration]
  if all(points[i] < points[i+1] for i in range(len(points)-1)):
   return points
 intro=max(5.0,duration*.075); outro_len=max(6.0,duration*.085); body=(duration-intro-outro_len)/6
 points=[0.0]
 for weight in [intro]+[body]*6+[outro_len]: points.append(points[-1]+weight)
 return points

def active_caption(cues,t):
 for start,end,caption in cues:
  if start <= t < end: return caption
 return ""
def ease(x):
 x=max(0,min(1,x)); return x*x*(3-2*x)
def mix(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def loadfont(p,n): return ImageFont.truetype(p,n)
def txt(d,xy,s,f,fill,anchor="mm",rtl=True):
 d.text(xy,s,font=f,fill=fill,anchor=anchor,direction="rtl" if rtl else "ltr",language="ar" if rtl else "en")
def rr(d,xy,fill,outline=None,r=16,w=1): d.rounded_rectangle(xy,radius=r,fill=fill,outline=outline,width=w)
def line(d,pts,fill,w=2): d.line(pts,fill=fill,width=w,joint="curve")
def glow(im,xy,r,col,a=65):
 lay=Image.new("RGBA",im.size,(0,0,0,0)); q=ImageDraw.Draw(lay); x,y=xy
 q.ellipse((x-r,y-r,x+r,y+r),fill=(*col,a)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(r*.52)))
def base(t,accent):
 im=Image.new("RGBA",(W,H),(*BG,255)); glow(im,(W//2,390),490,VIOLET,38); glow(im,(90,1040),300,accent,27)
 d=ImageDraw.Draw(im,"RGBA")
 # slow drifting technical grid and star particles
 off=int(t*9)%80
 for x in range(-80+off,W,80): line(d,[(x,130),(x,H-100)],(78,94,145,24),1)
 for y in range(150,H-80,80): line(d,[(35,y),(W-35,y)],(78,94,145,20),1)
 for k in range(28):
  x=(k*181+int(t*(8+k%3)))%W; y=(k*271+int(math.sin(t*.7+k)*12))%H
  d.ellipse((x,y,x+2,y+2),fill=(151,190,255,100))
 rr(d,(36,36,684,102),(17,22,48,225),(74,93,150,150),22,1)
 txt(d,(360,69),"FUTURE LAB   /   OPEN SOURCE",loadfont(LATIN,17),(193,207,246),rtl=False)
 return im
def chrome(d,rect,title,accent):
 x1,y1,x2,y2=rect; rr(d,rect,(13,18,39,245),(86,101,151,190),20,2)
 rr(d,(x1,y1,x2,y1+48),(28,35,66,255),None,18)
 for i,c in enumerate([(255,102,122),(255,196,92),(102,235,170)]):
  d.ellipse((x1+20+i*20,y1+17,x1+30+i*20,y1+27),fill=(*c,255))
 txt(d,(x1+112,y1+24),title,loadfont(LATIN,15),(212,221,248),rtl=False)
def cube(d,cx,cy,s,t,col):
 # isometric wireframe cube with rotating projected vertices
 verts=[]
 for z in (-1,1):
  for y in (-1,1):
   for x in (-1,1):
    a=x*math.cos(t*.8)-y*math.sin(t*.8); b=x*math.sin(t*.8)+y*math.cos(t*.8)
    X=cx+(a*.72+z*.42)*s; Y=cy+(b*.42-z*.75)*s
    verts.append((X,Y))
 edges=[(0,1),(0,2),(0,4),(1,3),(1,5),(2,3),(2,6),(3,7),(4,5),(4,6),(5,7),(6,7)]
 for a,b in edges: line(d,[verts[a],verts[b]],(*col,235),4)
 for x,y in verts: d.ellipse((x-5,y-5,x+5,y+5),fill=(255,255,255,240))
def draw_blender(d,t,col):
 chrome(d,(35,165,685,790),"BLENDER  /  3D VIEWPORT",col)
 # viewport
 rr(d,(52,226,520,700),(8,13,30,255),(45,60,97,255),8)
 for i in range(9):
  y=280+i*46; line(d,[(65,y),(505,y)],(56,75,110,90),1)
 for i in range(10):
  x=80+i*45; line(d,[(x,240),(x,685)],(56,75,110,75),1)
 cube(d,290,470,155,t,col)
 # right property panel
 rr(d,(535,226,668,700),(20,26,50,255),None,8)
 for i in range(7):
  rr(d,(550,250+i*55,650,270+i*55),(44,55,86,255),None,5)
  rr(d,(550,250+i*55,550+25+(i*11)%60,270+i*55),(*col,210),None,5)
 # bottom timeline animated playhead
 rr(d,(52,718,668,764),(21,29,53,255),None,8)
 for i in range(12):
  x=70+i*48; line(d,[(x,727),(x,755)],(111,132,175,140),1)
 px=70+(t*95%560); line(d,[(px,720),(px,762)],(255,255,255,255),3)
def draw_gimp(d,t,col):
 chrome(d,(35,165,685,790),"GIMP  /  IMAGE EDITOR",col)
 # image canvas: stylized landscape composite
 rr(d,(52,226,505,700),(9,14,31,255),None,8)
 # sky gradient strips
 for y in range(240,680,8):
  q=(y-240)/440; c=mix((28,52,92),(11,21,46),q)
  d.rectangle((65,y,492,y+8),fill=(*c,255))
 d.ellipse((335,300,425,390),fill=(255,205,130,245))
 # mountains and foreground
 line(d,[(65,575),(160,420),(240,540),(325,390),(492,560)],(102,184,204,255),18)
 line(d,[(65,625),(190,500),(280,610),(390,480),(492,610)],(52,135,139,255),28)
 d.rectangle((65,625,492,680),fill=(19,78,76,255))
 # brush reveal cursor
 bx=130+(t*110%300); by=510+math.sin(t*2)*55
 d.ellipse((bx-34,by-34,bx+34,by+34),outline=(*col,240),width=4)
 # layers panel
 rr(d,(520,226,668,700),(20,26,50,255),None,8); txt(d,(594,250),"LAYERS",loadfont(LATIN,14),WHITE,rtl=False)
 for i in range(6):
  yy=280+i*62; rr(d,(535,yy,653,yy+48),(37,47,75,255),(*col,120) if i==int(t*1.3)%6 else None,6)
  rr(d,(544,yy+8,570,yy+39),(*ACCENTS[i%6],230),None,4)
  line(d,[(580,yy+16),(640,yy+16)],(195,205,232,190),3)
  line(d,[(580,yy+29),(625,yy+29)],(104,121,165,160),2)
def draw_inkscape(d,t,col):
 chrome(d,(35,165,685,790),"INKSCAPE  /  VECTOR CANVAS",col)
 rr(d,(52,226,668,700),(248,249,252,255),None,8)
 # vector bezier abstract mark, handles and nodes
 pts=[(210,570),(250,330),(390,300),(490,470),(385,610),(210,570)]
 line(d,pts,(*col,255),9)
 # animated path draw
 p=ease((t%5)/3)
 d.arc((195,285,510,630),195,195+260*p,fill=(31,43,72,255),width=4)
 for i,(x,y) in enumerate(pts[:-1]):
  d.line((x,y,x+(i%2-0.5)*85,y-65),fill=(78,115,190,190),width=2)
  d.ellipse((x-11,y-11,x+11,y+11),fill=(255,255,255,255),outline=(*col,255),width=4)
 # tools and swatches
 for i in range(8):
  y=252+i*52; rr(d,(70,y,108,y+36),(226,232,243,255),None,7)
  d.ellipse((82,y+10,96,y+24),fill=(*ACCENTS[i%6],255))
 for i in range(6):
  d.ellipse((530+i*20,640,545+i*20,655),fill=(*ACCENTS[i],255))
def draw_obs(d,t,col):
 chrome(d,(35,165,685,790),"OBS STUDIO  /  LIVE PRODUCTION",col)
 # preview stage
 rr(d,(52,226,500,545),(6,12,26,255),(62,78,120,255),8)
 rr(d,(76,250,476,520),(17,31,57,255),None,5)
 # simulated live composition / camera card
 d.ellipse((205,300,335,430),fill=(31,65,91,255),outline=(*col,220),width=4)
 rr(d,(175,420,365,492),(32,47,73,255),None,20)
 rr(d,(86,265,190,295),(210,43,71,255),None,8); txt(d,(138,280),"LIVE",loadfont(LATIN,15),WHITE,rtl=False)
 # audio meter
 for i in range(28):
  h=12+int((.5+.5*math.sin(t*4+i*.42))*72)
  x=75+i*14; rr(d,(x,590-h,x+8,590),(*mix((40,180,130),(255,85,100),i/27),230),None,3)
 # scenes and sources
 for j in range(3):
  rr(d,(52+j*207,630,250+j*207,750),(24,33,60,255),(*col,120) if j==int(t*0.7)%3 else None,8,2)
  txt(d,(151+j*207,665),["SCENES","SOURCES","MIXER"][j],loadfont(LATIN,15),(216,225,247),rtl=False)
  for k in range(2): rr(d,(70+j*207,690+k*20,225+j*207,700+k*20),(69,85,125,255),None,4)
def draw_audacity(d,t,col):
 chrome(d,(35,165,685,790),"AUDACITY  /  AUDIO WORKSTATION",col)
 # track panels
 for tr in range(3):
  y=230+tr*150; rr(d,(52,y,668,y+130),(12,19,39,255),None,8)
  rr(d,(62,y+12,145,y+116),(31,42,70,255),None,6)
  txt(d,(103,y+44),["VOICE","MUSIC","FX"][tr],loadfont(LATIN,13),(219,229,249),rtl=False)
  # waveform animated and variable amplitude
  pts=[]
  for i in range(460):
   x=158+i
   amp=(22+tr*7)*(0.25+0.75*abs(math.sin(i*.019+tr)))
   val=math.sin(i*.19+t*(1.2+tr*.2))*amp
   pts.append((x,y+65+val))
  line(d,pts,(*ACCENTS[tr+1],240),2)
  line(d,[(158,y+65),(618,y+65)],(89,109,151,100),1)
 # playhead
 px=160+(t*125%455); line(d,[(px,218),(px,682)],(255,255,255,245),3)
 rr(d,(52,700,668,760),(25,34,61,255),None,8)
 for i in range(24):
  h=12+int(34*abs(math.sin(t*3+i*.35))); rr(d,(70+i*24,744-h,84+i*24,744),(*col,220),None,4)
def draw_kdenlive(d,t,col):
 chrome(d,(35,165,685,790),"KDENLIVE  /  MULTITRACK EDIT",col)
 # monitor
 rr(d,(52,226,365,465),(8,13,29,255),None,8)
 rr(d,(70,244,347,445),(19,37,59,255),None,5)
 # scene thumbnail
 d.ellipse((235,275,310,350),fill=(255,193,120,240))
 line(d,[(70,390),(145,300),(210,385),(280,315),(347,395)],(86,194,205,255),12)
 # bin panel
 rr(d,(380,226,668,465),(20,27,51,255),None,8)
 for i in range(3):
  x=395+i*88; rr(d,(x,246,x+75,310),(*ACCENTS[i],210),None,5)
  rr(d,(x,320,x+75,335),(73,88,126,255),None,4)
 # timeline tracks
 for tr in range(4):
  y=500+tr*62; rr(d,(52,y,668,y+50),(18,25,47,255),None,6)
  txt(d,(83,y+25),f"V{tr+1}",loadfont(LATIN,12),MUTED,rtl=False)
  x0=125
  for k in range(3+(tr%2)):
   ww=72+(k*17)%45; xx=x0+k*ww
   rr(d,(xx,y+8,xx+ww-5,y+42),(*ACCENTS[(tr+k)%6],190),None,5)
 px=125+(t*115%520); line(d,[(px,490),(px,735)],(255,255,255,255),3)
def render_scene(t,scene,local,fonts,caption_override=""):
 title,sub,accent=scene
 im=base(t,accent); d=ImageDraw.Draw(im,"RGBA")
 # intro / six product scenes / finale
 if title=="INTRO":
  txt(d,(360,250),"مختبرك الإبداعي",fonts["big"],WHITE)
  txt(d,(360,330),"ست أدوات مفتوحة المصدر",fonts["mid"],CYAN)
  # six connected orbiting nodes
  cx,cy=360,660
  for j in range(6):
   a=t*.42+j*math.tau/6; x=cx+math.cos(a)*205; y=cy+math.sin(a)*170
   line(d,[(cx,cy),(x,y)],(*ACCENTS[j],125),3)
   rr(d,(x-37,y-37,x+37,y+37),(*ACCENTS[j],235),None,24)
   txt(d,(x,y),str(j+1),loadfont(LATIN,28),(8,12,27),rtl=False)
  rr(d,(90,920,630,1000),(18,25,53,225),(*CYAN,160),24,2)
  txt(d,(360,960),"من الفكرة… إلى صناعة المحتوى",fonts["mid"],WHITE)
 elif title=="OUTRO":
  txt(d,(360,260),"الإبداع يبدأ منك",fonts["big"],WHITE)
  txt(d,(360,345),"اختر الأداة التي تخدم فكرتك",fonts["mid"],CYAN)
  # six cards connected by persistent animated wire
  xs=[95,201,307,413,519,625]; y=650
  for j,x in enumerate(xs):
   if j<5: line(d,[(x+23,y),(xs[j+1]-23,y)],(*ACCENTS[j],220),5)
   rr(d,(x-25,y-25,x+25,y+25),(*ACCENTS[j],240),None,14)
   txt(d,(x,y+75),str(j+1),loadfont(LATIN,19),WHITE,rtl=False)
  rr(d,(75,900,645,1000),(18,25,53,235),(*MINT,170),24,2)
  txt(d,(360,950),"استكشف • جرّب • ابتكر",fonts["mid"],MINT)
 else:
  tool=TOOLS[int(title)-1]; idx=int(title)-1
  txt(d,(360,170),tool["name"],fonts["latin_big"],WHITE,rtl=False)
  txt(d,(360,235),tool["tag"],fonts["mid"],accent)
  # application-specific animated workspace
  [draw_blender,draw_gimp,draw_inkscape,draw_obs,draw_audacity,draw_kdenlive][idx](d,t,accent)
  txt(d,(360,865),tool["desc"],fonts["small"],(218,226,247))
  rr(d,(65,940,655,1040),(18,25,53,235),(*accent,175),20,2)
  txt(d,(360,990),tool["caption"],fonts["mid"],WHITE)
  # camera focus brackets and moving scan line
  sy=190+int((t*110)%560)
  line(d,[(43,sy),(60,sy),(60,sy+22)],(*accent,120),2)
 # caption strip: intentionally burned into picture for mobile viewing
 caption=caption_override or (INTRO if title=="INTRO" else OUTRO if title=="OUTRO" else TOOLS[int(title)-1]["caption"])
 rr(d,(42,1100,678,1190),(2,5,16,230),(75,92,145,120),18,1)
 cap_font=fonts["caption"]
 while cap_font.size>18 and d.textbbox((0,0),caption,font=cap_font,direction="rtl",language="ar")[2]>590:
  cap_font=loadfont(ARABIC_FONT,cap_font.size-1)
 txt(d,(360,1145),caption,cap_font,WHITE)
 # progress line
 rr(d,(45,1225,675,1232),(53,65,103,180),None,4)
 return im.convert("RGB")
def main():
 global LATIN, ARABIC_FONT
 ap=argparse.ArgumentParser(); ap.add_argument("--output",default="out/6-open-source-tools/6-open-source-tools-v2.mp4"); a=ap.parse_args()
 if not shutil.which("ffmpeg") or not shutil.which("ffprobe"): raise SystemExit("FFmpeg/ffprobe missing")
 if not features.check("raqm"): raise SystemExit("Pillow libraqm required")
 arabic=next((p for p in ["/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf","/usr/share/fonts/truetype/noto/NotoSansArabic[wght].ttf"] if Path(p).exists()),None)
 if not arabic: raise SystemExit("Noto Arabic font missing")
  ARABIC_FONT=arabic
 LATIN="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
 if not Path(LATIN).exists(): LATIN=arabic
 fonts={"big":loadfont(arabic,54),"mid":loadfont(arabic,34),"small":loadfont(arabic,25),"caption":loadfont(arabic,27),"latin_big":loadfont(LATIN,48)}
 out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(prefix="future-lab-v2-") as tmp:
  tmp=Path(tmp); audio=tmp/"voice.mp3"; vtt=tmp/"voice.vtt"; backend="espeak-ng"
  if shutil.which("edge-tts"):
   try:
    run(["edge-tts","--voice","ar-SA-ZariyahNeural","--rate=+7%","--text",NARRATION,"--write-media",str(audio),"--write-subtitles",str(vtt)])
    backend="edge-tts ar-SA-ZariyahNeural"
   except Exception: audio.unlink(missing_ok=True); vtt.unlink(missing_ok=True)
  if not audio.exists() or audio.stat().st_size<1000:
   run(["espeak-ng","-v","ar","-s","155","-w",str(tmp/"voice.wav"),NARRATION]); audio=tmp/"voice.wav"
  duration=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(audio)],text=True).strip())
  cues=parse_vtt(vtt) if vtt.exists() else []
  bounds=scene_boundaries(cues,duration)
  scenes=[("INTRO",INTRO,CYAN)]+[(str(i+1),x["tag"],ACCENTS[i]) for i,x in enumerate(TOOLS)]+[("OUTRO",OUTRO,MINT)]
  starts=bounds[:-1]; weights=[bounds[i+1]-bounds[i] for i in range(len(bounds)-1)]
  total_dur=duration+1.0
  frames=tmp/"frames"; frames.mkdir(); total=math.ceil(total_dur*FPS)
  for fi in range(total):
   t=fi/FPS; si=max(i for i,start in enumerate(starts) if start<=t)
   si=min(si,len(scenes)-1); local=(t-starts[si])/weights[si]
   caption=active_caption(cues,t)
   im=render_scene(t,scenes[si],local,fonts,caption)
   im.save(frames/f"f{fi:05d}.jpg",quality=93,optimize=True)
  # External word-level VTT from neural TTS when available; fallback still supplies a readable phrase caption.
  if vtt.exists():
   cap=vtt.read_text(encoding="utf-8",errors="replace")
   if not cap.lstrip().startswith("WEBVTT"): cap="WEBVTT\n\n"+cap.replace(",",".")
   out.with_suffix(".vtt").write_text(cap,encoding="utf-8")
  else:
   out.with_suffix(".vtt").write_text("WEBVTT\n\n00:00:00.000 --> 00:00:06.000\n"+INTRO+"\n",encoding="utf-8")
  cmd=["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",str(frames/"f%05d.jpg"),"-i",str(audio),"-filter_complex","[1:a]loudnorm=I=-14:TP=-1:LRA=11[a]","-map","0:v:0","-map","[a]","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-r",str(FPS),"-movflags","+faststart","-t",f"{total_dur:.3f}","-c:a","aac","-b:a","160k",str(out)]
  run(cmd)
  # Contact sheet samples every scene midpoint
  thumbs=[]
  for s,w in zip(starts,weights):
   p=frames/f"f{int((s+w*.55)*FPS):05d}.jpg"; im=Image.open(p); im.thumbnail((180,320)); thumbs.append(im.copy())
  sheet=Image.new("RGB",(720,640),BG)
  for i,im in enumerate(thumbs): sheet.paste(im,((i%4)*180,(i//4)*320))
  sheet.save(out.with_suffix(".contact-sheet.jpg"),quality=92)
  probe=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_name,width,height,r_frame_rate","-of","default=noprint_wrappers=1",str(out)],capture_output=True,text=True,check=True)
  run(["ffmpeg","-v","error","-i",str(out),"-f","null","-"])
  (out.with_suffix(".qa.txt")).write_text("\n".join(["Render: PASS","Full decode: PASS","Arabic shaping: Pillow libraqm","Voice backend: "+backend,"Burned-in Arabic scene captions: PASS","Timed phrase captions: "+("Edge TTS VTT; burned into video by cue timestamps" if vtt.exists() else "fallback intro phrase only"),"Manual visual review: REQUIRED","Pronunciation review: REQUIRED","Target: 720x1280, 24fps, H.264/AAC","",probe.stdout])+"\n",encoding="utf-8")
  print("Rendered",out); print(probe.stdout); print("Voice backend",backend)
if __name__=="__main__": main()
