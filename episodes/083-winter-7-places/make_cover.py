"""ปกตอน 083 (9:16): รูปจริงทะเลบัวแดงเต็มบน + ตาราง 6 รูป + หัวเรื่อง
  python make_cover.py && cd cover && npx hyperframes snapshot . --at 0 --no-end -o ../snapcover"""
from pathlib import Path
C = Path(__file__).resolve().parent / "cover"
names = ["ปางอุ๋ง", "อินทนนท์", "ภูชี้ฟ้า", "ดอยเสมอดาว", "ภูทับเบิก", "ภูกระดึง"]
imgs = ["p1a", "p2b", "p3a", "p4b", "p5a", "p6a"]
grid = "".join(f'<div class="cell" style="left:{30 + (k % 3) * 345}px;top:{1180 + (k // 3) * 300}px"><img src="assets/{im}.jpg"/><span>{k+1} {n}</span></div>'
               for k, (im, n) in enumerate(zip(imgs, names)))
html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#0b1a33; }}
.abs {{ position:absolute; }}
.hero {{ left:0; top:0; width:1080px; height:1160px; object-fit:cover; object-position:40% 50%; }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.05; -webkit-text-stroke:24px #1e1e24; paint-order:stroke fill; }}
.cell {{ position:absolute; width:330px; height:285px; border-radius:22px; overflow:hidden; border:6px solid #fff; box-sizing:border-box; }}
.cell img {{ width:100%; height:100%; object-fit:cover; }}
.cell span {{ position:absolute; left:0; bottom:0; width:100%; text-align:center; padding:4px 0 8px; font-size:36px; font-weight:800; color:#fff; background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.75)); }}
.pk {{ left:560px; top:1010px; font-size:52px; font-weight:800; color:#fff; background:#ff5fa2; border:7px solid #1e1e24; border-radius:26px; padding:2px 26px 10px; transform:rotate(-4deg); }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <img class="abs hero" src="assets/p7a.jpg" />
  <div class="abs" style="left:0;top:0;width:1080px;height:640px;background:linear-gradient(rgba(5,12,28,.75),rgba(5,12,28,0))"></div>
  <div class="abs t" style="top:200px;font-size:110px;color:#fff">หน้าหนาวนี้</div>
  <div class="abs t" style="top:330px;font-size:170px;color:#ffd23f">7 จังหวัด</div>
  <div class="abs t" style="top:510px;font-size:150px;color:#7fd6ff">7 ที่ต้องไป!</div>
  <div class="abs pk">7 ทะเลบัวแดง 🌸</div>
  {grid}
  <div class="abs t" style="top:1800px;font-size:46px;color:#ffd23f;-webkit-text-stroke:10px #1e1e24">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <img class="abs" src="assets/watermark.png" style="left:36px;top:40px;width:130px;height:130px" />
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok")
