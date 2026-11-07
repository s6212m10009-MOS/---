"""สร้าง cover/index.html ตอน 086 (ปก 9:16 แผนที่ดาวเทียมมืด + คอนเสิร์ต มือถือแบตหมด) แล้วถ่ายภาพ:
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

import arena
_a, _l = arena.build()
rain = '<g transform="translate(0,260)" opacity=".55">' + _a + _l + '</g>'

html = f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8" />
<style>
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }}
@font-face {{ font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }}
:root {{ --ink:#050D1F; --gold:#FFD23F; --red:#e0243a; --blue:#4cc3ff; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:"Kanit",sans-serif; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#120c10; }}
.abs {{ position:absolute; }}
.shade {{ inset:0; background: radial-gradient(circle at 50% 45%, rgba(5,12,28,.25), rgba(5,12,28,.8) 80%); box-shadow: inset 0 0 220px 60px rgba(5,15,35,.6); }}
.brand {{ left:60px; top:96px; font-size:40px; font-weight:800; color:var(--gold); -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
.pill {{ left:0; top:230px; width:1080px; display:flex; justify-content:center; }}
.pill div {{ background:var(--gold); color:var(--ink); border:8px solid var(--ink); border-radius:999px; padding:6px 52px 12px; font-size:60px; font-weight:800; }}
.t {{ left:0; width:1080px; text-align:center; font-weight:800; line-height:1.02; -webkit-text-stroke:26px var(--ink); paint-order:stroke fill; white-space:nowrap; }}
.t1 {{ top:390px; font-size:110px; color:#ff3b4d; }}
.t2 {{ top:580px; font-size:112px; color:#ffd23f; }}
.t3 {{ top:760px; font-size:100px; color:#fff; }}
.t4 {{ top:1210px; font-size:170px; color:var(--red); -webkit-text-stroke-color:#fff; }}
.sub {{ left:0; top:1560px; width:1080px; text-align:center; font-size:76px; font-weight:800; color:var(--gold); -webkit-text-stroke:14px var(--ink); paint-order:stroke fill; }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="1">
  <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">{rain}</svg>
  <div class="abs shade"></div>
  <div class="abs brand">เล่าไม่รู้บ้าง...รู้บ้าง</div>
  <div class="abs pill"><div>ไปคอนต้องรู้</div></div>
  <div class="abs t t1">ไปคอนแล้วแบตหมด!</div>
  <div class="abs t t2">ของ 7 อย่างต้องพก</div>
  <div class="abs t t3">+ ทริกไม่หลงเพื่อน</div>
<svg class="abs" style="left:0;top:1000px" width="1080" height="480" viewBox="0 0 1080 480">
        <defs><radialGradient id="fg"><stop offset="0" stop-color="#c04cff" stop-opacity=".85"/><stop offset=".5" stop-color="#6a2bd8" stop-opacity=".4"/><stop offset="1" stop-color="#2a0f6a" stop-opacity="0"/></radialGradient>
        <linearGradient id="bmA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff4fd8" stop-opacity=".85"/><stop offset="1" stop-color="#ff4fd8" stop-opacity="0"/></linearGradient>
        <linearGradient id="bmB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4cf0ff" stop-opacity=".85"/><stop offset="1" stop-color="#4cf0ff" stop-opacity="0"/></linearGradient></defs>
        <ellipse id="glow" cx="540" cy="150" rx="520" ry="230" fill="url(#fg)" opacity=".8"/>
        <g id="stage"><rect x="210" y="40" width="660" height="150" rx="10" fill="#141826" stroke="#fff" stroke-width="5"/>
          <rect id="scr" x="250" y="60" width="580" height="110" rx="6" fill="#ff4fd8" opacity=".55"/>
          <text x="540" y="132" text-anchor="middle" font-size="58" font-weight="800" fill="#fff">LIVE</text>
          <rect x="180" y="186" width="720" height="30" fill="#2a2d3a" stroke="#fff" stroke-width="4"/></g>
        <g id="beams">
          <path class="bm" d="M260,40 L150,470 L300,470Z" fill="url(#bmA)"/><path class="bm" d="M400,40 L330,470 L470,470Z" fill="url(#bmB)"/>
          <path class="bm" d="M680,40 L610,470 L750,470Z" fill="url(#bmA)"/><path class="bm" d="M820,40 L780,470 L930,470Z" fill="url(#bmB)"/>
        </g>
        <g id="crowd">
          <g class="row" id="rowB"><g class="hd"><circle cx="-42" cy="335" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M-84,433.6834521583064 Q-84,362 -42,362 Q-1,362 -1,433.6834521583064Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="74" cy="344" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M32,441.9718888655448 Q32,371 74,371 Q116,371 116,441.9718888655448Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><path d="M88,374 L98,308" stroke="#20243a" stroke-width="11" stroke-linecap="round"/><rect class="cph" x="84" y="266" width="28" height="44" rx="5" fill="#fff6a8" stroke="#2a2d3a" stroke-width="3"/><g class="hd"><circle cx="148" cy="340" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M106,438.3950465656754 Q106,367 148,367 Q189,367 189,438.3950465656754Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="254" cy="333" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M213,431.8337339512899 Q213,361 254,361 Q296,361 296,431.8337339512899Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="357" cy="332" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M315,430.72812847811366 Q315,360 357,360 Q399,360 399,430.72812847811366Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><path d="M371,363 L381,297" stroke="#20243a" stroke-width="11" stroke-linecap="round"/><rect class="cph" x="367" y="255" width="28" height="44" rx="5" fill="#fff6a8" stroke="#2a2d3a" stroke-width="3"/><g class="hd"><circle cx="442" cy="342" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M400,440.40176438291275 Q400,369 442,369 Q483,369 483,440.40176438291275Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="538" cy="344" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M496,442.08316571451536 Q496,371 538,371 Q580,371 580,442.08316571451536Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="642" cy="353" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M601,450.9504141160664 Q601,380 642,380 Q684,380 684,450.9504141160664Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="724" cy="345" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M682,443.5651329699158 Q682,372 724,372 Q765,372 765,443.5651329699158Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><path d="M738,376 L748,310" stroke="#20243a" stroke-width="11" stroke-linecap="round"/><rect class="cph" x="734" y="268" width="28" height="44" rx="5" fill="#fff6a8" stroke="#2a2d3a" stroke-width="3"/><g class="hd"><circle cx="831" cy="337" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M789,435.02529797629967 Q789,364 831,364 Q872,364 872,435.02529797629967Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="905" cy="353" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M863,451.3630465943939 Q863,380 905,380 Q947,380 947,451.3630465943939Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="1009" cy="337" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M967,435.53566404882406 Q967,364 1009,364 Q1051,364 1051,435.53566404882406Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g><path d="M1023,368 L1033,302" stroke="#20243a" stroke-width="11" stroke-linecap="round"/><rect class="cph" x="1019" y="260" width="28" height="44" rx="5" fill="#fff6a8" stroke="#2a2d3a" stroke-width="3"/><g class="hd"><circle cx="1122" cy="344" r="24" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/><path d="M1080,442.04391055738176 Q1080,371 1122,371 Q1163,371 1163,442.04391055738176Z" fill="#20243a" stroke="#7a6aa8" stroke-width="3"/></g></g>
          <g class="row" id="rowF"><g class="hd"><circle cx="-31" cy="401" r="34" fill="#141826" stroke="#7a6aa8" stroke-width="3"/><path d="M-91,516.5586482315716 Q-91,440 -31,440 Q29,440 29,516.5586482315716Z" fill="#141826" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="98" cy="400" r="34" fill="#141826" stroke="#7a6aa8" stroke-width="3"/><path d="M39,514.967162295735 Q39,439 98,439 Q158,439 158,514.967162295735Z" fill="#141826" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="251" cy="385" r="34" fill="#141826" stroke="#7a6aa8" stroke-width="3"/><path d="M191,500.18046512410217 Q191,424 251,424 Q311,424 311,500.18046512410217Z" fill="#141826" stroke="#7a6aa8" stroke-width="3"/></g><path d="M272,429 L286,321" stroke="#141826" stroke-width="16" stroke-linecap="round"/><rect class="cph" x="272" y="279" width="28" height="44" rx="5" fill="#fff6a8" stroke="#2a2d3a" stroke-width="3"/><g class="hd"><circle cx="402" cy="405" r="34" fill="#141826" stroke="#7a6aa8" stroke-width="3"/><path d="M343,520.3551325137926 Q343,444 402,444 Q462,444 462,520.3551325137926Z" fill="#141826" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="531" cy="398" r="34" fill="#141826" stroke="#7a6aa8" stroke-width="3"/><path d="M471,513.1221647948482 Q471,437 531,437 Q591,437 591,513.1221647948482Z" fill="#141826" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="676" cy="401" r="34" fill="#141826" stroke="#7a6aa8" stroke-width="3"/><path d="M617,515.8021603216639 Q617,440 676,440 Q736,440 736,515.8021603216639Z" fill="#141826" stroke="#7a6aa8" stroke-width="3"/></g><path d="M697,444 L711,336" stroke="#141826" stroke-width="16" stroke-linecap="round"/><rect class="cph" x="697" y="294" width="28" height="44" rx="5" fill="#fff6a8" stroke="#2a2d3a" stroke-width="3"/><g class="hd"><circle cx="832" cy="388" r="34" fill="#141826" stroke="#7a6aa8" stroke-width="3"/><path d="M772,503.2491701896513 Q772,427 832,427 Q891,427 891,503.2491701896513Z" fill="#141826" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="977" cy="399" r="34" fill="#141826" stroke="#7a6aa8" stroke-width="3"/><path d="M918,513.7836530609578 Q918,438 977,438 Q1037,438 1037,513.7836530609578Z" fill="#141826" stroke="#7a6aa8" stroke-width="3"/></g><g class="hd"><circle cx="1115" cy="402" r="34" fill="#141826" stroke="#7a6aa8" stroke-width="3"/><path d="M1056,517.6818180040929 Q1056,442 1115,442 Q1175,442 1175,517.6818180040929Z" fill="#141826" stroke="#7a6aa8" stroke-width="3"/></g></g>
        </g>
        <text id="qm" x="300" y="300" text-anchor="middle" font-size="120" font-weight="800" fill="#ffd23f" stroke="#1e1e24" stroke-width="10" paint-order="stroke" >?</text>
        <g id="myph" transform="translate(800,300) rotate(10)">
          <path d="M-40,180 Q-60,120 -40,90 L40,90 Q60,120 50,180Z" fill="#ffd2a8" stroke="#fff" stroke-width="5"/>
          <rect x="-80" y="-150" width="160" height="270" rx="22" fill="#2a2d3a" stroke="#fff" stroke-width="6"/>
          <rect id="phscr" x="-66" y="-134" width="132" height="238" rx="10" fill="#4cc3ff"/>
          <g id="batok"><rect x="-44" y="-70" width="80" height="44" rx="8" fill="none" stroke="#fff" stroke-width="6"/><rect x="38" y="-58" width="8" height="20" rx="3" fill="#fff"/>
            <rect id="batbar" x="-38" y="-64" width="6" height="32" rx="4" fill="#e0243a"/>
            <text id="p23" x="0" y="20" text-anchor="middle" font-size="46" font-weight="800" fill="#fff" opacity="0">23%</text>
            <text id="p1" x="0" y="20" text-anchor="middle" font-size="46" font-weight="800" fill="#ff3b4d">1%</text></g>
          <g id="phdead" opacity="0"><rect x="-66" y="-134" width="132" height="238" rx="10" fill="#050608"/>
            <rect x="-34" y="-30" width="62" height="34" rx="6" fill="none" stroke="#e0243a" stroke-width="5"/><rect x="28" y="-20" width="6" height="14" fill="#e0243a"/>
            <path d="M-28,-24 L22,-2" stroke="#e0243a" stroke-width="5"/></g>
        </g>
      </svg>
  <div class="abs sub">กดบันทึกไว้ 📌</div>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = {{ duration: function () {{ return 1; }}, pause: function () {{}}, seek: function () {{}}, time: function () {{ return 0; }} }};</script>
</body></html>'''
(C / "index.html").write_text(html, encoding="utf-8")
print("cover/index.html", len(html))
