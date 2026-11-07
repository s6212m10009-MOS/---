"""ปกตอน 085 (9:16) -> cover/index.html
python make_cover.py  แล้ว: npx hyperframes snapshot cover --at 0 --no-end -o snapcover  แล้วคัดลอกเป็น cover-out/prehistoric-whatif-cover-916.png"""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageEnhance
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build  # ใช้ kid(), trex(), fern(), volcano(), P()

C = HERE / "cover"; (C / "assets").mkdir(parents=True, exist_ok=True)
shutil.copytree(HERE / "video" / "fonts", C / "fonts", dirs_exist_ok=True)
shutil.copy(HERE / "video" / "hyperframes.json", C / "hyperframes.json")
im = Image.open(HERE / "video" / "assets" / "thai-map.jpg").convert("RGB")
cx, cy = build.P(101.0, 14.6)
W = 860; H = round(W * 1920 / 1080)
x0, y0 = max(0, cx - W // 2), max(0, cy - H // 2)
crop = im.crop((x0, y0, x0 + W, y0 + H)).resize((1080, 1920), Image.LANCZOS)
crop = ImageEnhance.Color(crop).enhance(1.5)
crop = ImageEnhance.Brightness(crop).enhance(.8)
crop.save(C / "assets" / "bg.jpg", quality=92)
FOOT = '<path d="M0,30 Q-30,10 -26,-18 L-46,-60 L-14,-30 L0,-80 L14,-30 L46,-60 L26,-18 Q30,10 0,30Z" fill="#0a140a" opacity=".75"/>'
feet = "".join(f'<g transform="translate({x},{y}) rotate({a}) scale(1.3)">{FOOT}</g>' for x, y, a in [(900, 760, 210), (780, 900, 230), (860, 1040, 210), (720, 1170, 230)])
art = (build.volcano(930, 1500, .8) + build.fern(80, 1920, 2.2) + build.fern(1000, 1920, 1.8, "#388e3c")
       + build.trex(380, 1700, 2.2, "#d2691e") + build.kid("ck", 820, 1890, 1.6, "pj", "o"))
html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#10200f; --gold:#ffcf4a; --red:#e0301e; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#10200f url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.shade {{ inset:0; background:linear-gradient(180deg, rgba(8,20,10,.85) 0%, rgba(8,20,10,.35) 30%, rgba(8,20,10,.1) 50%, rgba(8,20,10,.55) 100%); box-shadow: inset 0 0 120px 40px #050c05; }}
.brand {{ left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.wif {{ left:50%; top:180px; transform:translateX(-50%); font-size:90px; font-weight:800; color:var(--ink); background:var(--gold); padding:0 34px; border-radius:16px; border:8px solid var(--ink); }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:24px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t1 {{ top:340px; font-size:112px; color:#fff7e6; }}
.t2 {{ top:490px; font-size:170px; color:var(--red); -webkit-text-stroke:28px var(--ink); filter:drop-shadow(0 0 26px rgba(255,80,0,.7)); }}
.bang {{ left:600px; top:1360px; font-size:140px; font-weight:800; color:var(--gold); -webkit-text-stroke:16px var(--ink); paint-order:stroke fill; transform:rotate(-10deg); }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs shade"></div>
  <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">{feet}{art}</svg>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs wif">WHAT IF</div>
  <div class="abs t t1">ตื่นมาเจอไดโนเสาร์…</div>
  <div class="abs t t2">รอดกี่วัน?</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html")
