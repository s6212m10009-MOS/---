"""ปกตอน 078 (9:16) -> cover/index.html แล้ว snapshot -> cover-out/yonok-ep2-cover-916.png"""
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
W = 560; H = round(W * 1920 / 1080); x0, y0 = cx - W // 2, cy - H // 3
g = ImageOps.grayscale(im.crop((x0, y0, x0 + W, y0 + H)).resize((1080, 1920), Image.LANCZOS))
ImageOps.colorize(ImageEnhance.Contrast(g).enhance(1.3), black="#04140c", white="#d8e8c0", mid="#3a6a4a").save(C / "assets" / "bg.jpg", quality=92)
# ผังเมือง: ทุกบ้านจุดแดง เหลือบ้านแม่ม่ายเขียว + ปลาไหลเผือกยักษ์ + แม่ม่าย
dots = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#e0301e" stroke="#fff" stroke-width="2"/>' for x, y in build.HOUSES)
plan = build.city_plan("cpc").replace('<g transform="translate(122,64)">', dots + '<g transform="translate(122,64)">', 1).replace(
    '<g transform="translate(122,64)">', '<g transform="translate(122,64)"><circle r="34" fill="url(#widG)"/><circle r="11" fill="#5dff9e" stroke="#fff" stroke-width="3"/>', 1)
art = (f'<g transform="translate(560,980) scale(1.25)">{plan}</g>'
       + '<g transform="translate(560,980) scale(1.25)"><g transform="scale(1.8) translate(122,64)"><circle r="40" fill="url(#widG)"/><circle r="13" fill="#5dff9e" stroke="#fff" stroke-width="3"/></g></g>'
       + build.EELB("ce", "M880,1960 C820,1600 1020,1460 980,1200 C960,1040 1020,940 1060,960", 110)
       + '<circle cx="1050" cy="958" r="16" fill="#e02020" stroke="#14202e" stroke-width="5"/>'
       + build.widow("cw", 250, 1880, 2.0, "smile"))
html = (HERE.parent / "077-yonok-ep1-naga-city" / "cover" / "index.html").read_text(encoding="utf-8")
import re
html = re.sub(r'<svg class="abs".*?</svg>', lambda m: f'<svg class="abs" style="left:0;top:0;font-family:Kanit" width="1080" height="1920" viewBox="0 0 1080 1920">{build.DEFS}{art}</svg>', html, flags=re.S)
for a, b in [("EP1/3", "EP2/3"), ('<div class="abs t t1">เมืองที่</div>', '<div class="abs t t1">ทั้งเมืองกินปลาไหล</div>'),
             ('<div class="abs t t2">พญานาคสร้าง</div>', '<div class="abs t t2" style="color:#f6f6f0;filter:drop-shadow(0 0 30px rgba(150,230,255,.8))">มีคนเดียวรอด!</div>'),
             ('<div class="abs t t3">จมหายในคืนเดียว!</div>', '<div class="abs t t3">ปลาไหลเผือก ยาวเท่าต้นตาล</div>')]:
    assert a in html, a; html = html.replace(a, b)
html = html.replace(".t3 {{ top:540px; font-size:96px;", ".t3 {{ top:540px; font-size:80px;").replace(".t3 { top:540px; font-size:96px;", ".t3 { top:540px; font-size:80px;")
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok")
