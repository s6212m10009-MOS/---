"""ปกตอน 073 (9:16) -> cover/index.html
python make_cover.py  แล้ว: cd cover && npx hyperframes snapshot . --at 0 --no-end -o ../snapcover  แล้วคัดลอกเป็น cover-out/rs112-whatif-cover-916.png"""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build  # ใช้ kid(), prang(), P() (build จะเขียน video/index.html ซ้ำ ไม่เป็นไร)

C = HERE / "cover"; (C / "assets").mkdir(parents=True, exist_ok=True)
shutil.copytree(HERE / "video" / "fonts", C / "fonts", dirs_exist_ok=True)
shutil.copy(HERE / "video" / "hyperframes.json", C / "hyperframes.json")
im = Image.open(HERE / "video" / "assets" / "thai-map.jpg")
cx, cy = build.P(103.2, 17.4)
W = 1500; H = round(W * 1920 / 1080)
x0, y0 = cx - W // 2, cy - H // 2
crop = im.crop((x0, y0, x0 + W, y0 + H)).resize((1080, 1920), Image.LANCZOS)
g = ImageOps.grayscale(crop)
ImageOps.colorize(ImageEnhance.Contrast(g).enhance(1.25), black="#2a1606", white="#f3e2bd", mid="#a8743a").save(C / "assets" / "bg.jpg", quality=92)
sc = 1080 / W
LBs = " ".join(("M" if k == 0 else "L") + f"{(build.P(lo, la)[0] - x0) * sc:.0f},{(build.P(lo, la)[1] - y0) * sc:.0f}" for k, (lo, la) in enumerate(build.LEFTBANK)) + " Z"
MKs = " ".join(("M" if k == 0 else "L") + f"{(build.P(lo, la)[0] - x0) * sc:.0f},{(build.P(lo, la)[1] - y0) * sc:.0f}" for k, (lo, la) in enumerate(build.MEKONG))
bx, by = [(v - o) * sc for v, o in zip(build.P(*build.BKK), (x0, y0))]
art = (f'<path d="{LBs}" fill="#ffcf4a" fill-opacity=".5" stroke="#ffcf4a" stroke-width="8"/><path d="{MKs}" fill="none" stroke="#b3261e" stroke-width="10"/>'
       + build.gunboat("cg", 840, 1840, 1.1) + build.kid("ck", 250, 1880, 2.0, "r5", "o"))
html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#2a1606; --gold:#ffcf4a; --red:#e0301e; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#2a1606 url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.shade {{ inset:0; background:linear-gradient(180deg, rgba(42,22,6,.8) 0%, rgba(42,22,6,.3) 32%, rgba(42,22,6,.1) 50%, rgba(42,22,6,.7) 100%); box-shadow: inset 0 0 120px 40px #1c0c02; }}
.brand {{ left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.wif {{ left:50%; top:180px; transform:translateX(-50%); font-size:90px; font-weight:800; color:var(--ink); background:var(--gold); padding:0 34px; border-radius:16px; border:8px solid var(--ink); }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:24px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t1 {{ top:340px; font-size:120px; color:#fff7e6; }}
.t2 {{ top:500px; font-size:130px; color:var(--red); -webkit-text-stroke:28px var(--ink); filter:drop-shadow(0 0 26px rgba(255,80,0,.7)); }}
.pct {{ left:0; width:1080px; top:860px; text-align:center; font-size:200px; font-weight:800; color:var(--gold); -webkit-text-stroke:24px var(--ink); paint-order:stroke fill; filter:drop-shadow(0 0 30px rgba(255,160,0,.8)); }}
.lb {{ font-size:46px; font-weight:800; color:var(--ink); -webkit-text-stroke:10px #f3e2bd; paint-order:stroke fill; }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs shade"></div>
  <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">{art}</svg>
  <div class="abs pct">+30%</div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs wif">WHAT IF</div>
  <div class="abs t t1">ถ้าไม่เสียลาว…</div>
  <div class="abs t t2">ไทยจะใหญ่แค่ไหน?</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html")
