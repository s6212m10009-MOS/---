"""สร้าง cover/index.html ตอน 081 (ปก 9:16 แผนที่ดาวเทียมมืด + รถ EV ไฟไหม้) แล้วถ่ายภาพ:
  python make_cover.py && cd cover && npx hyperframes snapshot --at 0 -o ../snapcover"""
import shutil
import numpy as np
from pathlib import Path
from PIL import Image, ImageEnhance

H = Path(__file__).resolve().parent
C = H / "cover"
(C / "fonts").mkdir(parents=True, exist_ok=True); (C / "assets").mkdir(exist_ok=True)
for f in (H / "video" / "fonts").glob("*"):
    shutil.copy(f, C / "fonts" / f.name)
shutil.copy(H / "video" / "hyperframes.json", C / "hyperframes.json")

# ตัดภาพดาวเทียมรอบไทย (lon 94-110, lat -2..26) ให้เป็น 9:16
PPD, LON0, LAT1 = 22.8, -5.0, 75.0
im = Image.open(H / "video" / "assets" / "sat.jpg")
box = (int((94 - LON0) * PPD), int((LAT1 - 26) * PPD), int((110 - LON0) * PPD), int((LAT1 + 2) * PPD))
bg = im.crop(box).resize((1080, 1920), Image.LANCZOS)
bg = ImageEnhance.Brightness(bg).enhance(0.8)
bg.save(C / "assets" / "bg.jpg", quality=88)

rain = ""

html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#050D1F; --gold:#FFD23F; --red:#e0243a; --blue:#4cc3ff; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#050c1c url(assets/bg.jpg) center/cover; }}
.abs {{ position:absolute; }}
.shade {{ inset:0; background: radial-gradient(circle at 50% 45%, rgba(5,12,28,.25), rgba(5,12,28,.8) 80%); box-shadow: inset 0 0 220px 60px rgba(5,15,35,.6); }}
.brand {{ left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.pill {{ left:0; top:230px; width:1080px; display:flex; justify-content:center; }}
.pill div {{ background:var(--gold); color:var(--ink); border:8px solid var(--ink); border-radius:999px; padding:6px 52px 12px; font-size:60px; font-weight:800; }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:26px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t1 {{ top:380px; font-size:132px; color:#ff3b4d; }}
.t2 {{ top:580px; font-size:112px; color:#ffd23f; }}
.t3 {{ top:760px; font-size:100px; color:#fff; }}
.t4 {{ top:1210px; font-size:170px; color:var(--red); -webkit-text-stroke-color:#fff; }}
.sub {{ left:0; top:1560px; width:1080px; text-align:center; font-size:76px; font-weight:800; color:var(--gold); -webkit-text-stroke:14px var(--ink); paint-order:stroke fill; }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <div class="abs shade"></div>
  <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">{rain}</svg>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs pill"><div>รถ EV ต้องรู้</div></div>
  <div class="abs t t1">ถ้ารถ EV ไฟไหม้</div>
  <div class="abs t t2">ของ 7 อย่างที่ต้องมี!</div>
  <div class="abs t t3">+ วิธีหนีออกจากรถ</div>
<svg class="abs" style="left:0;top:1010px" width="1080" height="480" viewBox="0 0 1080 480">
        <defs><radialGradient id="fg"><stop offset="0" stop-color="#ffb02e" stop-opacity=".9"/><stop offset=".45" stop-color="#ff5a1c" stop-opacity=".45"/><stop offset="1" stop-color="#ff3b1c" stop-opacity="0"/></radialGradient>
        <linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="#fff6a8" stop-opacity=".75"/><stop offset="1" stop-color="#fff6a8" stop-opacity="0"/></linearGradient></defs>
        <ellipse id="glow" cx="540" cy="330" rx="520" ry="240" fill="url(#fg)" opacity="1"/>
        <rect x="-10" y="400" width="1100" height="90" fill="#22252e"/><path d="M0,446 H1080" stroke="#f7f0df" stroke-width="8" stroke-dasharray="70 50" opacity=".7"/>
        <g id="smk"><circle id="sm0" cx="470" cy="210" r="60" fill="#5b5f6a"/><circle id="sm1" cx="560" cy="200" r="74" fill="#4a4e58"/><circle id="sm2" cx="650" cy="220" r="56" fill="#6b707b"/><circle id="sm3" cx="510" cy="190" r="66" fill="#3e424c"/><circle id="sm4" cx="610" cy="180" r="62" fill="#575b66"/><circle id="sm5" cx="420" cy="230" r="50" fill="#666a75"/></g>
        <g id="evcar" transform="translate(540,410) scale(2.6)">
          <path id="hl" opacity="0" d="M120,-24 L300,-60 L300,20 L120,-12Z" fill="url(#beam)"/>
          <path d="M-110,0 L-92,-32 Q-60,-64 -10,-64 L44,-64 Q80,-62 94,-30 L112,-24 Q122,-20 122,0Z" fill="#2d6ae0" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/>
          <path id="cabwin" d="M-76,-32 Q-52,-54 -10,-54 L20,-54 L20,-32Z M32,-54 L52,-54 Q76,-52 82,-32 L32,-32Z" fill="#cfe8ff" stroke="#fff" stroke-width="1.4"/>
          <path id="cabsmoke" d="M-76,-32 Q-52,-54 -10,-54 L20,-54 L20,-32Z M32,-54 L52,-54 Q76,-52 82,-32 L32,-32Z" fill="#3a3d45" opacity="0"/>
          <rect x="-40" y="-22" width="34" height="14" rx="3" fill="#4cff9a" stroke="#fff" stroke-width="1"/><text x="-23" y="-11" text-anchor="middle" font-size="11" font-weight="800" fill="#0a1830">EV</text>
          <rect x="22" y="-22" width="14" height="5" rx="2" fill="#cfd5df"/>
          <circle cx="-62" cy="4" r="24" fill="#2a2a30" stroke="#fff" stroke-width="2.6"/><circle cx="68" cy="4" r="24" fill="#2a2a30" stroke="#fff" stroke-width="2.6"/>
          <g id="lockic"><rect x="4" y="-30" width="30" height="24" rx="4" fill="#e0243a" stroke="#fff" stroke-width="2"/><path d="M10,-30 v-8 a9,9 0 0 1 18,0 v8" fill="none" stroke="#fff" stroke-width="3"/></g>
        </g>
        <g id="flames" transform="translate(470,420) scale(0.8) translate(-540,-420)">
          <path class="fl" d="M330,420 Q300,330 360,270 Q350,330 395,320 Q380,250 440,200 Q450,290 490,300 Q500,250 530,230 Q540,320 590,320 Q590,260 640,240 Q630,320 690,330 Q700,290 730,280 Q740,360 720,420Z" fill="#ff5a1c" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>
          <path class="fl" d="M370,420 Q360,350 400,320 Q400,360 440,350 Q440,300 480,270 Q490,330 530,330 Q540,290 570,280 Q570,340 620,340 Q630,310 660,300 Q680,370 680,420Z" fill="#ffb02e"/>
          <path class="fl" d="M420,420 Q420,380 450,360 Q460,385 490,380 Q500,350 530,340 Q540,380 570,380 Q590,360 610,355 Q630,400 620,420Z" fill="#fff3a0"/>
        </g>
      </svg>
  <div class="abs sub">กดบันทึกไว้ 📌</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html", len(html))
