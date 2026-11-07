"""ปกตอน 125 (9:16) — ช็อตฮุก ทุบหม้อข้าว จาก scene.js ที่ t=1.9 + ข้อความปก
  python make_cover.py && cd cover && npx hyperframes snapshot --at 0 -o ../snapcover"""
import re, shutil
from pathlib import Path
H = Path(__file__).resolve().parent
V, C = H / "video", H / "cover"
if C.exists():
    shutil.rmtree(C)
C.mkdir()
for d in ("fonts", "assets", "three"):
    shutil.copytree(V / d, C / d)
for f in ("scene.js", "data.js", "gsap.min.js", "hyperframes.json"):
    shutil.copy(V / f, C / f)
html = (V / "index.html").read_text(encoding="utf-8")
html = re.sub(r"\s*<audio[^>]*></audio>", "", html)
html = re.sub(r'data-duration="[\d.]+"', 'data-duration="1"', html)
html = html.replace("#caps {", "#caps { display:none;")
extra = '''
      <div id="cv" style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:25;font-family:NST,serif;text-align:center">
        <div style="position:absolute;left:0;top:1430px;width:1080px;font-size:96px;font-weight:700;color:#F2EBDD;-webkit-text-stroke:18px #1E1712;paint-order:stroke fill">ทุบ<span style="color:#D9B36A">หม้อข้าว</span>ตีเมือง</div>
        <div style="position:absolute;left:290px;top:1600px;width:500px;height:8px;background:#B58B45"></div>
        <div style="position:absolute;left:0;top:1650px;width:1080px;font-size:54px;font-weight:600;color:#D9B36A;-webkit-text-stroke:10px #1E1712;paint-order:stroke fill">พระยาตาก · จันทบุรี พ.ศ. 2310</div>
        <div style="position:absolute;left:0;top:1770px;width:1080px;font-size:44px;font-weight:700;color:#F2EBDD;-webkit-text-stroke:9px #1E1712;paint-order:stroke fill">เล่าไม่รู้บ้าง...รู้บ้าง</div>
      </div>'''
html = html.replace('<div id="caps"></div>', '<div id="caps"></div>' + extra)
html = html.replace("window.__renderAt(tl.time());", "window.__renderAt(1.9);").replace("window.__renderAt(e.detail.time);", "window.__renderAt(1.9);")
html = html.replace('<script src="data.js"></script>', '<script src="data.js"></script><script>window.__hfThreeTime = 1.9;</script>')
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok")
