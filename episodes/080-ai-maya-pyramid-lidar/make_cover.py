"""ปกตอน 080 (9:16) -> cover/index.html
python make_cover.py  แล้ว: cd cover && npx hyperframes snapshot . --at 0 --no-end -o ../snapcover  แล้วคัดลอกเป็น cover-out/maya-pyramid-cover-916.png"""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageEnhance
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build  # ใช้ kid() (build จะเขียน video/index.html ซ้ำ ไม่เป็นไร)

C = HERE / "cover"; (C / "assets").mkdir(parents=True, exist_ok=True)
shutil.copytree(HERE / "video" / "fonts", C / "fonts", dirs_exist_ok=True)
shutil.copy(HERE / "video" / "hyperframes.json", C / "hyperframes.json")
shutil.copy(HERE / "video" / "assets" / "lidar.png", C / "assets" / "lidar.png")
# พื้นหลัง: ภาพดาวเทียมป่ามายาจริง ครอป 9:16
im = Image.open(HERE / "video" / "assets" / "maya.jpg")
W = 760; H = round(W * 1920 / 1080); cx, cy = im.width // 2 - 60, im.height // 2 - 60
crop = im.crop((cx - W // 2, cy - H // 2, cx + W // 2, cy + H // 2)).resize((1080, 1920), Image.LANCZOS)
ImageEnhance.Brightness(ImageEnhance.Contrast(crop).enhance(1.1)).enhance(1.15).save(C / "assets" / "bg.jpg", quality=92)
kid = build.kid("ck", 210, 1880, 1.9, "#ff7a45", "o")
F = build.F["pyramid"]

html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#06101f; --gold:#FFD23F; --red:#ff3b3b; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#10202e url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.shade {{ inset:0; background:linear-gradient(180deg, rgba(8,16,28,.75) 0%, rgba(8,16,28,.3) 36%, rgba(8,16,28,.25) 55%, rgba(8,16,28,.85) 100%); }}
.brand {{ left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:24px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t1 {{ top:200px; font-size:104px; color:#fff; }}
.t2 {{ top:340px; font-size:132px; color:#fff; }}
.t3 {{ top:490px; font-size:190px; color:var(--red); -webkit-text-stroke:28px var(--ink); filter:drop-shadow(0 0 26px rgba(255,59,59,.75)); }}
.sub {{ left:0; top:760px; width:1080px; text-align:center; font-size:66px; font-weight:800; color:var(--gold); -webkit-text-stroke:14px var(--ink); paint-order:stroke fill; }}
.panel {{ left:330px; top:900px; width:680px; height:547px; border:10px solid var(--gold); border-radius:36px; overflow:hidden; box-shadow:0 14px 40px rgba(0,0,0,.6); }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs shade"></div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs t t1">ไม่ใช่นักโบราณคดี</div>
  <div class="abs t t2">แต่หาพีระมิดเจอ</div>
  <div class="abs t t3">ใน 3 วัน</div>
  <div class="abs sub">ใช้ AI 48 ตัว ส่องใต้ป่ามายา</div>
  <svg class="abs panel" viewBox="0 140 1080 869"><image href="assets/lidar.png" x="0" y="140" width="1080" height="869"/>
    <circle cx="{F[0]}" cy="{F[1]}" r="160" fill="none" stroke="#ffd23f" stroke-width="14" stroke-dasharray="30 16"/>
    <rect x="800" y="950" width="260" height="46" rx="10" fill="rgba(0,0,0,.6)"/><text x="930" y="983" text-anchor="middle" font-size="30" font-weight="800" fill="#fff" font-family="Kanit">ภาพจำลอง</text></svg>
  <svg class="abs" style="left:0;top:1000px" width="1080" height="920" viewBox="0 1000 1080 920">{kid}</svg>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html")
