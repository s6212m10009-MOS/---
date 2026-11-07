"""ปกตอน 055 (9:16): ลูกโลกไม่มีเมฆ + หมุดกรีนแลนด์ + ถ้าน้ำแข็งขั้วโลก ละลายหมด WHAT IF?
ลูกโลกคำนวณด้วย numpy จาก video/assets/earth.jpg เป็น globe.png (ไม่ต้องรอโหลดภาพตอนสแนปช็อต)
  C:\\ev\\Scripts\\python.exe make_cover.py && cd cover && npx hyperframes snapshot . --at 0 -o ../snapcover
  แล้วคัดลอก snapcover/frame-*.png เป็น cover/polar-ice-cover-916.png"""
import shutil, subprocess, sys
from pathlib import Path
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
H = Path(__file__).resolve().parent
C = H / "cover"
(C / "fonts").mkdir(parents=True, exist_ok=True); (C / "assets").mkdir(exist_ok=True)
for f in (H / "video" / "fonts").glob("*"):
    shutil.copy(f, C / "fonts" / f.name)
shutil.copy(H / "video" / "assets" / "watermark.png", C / "assets" / "watermark.png")
shutil.copy(H / "video" / "hyperframes.json", C / "hyperframes.json")

TW, TH = 4096, 2048
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(H / "video" / "assets" / "earth.jpg"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
tex = np.frombuffer(raw, dtype=np.uint8).reshape(TH, TW, 3).astype(np.float32)

W, HH = 1080, 1920
R, cx, cy = 560, 540, 1180
lon0, lat0 = np.radians(-38), np.radians(48)
ys, xs = np.mgrid[0:HH, 0:W].astype(np.float32)
dx, dy = (xs - cx) / R, (cy - ys) / R
r2 = dx * dx + dy * dy
inside = r2 < 1
z = np.sqrt(np.clip(1 - r2, 0, 1))
s0, c0 = np.sin(lat0), np.cos(lat0)
lat = np.arcsin(np.clip(z * s0 + dy * c0, -1, 1))
lon = lon0 + np.arctan2(dx, z * c0 - dy * s0)
u = (lon / (2 * np.pi) + 0.5) % 1.0
v = 0.5 - lat / np.pi
ti, tj = (u * (TW - 1)).astype(int), np.clip((v * (TH - 1)).astype(int), 0, TH - 1)
col = tex[tj, ti] * (0.62 + 0.38 * z)[..., None] * 1.3
col = np.clip(col, 0, 255)
# ขอบนุ่ม (anti-alias) ด้วยความโปร่งใสตามระยะจากขอบ
edge = np.clip((1 - np.sqrt(np.clip(r2, 0, 4))) * R, 0, 1)
rgba = np.dstack([col, edge * 255]).astype(np.uint8)
rgba[~inside, 3] = 0
sub = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{HH}", "-i", "-", str(C / "assets" / "globe.png")],
                     input=rgba.tobytes(), check=True)

# ตำแหน่งหมุดกรีนแลนด์
f, lg = np.radians(74), np.radians(-41) - lon0
px = cx + R * np.cos(f) * np.sin(lg)
py = cy - R * (c0 * np.sin(f) - s0 * np.cos(f) * np.cos(lg))
print("pin", round(float(px)), round(float(py)))

html = '''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }
:root { --ink:#1e1e24; --yellow:#ffd23f; --blue:#4cc3ff; }
body { margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; background:radial-gradient(circle at 50% 55%, #12305e, #050c1c); }
.abs { position:absolute; }
.glow { left:%GX%px; top:%GY%px; width:%GD%px; height:%GD%px; border-radius:50%; background:radial-gradient(circle, rgba(90,190,255,0) 80%, rgba(90,190,255,.6) 88%, rgba(90,190,255,0) 100%); }
#globe { left:0; top:0; width:1080px; height:1920px; }
.t { left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:28px var(--ink); paint-order:stroke fill; white-space:nowrap; }
.t0 { top:190px; font-size:120px; color:#fff; }
.t1 { top:390px; font-size:215px; color:var(--yellow); }
.t2 { top:640px; font-size:180px; color:var(--blue); }
.sub { left:0; top:1720px; width:1080px; text-align:center; font-size:68px; font-weight:800; color:#fff; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; }
.brand { left:0; top:1810px; width:1080px; text-align:center; font-size:46px; font-weight:800; color:var(--yellow); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }
#wm { left:36px; top:40px; width:130px; height:130px; filter:drop-shadow(0 4px 10px rgba(0,0,0,.6)); }
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs glow"></div>
  <img class="abs" id="globe" src="assets/globe.png" />
  <svg class="abs" style="left:0;top:0" viewBox="0 0 1080 1920" width="1080" height="1920">
    <circle cx="%PX%" cy="%PY%" r="62" fill="none" stroke="#ff4b3a" stroke-width="8" opacity=".75"/>
    <circle cx="%PX%" cy="%PY%" r="36" fill="none" stroke="#ff4b3a" stroke-width="8" opacity=".9"/>
    <g transform="translate(%PX%,%PY%) scale(2)"><circle cy="-26" r="20" fill="#e0243a" stroke="#fff" stroke-width="5"/><path d="M-12,-14 L0,0 L12,-14Z" fill="#e0243a" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></g>
  </svg>
  <img class="abs" id="wm" src="assets/watermark.png" />
  <div class="abs t t0">ถ้าน้ำแข็งขั้วโลก</div>
  <div class="abs t t1">ละลายหมด</div>
  <div class="abs t t2">WHAT IF?</div>
  <div class="abs sub">โลกจะเป็นยังไง?</div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
</div>
<script>window.__timelines = window.__timelines || {}; window.__timelines["main"] = { duration: function () { return 1; }, pause: function () {}, seek: function () {}, time: function () { return 0; } };</script>
</body></html>'''
gd = round(R * 2 * 1.12)
html = (html.replace("%PX%", f"{px:.0f}").replace("%PY%", f"{py:.0f}").replace("%GD%", str(gd))
        .replace("%GX%", str(round(cx - gd / 2))).replace("%GY%", str(round(cy - gd / 2))))
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok")
