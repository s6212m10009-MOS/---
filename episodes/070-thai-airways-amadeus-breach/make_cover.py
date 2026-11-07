"""ปกตอน 070 (9:16) -> cover/index.html
python make_cover.py  แล้วรัน: cd cover && npx hyperframes snapshot . --at 0 --no-end -o ../snapcover  แล้วคัดลอกเป็น cover-out/thai-airways-cover-916.png"""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageEnhance
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build  # ใช้ kid(), plane(), P() (build จะเขียน video/index.html ซ้ำ ไม่เป็นไร)

C = HERE / "cover"; (C / "assets").mkdir(parents=True, exist_ok=True)
shutil.copytree(HERE / "video" / "fonts", C / "fonts", dirs_exist_ok=True)
shutil.copy(HERE / "video" / "hyperframes.json", C / "hyperframes.json")

# พื้นหลัง: ภาพดาวเทียมจริงรอบไทย ครอป 9:16
im = Image.open(HERE / "video" / "assets" / "thai-map.jpg")
cx, cy = build.P(100.75, 13.69)
W = 700; H = round(W * 1920 / 1080)
x0, y0 = cx - W // 2, cy - int(H * 0.5)
crop = im.crop((x0, y0, x0 + W, y0 + H)).resize((1080, 1920), Image.LANCZOS)
crop = ImageEnhance.Brightness(ImageEnhance.Contrast(crop).enhance(1.1)).enhance(1.2)
crop.save(C / "assets" / "bg.jpg", quality=92)
sc = 1080 / W
bx, by = (cx - x0) * sc, (cy - y0) * sc
ticket = '<g transform="translate(78,-96) rotate(-10)"><rect x="-10" y="-40" width="110" height="60" rx="8" fill="#fff" stroke="#14202e" stroke-width="5"/><rect x="-10" y="-40" width="110" height="18" fill="#6b2c91"/><path d="M6,-6 H80 M6,8 H60" stroke="#14202e" stroke-width="4"/></g>'
kid = build.kid("ck", 300, 1860, 2.2, "#ff7a45", "o", extra=ticket)
pl = build.plane("cp", 760, 1380, 1.6, rot=-14)

html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#06101f; --gold:#FFD23F; --red:#ff3b3b; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#10202e url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.shade {{ inset:0; background:linear-gradient(180deg, rgba(8,16,28,.7) 0%, rgba(8,16,28,.25) 34%, rgba(8,16,28,.2) 55%, rgba(8,16,28,.85) 100%); }}
.brand {{ left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:24px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t1 {{ top:210px; font-size:112px; color:#fff; }}
.t2 {{ top:360px; font-size:150px; color:#fff; }}
.t3 {{ top:520px; font-size:190px; color:var(--red); -webkit-text-stroke:28px var(--ink); filter:drop-shadow(0 0 26px rgba(255,59,59,.75)); }}
.sub {{ left:0; top:800px; width:1080px; text-align:center; font-size:70px; font-weight:800; color:var(--gold); -webkit-text-stroke:14px var(--ink); paint-order:stroke fill; }}
.pin {{ left:{bx - 34:.0f}px; top:{by - 34:.0f}px; width:68px; height:68px; border-radius:50%; background:var(--red); border:8px solid #fff; box-sizing:border-box; box-shadow:0 0 0 18px rgba(255,59,59,.35), 0 0 40px rgba(255,59,59,.9); }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs shade"></div>
  <div class="abs pin"></div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs t t1">เคยบินการบินไทย?</div>
  <div class="abs t t2">ข้อมูลคุณ</div>
  <div class="abs t t3">อาจโดนแล้ว</div>
  <div class="abs sub">60,529 รายการ ถูกเข้าถึง</div>
  <svg class="abs" style="left:0;top:1000px" width="1080" height="920" viewBox="0 1000 1080 920">{pl}{kid}</svg>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html")
