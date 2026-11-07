"""ปกตอน 077 (9:16) -> cover/index.html แล้ว snapshot -> cover-out/yonok-ep1-cover-916.png"""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build
C = HERE / "cover"; (C / "assets").mkdir(parents=True, exist_ok=True)
shutil.copytree(HERE / "video" / "fonts", C / "fonts", dirs_exist_ok=True)
shutil.copy(HERE / "video" / "hyperframes.json", C / "hyperframes.json")
im = Image.open(HERE / "video" / "assets" / "north-map.jpg")
cx, cy = build.P(*build.YONOK)
W = 560; H = round(W * 1920 / 1080)
x0, y0 = cx - W // 2, cy - H // 3
crop = im.crop((x0, y0, x0 + W, y0 + H)).resize((1080, 1920), Image.LANCZOS)
g = ImageOps.grayscale(crop)
ImageOps.colorize(ImageEnhance.Contrast(g).enhance(1.3), black="#04140c", white="#d8e8c0", mid="#3a6a4a").save(C / "assets" / "bg.jpg", quality=92)
lx, ly = (cx - x0) * 1080 / W, (cy - y0) * 1080 / W
art = (f'<g transform="translate(560,1000) scale(1.45)">' + build.LAKE.replace('opacity="0"', '', 1) + build.naga_map("cn", build.spiral()).replace('style="opacity:0"', '') + '</g>'
       + build.lanna("ck", 250, 1880, 2.0, "o") + '<g transform="translate(-60,0)">' + build.naga_head_svg("cnh", 760, 1420, 1.6) + '</g>')
html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#04100a; --gold:#ffcf4a; --naga:#5dff9e; --red:#ff4a2e; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#04140c url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.shade {{ inset:0; background:linear-gradient(180deg, rgba(4,16,10,.85) 0%, rgba(4,16,10,.35) 30%, rgba(4,16,10,.1) 50%, rgba(4,16,10,.75) 100%); box-shadow: inset 0 0 120px 40px #020a06; }}
.brand {{ left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.ep {{ right:60px; top:86px; font-size:56px; font-weight:800; color:var(--ink); background:var(--gold); padding:0 26px; border-radius:14px; border:6px solid var(--ink); }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:24px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t1 {{ top:210px; font-size:104px; color:#f6fff2; }}
.t2 {{ top:350px; font-size:150px; color:var(--naga); -webkit-text-stroke:28px var(--ink); filter:drop-shadow(0 0 30px rgba(40,220,120,.8)); }}
.t3 {{ top:540px; font-size:96px; color:var(--red); }}
.lg {{ left:60px; top:1830px; font-size:30px; font-weight:800; color:#d8e8c0; }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs shade"></div>
  <svg class="abs" style="left:0;top:0;font-family:Kanit" width="1080" height="1920" viewBox="0 0 1080 1920">{build.DEFS}{art}</svg>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs ep">EP1/3</div>
  <div class="abs t t1">เมืองที่</div>
  <div class="abs t t2">พญานาคสร้าง</div>
  <div class="abs t t3">จมหายในคืนเดียว!</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok", round(lx), round(ly))
