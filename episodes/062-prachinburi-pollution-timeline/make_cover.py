"""ปกตอน 062 (9:16): แผนที่ปราจีนบุรี + แม่น้ำเขียวพิษ + ถ้าแหล่งน้ำประเทศไทย...
  python make_cover.py && cd cover && npx hyperframes snapshot --at 0 -o ../snapcover"""
import re, shutil
from pathlib import Path
H = Path(__file__).resolve().parent
C = H / "cover"
(C / "fonts").mkdir(parents=True, exist_ok=True); (C / "assets").mkdir(exist_ok=True)
for f in (H / "video" / "fonts").glob("*"):
    shutil.copy(f, C / "fonts" / f.name)
shutil.copy(H / "video" / "assets" / "earth.jpg", C / "assets" / "earth.jpg")
shutil.copy(H / "video" / "assets" / "watermark.png", C / "assets" / "watermark.png")
shutil.copy(H / "video" / "hyperframes.json", C / "hyperframes.json")
RIVER = [(101.78, 13.99), (101.66, 13.99), (101.56, 13.97), (101.47, 13.97), (101.38, 14.03), (101.29, 14.0), (101.2, 13.96), (101.14, 13.88),
         (101.1, 13.79), (101.07, 13.69), (101.03, 13.6), (100.99, 13.51), (100.95, 13.44), (100.9, 13.34), (100.85, 13.22)]
MAINS = {
    "mekong": [(100.08, 20.35), (100.4, 20.27), (100.6, 19.9), (101.2, 17.85), (101.7, 17.9), (102.74, 17.88), (103.65, 18.37), (104.2, 17.9), (104.78, 17.4), (104.73, 16.54), (105.2, 15.8), (105.5, 15.32)],
    "chaophraya": [(100.12, 15.7), (100.13, 15.19), (100.4, 14.6), (100.55, 14.35), (100.5, 13.9), (100.5, 13.7), (100.58, 13.5), (100.56, 13.38)],
    "ping": [(98.99, 18.79), (99.0, 17.6), (99.1, 16.85), (99.6, 16.2), (100.1, 15.7)],
    "nan": [(100.77, 18.78), (100.6, 18.0), (100.1, 17.63), (100.26, 16.82), (100.35, 16.44), (100.12, 15.7)],
    "yom": [(100.2, 19.0), (100.15, 18.15), (100.0, 17.3), (100.1, 16.6), (100.26, 16.2)],
    "mun": [(101.6, 14.4), (102.2, 15.0), (103.2, 15.2), (104.0, 15.1), (104.7, 15.2), (105.5, 15.32)],
    "chi": [(101.4, 16.4), (102.0, 16.5), (102.8, 16.4), (103.5, 16.0), (104.2, 15.7), (104.6, 15.25)],
    "thachin": [(100.13, 15.19), (100.1, 14.4), (100.3, 13.9), (100.3, 13.5), (100.28, 13.42)],
    "maeklong": [(99.4, 14.6), (99.5, 14.0), (99.6, 13.5), (99.9, 13.4), (99.95, 13.36)],
    "prachin": RIVER,
    "tapi": [(98.8, 8.9), (99.1, 9.0), (99.35, 9.15), (99.42, 9.1)],
    "pattani": [(101.3, 6.1), (101.2, 6.8), (101.25, 6.87), (101.3, 6.92)],
}
PX = 124.0   # px ต่อองศา (sea_hi.jpg = lon 85-125, lat -5..30, 8000x7000)
SC_ = PX / 200
W = 8000 * SC_; Hh = 7000 * SC_
CLON, CLAT, CY = 101.2, 13.5, 1330
bx = (CLON - 85) / 40 * W - 540
by = (30 - CLAT) / 35 * Hh - CY
xy = lambda a, c: f"{540 + (a - CLON) * PX:.0f},{CY + (CLAT - c) * PX:.0f}"
RIV = ""
for pts in MAINS.values():
    d = "M" + " L".join(xy(a, c) for a, c in pts)
    RIV += f'<path d="{d}" fill="none" stroke="url(#oil)" stroke-opacity=".45" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
    RIV += f'<path d="{d}" fill="none" stroke="url(#oil)" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
for a, c in [(100.56, 13.38), (100.28, 13.42), (99.95, 13.36), (100.95, 13.44)]:
    x, y = xy(a, c).split(",")
    RIV += f'<circle cx="{x}" cy="{y}" r="30" fill="#b9ff8f" opacity=".45"/>'
shutil.copy(H / "video" / "assets" / "sea_hi.jpg", C / "assets" / "sea_hi.jpg")
html = '''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }
:root { --ink:#1e1e24; --yellow:#ffd23f; --red:#ff4b3a; }
body { margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; background:#050c1c; }
.abs { position:absolute; }
#map { left:0; top:0; width:1080px; height:1920px; background:url(assets/sea_hi.jpg) no-repeat; background-size:%W%px %H%px; background-position:-%BX%px -%BY%px; filter: brightness(.45) saturate(.6) contrast(1.1); }
.vig { inset:0; background: radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 30%, rgba(5,12,30,.85) 100%); }
.fire { display:none; }
.red { display:none; }
.t { left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:28px var(--ink); paint-order:stroke fill; white-space:nowrap; }
.t0 { top:170px; font-size:110px; color:#fff; }
.t1 { top:300px; font-size:190px; color:var(--yellow); }
.t2 { top:530px; font-size:128px; color:var(--red); }
.sub { left:0; top:1650px; width:1080px; text-align:center; font-size:62px; font-weight:800; color:#fff; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; }
.brand { left:0; top:1790px; width:1080px; text-align:center; font-size:46px; font-weight:800; color:var(--yellow); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }
.stp { left:90px; top:1450px; white-space:nowrap; padding:4px 34px 14px; font-size:92px; font-weight:800; color:#e0243a; background:#fff; border:12px solid #e0243a; border-radius:28px; transform:rotate(-10deg); }
#wm { left:36px; top:40px; width:130px; height:130px; filter:drop-shadow(0 4px 10px rgba(0,0,0,.6)); }
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs" id="map"></div>
  <div class="abs red"></div>
  <div class="abs fire"></div>
  <svg class="abs" style="left:0;top:0" viewBox="0 0 1080 1920" width="1080" height="1920"><defs><linearGradient id="oil" gradientUnits="userSpaceOnUse" x1="0" y1="500" x2="240" y2="740" spreadMethod="repeat"><stop offset="0" stop-color="#8a3cff"/><stop offset=".2" stop-color="#18c8ff"/><stop offset=".4" stop-color="#46e26a"/><stop offset=".6" stop-color="#ffe23f"/><stop offset=".8" stop-color="#ff4b8a"/><stop offset="1" stop-color="#8a3cff"/></linearGradient></defs>%R%</svg>
  <div class="abs vig"></div>
  <div class="abs stp">ท่อน้ำพิษ?</div>
  <img class="abs" id="wm" src="assets/watermark.png" />
  <div class="abs t t0">ถ้าแหล่งน้ำ</div>
  <div class="abs t t1">ประเทศไทย</div>
  <div class="abs t t2">เป็นแบบนี้?</div>
  <div class="abs sub">ไทม์ไลน์มลพิษปราจีนบุรี ก.ค.–ต.ค. 69</div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
</div>
<script>window.__timelines = window.__timelines || {}; window.__timelines["main"] = { duration: function () { return 1; }, pause: function () {}, seek: function () {}, time: function () { return 0; } };</script>
</body></html>'''
html = html.replace("%R%", RIV).replace("%W%", f"{W:.0f}").replace("%H%", f"{Hh:.0f}").replace("%BX%", f"{bx:.0f}").replace("%BY%", f"{by:.0f}")
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok")
