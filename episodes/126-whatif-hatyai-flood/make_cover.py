"""ปกตอน 126 (9:16) ภาพดาวเทียมหาดใหญ่จริง + คลองอู่ตะเภาเรืองฟ้า + น้ำท่วมครึ่งล่าง
  python make_cover.py && cd cover && npx hyperframes snapshot --at 0 --no-end -o ../snapcover"""
import json, shutil
from pathlib import Path
from PIL import Image

H = Path(__file__).resolve().parent
C = H / "cover"
(C / "fonts").mkdir(parents=True, exist_ok=True); (C / "assets").mkdir(exist_ok=True)
for f in (H / "video" / "fonts").glob("*"):
    shutil.copy(f, C / "fonts" / f.name)
shutil.copy(H / "video" / "assets" / "watermark.png", C / "assets" / "watermark.png")
shutil.copy(H / "video" / "hyperframes.json", C / "hyperframes.json")
M = json.loads((H / "video" / "hatyai.json").read_text(encoding="utf-8"))[0]
PX = 2600
# กรอบ 0.32° x 0.66° รอบแม่สาย -> 1080x1920
L0, B1 = 100.31, 7.30
K = 1080 / (0.32 * PX)
im = Image.open(H / "video" / "assets" / "hatyai.webp").convert("RGB")
x0, y0 = (L0 - M["lon0"]) * PX, (M["lat1"] - B1) * PX
im.crop((int(x0), int(y0), int(x0 + 0.32 * PX), int(y0 + 1920 / K))).resize((1080, 1920)).save(C / "assets" / "bg.jpg", quality=90)
fx = lambda lon: (lon - L0) * PX * K
fy = lambda lat: (B1 - lat) * PX * K
RIVER = [(100.425, 6.74), (100.435, 6.80), (100.44, 6.86), (100.448, 6.92), (100.455, 6.97), (100.462, 7.01), (100.458, 7.05), (100.452, 7.09), (100.447, 7.12), (100.443, 7.15)]
D = "M" + " L".join(f"{fx(a):.0f},{fy(b):.0f}" for a, b in RIVER)
ms = (fx(100.474), fy(7.008))
html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#1e1e24; --yellow:#ffd23f; --red:#ff4b3a; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.vig {{ inset:0; background: radial-gradient(ellipse at 50% 60%, rgba(0,0,0,0) 35%, rgba(5,15,35,.8) 100%); }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:26px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t0 {{ top:200px; font-size:120px; color:#fff; }}
.t1 {{ top:370px; font-size:170px; color:var(--yellow); }}
.t2 {{ top:590px; font-size:180px; color:var(--red); }}
.lb {{ font-size:54px; font-weight:800; color:#fff; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.sub {{ left:0; top:1640px; width:1080px; text-align:center; font-size:64px; font-weight:800; color:#fff; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; }}
.brand {{ left:0; top:1790px; width:1080px; text-align:center; font-size:46px; font-weight:800; color:var(--yellow); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.as {{ left:780px; top:1330px; width:190px; height:190px; border-radius:50%; background:#4fc3ff; border:12px solid #fff; display:grid; place-items:center; font-size:110px; font-weight:800; color:var(--ink); transform:rotate(-8deg); box-shadow:0 0 60px 20px rgba(79,195,255,.6); }}
#wm {{ left:36px; top:40px; width:130px; height:130px; filter:drop-shadow(0 4px 10px rgba(0,0,0,.6)); }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs vig"></div>
  <svg class="abs" style="left:0;top:0" viewBox="0 0 1080 1920" width="1080" height="1920">
    <path d="{D}" fill="none" stroke="#4fc3ff" stroke-opacity=".4" stroke-width="60" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="{D}" fill="none" stroke="#c9f3ff" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="{ms[0]:.0f}" cy="{ms[1]:.0f}" r="22" fill="#e0243a" stroke="#fff" stroke-width="7"/>
  </svg>
  <div class="abs lb" style="left:{ms[0] - 150:.0f}px;top:{ms[1] + 40:.0f}px">หาดใหญ่</div>
  <div class="abs lb" style="left:{ms[0] - 330:.0f}px;top:{ms[1] - 330:.0f}px;color:#ffd23f">ทะเลสาบสงขลา</div>
  <svg class="abs" style="left:0;top:1150px" viewBox="0 0 1080 770" width="1080" height="770"><path d="M-50,40 Q100,0 250,40 T550,40 T850,40 T1150,40 V800 H-50Z" fill="#2a7fb8" fill-opacity=".6"/><path d="M-50,40 Q100,0 250,40 T550,40 T850,40 T1150,40" fill="none" stroke="#dff6ff" stroke-width="10"/></svg>
  <div class="abs as"><div style="font-size:66px;line-height:1;text-align:center">350<br><span style="font-size:40px">มม.</span></div></div>
  <img class="abs" id="wm" src="assets/watermark.png" />
  <div class="abs t t0">ฝนหนักมาก กลับมา</div>
  <div class="abs t t1">หาดใหญ่</div>
  <div class="abs t t2">จะจมซ้ำไหม?</div>
  <div class="abs sub">What if ซ้ำรอยน้ำท่วม พ.ย. 68</div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok", ms)
