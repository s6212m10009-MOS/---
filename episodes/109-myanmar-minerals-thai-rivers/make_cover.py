"""ปกตอน 109 (9:16) ภาพดาวเทียมไทยจริง + เส้นทางแร่ส้ม + แม่น้ำเขียวพิษ + ถุงแร่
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
M = json.loads((H / "video" / "patches.json").read_text(encoding="utf-8"))[0]
PX = 170
L0, B1, WD = 95.8, 22.6, 9.5  # กรอบซ้าย/บน และความกว้าง (องศา)
K = 1080 / (WD * PX)
im = Image.open(H / "video" / "assets" / "p0.webp").convert("RGB")
x0, y0 = (L0 - M["lon0"]) * PX, (M["lat1"] - B1) * PX
im.crop((int(x0), int(y0), int(x0 + WD * PX), int(y0 + 1920 / K))).resize((1080, 1920)).save(C / "assets" / "bg.jpg", quality=90)
fx = lambda lon: (lon - L0) * PX * K
fy = lambda lat: (B1 - lat) * PX * K
Dp = lambda pts: "M" + " L".join(f"{fx(a):.0f},{fy(b):.0f}" for a, b in pts)
ns = {}
exec((H / "build.py").read_text(encoding="utf-8").split("# ---------- เส้นทาง (แนวโดยประมาณ) ----------")[1].split("# ---------- คิวเวลา")[0], ns)
routes = "".join(f'<path d="{Dp(r)}" fill="none" stroke="#ff9a2e" stroke-opacity=".35" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="{Dp(r)}" fill="none" stroke="#ff9a2e" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>' for r in (ns["R1"], ns["R2"]))
rivers = "".join(f'<path d="{Dp(p)}" fill="none" stroke="#3cff7a" stroke-opacity=".45" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="{Dp(p)}" fill="none" stroke="#b8ff3a" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>' for _, _, p, _ in ns["RIVERS"])
lc = (fx(ns["LC"][0]), fy(ns["LC"][1]))
html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#1e1e24; --yellow:#ffd23f; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.vig {{ inset:0; background: radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 30%, rgba(5,12,20,.85) 100%); }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:26px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t0 {{ top:190px; font-size:150px; color:#fff; }}
.t1 {{ top:370px; font-size:140px; color:var(--yellow); }}
.t2 {{ top:540px; font-size:128px; color:#3cff7a; }}
.sub {{ left:0; top:1640px; width:1080px; text-align:center; font-size:60px; font-weight:800; color:#fff; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; }}
.brand {{ left:0; top:1790px; width:1080px; text-align:center; font-size:46px; font-weight:800; color:var(--yellow); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.lb {{ font-size:50px; font-weight:800; color:#fff; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
#wm {{ left:36px; top:40px; width:130px; height:130px; filter:drop-shadow(0 4px 10px rgba(0,0,0,.6)); }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs vig"></div>
  <svg class="abs" style="left:0;top:0" viewBox="0 0 1080 1920" width="1080" height="1920">
    {rivers}{routes}
    <circle cx="{lc[0]:.0f}" cy="{lc[1]:.0f}" r="22" fill="#ff9a2e" stroke="#fff" stroke-width="7"/>
    <g transform="translate(250,1080) rotate(-8)"><path d="M-40,-120 Q-40,-160 -10,-150 M40,-120 Q40,-160 10,-150" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>
      <path d="M-95,-115 Q0,-140 95,-115 L110,70 Q0,100 -110,70Z" fill="#f2f2ee" stroke="#1E1E24" stroke-width="9" stroke-linejoin="round"/>
      <text x="0" y="-5" font-size="58" font-weight="800" fill="#e0243a" text-anchor="middle" font-family="Kanit">GA39</text></g>
  </svg>
  <div class="abs lb" style="left:{lc[0] + 40:.0f}px;top:{lc[1] - 40:.0f}px">→ จีน</div>
  <img class="abs" id="wm" src="assets/watermark.png" />
  <div class="abs t t0">แร่แสนตัน</div>
  <div class="abs t t1">ผ่านไทย ไปจีน</div>
  <div class="abs t t2">พิษทิ้งไว้ที่ไทย!</div>
  <div class="abs sub">แม่น้ำไทย 6 สาย เจอโลหะหนัก</div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok", lc)
