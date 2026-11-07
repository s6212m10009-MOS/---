"""ปกตอน 069 (9:16) -> cover/index.html + cover-out/rare-earth-cover-916.png
python make_cover.py  แล้วรัน: cd cover && npx hyperframes snapshot --at 0 -o ../snapcover --no-end  (สคริปต์นี้รันให้เอง)"""
import shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageEnhance
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build  # ใช้ kid(), P(), KOK/MEK (build จะเขียน video/index.html ซ้ำ ไม่เป็นไร)

C = HERE / "cover"; (C / "assets").mkdir(parents=True, exist_ok=True)
shutil.copytree(HERE / "video" / "fonts", C / "fonts", dirs_exist_ok=True)
shutil.copy(HERE / "video" / "hyperframes.json", C / "hyperframes.json")

# พื้นหลัง: ภาพดาวเทียมจริงรอบเชียงราย ครอป 9:16
im = Image.open(HERE / "video" / "assets" / "thai-map.jpg")
cx, cy = build.P(99.9, 20.0)
W = 560; H = round(W * 1920 / 1080)
x0, y0 = cx - W // 2, cy - int(H * 0.38)
crop = im.crop((x0, y0, x0 + W, y0 + H)).resize((1080, 1920), Image.LANCZOS)
crop = ImageEnhance.Brightness(ImageEnhance.Contrast(crop).enhance(1.1)).enhance(1.25)
crop.save(C / "assets" / "bg.jpg", quality=92)
sc = 1080 / W
def pts(lst): return " ".join(f"{(build.P(*q)[0]-x0)*sc:.0f},{(build.P(*q)[1]-y0)*sc:.0f}" for q in lst)
kid = build.kid("ck", 540, 1800, 2.3, "#ff7a45", "o")

html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#06101f; --gold:#FFD23F; --toxic:#c6ff3a; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#10202e url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.shade {{ inset:0; background:linear-gradient(180deg, rgba(8,16,28,.55) 0%, rgba(8,16,28,.1) 30%, rgba(8,16,28,.15) 55%, rgba(8,16,28,.85) 100%); }}
.brand {{ left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:24px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t1 {{ top:230px; font-size:128px; color:#fff; }}
.t2 {{ top:390px; font-size:150px; color:#fff; }}
.t3 {{ top:520px; font-size:310px; color:var(--toxic); -webkit-text-stroke:30px var(--ink); filter:drop-shadow(0 0 28px rgba(198,255,58,.8)); }}
.sub {{ left:0; top:900px; width:1080px; text-align:center; font-size:76px; font-weight:800; color:var(--gold); -webkit-text-stroke:14px var(--ink); paint-order:stroke fill; }}
.skull {{ left:790px; top:1280px; }}
svg.river {{ position:absolute; left:0; top:0; }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs shade"></div>
  <svg class="river" width="1080" height="1920" viewBox="0 0 1080 1920" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <polyline points="{pts(build.MEK)}" stroke="#2f8fff" stroke-width="22" style="filter:drop-shadow(0 0 14px #2f8fff)"/>
    <polyline points="{pts(build.KOK)}" stroke="#c6ff3a" stroke-width="22" style="filter:drop-shadow(0 0 16px #c6ff3a)"/>
    <polyline points="{pts(build.SAI)}" stroke="#c6ff3a" stroke-width="18" style="filter:drop-shadow(0 0 16px #c6ff3a)"/>
  </svg>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs t t1">น้ำที่คนไทยกิน</div>
  <div class="abs t t2">ต้นน้ำมี</div>
  <div class="abs t t3">สารหนู</div>
  <div class="abs sub">จากเหมืองแรร์เอิร์ธในพม่า</div>
  <svg class="abs" style="left:0;top:1000px" width="1080" height="920" viewBox="0 1000 1080 920">{kid}</svg>
  <svg class="abs skull" width="200" height="200" viewBox="-70 -70 140 140"><circle r="62" fill="#14202e" stroke="#c6ff3a" stroke-width="7"/><circle cx="-22" cy="-6" r="14" fill="#c6ff3a"/><circle cx="22" cy="-6" r="14" fill="#c6ff3a"/><path d="M-22,32 H22 M-10,22 V42 M10,22 V42" stroke="#c6ff3a" stroke-width="6"/></svg>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html")
