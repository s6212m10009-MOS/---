"""สร้าง video/index.html ตอน 075 (100 บาทเดินตลาดนัด) จาก video/timing_gm.json   python build.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L = T["total"], T["lines"]
SC = [0.0] + [round(L[i]["start"] - 0.2, 2) for i in range(1, 9)]
SCE = SC[1:] + [TOTAL]
# ร้าน: (ชื่อ, อีโมจิ, จำนวน, ราคา, เงินเหลือ, สีผ้าใบ)
STOPS = [("หมูปิ้ง", "🍢", 3, 30, 70, "#e0243a"), ("ข้าวเหนียว", "🍚", 1, 10, 60, "#1f9d55"),
         ("ลูกชิ้นทอด", "🍡", 1, 20, 40, "#f08a1c"), ("ชาเย็น", "🧋", 1, 20, 20, "#2d6ae0"),
         ("ขนมครก", "🥞", 1, 10, 10, "#a64bd6"), ("ฝรั่งจิ้มพริกเกลือ", "🍐", 1, 10, 0, "#14a39a")]
SUB = ["เงินร้อยเดียว เดินตลาดนัดทั้งตลาด<br>จะได้กิน<b>กี่อย่าง</b>",
       "ร้านแรก <b>หมูปิ้ง</b> สามไม้<br>สามสิบบาท <b>เหลือเจ็ดสิบ</b>",
       "ร้านสอง <b>ข้าวเหนียว</b> หนึ่งถุง<br>สิบบาท <b>เหลือหกสิบ</b>",
       "ร้านสาม <b>ลูกชิ้นทอด</b> หนึ่งถุง<br>ยี่สิบบาท <b>เหลือสี่สิบ</b>",
       "ร้านสี่ <b>ชาเย็น</b> แก้วเล็ก<br>ยี่สิบบาท <b>เหลือยี่สิบ</b>",
       "ร้านห้า <b>ขนมครก</b><br>สิบบาท <b>เหลือแค่สิบ</b>",
       "ร้านสุดท้าย <b>ฝรั่ง</b>จิ้มพริกเกลือ<br>สิบบาท <b>เงินหมดพอดี</b>",
       "เฉลย! ร้อยบาท ได้กิน<b>แปดอย่าง</b><br>อิ่มจนเดินไม่ไหว",
       "ตลาดนัดแถวบ้านคุณ<br>ร้อยบาทได้<b>กี่อย่าง</b>? <b>คอมเมนต์</b>บอกหน่อย"]

scenes = ['<div class="sc" id="s0"><div class="big" id="h1">ถือเงิน<span class="y"> 100 บาท</span></div>'
          '<div class="big sm" id="h2">เดินตลาดนัด<br>ได้กี่อย่าง?</div><div class="em huge" id="hm">👛</div></div>']
for k, (nm, em, n, pr, left, col) in enumerate(STOPS):
    i = k + 1
    items = "".join(f'<span class="em it{i}" style="left:{(440 if n == 1 else 90 + j * 300)}px">{em}</span>' for j in range(n))
    scenes.append(f'<div class="sc" id="s{i}"><div class="awn" style="background:repeating-linear-gradient(90deg,{col} 0 90px,#fff 90px 180px)"></div>'
                  f'<div class="shop">ร้านที่ {i}</div><div class="tray">{items}</div><div class="nm">{nm}</div><div class="pr" id="pr{i}">-{pr} ฿</div></div>')
grid = "".join(f'<span class="em g8" style="left:{90 + (j % 4) * 230}px;top:{(j // 4) * 250}px">{e}</span>'
               for j, e in enumerate("🍢🍢🍢🍚🍡🧋🥞🍐"))
scenes.append(f'<div class="sc" id="s7"><div class="big" id="r1">100 บาท =</div><div class="grid">{grid}</div><div class="big y2" id="r2">8 อย่าง!</div></div>')
scenes.append('<div class="sc" id="s8"><div class="em huge" id="cm">💬</div><div class="big sm">ตลาดนัดแถวบ้านคุณ<br>100 บาทได้กี่อย่าง?</div>'
              '<div class="note">* ราคาเป็นค่าประมาณ แต่ละที่ไม่เท่ากัน</div></div>')
caps = "".join(f'<div class="cap" id="c{i}">{s}</div>' for i, s in enumerate(SUB))

tl = ['tl.set("#c0",{opacity:1},0);',
      'tl.fromTo("#h1",{scale:.9},{scale:1,duration:.5,ease:"back.out(2)"},0.05);',
      'tl.fromTo("#hm",{y:0},{y:-24,duration:.6,yoyo:true,repeat:5,ease:"sine.inOut"},0);',
      'tl.fromTo("#h2",{scale:.95},{scale:1,duration:.4,ease:"back.out(2)"},.6);']
for i in range(1, 9):
    s = SC[i]
    tl.append(f'tl.set("#s{i-1}",{{display:"none"}},{s});tl.set("#s{i}",{{display:"block"}},{s});'
              f'tl.set("#c{i-1}",{{opacity:0}},{s});tl.fromTo("#c{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.25}},{s});')
    if i <= 6:
        nm, em, n, pr, left, col = STOPS[i - 1]
        d = L[i]["end"] - L[i]["start"]
        tl.append(f'tl.fromTo("#s{i} .awn",{{y:-160}},{{y:0,duration:.35,ease:"back.out(2)"}},{s});')
        tl.append(f'tl.fromTo(".it{i}",{{y:-700,opacity:0,rotate:-40}},{{y:0,opacity:1,rotate:0,duration:.5,stagger:.14,ease:"bounce.out"}},{s + .35});')
        tl.append(f'tl.fromTo("#pr{i}",{{scale:.2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(3)"}},{round(s + d * .45, 2)});')
        tl.append(f'tl.to(W,{{v:{left},duration:.6,ease:"power2.out",onUpdate:setW}},{round(s + d * .5, 2)});'
                  f'tl.fromTo("#wal",{{scale:1}},{{scale:1.18,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{round(s + d * .5, 2)});')
    if i == 7:
        tl.append(f'tl.fromTo(".g8",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.3,stagger:.18,ease:"back.out(3)"}},{s + .4});'
                  f'tl.fromTo("#r2",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(3)"}},{s + 2.0});')
    if i == 8:
        tl.append(f'tl.fromTo("#cm",{{scale:.4}},{{scale:1,duration:.5,ease:"back.out(3)"}},{s});')

CSS = """
@font-face{font-family:"Kanit";font-weight:600;src:url("fonts/kanit-thai-600-normal.woff2");unicode-range:U+0E01-0E5B,U+200C-200D,U+25CC}
@font-face{font-family:"Kanit";font-weight:600;src:url("fonts/kanit-latin-600-normal.woff2");unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+0E3F}
@font-face{font-family:"Kanit";font-weight:800;src:url("fonts/kanit-thai-800-normal.woff2");unicode-range:U+0E01-0E5B,U+200C-200D,U+25CC}
@font-face{font-family:"Kanit";font-weight:800;src:url("fonts/kanit-latin-800-normal.woff2");unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+0E3F}
body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:"Kanit",sans-serif}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(#1b1240,#5b2a6e 45%,#e8743b 100%)}
.lights{position:absolute;top:0;left:0;width:1080px;height:90px;background:radial-gradient(circle,#ffe27a 0 9px,transparent 11px) 0 40px/90px 60px repeat-x;filter:drop-shadow(0 0 8px #ffd23f)}
#hud{position:absolute;top:110px;left:0;width:1080px;text-align:center;z-index:20}
#wal{display:inline-block;background:#1e1e24;border:8px solid #fff;border-radius:60px;padding:6px 50px 14px;font-size:120px;font-weight:800;color:#ffd23f}
.sc{position:absolute;inset:0;display:none}#s0{display:block}
.big{position:absolute;left:0;top:420px;width:1080px;text-align:center;font-weight:800;font-size:130px;line-height:1.1;color:#fff;-webkit-text-stroke:20px #1e1e24;paint-order:stroke fill}
.big.sm{font-size:96px;top:800px}.y{color:#ffd23f}.y2{color:#ffd23f;font-size:190px;top:1020px}#r1{top:340px;font-size:120px}
.em{position:absolute;font-size:200px;line-height:1}.huge{font-size:300px;left:390px;top:1000px}#hm{top:960px}
.awn{position:absolute;left:0;top:340px;width:1080px;height:170px;border-bottom:14px solid #1e1e24;border-radius:0 0 40px 40px}
.shop{position:absolute;left:0;top:540px;width:1080px;text-align:center;font-size:70px;font-weight:800;color:#fff;-webkit-text-stroke:14px #1e1e24;paint-order:stroke fill}
.tray{position:absolute;left:0;top:660px;width:1080px;height:300px}.tray .em{top:20px;font-size:260px}
.tray:after{content:"";position:absolute;left:90px;top:320px;width:900px;height:36px;background:#8a5a2e;border:6px solid #1e1e24;border-radius:18px}
.nm{position:absolute;left:0;top:1030px;width:1080px;text-align:center;font-size:84px;font-weight:800;color:#fff;-webkit-text-stroke:16px #1e1e24;paint-order:stroke fill}
.pr{position:absolute;left:0;top:1140px;width:1080px;text-align:center;font-size:150px;font-weight:800;color:#ff5266;-webkit-text-stroke:20px #1e1e24;paint-order:stroke fill}
.grid{position:absolute;left:0;top:480px;width:1080px;height:520px}.g8{font-size:190px}
.note{position:absolute;left:0;top:1320px;width:1080px;text-align:center;font-size:44px;color:#fff;-webkit-text-stroke:8px #1e1e24;paint-order:stroke fill}
#caps{position:absolute;left:0;top:1390px;width:1080px;height:400px;z-index:30}
.cap{position:absolute;left:40px;width:1000px;text-align:center;font-size:72px;font-weight:800;line-height:1.3;color:#fff;-webkit-text-stroke:14px #1e1e24;paint-order:stroke fill;opacity:0}.cap b{color:#ffd23f}
"""
html = ("<!doctype html><html lang=\"th\"><head><meta charset=\"UTF-8\"/><script src=\"https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js\"></script><style>"
        + CSS + "</style></head><body>\n"
        f'<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="{TOTAL}">\n'
        '<div class="lights"></div><div id="hud"><div id="wal">฿100</div></div>\n'
        + "".join(scenes) + f'<div id="caps">{caps}</div>\n'
        f'<audio id="aVO" data-start="0" data-duration="{TOTAL}" data-track-index="2" src="audio_gm/vo.wav" data-volume="1"></audio>\n'
        f'<audio id="aSFX" data-start="0" data-duration="{TOTAL}" data-track-index="3" src="audio_gm/sfx.wav" data-volume="0.6"></audio>\n'
        f'<audio id="aMusic" data-start="0" data-duration="{TOTAL}" data-track-index="4" src="audio_gm/music.wav" data-volume="0.25"></audio>\n'
        '<script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});const W={v:100};'
        'const setW=()=>{document.getElementById("wal").textContent="฿"+Math.round(W.v)};\n'
        + "\n".join(tl) + '\nwindow.__timelines["main"]=tl;</script></div></body></html>')
(V / "index.html").write_text(html, encoding="utf-8")
print("ok", TOTAL, SC)
