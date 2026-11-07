"""ปก 9:16 ตอน 058 โอกินาว่า ใช้เฟรมปืนใหญ่เรือรบจากฟุตเทจ
  python make_cover.py && cd cover && npx hyperframes snapshot --at 0 -o ../snapcover"""
from pathlib import Path

H = Path(__file__).resolve().parent
C = H / "cover"
html = '''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }
@font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }
:root { --ink:#050D1F; --gold:#FFD23F; --red:#e0243a; }
body { margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; background:#050c1c; }
.abs { position:absolute; }
.bg { left:0; top:0; width:1080px; height:1920px; background:url(assets/f13.5.png) 12% 50%/auto 1920px no-repeat; filter:saturate(1.15) contrast(1.05); }
.shade { inset:0; background:linear-gradient(180deg, rgba(5,12,28,.55) 0%, rgba(5,12,28,.05) 30%, rgba(5,12,28,.25) 55%, rgba(5,12,28,.92) 100%); box-shadow: inset 0 0 200px 50px rgba(5,12,28,.55); }
.brand { left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }
.pill { left:0; top:210px; width:1080px; display:flex; justify-content:center; }
.pill div { background:var(--red); color:#fff; border:8px solid var(--ink); border-radius:999px; padding:6px 52px 12px; font-size:60px; font-weight:800; }
.t { left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:26px var(--ink); paint-order:stroke fill; white-space:nowrap; }
.t1 { top:1000px; font-size:230px; color:var(--gold); }
.t2 { top:1280px; font-size:150px; color:#fff; }
.t3 { top:1480px; font-size:128px; color:#fff; }
.sub { left:0; top:1700px; width:1080px; text-align:center; font-size:70px; font-weight:800; color:var(--gold); -webkit-text-stroke:14px var(--ink); paint-order:stroke fill; }
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs bg"></div>
  <div class="abs shade"></div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs pill"><div>1 เม.ย. 1945</div></div>
  <div class="abs t t1">ฝนเหล็ก</div>
  <div class="abs t t2">ล้างเกาะ 10 วัน</div>
  <div class="abs t t3">ก่อนบุก<span style="color:var(--red);-webkit-text-stroke-color:#fff">โอกินาว่า</span></div>
  <div class="abs sub">ภาพจากฟุตเทจยุคสงคราม</div>
</div>
<script>window.__timelines = window.__timelines || {}; window.__timelines["main"] = { duration: function () { return 1; }, pause: function () {}, seek: function () {}, time: function () { return 0; } };</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html", len(html))
