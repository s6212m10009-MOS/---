"""ปกตอน 079 (9:16) ครึ่งบนแผนที่โบราณ/ครึ่งล่างดาวเทียมจริง -> cover-out/yonok-ep3-cover-916.png"""
import shutil, sys, re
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
W = 560; H = round(W * 1920 / 1080); x0, y0 = cx - W // 2, cy - H // 3
crop = im.crop((x0, y0, x0 + W, y0 + H)).resize((1080, 1920), Image.LANCZOS)
old = ImageOps.colorize(ImageEnhance.Contrast(ImageOps.grayscale(crop)).enhance(1.3), black="#04140c", white="#d8e8c0", mid="#3a6a4a")
real = ImageEnhance.Color(ImageEnhance.Brightness(crop).enhance(1.25)).enhance(1.2)
mask = Image.linear_gradient("L").resize((1080, 1920)).point(lambda v: 0 if v < 110 else (255 if v > 146 else (v - 110) * 7))
Image.composite(real, old, mask).save(C / "assets" / "bg.jpg", quality=92)
lx, ly = (cx - x0) * 1080 / W, (cy - y0) * 1080 / W
art = (f'<g transform="translate({lx:.0f},{ly:.0f}) scale(1.5)"><path d="{build.LAKEP}" fill="url(#lakeF)" stroke="#0f3a4a" stroke-width="6" opacity=".92"/>'
       f'<g transform="translate(150,80)">' + build.ISLAND("ci", 0, 0, .55) + '</g></g>'
       + build.tourist("ck", 250, 1880, 1.9, "o", build.CAMERA))
html = (HERE.parent / "077-yonok-ep1-naga-city" / "cover" / "index.html").read_text(encoding="utf-8")
html = re.sub(r'<svg class="abs".*?</svg>', lambda m: f'<svg class="abs" style="left:0;top:0;font-family:Kanit" width="1080" height="1920" viewBox="0 0 1080 1920">{build.DEFS}{build.WATERDEF}{art}</svg>', html, flags=re.S)
for a, b in [("EP1/3", "EP3 ตอนจบ"), ('<div class="abs t t1">เมืองที่</div>', '<div class="abs t t1">เมืองจมในคืนเดียว…</div>'),
             ('<div class="abs t t2">พญานาคสร้าง</div>', '<div class="abs t t2" style="color:#9fe8ff;filter:drop-shadow(0 0 30px rgba(80,200,255,.8))">ยังอยู่จริง!</div>'),
             ('<div class="abs t t3">จมหายในคืนเดียว!</div>', '<div class="abs t t3" style="font-size:80px">ปลาไหลเผือก หรือแผ่นดินไหว?</div>')]:
    assert a in html, a; html = html.replace(a, b)
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok", round(lx), round(ly))
