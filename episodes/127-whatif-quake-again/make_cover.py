"""ปกตอน 127 (9:16) ภาพดาวเทียมแม่สายจริง + เส้นแม่น้ำสายเรืองเขียว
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
M = json.loads((H / "video" / "bkk.json").read_text(encoding="utf-8"))[0]
PX = 2600
# กรอบ 0.37° x 0.66° รอบแม่สาย -> 1080x1920
L0, B1 = 100.368, 14.13
K = 1080 / (0.37 * PX)
im = Image.open(H / "video" / "assets" / "bkk.webp").convert("RGB")
x0, y0 = (L0 - M["lon0"]) * PX, (M["lat1"] - B1) * PX
im.crop((int(x0), int(y0), int(x0 + 0.37 * PX), int(y0 + 1920 / K))).resize((1080, 1920)).save(C / "assets" / "bg.jpg", quality=90)
fx = lambda lon: (lon - L0) * PX * K
fy = lambda lat: (B1 - lat) * PX * K
ms = (fx(100.553), fy(13.80))
html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#1e1e24; --yellow:#ffd23f; --red:#ff4b3a; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.vig {{ inset:0; background: radial-gradient(ellipse at 50% 60%, rgba(0,0,0,0) 35%, rgba(5,20,10,.8) 100%); }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:26px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t0 {{ top:200px; font-size:120px; color:#fff; }}
.t1 {{ top:370px; font-size:170px; color:var(--yellow); }}
.t2 {{ top:590px; font-size:180px; color:var(--red); }}
.lb {{ font-size:54px; font-weight:800; color:#fff; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.sub {{ left:0; top:1640px; width:1080px; text-align:center; font-size:64px; font-weight:800; color:#fff; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; }}
.brand {{ left:0; top:1790px; width:1080px; text-align:center; font-size:46px; font-weight:800; color:var(--yellow); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.stp2 {{ left:160px; top:1330px; white-space:nowrap; padding:4px 40px 16px; font-size:120px; font-weight:800; color:#e0243a; background:#fff; border:14px solid #e0243a; border-radius:30px; transform:rotate(-8deg); }}
.as {{ left:780px; top:1330px; width:190px; height:190px; border-radius:50%; background:#7CFF4F; border:12px solid #fff; display:grid; place-items:center; font-size:110px; font-weight:800; color:var(--ink); transform:rotate(-8deg); box-shadow:0 0 60px 20px rgba(124,255,79,.6); }}
#wm {{ left:36px; top:40px; width:130px; height:130px; filter:drop-shadow(0 4px 10px rgba(0,0,0,.6)); }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs vig"></div>
  <svg class="abs" style="left:0;top:0" viewBox="0 0 1080 1920" width="1080" height="1920">
    <circle cx="{ms[0]:.0f}" cy="{ms[1]:.0f}" r="22" fill="#e0243a" stroke="#fff" stroke-width="7"/>
  </svg>
  <div class="abs lb" style="left:{ms[0] - 170:.0f}px;top:{ms[1] + 40:.0f}px">จุดตึก สตง. ถล่ม</div>
  <div class="abs stp2">WHAT IF</div>
  <img class="abs" id="wm" src="assets/watermark.png" />
  <div class="abs t t0">แผ่นดินไหว 7.7</div>
  <div class="abs t t1">อีกรอบ!</div>
  <div class="abs t t2" style="font-size:140px">ตึกคุณรอดไหม?</div>
  <div class="abs sub">แบบ 28 มี.ค. 68 · ถ้าเกิดซ้ำ</div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok", ms)
