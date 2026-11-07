"""สร้าง video/index.html ตอน 084 (อาหาร 7 อย่าง กินกลางวันกลางเดือน) จาก video/timing_gm.json   python build.py
ฉาก/กราฟิกดัดแปลงจาก ep.075: ผ้าใบร้าน + อีโมจิตกถาด + ป้ายราคา, นับถอยหลังอันดับ 7 -> 1"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L = T["total"], T["lines"]
SC = [0.0] + [round(L[i]["start"] - 0.2, 2) for i in range(1, 10)]
SCE = SC[1:] + [TOTAL]
# อันดับ 7..1: (ชื่อ, อีโมจิ, จำนวน, ป้ายราคา, สีผ้าใบ)
STOPS = [("ข้าวกะเพราหมูสับ", "🍛", 1, "50 ฿", "#e0243a"), ("ก๋วยเตี๋ยวน้ำใส", "🍜", 1, "45 ฿", "#f08a1c"),
         ("ข้าวมันไก่", "🍗", 1, "45 ฿", "#1f9d55"), ("ข้าวราดแกง 1 อย่าง", "🍲", 1, "40 ฿", "#a64bd6"),
         ("โจ๊กหมู", "🥣", 1, "35 ฿", "#2d6ae0"), ("หมูปิ้ง 2 ไม้ + ข้าวเหนียว", "🍢", 2, "30 ฿", "#14a39a"),
         ("ข้าวไข่เจียว (ทำเอง)", "🍳", 1, "ไม่ถึง 20 ฿", "#ffb000")]
SUB = ["ถ้ากลางเดือน <b>เงินหมด</b> กินอะไรดี?<br><b>7 เมนูแนะนำ</b> ไม่เกิน 50 บาท",
       "อันดับ 7 <b>ข้าวกะเพราหมูสับ</b> 50 บาท<br>งดไข่ดาว <b>ประหยัดไปอีกสิบ</b>",
       "อันดับ 6 <b>ก๋วยเตี๋ยวน้ำใส</b> 45 บาท<br>ซดน้ำซุปร้อนๆ <b>อิ่มท้อง</b>",
       "อันดับ 5 <b>ข้าวมันไก่</b> 45 บาท<br><b>น้ำซุปฟรี</b> แถมอิ่มนาน",
       "อันดับ 4 <b>ข้าวราดแกง</b> 40 บาท<br>เลือกแกงที่มีผัก <b>ได้ครบหมู่</b>",
       "อันดับ 3 <b>โจ๊กหมู</b> 35 บาท<br>ร้อนๆ <b>อิ่มกว่าที่คิด</b>",
       "อันดับ 2 <b>หมูปิ้ง 2 ไม้ + ข้าวเหนียว</b><br>30 บาท <b>พกไปกินที่ทำงานได้</b>",
       "อันดับ 1 <b>ข้าวไข่เจียว</b> ทำเองที่บ้าน<br>ไม่ถึง 20 บาท <b>เมนูกู้ชีพของจริง!</b>",
       "7 เมนูนี้ วนกินได้ทั้งอาทิตย์<br><b>รอดถึงสิ้นเดือนสบายๆ</b>",
       "เมนูกู้ชีพของคุณคืออะไร?<br><b>คอมเมนต์</b>บอกหน่อย กด<b>เซฟ</b>ไว้ด้วย"]

scenes = ['<div class="sc" id="s0"><div class="big" id="h1" style="top:360px;font-size:130px">ถ้ากลางเดือน</div>'
          '<div class="big" id="h1b" style="top:520px;font-size:200px;color:#ff5266">เงินหมด!</div>'
          '<div class="em" id="hm">💸</div><div class="big" id="h7" style="top:820px;font-size:230px;color:#ffd23f">7 เมนู</div>'
          '<div class="big" id="h7b" style="top:1090px;font-size:100px">แนะนำกลางเดือน</div></div>']
for k, (nm, em, n, tag, col) in enumerate(STOPS):
    i, rank = k + 1, 7 - k
    if n == 1:
        items = f'<span class="em it{i}" style="left:410px">{em}</span>'
    else:
        items = (f'<span class="em it{i}" style="left:170px">{em}</span><span class="em it{i}" style="left:420px">{em}</span>'
                 f'<span class="em it{i}" style="left:680px">🍙</span>')
    scenes.append(f'<div class="sc" id="s{i}"><div class="awn" style="background:repeating-linear-gradient(90deg,{col} 0 90px,#fff 90px 180px)"></div>'
                  f'<div class="rank{" gold" if rank == 1 else ""}" id="rk{i}">อันดับ {rank}</div><div class="tray">{items}</div>'
                  f'<div class="nm">{nm}</div><div class="pr" id="pr{i}">{tag}</div></div>')
POS = [(90, 0), (320, 0), (550, 0), (780, 0), (205, 250), (435, 250), (665, 250)]
grid = "".join(f'<span class="em g8" style="left:{x}px;top:{y}px">{e}</span>' for (x, y), e in zip(POS, "🍛🍜🍗🍲🥣🍢🍳"))
scenes.append(f'<div class="sc" id="s8"><div class="big" id="r1">7 เมนูกู้ชีพ</div><div class="grid">{grid}</div><div class="big y2" id="r2">รอดสิ้นเดือน!</div></div>')
scenes.append('<div class="sc" id="s9"><div class="em huge" id="cm">💬</div><div class="big sm">เมนูกู้ชีพ<br>ของคุณคืออะไร?</div>'
              '<div class="note">* ราคาเป็นค่าประมาณ แต่ละร้านไม่เท่ากัน</div></div>')
caps = "".join(f'<div class="cap" id="c{i}">{s}</div>' for i, s in enumerate(SUB))

tl = ['tl.set("#c0",{opacity:1},0);',
      'tl.fromTo("#hm",{y:0},{y:-24,duration:.5,yoyo:true,repeat:5,ease:"sine.inOut"},0);',
      'tl.to(W,{v:0,duration:1.0,ease:"power2.in",onUpdate:setW},0.2);',
      'tl.to("#wal",{color:"#ff5266",duration:.2},1.0);',
      'tl.fromTo("#wal",{x:0},{x:14,duration:.06,yoyo:true,repeat:9,immediateRender:false},1.2);',
      'tl.fromTo("#h1b",{scale:1.6,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(2)"},1.1);',
      'tl.fromTo("#h1b",{x:0},{x:10,duration:.05,yoyo:true,repeat:7,immediateRender:false},1.4);',
      'tl.to("#hm",{opacity:0,scale:.3,duration:.2},3.8);',
      'tl.fromTo("#h7",{scale:.2,opacity:0},{scale:1,opacity:1,duration:.4,ease:"back.out(3)"},3.9);',
      'tl.fromTo("#h7b",{y:40,opacity:0},{y:0,opacity:1,duration:.3},4.3);',
      'tl.fromTo("#h7",{scale:1},{scale:1.08,duration:.4,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false},4.4);',
      f'tl.call(budget,null,{SC[1]});']
for i in range(1, 10):
    s = SC[i]
    tl.append(f'tl.set("#s{i-1}",{{display:"none"}},{s});tl.set("#s{i}",{{display:"block"}},{s});'
              f'tl.set("#c{i-1}",{{opacity:0}},{s});tl.fromTo("#c{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.25}},{s});')
    if i <= 7:
        d = L[i]["end"] - L[i]["start"]
        tl.append(f'tl.fromTo("#s{i} .awn",{{y:-160}},{{y:0,duration:.35,ease:"back.out(2)"}},{s});')
        tl.append(f'tl.fromTo("#rk{i}",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(3)"}},{s + .1});')
        tl.append(f'tl.fromTo(".it{i}",{{y:-700,opacity:0,rotate:-40}},{{y:0,opacity:1,rotate:0,duration:.5,stagger:.14,ease:"bounce.out"}},{s + .35});')
        tl.append(f'tl.fromTo("#pr{i}",{{scale:.2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(3)"}},{round(s + d * .4, 2)});')
        if i == 7:
            tl.append(f'tl.fromTo("#rk7",{{rotate:-4}},{{rotate:4,duration:.25,yoyo:true,repeat:9,immediateRender:false}},{s + .5});')
    if i == 8:
        tl.append(f'tl.fromTo(".g8",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.3,stagger:.15,ease:"back.out(3)"}},{s + .3});'
                  f'tl.fromTo("#r2",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(3)"}},{s + 1.5});')
    if i == 9:
        tl.append(f'tl.fromTo("#cm",{{scale:.4}},{{scale:1,duration:.5,ease:"back.out(3)"}},{s});')

CSS = """
@font-face{font-family:"Kanit";font-weight:600;src:url("fonts/kanit-thai-600-normal.woff2");unicode-range:U+0E01-0E5B,U+200C-200D,U+25CC}
@font-face{font-family:"Kanit";font-weight:600;src:url("fonts/kanit-latin-600-normal.woff2");unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+0E3F}
@font-face{font-family:"Kanit";font-weight:800;src:url("fonts/kanit-thai-800-normal.woff2");unicode-range:U+0E01-0E5B,U+200C-200D,U+25CC}
@font-face{font-family:"Kanit";font-weight:800;src:url("fonts/kanit-latin-800-normal.woff2");unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+0E3F}
body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:"Kanit",sans-serif}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(#0f3d5c,#2a7f8f 45%,#f2b84b 100%)}
#hud{position:absolute;top:90px;left:0;width:1080px;text-align:center;z-index:20}
#walL{display:block;font-size:50px;font-weight:800;color:#fff;-webkit-text-stroke:10px #1e1e24;paint-order:stroke fill;margin-bottom:4px}
#wal{display:inline-block;background:#1e1e24;border:8px solid #fff;border-radius:60px;padding:6px 50px 14px;font-size:110px;font-weight:800;color:#ffd23f}
.sc{position:absolute;inset:0;display:none}#s0{display:block}
.cal{position:absolute;left:340px;top:400px;width:400px;height:420px;background:#fff;border:10px solid #1e1e24;border-radius:40px;overflow:hidden;text-align:center}
.calh{background:#e0243a;color:#fff;font-size:70px;font-weight:800;padding:8px 0 18px;border-bottom:10px solid #1e1e24}
.cald{font-size:240px;font-weight:800;color:#1e1e24;line-height:1.15}
.big{position:absolute;left:0;top:420px;width:1080px;text-align:center;font-weight:800;font-size:130px;line-height:1.1;color:#fff;-webkit-text-stroke:20px #1e1e24;paint-order:stroke fill}
.big.sm{font-size:96px;top:880px}.y{color:#ffd23f}.y2{color:#ffd23f;font-size:150px;top:1040px}#r1{top:380px;font-size:120px}
.em{position:absolute;font-size:200px;line-height:1}.huge{font-size:280px;left:400px;top:480px}#hm{left:420px;top:880px;font-size:240px}
.awn{position:absolute;left:0;top:375px;width:1080px;height:140px;border-bottom:14px solid #1e1e24;border-radius:0 0 40px 40px}
.rank{position:absolute;left:0;top:545px;width:1080px;text-align:center;font-size:90px;font-weight:800;color:#fff;-webkit-text-stroke:16px #1e1e24;paint-order:stroke fill}
.rank.gold{color:#ffd23f;font-size:110px;top:530px}
.tray{position:absolute;left:0;top:670px;width:1080px;height:300px}.tray .em{top:20px;font-size:240px}
.tray:after{content:"";position:absolute;left:90px;top:310px;width:900px;height:36px;background:#8a5a2e;border:6px solid #1e1e24;border-radius:18px}
.nm{position:absolute;left:0;top:1030px;width:1080px;text-align:center;font-size:76px;font-weight:800;color:#fff;-webkit-text-stroke:16px #1e1e24;paint-order:stroke fill}
.pr{position:absolute;left:0;top:1135px;width:1080px;text-align:center;font-size:140px;font-weight:800;color:#ffd23f;-webkit-text-stroke:20px #1e1e24;paint-order:stroke fill}
.grid{position:absolute;left:0;top:560px;width:1080px;height:520px}.g8{font-size:190px}
.note{position:absolute;left:0;top:1320px;width:1080px;text-align:center;font-size:44px;color:#fff;-webkit-text-stroke:8px #1e1e24;paint-order:stroke fill}
#caps{position:absolute;left:0;top:1420px;width:1080px;height:400px;z-index:30}
.cap{position:absolute;left:40px;width:1000px;text-align:center;font-size:66px;font-weight:800;line-height:1.3;color:#fff;-webkit-text-stroke:14px #1e1e24;paint-order:stroke fill;opacity:0}.cap b{color:#ffd23f}
"""
html = ("<!doctype html><html lang=\"th\"><head><meta charset=\"UTF-8\"/><script src=\"https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js\"></script><style>"
        + CSS + "</style></head><body>\n"
        f'<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="{TOTAL}">\n'
        '<div id="hud"><span id="walL">เงินในบัญชี</span><div id="wal">฿8,500</div></div>\n'
        + "".join(scenes) + f'<div id="caps">{caps}</div>\n'
        f'<audio id="aVO" data-start="0" data-duration="{TOTAL}" data-track-index="2" src="audio_gm/vo.wav" data-volume="1"></audio>\n'
        f'<audio id="aSFX" data-start="0" data-duration="{TOTAL}" data-track-index="3" src="audio_gm/sfx.wav" data-volume="0.6"></audio>\n'
        f'<audio id="aMusic" data-start="0" data-duration="{TOTAL}" data-track-index="4" src="audio_gm/music.wav" data-volume="0.25"></audio>\n'
        '<script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});const W={v:8500};'
        'const wal=document.getElementById("wal"),walL=document.getElementById("walL");'
        'const setW=()=>{wal.textContent="฿"+Math.round(W.v).toLocaleString("en-US")};'
        # ช่วงฮุก = ยอดเงินในบัญชีนับลง, หลังฮุก = ป้ายงบมื้อละ ≤ ฿50 (เลื่อนกลับได้ เพราะ render seek ไปมา)
        f'const budget=()=>{{}};tl.eventCallback("onUpdate",()=>{{const b=tl.time()>={SC[1]};'
        'walL.textContent=b?"งบมื้อละ":"เงินในบัญชี";if(b){wal.textContent="ไม่เกิน ฿50";wal.style.color="#ffd23f";}});\n'
        + "\n".join(tl) + '\nwindow.__timelines["main"]=tl;</script></div></body></html>')
(V / "index.html").write_text(html, encoding="utf-8")
print("ok", TOTAL, SC)
