"""ปกตอน 071 (9:16) -> cover/index.html
python make_cover.py  แล้ว: cd cover && npx hyperframes snapshot . --at 0 --no-end -o ../snapcover  แล้วคัดลอกเป็น cover-out/burma-5-cover-916.png"""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build  # ใช้ kid(), seal(), P() (build จะเขียน video/index.html ซ้ำ ไม่เป็นไร)

C = HERE / "cover"; (C / "assets").mkdir(parents=True, exist_ok=True)
shutil.copytree(HERE / "video" / "fonts", C / "fonts", dirs_exist_ok=True)
shutil.copy(HERE / "video" / "hyperframes.json", C / "hyperframes.json")

# พื้นหลัง: แผนที่พม่า ย้อมซีเปียแบบแผนที่โบราณ
im = Image.open(HERE / "video" / "assets" / "thai-map.jpg")
cx, cy = build.P(96.6, 19.4)
W = 900; H = round(W * 1920 / 1080)
x0, y0 = cx - W // 2, cy - H // 2
crop = im.crop((x0, y0, x0 + W, y0 + H)).resize((1080, 1920), Image.LANCZOS)
g = ImageOps.grayscale(crop)
sep = ImageOps.colorize(ImageEnhance.Contrast(g).enhance(1.25), black="#2a1606", white="#f3e2bd", mid="#a8743a")
sep.save(C / "assets" / "bg.jpg", quality=92)
sc = 1080 / W
def scr(lon, lat):
    x, y = build.P(lon, lat); return (x - x0) * sc, (y - y0) * sc
ax, ay = scr(*build.AVA); px, py = scr(*build.PEGU)
seals = (f'<g transform="translate({ax - 250},{ay + 340})">{build.seal("c1", "1", 70, "ไทใหญ่", build.SHAN)}</g>'
         f'<g transform="translate({ax - 120},{ay + 150})">{build.seal("c2", "2", 70, "ไทใหญ่", build.SHAN)}</g>'
         f'<g transform="translate({px + 230},{py - 20})">{build.seal("c3", "3", 70, "ยะไข่", build.ARAK)}</g>'
         f'<g transform="translate({ax + 140},{ay + 150})">{build.seal("c4", "4", 70, "มอญ", build.MON)}</g>'
         f'<g transform="translate({ax + 300},{ay + 340})">{build.seal("c5", "5", 70, "อังกฤษ", build.BRIT)}</g>')
kid = build.kid("ck", 250, 1880, 2.0, "ayu", "o", build.SCROLL)
fl = build.flame("", 900, 1880, 2.4) + build.flame("", 1040, 1880, 1.8) + build.flame("", 760, 1890, 1.4)

html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
@font-face {{ font-family: "Kanit"; font-weight: 600; src: url("fonts/kanit-thai-600-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
:root {{ --ink:#2a1606; --gold:#ffcf4a; --red:#e0301e; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#2a1606 url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.shade {{ inset:0; background:linear-gradient(180deg, rgba(42,22,6,.8) 0%, rgba(42,22,6,.3) 30%, rgba(42,22,6,.1) 50%, rgba(42,22,6,.75) 100%); box-shadow: inset 0 0 120px 40px #1c0c02; }}
.fire {{ inset:0; box-shadow: inset 0 0 140px 50px rgba(255,90,0,.75); mix-blend-mode:screen; }}
.brand {{ left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:24px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t1 {{ top:190px; font-size:120px; color:#fff7e6; }}
.t2 {{ top:340px; font-size:132px; color:var(--gold); }}
.t3 {{ top:500px; font-size:250px; color:var(--red); -webkit-text-stroke:30px var(--ink); filter:drop-shadow(0 0 30px rgba(255,80,0,.8)); }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs shade"></div><div class="abs fire"></div>
  <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920" font-family="Kanit">{seals}{fl}{kid}</svg>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs t t1">พม่าโดนตีเมืองแตก</div>
  <div class="abs t t2">มากกว่าเราอีก!</div>
  <div class="abs t t3">5 ครั้ง</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html", round(ax), round(ay), round(px), round(py))
