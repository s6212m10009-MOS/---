"""ปกตอน 130 (9:16) ดาวเทียมกรุงเทพฯ จริง ครึ่งบนไฟเมืองสว่าง ครึ่งล่างมืด + WHAT IF เหลืองใหญ่
  python make_cover.py && cd cover && npx hyperframes snapshot --at 0 -o ../snapcover"""
import json, random, shutil
from pathlib import Path
from PIL import Image, ImageEnhance

H = Path(__file__).resolve().parent
C = H / "cover"
(C / "fonts").mkdir(parents=True, exist_ok=True); (C / "assets").mkdir(exist_ok=True)
for f in (H / "video" / "fonts").glob("*"):
    shutil.copy(f, C / "fonts" / f.name)
shutil.copy(H / "video" / "assets" / "watermark.png", C / "assets" / "watermark.png")
shutil.copy(H / "video" / "hyperframes.json", C / "hyperframes.json")
M = json.loads((H / "video" / "bkk.json").read_text(encoding="utf-8"))[0]
PX = 2600
L0, B1, WD = 100.42, 13.98, 0.30          # กรอบ 0.30° กว้าง รอบกรุงเทพฯ
K = 1080 / (WD * PX)
im = Image.open(H / "video" / "assets" / "bkk.webp").convert("RGB")
x0, y0 = (L0 - M["lon0"]) * PX, (M["lat1"] - B1) * PX
bg = im.crop((int(x0), int(y0), int(x0 + WD * PX), int(y0 + 1920 / K))).resize((1080, 1920))
ImageEnhance.Brightness(bg).enhance(0.45).save(C / "assets" / "bg.jpg", quality=90)
fx = lambda lon: (lon - L0) * PX * K
fy = lambda lat: (B1 - lat) * PX * K
random.seed(11)
dots = ""
for _ in range(500):
    lon, lat = random.gauss(100.55, 0.075), random.gauss(13.75, 0.07)
    x, y = fx(lon), fy(lat)
    if 0 < x < 1080 and 0 < y < 1920:
        dots += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice((4, 5, 7))}"/>'
html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#1e1e24; --yellow:#ffd23f; --red:#ff4b3a; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.vig {{ inset:0; background: radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 35%, rgba(2,8,20,.85) 100%); }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; paint-order:stroke fill; white-space:nowrap; }}
.t0 {{ top:230px; font-size:250px; color:var(--yellow); -webkit-text-stroke:32px var(--ink); }}
.t1 {{ top:520px; font-size:118px; color:#fff; -webkit-text-stroke:24px var(--ink); }}
.t2 {{ top:670px; font-size:118px; color:var(--red); -webkit-text-stroke:24px var(--ink); }}
.sub {{ left:0; top:1560px; width:1080px; text-align:center; font-size:58px; font-weight:800; color:#fff; -webkit-text-stroke:13px var(--ink); paint-order:stroke fill; }}
.sub y {{ color:var(--yellow); }}
.brand {{ left:0; top:1790px; width:1080px; text-align:center; font-size:46px; font-weight:800; color:var(--yellow); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.bar {{ left:0; top:110px; width:1080px; height:84px; background:#c1121f; border-top:5px solid #fff; border-bottom:5px solid #fff; display:flex; align-items:center; justify-content:center; gap:20px; }}
.bar b {{ background:#fff; color:#c1121f; font-size:48px; padding:0 22px 6px; border-radius:10px; }}
.bar span {{ color:#fff; font-size:40px; font-weight:800; }}
#wm {{ left:920px; top:1770px; width:120px; height:120px; filter:drop-shadow(0 4px 10px rgba(0,0,0,.6)); }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <svg class="abs" style="left:0;top:0;clip-path:none" viewBox="0 0 1080 1920" width="1080" height="1920"><g fill="#ffe08a" style="filter:drop-shadow(0 0 6px #ffb200)">{dots}</g></svg>
  <div class="abs vig"></div>
  <svg class="abs" style="left:0;top:0" viewBox="0 0 1080 1920" width="1080" height="1920"><path d="M-50,1180 Q100,1140 250,1180 T550,1180 T850,1180 T1150,1180 V1950 H-50Z" fill="#2a7fb8" fill-opacity=".62"/><path d="M-50,1180 Q100,1140 250,1180 T550,1180 T850,1180 T1150,1180" fill="none" stroke="#dff6ff" stroke-width="10"/><path d="M80,260 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M300,900 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M520,140 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M760,980 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M980,380 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M160,1060 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M640,560 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M880,760 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M420,1100 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M1040,1000 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M220,640 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/><path d="M700,1080 l-26,90" stroke="#cfefff" stroke-width="4" stroke-opacity=".6"/></svg>
  <div class="abs bar"><b>สมมติ</b><span>ฝนตกหนัก · ลานจอดใต้ดิน</span></div>
  <img class="abs" id="wm" src="assets/watermark.png" />
  <div class="abs t t0">WHAT IF</div>
  <div class="abs t t1" style="font-size:104px">น้ำท่วมลิฟต์ชั้นใต้ดิน</div>
  <div class="abs t t2">ห้ามทำอะไร?</div>
  <div class="abs sub"><y>เกาหลีใต้ 2565 · 7 คนไม่ได้กลับขึ้นมา</y><br>เพราะลงไปย้ายรถ</div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok")
