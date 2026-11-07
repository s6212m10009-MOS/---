"""ปกตอน 076 (9:16): เฟรมฮุกจากคลิป (หมุด 8 จุด) + ตราประทับ + ชื่อช่อง
  python make_cover.py && cd cover && npx hyperframes snapshot . --at 0 --no-end -o ../snapcover"""
from pathlib import Path
C = Path(__file__).resolve().parent / "cover"
html = '''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }
body { margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; background:#050c1c; }
.abs { position:absolute; }
.stp { left:250px; top:1440px; white-space:nowrap; padding:4px 34px 14px; font-size:84px; font-weight:800; color:#e0243a; background:#fff; border:12px solid #e0243a; border-radius:28px; transform:rotate(-8deg); }
.sub { left:0; top:1660px; width:1080px; text-align:center; font-size:58px; font-weight:800; color:#fff; -webkit-text-stroke:12px #1e1e24; paint-order:stroke fill; }
.brand { left:0; top:1790px; width:1080px; text-align:center; font-size:46px; font-weight:800; color:#ffd23f; -webkit-text-stroke:10px #1e1e24; paint-order:stroke fill; }
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <img class="abs" src="assets/bg.png" style="left:0;top:0;width:1080px;height:1920px" />
  <div class="abs" style="left:0;top:1400px;width:1080px;height:520px;background:linear-gradient(rgba(5,12,28,0),rgba(5,12,28,1) 20%)"></div>
  <div class="abs stp">บึ้ม-เผา อบต.</div>
  <div class="abs sub">ลามถึงสงขลา-สตูล ในวันต่อมา</div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
</div>
<script>window.__timelines = window.__timelines || {}; window.__timelines["main"] = { duration: function () { return 1; }, pause: function () {}, seek: function () {}, time: function () { return 0; } };</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover ok")
