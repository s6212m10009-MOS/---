"""ปกตอน 112 (9:16)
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
K = 1.2 * 1080 / 3600 * 3.6  # earth.jpg ถูกใช้ที่ 8192px: ขยายให้สูงเกิน 1920
W = 8192 * 0.8; Hh = 4096 * 0.8
bx = (114.06 + 180) / 360 * W - 520
by = (90 - 22.54) / 180 * Hh - 1120
def orb(x, y, ang, col, name, lx, ly):
    return (f'<g transform="translate({x},{y}) rotate({ang})"><rect x="-520" y="-18" width="500" height="36" rx="18" fill="{col}" opacity=".55"/>'
            f'<circle r="70" fill="{col}" opacity=".35"/><circle r="44" fill="{col}" stroke="#fff" stroke-width="9"/></g>'
            f'<text x="{lx}" y="{ly}" font-size="64" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit" stroke="#1e1e24" stroke-width="16" paint-order="stroke">{name}</text>')
ROBOT = orb(830, 1020, 160, "#2f7fff", "สหรัฐฯ", 900, 940) + orb(740, 1310, -140, "#ff2a2a", "จีน", 950, 1290) + orb(400, 920, 60, "#ffffff", "รัสเซีย", 300, 860)
html = '''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }
:root { --ink:#1e1e24; --yellow:#ffd23f; --red:#ff4b3a; }
body { margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; background:#050c1c; }
.abs { position:absolute; }
#map { left:0; top:0; width:1080px; height:1920px; background:url(assets/earth.jpg) no-repeat; background-size:%W%px %H%px; background-position:-%BX%px -%BY%px; filter: brightness(1.7) saturate(1.3); }
.vig { inset:0; background: radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 30%, rgba(5,12,30,.85) 100%); }
.fire { left:220px; top:820px; width:600px; height:600px; border-radius:50%; background: radial-gradient(circle, #fff 0%, #ffd23f 22%, #ff4b1a 48%, rgba(255,75,26,0) 70%); opacity:.85; }
.red { inset:0; background: rgba(160,20,20,.12); }
.t { left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:28px var(--ink); paint-order:stroke fill; white-space:nowrap; }
.t0 { top:200px; font-size:108px; color:#fff; }
.t1 { top:390px; font-size:180px; color:var(--yellow); }
.t2 { top:630px; font-size:170px; color:var(--red); }
.lb { font-size:80px; font-weight:800; color:#fff; -webkit-text-stroke:14px var(--ink); paint-order:stroke fill; }
.sub { left:0; top:1650px; width:1080px; text-align:center; font-size:62px; font-weight:800; color:#fff; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; }
.brand { left:0; top:1790px; width:1080px; text-align:center; font-size:46px; font-weight:800; color:var(--yellow); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }
.stp { left:540px; top:1440px; white-space:nowrap; padding:4px 34px 14px; font-size:92px; font-weight:800; color:#e0243a; background:#fff; border:12px solid #e0243a; border-radius:28px; transform:rotate(-10deg); }
#wm { left:36px; top:40px; width:130px; height:130px; filter:drop-shadow(0 4px 10px rgba(0,0,0,.6)); }
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs" id="map"></div>
  <div class="abs red"></div>
  <div class="abs fire"></div>
  <svg class="abs" style="left:0;top:0" viewBox="0 0 1080 1920" width="1080" height="1920">%R%</svg>
  <div class="abs vig"></div>
  <div class="abs stp">WHAT IF</div>
  <img class="abs" id="wm" src="assets/watermark.png" />
  <div class="abs t t0">3 มหาอำนาจ</div>
  <div class="abs t t1" style="font-size:146px">จับมือครั้งแรก</div>
  <div class="abs t t2">ไทยอยู่ไหน?</div>
  <div class="abs lb" style="left:560px;top:1150px;font-size:54px;color:#ffd23f">เซินเจิ้น</div><svg class="abs" style="left:0;top:0" viewBox="0 0 1080 1920" width="1080" height="1920"><circle cx="235" cy="1330" r="22" fill="#ffd23f" stroke="#1e1e24" stroke-width="7"/><text x="235" y="1260" font-size="76" font-weight="800" fill="#ffd23f" text-anchor="middle" font-family="Kanit" stroke="#1e1e24" stroke-width="18" paint-order="stroke">ไทย ?</text></svg><div class="abs sub">ทรัมป์ · สี จิ้นผิง · ปูติน</div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
</div>
<script>window.__timelines = window.__timelines || {}; window.__timelines["main"] = { duration: function () { return 1; }, pause: function () {}, seek: function () {}, time: function () { return 0; } };</script>
</body></html>'''
html = html.replace("%R%", ROBOT).replace("%W%", f"{W:.0f}").replace("%H%", f"{Hh:.0f}").replace("%BX%", f"{bx:.0f}").replace("%BY%", f"{by:.0f}")
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok")
