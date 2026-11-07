"""ปก 9:16 ตอน 105 — ภาพเวทีจากคลิป (วินาที 24.3 หน้าเบี้ยว) + หัวข้อใหญ่
  python make_cover.py && cd cover && npx hyperframes snapshot --at 0 --no-end -o ../snapcover"""
from pathlib import Path

C = Path(__file__).resolve().parent / "cover"
html = '''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }
:root { --ink:#1e1e24; --gold:#FFD23F; --red:#e0243a; }
body { margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; background: radial-gradient(circle at 50% 40%, #2a1f33 0%, #120d18 70%); }
.abs { position:absolute; }
.brand { left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }
.pill { left:0; top:200px; width:1080px; display:flex; justify-content:center; }
.pill div { background:var(--red); color:#fff; border:8px solid #fff; border-radius:999px; padding:4px 52px 12px; font-size:64px; font-weight:800; }
.t { left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:24px var(--ink); paint-order:stroke fill; white-space:nowrap; }
.t1 { top:350px; font-size:132px; color:var(--gold); }
.t2 { top:530px; font-size:104px; color:#fff; }
.stage { left:0; top:720px; width:1080px; height:760px; background:url(assets/stage.jpg) center/cover; box-shadow:0 0 0 8px #000; }
.t4 { top:1545px; font-size:96px; color:#fff; }
.t4 b { color:#ff4458; }
.sub { left:0; top:1710px; width:1080px; text-align:center; font-size:72px; font-weight:800; color:var(--gold); -webkit-text-stroke:14px var(--ink); paint-order:stroke fill; }
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs pill"><div>⚠ ด่วน · ลอยกระทง 24 พ.ย.</div></div>
  <div class="abs t t1">ลอยกระทงปีนี้</div>
  <div class="abs t t2">ระวัง <span style="color:#7fe04a">สารหนู!</span></div>
  <div class="abs stage"></div>
  <div class="abs t t4">ต้มน้ำ <b>ไม่ช่วย!</b></div>
  <div class="abs sub">4 ข้อ คนเชียงรายต้องรู้ 📌</div>
</div>
<script>window.__timelines = window.__timelines || {}; window.__timelines["main"] = { duration: function () { return 1; }, pause: function () {}, seek: function () {}, time: function () { return 0; } };</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html", len(html))
