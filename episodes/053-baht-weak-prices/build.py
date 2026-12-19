"""สร้าง video/index.html ของตอน 053 (บาทอ่อนสุดในรอบ 20 เดือน ของจะแพงขึ้นไหม?) — สไตล์เดียวกับตอน 052
พื้นกรมท่า + แผนที่โลกจาง ๆ (ไทยอยู่กลาง) + การ์ดลอยตามคิวซับ + ซับขาว/เหลือง
ทุกอย่างคำนวณจากเวลา t ใน R(t) เพื่อให้ render.py จับเฟรมได้ตรงเป๊ะ
  python build.py   (ต้องมี video/timing.json จากสคริปต์พากย์ หรือ make_timing_estimate.py)"""
import json, re
from pathlib import Path
from lines import CAPS, SCENES

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing.json").read_text(encoding="utf-8"))
WORLD = (HERE.parent / "051-robot-takeover-whatif" / "video" / "world-line.txt").read_text()

CAPH = [[re.sub(r"\[(.+?)\]", r"<b>\1</b>", c) for c in line] for line in CAPS]
TAGS = ["วันนี้: <b>บาทอ่อนสุดรอบ 20 เดือน</b>", "ตัวเลขยิ่งสูง <b>= บาทยิ่งอ่อน</b>", "ทำไม<b>บาทอ่อน?</b>",
        "อะไรจะ<b>แพงขึ้นก่อน?</b>", "อีกด้านของ<b>เหรียญ</b>", "คนไทย<b>ต้องทำอะไร?</b>"]
DATA = {"timing": timing, "caps": CAPH, "tags": TAGS, "scenes": SCENES}

# ไอคอน SVG (viewBox 0 0 120 120)
ICON = {
    "pump": '<rect x="22" y="18" width="50" height="86" rx="8" fill="#12295A" stroke="#D9A53A" stroke-width="6"/><rect x="31" y="30" width="32" height="22" rx="4" fill="#050D1F" stroke="#D9A53A" stroke-width="4"/><rect x="14" y="102" width="66" height="10" rx="4" fill="#D9A53A"/><path d="M72 46 L88 46 L94 58 L94 88 Q94 96 101 96 Q108 96 108 88 L108 56" fill="none" stroke="#D9A53A" stroke-width="6" stroke-linecap="round"/>',
    "phone": '<rect x="34" y="10" width="52" height="100" rx="12" fill="#12295A" stroke="#D9A53A" stroke-width="6"/><rect x="42" y="24" width="36" height="66" rx="4" fill="#0E2350"/><circle cx="60" cy="100" r="4" fill="#D9A53A"/>',
    "box": '<path d="M60 14 L104 34 L104 86 L60 106 L16 86 L16 34 Z" fill="#12295A" stroke="#D9A53A" stroke-width="6" stroke-linejoin="round"/><path d="M16 34 L60 54 L104 34 M60 54 L60 106" fill="none" stroke="#D9A53A" stroke-width="5"/><path d="M38 24 L82 44" stroke="#FFD45A" stroke-width="6"/>',
    "plane": '<path d="M60 10 Q66 10 66 22 L66 48 L108 72 L108 82 L66 68 L66 92 L80 102 L80 110 L60 104 L40 110 L40 102 L54 92 L54 68 L12 82 L12 72 L54 48 L54 22 Q54 10 60 10 Z" fill="#12295A" stroke="#D9A53A" stroke-width="5" stroke-linejoin="round"/>',
    "chart": '<rect x="10" y="14" width="100" height="92" rx="10" fill="#12295A" stroke="#D9A53A" stroke-width="5"/><path d="M22 36 L46 52 L64 44 L96 86" fill="none" stroke="#FF7A5A" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M80 86 L97 88 L95 70" fill="none" stroke="#FF7A5A" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
    "suitcase": '<rect x="18" y="34" width="84" height="66" rx="10" fill="#12295A" stroke="#D9A53A" stroke-width="6"/><path d="M44 34 L44 20 L76 20 L76 34" fill="none" stroke="#D9A53A" stroke-width="6"/><line x1="18" y1="58" x2="102" y2="58" stroke="#D9A53A" stroke-width="4"/><text x="60" y="92" text-anchor="middle" font-family="K" font-weight="800" font-size="26" fill="#FFD45A">CN</text>',
    "gold": '<path d="M14 92 L30 60 L90 60 L106 92 Z" fill="#D9A53A" stroke="#050D1F" stroke-width="4" stroke-linejoin="round"/><path d="M34 60 L46 34 L74 34 L86 60 Z" fill="#FFD45A" stroke="#050D1F" stroke-width="4" stroke-linejoin="round"/>',
    "dollar": '<circle cx="60" cy="60" r="48" fill="#1E5C3E" stroke="#74C79A" stroke-width="6"/><text x="60" y="84" text-anchor="middle" font-family="K" font-weight="900" font-size="72" fill="#74C79A">$</text>',
    "factory": '<path d="M12 104 L12 54 L38 68 L38 54 L64 68 L64 54 L90 68 L90 22 L106 22 L106 104 Z" fill="#12295A" stroke="#74C79A" stroke-width="5" stroke-linejoin="round"/><rect x="24" y="80" width="14" height="14" fill="#74C79A"/><rect x="52" y="80" width="14" height="14" fill="#74C79A"/><rect x="80" y="80" width="14" height="14" fill="#74C79A"/>',
    "wallet": '<rect x="10" y="30" width="100" height="72" rx="12" fill="#12295A" stroke="#D9A53A" stroke-width="6"/><path d="M22 30 L80 12 L88 30" fill="none" stroke="#D9A53A" stroke-width="5"/><rect x="74" y="52" width="36" height="28" rx="6" fill="#D9A53A"/><circle cx="88" cy="66" r="5" fill="#050D1F"/>',
}


def icon(name, size):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 120 120">{ICON[name]}</svg>'


def arrow(up, col, size=64):
    d = "M32 54 L32 12 M12 30 L32 10 L52 30" if up else "M32 10 L32 52 M12 34 L32 54 L52 34"
    return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64"><path d="{d}" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'


REASONS = [("rs0", "chart", "ต่างชาติขายหุ้นไทย", "ราว $909 ล้าน ในไตรมาสนี้", False, "#FF7A5A"),
           ("rs1", "suitcase", "นักท่องเที่ยวจีนชะลอ", "เงินเข้าช่วงไฮซีซันน้อยลง", False, "#FF7A5A"),
           ("rs2", "gold", "ราคาทองคำร่วง", "ไทยเป็นศูนย์ค้าทองใหญ่", False, "#FF7A5A"),
           ("rs3", "dollar", "ดอลลาร์แข็ง", "ตลาดคาดดอกเบี้ยสหรัฐยังสูง", True, "#74C79A")]
reasons = ""
for k, (rid, ic, h, sub, up, col) in enumerate(REASONS):
    x, y = 60 + (k % 2) * 490, 330 + (k // 2) * 450
    reasons += (f'<div id="{rid}" class="card" style="left:{x}px;top:{y}px;width:470px;height:420px;text-align:center">'
                f'<div style="margin-top:26px">{icon(ic, 150)}</div>'
                f'<div class="abs" style="right:26px;top:26px">{arrow(up, col, 70)}</div>'
                f'<div style="font-weight:900;font-size:46px;color:#F2E6C9;line-height:1.15;margin-top:12px">{h}</div>'
                f'<div style="font-weight:600;font-size:30px;color:#A9B3C9;margin-top:10px">{sub}</div></div>')

ITEMS = [("it0", "pump", "น้ำมัน"), ("it1", "phone", "มือถือ"), ("it2", "box", "ของนำเข้า"), ("it3", "plane", "เที่ยวต่างประเทศ")]
items = ""
for k, (iid, ic, lab) in enumerate(ITEMS):
    x = 40 + k * 252
    items += (f'<div id="{iid}" class="card" style="left:{x}px;top:340px;width:236px;height:330px;text-align:center">'
              f'<div style="margin-top:30px">{icon(ic, 140)}</div>'
              f'<div class="abs" style="right:12px;top:12px">{arrow(True, "#FF7A5A", 54)}</div>'
              f'<div style="font-weight:800;font-size:{34 if len(lab) < 10 else 28}px;color:#F2E6C9;margin-top:14px">{lab}</div></div>')

HTML = r"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8">
<style>
@font-face{font-family:K;src:url(fonts/Kanit-SemiBold.ttf);font-weight:600}
@font-face{font-family:K;src:url(fonts/Kanit-Bold.ttf);font-weight:700}
@font-face{font-family:K;src:url(fonts/Kanit-ExtraBold.ttf);font-weight:800}
@font-face{font-family:K;src:url(fonts/Kanit-Black.ttf);font-weight:900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#050D1F;font-family:K,sans-serif;color:#F2E6C9}
#stage{position:absolute;inset:0;overflow:hidden;background:radial-gradient(ellipse at 50% 40%,#0E2350 0%,#0A1A3C 45%,#050D1F 100%)}
#map{position:absolute;left:0;top:0}
.abs{position:absolute}
#vign{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(5,13,31,0) 35%,rgba(5,13,31,.9) 100%)}
#head{position:absolute;left:60px;right:60px;top:110px}
#date{display:inline-block;font-weight:700;font-size:34px;color:#050D1F;background:#D9A53A;padding:4px 22px;border-radius:8px}
#chan{display:inline-block;font-weight:600;font-size:30px;color:#A9B3C9;margin-left:18px;vertical-align:middle}
#tag{margin-top:18px;font-weight:800;font-size:60px;line-height:1.15;color:#F2E6C9;text-shadow:0 4px 18px rgba(0,0,0,.7)}
#tag b{color:#FFD45A}
#cap{position:absolute;left:40px;right:40px;top:1330px;text-align:center;font-weight:900;font-size:92px;line-height:1.12;color:#fff;
 -webkit-text-stroke:16px #050D1F;paint-order:stroke fill;text-shadow:0 8px 24px rgba(0,0,0,.6)}
#cap b{color:#FFD45A;font-weight:900}
.card{position:absolute;background:rgba(10,26,60,.94);border:3px solid #D9A53A;border-radius:22px;box-shadow:0 0 50px rgba(217,165,58,.22),0 20px 60px rgba(0,0,0,.6)}
.chip{position:absolute;font-weight:700;font-size:34px;padding:8px 22px;border-radius:12px;white-space:nowrap}
.big{font-weight:900;line-height:1.05}
#est{position:absolute;right:20px;bottom:20px;font-weight:700;font-size:26px;color:#FF7A5A;background:rgba(5,13,31,.8);padding:4px 12px;border-radius:8px}
</style></head><body><div id="stage">
<svg id="map" width="1080" height="1920" viewBox="0 0 1080 1920"><g id="cam">
 <g id="grid" stroke="#1B3366" stroke-width="1" opacity=".5"></g>
 <path d="%%WORLD%%" id="world" fill="none" stroke="#D9A53A" stroke-opacity=".45" stroke-linejoin="round"/>
 <g id="pinT"><circle class="pr" r="40" fill="none" stroke="#FFD45A" stroke-width="5"/><circle r="12" fill="#FFD45A"/></g>
</g></svg>
<div id="vign"></div>
<div id="cards">
 <!-- ฉาก 1 -->
 <div id="cSal" class="card" style="left:120px;top:360px;width:840px;height:300px">
  <div class="abs" style="left:40px;top:40px">%%WALLET%%</div>
  <div class="abs" style="left:250px;top:46px;font-weight:700;font-size:40px;color:#A9B3C9">เงินเดือนเดือนนี้</div>
  <div class="abs big" style="left:250px;top:100px;font-size:96px;color:#F2E6C9">= เท่าเดิม</div></div>
 <div id="cBoard" class="card" style="left:90px;top:720px;width:900px;height:420px;border-color:#FF7A5A;text-align:center">
  <div style="font-weight:700;font-size:44px;color:#A9B3C9;margin-top:30px">1 ดอลลาร์ แลกได้</div>
  <div class="big" style="font-size:190px;color:#FFD45A"><span id="rateH">34.20</span> <span style="font-size:110px">บาท</span></div>
  <div style="display:inline-block;margin-top:6px;font-weight:900;font-size:46px;color:#050D1F;background:#FF7A5A;border-radius:12px;padding:2px 26px">บาทอ่อนสุดในรอบ 20 เดือน</div></div>
 <div id="cTagQ" class="abs" style="left:300px;top:640px;width:480px;height:600px">
  <svg width="480" height="600" viewBox="0 0 480 600"><g id="tagSwing">
   <line x1="240" y1="0" x2="240" y2="120" stroke="#D9A53A" stroke-width="6"/>
   <path d="M120 150 L240 110 L360 150 L360 560 L120 560 Z" fill="#FFD45A" stroke="#050D1F" stroke-width="8" stroke-linejoin="round"/>
   <circle cx="240" cy="160" r="18" fill="#050D1F"/>
   <text x="240" y="420" text-anchor="middle" font-family="K" font-weight="900" font-size="230" fill="#050D1F">?</text>
   <text x="240" y="520" text-anchor="middle" font-family="K" font-weight="900" font-size="60" fill="#050D1F">ราคา</text></g></svg></div>
 <!-- ฉาก 2 -->
 <div id="cRate" class="card" style="left:90px;top:330px;width:900px;height:560px">
  <div class="abs" style="left:44px;top:30px;font-weight:800;font-size:44px">ค่าเงินบาท <span style="color:#A9B3C9;font-size:32px;font-weight:600">(บาท ต่อ 1 ดอลลาร์ · ราคาปิด)</span></div>
  <div class="abs" style="left:60px;top:130px;width:330px;text-align:center">
   <div style="font-weight:700;font-size:36px;color:#A9B3C9">11 ธ.ค.</div>
   <div class="big" style="font-size:110px;color:#A9B3C9">33.91</div></div>
  <div class="abs" style="left:395px;top:190px">%%ARROWR%%</div>
  <div class="abs" style="left:510px;top:130px;width:360px;text-align:center">
   <div style="font-weight:800;font-size:36px;color:#FFD45A">18 ธ.ค.</div>
   <div id="rateN" class="big" style="font-size:130px;color:#FFD45A">34.20</div></div>
  <div id="rNote" class="abs" style="left:44px;top:360px;right:44px;font-weight:700;font-size:38px;color:#F2E6C9;text-align:center;border-top:2px solid #1B3366;padding-top:26px">
   ต้องใช้บาท<span style="color:#FF7A5A">มากขึ้น</span>แลก 1 ดอลลาร์ = บาท<span style="color:#FF7A5A">อ่อน</span></div>
  <div class="abs" style="right:26px;bottom:-50px;font-weight:600;font-size:26px;color:#A9B3C9">ที่มา: กรุงเทพธุรกิจ 18 ธ.ค. 69</div></div>
 <div id="cApr" class="chip" style="left:90px;top:940px;background:#FF7A5A;color:#050D1F">อ่อนสุดตั้งแต่ เม.ย. 2568</div>
 <div id="c7" class="card" style="left:90px;top:1020px;width:900px;height:220px;border-color:#FF7A5A">
  <div class="abs" style="left:44px;top:34px;font-weight:700;font-size:40px;color:#A9B3C9">ตั้งแต่ต้นปี 2569</div>
  <div class="abs big" style="left:44px;top:88px;font-size:96px;color:#FF7A5A">อ่อนลง &gt;7%</div>
  <div class="abs" style="right:30px;top:96px">%%ARROWD%%</div>
  <div class="abs" style="right:26px;bottom:-46px;font-weight:600;font-size:24px;color:#A9B3C9">ที่มา: Bloomberg ผ่าน The Edge Singapore</div></div>
 <div id="c4why" class="card" style="left:190px;top:520px;width:700px;height:420px;text-align:center">
  <div class="big" style="font-size:240px;color:#FFD45A;margin-top:20px">4</div>
  <div style="font-weight:900;font-size:70px;color:#F2E6C9">สาเหตุหลัก</div></div>
 <!-- ฉาก 3 -->
 %%REASONS%%
 <div id="cPay" class="card" style="left:90px;top:400px;width:900px;height:520px;text-align:center">
  <div style="font-weight:700;font-size:42px;color:#A9B3C9;margin-top:34px">ของที่ต้อง<span style="color:#74C79A">จ่ายเป็นดอลลาร์</span></div>
  <div style="margin-top:24px;display:flex;justify-content:center;align-items:center;gap:30px">%%DOLLAR%%
   <svg width="130" height="80" viewBox="0 0 130 80"><path d="M10 40 L110 40 M80 12 L114 40 L80 68" fill="none" stroke="#FFD45A" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>
   <div class="big" style="font-size:150px;color:#FF7A5A">฿฿฿</div></div>
  <div class="big" style="font-size:72px;color:#F2E6C9;margin-top:26px">ต้องใช้บาท<span style="color:#FF7A5A">มากขึ้น</span></div></div>
 <!-- ฉาก 4 -->
 %%ITEMS%%
 <div id="cCalc" class="card" style="left:90px;top:720px;width:900px;height:500px">
  <div class="abs" style="left:44px;top:30px;font-weight:800;font-size:44px">ของราคา <span style="color:#FFD45A">$1,000</span> คิดเป็นเงินบาท</div>
  <div class="abs" style="left:44px;top:120px;font-weight:700;font-size:40px;color:#A9B3C9">11 ธ.ค. (33.91)</div>
  <div class="abs big" style="right:44px;top:104px;font-size:72px;color:#A9B3C9">33,910 ฿</div>
  <div class="abs" style="left:44px;top:230px;font-weight:800;font-size:40px;color:#FFD45A">18 ธ.ค. (34.20)</div>
  <div class="abs big" style="right:44px;top:214px;font-size:72px;color:#FFD45A"><span id="calcN">34,200</span> ฿</div>
  <div id="calcD" class="abs big" style="left:44px;right:44px;top:330px;text-align:center;font-size:110px;color:#050D1F;background:#FF7A5A;border-radius:18px;padding:6px 0">+290 ฿</div>
  <div class="abs" style="right:26px;bottom:-46px;font-weight:600;font-size:24px;color:#A9B3C9">คำนวณจากค่าเงินบาท · ต้นทุนเพิ่ม ไม่ใช่ราคาขายปลีกที่ร้านประกาศ</div></div>
 <!-- ฉาก 5 -->
 <div id="cWin" class="card" style="left:90px;top:330px;width:900px;height:330px;border-color:#74C79A">
  <div class="abs" style="left:40px;top:50px">%%FACTORY%%</div>
  <div class="abs" style="left:250px;top:40px;font-weight:700;font-size:40px;color:#A9B3C9">ผู้ส่งออก · การท่องเที่ยว</div>
  <div class="abs big" style="left:250px;top:100px;font-size:80px;color:#74C79A">ได้บาทมากขึ้น</div>
  <div class="abs" style="left:250px;top:200px;font-weight:600;font-size:32px;color:#A9B3C9">ขายของ 1 ดอลลาร์ แลกกลับได้ 34.20 บาท</div></div>
 <div id="cInf" class="card" style="left:90px;top:700px;width:900px;height:540px">
  <div class="abs" style="left:44px;top:28px;font-weight:800;font-size:44px">เงินเฟ้อทั่วไปไทย <span style="color:#A9B3C9;font-size:30px;font-weight:600">(เทียบปีก่อน)</span></div>
  <svg class="abs" style="left:0;top:100px" width="900" height="400" viewBox="0 0 900 400">
   <line x1="80" y1="340" x2="820" y2="340" stroke="#A9B3C9" stroke-width="3"/>
   <rect id="ib0" x="180" width="220" fill="#8D9BBA"/><rect id="ib1" x="500" width="220" fill="#FFD45A"/>
   <text id="it0v" x="290" text-anchor="middle" font-family="K" font-weight="800" font-size="62" fill="#F2E6C9">3.90%</text>
   <text id="it1v" x="610" text-anchor="middle" font-family="K" font-weight="900" font-size="70" fill="#FFD45A">3.13%</text>
   <text x="290" y="388" text-anchor="middle" font-family="K" font-weight="700" font-size="38" fill="#A9B3C9">ต.ค. 69</text>
   <text x="610" y="388" text-anchor="middle" font-family="K" font-weight="800" font-size="38" fill="#FFD45A">พ.ย. 69</text></svg>
  <div id="infSlow" class="abs" style="right:40px;top:110px;font-weight:900;font-size:44px;color:#050D1F;background:#74C79A;border-radius:12px;padding:2px 20px">▼ ชะลอลง</div>
  <div class="abs" style="right:26px;bottom:-46px;font-weight:600;font-size:24px;color:#A9B3C9">ที่มา: สนค. กระทรวงพาณิชย์</div></div>
 <!-- ฉาก 6 -->
 <div id="cSq" class="abs" style="left:90px;top:330px;width:900px;height:430px">
  <div class="abs" style="left:330px;top:90px">%%WALLET2%%</div>
  <div class="abs" style="left:300px;top:340px;width:300px;text-align:center;font-weight:900;font-size:46px;color:#F2E6C9;-webkit-text-stroke:8px #050D1F;paint-order:stroke fill">ค่าครองชีพ</div>
  <div id="sqL" class="abs" style="left:0;top:120px;width:300px;text-align:center">
   <div style="font-weight:900;font-size:50px;color:#FF7A5A">บาทอ่อน</div>
   <svg width="300" height="90" viewBox="0 0 300 90"><path d="M20 45 L250 45 M210 12 L262 45 L210 78" fill="none" stroke="#FF7A5A" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
  <div id="sqR" class="abs" style="right:0;top:120px;width:300px;text-align:center">
   <div style="font-weight:900;font-size:50px;color:#F0B456">น้ำมันแพง</div>
   <svg width="300" height="90" viewBox="0 0 300 90"><path d="M280 45 L50 45 M90 12 L38 45 L90 78" fill="none" stroke="#F0B456" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
 <div id="cTip" class="card" style="left:90px;top:820px;width:900px;height:230px">
  <div class="abs" style="left:40px;top:44px">%%BOX%%</div>
  <div class="abs" style="left:230px;top:40px;font-weight:700;font-size:40px;color:#A9B3C9">ของชิ้นใหญ่ที่นำเข้า</div>
  <div class="abs big" style="left:230px;top:100px;font-size:76px;color:#F2E6C9">เทียบราคา<span style="color:#FFD45A">ก่อนซื้อ</span></div></div>
 <div id="cQ" class="card" style="left:70px;top:420px;width:940px;height:600px;border-width:5px;text-align:center">
  <div style="font-weight:800;font-size:52px;color:#A9B3C9;margin-top:56px">คุณรู้สึกว่า...</div>
  <div class="big" style="font-size:128px;color:#FFD45A;line-height:1.15;margin-top:10px">ของแพงขึ้น<br>หรือยัง?</div>
  <div style="font-weight:800;font-size:44px;color:#F2E6C9;margin-top:36px">บอกในคอมเมนต์ อะไรแพงขึ้นบ้าง</div></div>
</div>
<div id="head"><span id="date">18 ธ.ค. 2569</span><span id="chan">เล่าไม่รู้บ้าง...รู้บ้าง</span><div id="tag"></div></div>
<div id="cap"></div>
<div id="est">ภาพตัวอย่าง · เวลาซับประมาณการ ยังไม่มีเสียงพากย์</div>
<div id="flash" class="abs" style="inset:0;background:#FFF3D0;opacity:0"></div>
</div>
<script>
const D = %%DATA%%;
const L = D.timing.lines, TOTAL = D.timing.total, N = L.length;
if (!D.timing.estimated) document.getElementById("est").remove();
const SC = L.map((l, i) => i ? l.start - 0.2 : 0), SCE = SC.slice(1).concat([TOTAL]);
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const P = (t, a, d) => cl((t - a) / d);
const eo = x => 1 - Math.pow(1 - x, 3);
const eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const eb = x => { const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const mx = lon => (lon + 180) * 10, my = lat => (90 - lat) * 10;
const $ = id => document.getElementById(id);
const capAt = (i, k) => L[i].caps[Math.min(k, L[i].caps.length - 1)][0];
let g = "";
for (let lo = -180; lo <= 180; lo += 10) g += `<line x1="${mx(lo)}" y1="0" x2="${mx(lo)}" y2="1800"/>`;
for (let la = -80; la <= 80; la += 10) g += `<line x1="0" y1="${my(la)}" x2="3600" y2="${my(la)}"/>`;
$("grid").innerHTML = g;

function show(id, on, tr = "") { const e = $(id); e.style.opacity = on; e.style.transform = tr; e.style.display = on > .001 ? "" : "none"; }
function pop(t, a, b, dIn = .35, dOut = .3) { if (t < a || t > b + dOut) return 0; return Math.min(eo(P(t, a, dIn)), 1 - P(t, b, dOut)); }
const up = (t, a, px = 60) => `translateY(${(1 - eo(P(t, a, .4))) * px}px)`;
const sc = (t, a) => `scale(${.7 + .3 * eb(P(t, a, .4))})`;
const fmt = n => Math.round(n).toLocaleString("en-US");

function R(t) {
  let si = 0; while (si + 1 < N && t >= SC[si + 1]) si++;
  // กล้อง: ไทยอยู่กลาง ค่อย ๆ ซูมเข้าช้า ๆ ตลอดคลิป
  const k = 2.2 + 1.6 * (t / TOTAL), cx = 100.5, cy = 13.7, CY = 900;
  $("cam").setAttribute("transform", `translate(${540 - mx(cx) * k},${CY - my(cy) * k}) scale(${k})`);
  $("world").setAttribute("stroke-width", 2 / k); $("grid").setAttribute("stroke-width", 1 / k);
  const pT = $("pinT"); pT.setAttribute("transform", `translate(${mx(cx)},${my(cy)}) scale(${1 / k})`);
  pT.querySelector(".pr").setAttribute("r", 30 + 30 * ((t * 1.2) % 1)); pT.querySelector(".pr").style.opacity = 1 - ((t * 1.2) % 1);

  const tp = eo(P(t, SC[si] + .05, .4));
  $("tag").innerHTML = D.tags[si]; $("tag").style.opacity = tp; $("tag").style.transform = `translateX(${(1 - tp) * -60}px)`;

  let ci = -1, li = -1;
  for (let i = 0; i < N; i++) L[i].caps.forEach((c, j) => { if (t >= c[0] - .05 && t < c[1] + (j === L[i].caps.length - 1 ? .2 : 0)) { li = i; ci = j; } });
  const cap = $("cap");
  if (li >= 0) {
    const p = P(t, L[li].caps[ci][0] - .05, .18);
    cap.innerHTML = D.caps[li][ci]; cap.style.opacity = 1; cap.style.transform = `scale(${.86 + .14 * eb(p)})`;
    const len = cap.textContent.length; cap.style.fontSize = (len > 20 ? 76 : len > 16 ? 84 : 92) + "px";
  } else cap.style.opacity = 0;

  // ฉาก 1: เงินเดือนเท่าเดิม -> กระดาน 34.20 -> ป้ายราคา ?
  show("cSal", si === 0 ? pop(t, capAt(0, 0) + .05, capAt(0, 3) - .3) : 0, up(t, capAt(0, 0) + .05));
  show("cBoard", si === 0 ? pop(t, capAt(0, 1), capAt(0, 3) - .3) : 0, sc(t, capAt(0, 1)));
  $("rateH").textContent = (33.91 + 0.29 * eo(P(t, capAt(0, 1), 1.2))).toFixed(2);
  show("cTagQ", si === 0 ? eb(P(t, capAt(0, 3) - .1, .45)) * (1 - P(t, SCE[0] - .3, .3)) : 0);
  $("tagSwing").setAttribute("transform", `rotate(${8 * Math.sin(t * 3.2) * Math.exp(-(t - capAt(0, 3)) * .4)} 240 0)`);
  // ฉาก 2
  show("cRate", si === 1 ? pop(t, SC[1] + .25, SCE[1] - .3) : 0, up(t, SC[1] + .25));
  $("rateN").textContent = (33.91 + 0.29 * eo(P(t, capAt(1, 2) - .2, 1))).toFixed(2);
  $("rateN").style.opacity = P(t, capAt(1, 2) - .3, .2);
  $("rNote").style.opacity = P(t, capAt(1, 2) + .8, .4);
  show("cApr", si === 1 ? pop(t, capAt(1, 3), SCE[1] - .3) : 0, `translateX(${(1 - eo(P(t, capAt(1, 3), .4))) * -60}px)`);
  show("c7", si === 1 ? pop(t, capAt(1, 5) - .1, SCE[1] - .3) : 0, sc(t, capAt(1, 5) - .1));
  show("c4why", si === 2 ? pop(t, SC[2] + .2, capAt(2, 1) - .35) : 0, sc(t, SC[2] + .2));
  // ฉาก 3: เหตุผล 4 ข้อ
  [1, 2, 3, 4].forEach((c, j) => show("rs" + j, si === 2 ? pop(t, capAt(2, c) - .1, SCE[2] - .3) : 0, sc(t, capAt(2, c) - .1)));
  // ฉาก 4: ของที่แพงขึ้น + คำนวณ
  show("cPay", si === 3 ? pop(t, SC[3] + .2, capAt(3, 3) - .35) : 0, sc(t, SC[3] + .2));
  const itT = [capAt(3, 3), capAt(3, 3) + .35, capAt(3, 3) + .7, capAt(3, 4)];
  itT.forEach((a, j) => show("it" + j, si === 3 ? pop(t, a - .05, SCE[3] - .3) : 0, sc(t, a - .05)));
  show("cCalc", si === 3 ? pop(t, capAt(3, 5) - .1, SCE[3] - .3) : 0, up(t, capAt(3, 5) - .1));
  $("calcN").textContent = fmt(33910 + 290 * eo(P(t, capAt(3, 6) - .3, .9)));
  $("calcN").parentElement.style.opacity = P(t, capAt(3, 6) - .4, .2);
  show("calcD", si === 3 ? eb(P(t, capAt(3, 6) + .3, .35)) : 0, `scale(${.6 + .4 * eb(P(t, capAt(3, 6) + .3, .35))})`);
  // ฉาก 5
  show("cWin", si === 4 ? pop(t, SC[4] + .25, SCE[4] - .3) : 0, up(t, SC[4] + .25));
  show("cInf", si === 4 ? pop(t, capAt(4, 3) - .1, SCE[4] - .3) : 0, up(t, capAt(4, 3) - .1));
  const S = 64; // px ต่อ 1% (เริ่มจาก 0 ไม่บิดสเกล)
  const b0 = eo(P(t, capAt(4, 3) + .2, .6)), b1 = eo(P(t, capAt(4, 4) - .1, .6));
  $("ib0").setAttribute("y", 340 - 3.90 * S * b0); $("ib0").setAttribute("height", 3.90 * S * b0);
  $("ib1").setAttribute("y", 340 - 3.13 * S * b1); $("ib1").setAttribute("height", 3.13 * S * b1);
  $("it0v").setAttribute("y", 320 - 3.90 * S * b0); $("it0v").style.opacity = b0;
  $("it1v").setAttribute("y", 320 - 3.13 * S * b1); $("it1v").style.opacity = b1;
  show("infSlow", si === 4 ? eb(P(t, capAt(4, 5) - .05, .35)) : 0, `scale(${.6 + .4 * eb(P(t, capAt(4, 5) - .05, .35))}) rotate(-3deg)`);
  // ฉาก 6
  const sqA = si === 5 ? pop(t, SC[5] + .25, capAt(5, 6) - .3) : 0;
  show("cSq", sqA);
  const squeeze = eo(P(t, capAt(5, 3) - .1, .5)), wob = squeeze * 6 * Math.sin(t * 20) * Math.exp(-(t - capAt(5, 3)) * 1.5);
  $("sqL").style.transform = `translateX(${squeeze * 40 + wob}px)`; $("sqR").style.transform = `translateX(${-squeeze * 40 - wob}px)`;
  $("sqL").style.opacity = P(t, capAt(5, 1) + .1, .3); $("sqR").style.opacity = P(t, capAt(5, 1) + .7, .3);
  show("cTip", si === 5 ? pop(t, capAt(5, 4) - .1, capAt(5, 6) - .3) : 0, `translateX(${(1 - eo(P(t, capAt(5, 4) - .1, .4))) * 80}px)`);
  show("cQ", si === 5 ? eb(P(t, capAt(5, 6) - .1, .45)) : 0, sc(t, capAt(5, 6) - .1));

  let fo = 0; [capAt(0, 2), capAt(3, 6) + .3].forEach(x => { const q = P(t, x, .25); if (q > 0 && q < 1) fo = Math.max(fo, .3 * (1 - q)); });
  $("flash").style.opacity = fo;
}
window.R = R; window.TOTAL = TOTAL;
window.EVENTS = {
  whoosh: [0.15, ...SC.slice(1)],
  pop: [SC[2] + .2, SC[3] + .2, capAt(0, 0) + .05, capAt(0, 3) - .1, capAt(1, 3), capAt(2, 1) - .1, capAt(2, 2) - .1, capAt(2, 3) - .1, capAt(2, 4) - .1,
        capAt(3, 3), capAt(3, 3) + .35, capAt(3, 3) + .7, capAt(3, 4), capAt(4, 1) - .1, capAt(5, 4) - .1, capAt(5, 6) - .1],
  boom: [capAt(0, 2)], stamp: [capAt(1, 5) - .1, capAt(3, 6) + .3, capAt(5, 3) - .1], ding: [capAt(4, 5) - .05], rise: [capAt(1, 2) - .2]
};
document.fonts.ready.then(() => { R(0); window.READY = true; });
</script></body></html>"""

ARR = '<svg width="110" height="80" viewBox="0 0 110 80"><path d="M10 40 L90 40 M62 12 L94 40 L62 68" fill="none" stroke="#FFD45A" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>'
rep = {"%%WORLD%%": WORLD, "%%DATA%%": json.dumps(DATA, ensure_ascii=False), "%%REASONS%%": reasons, "%%ITEMS%%": items,
       "%%WALLET%%": icon("wallet", 180), "%%WALLET2%%": icon("wallet", 240), "%%FACTORY%%": icon("factory", 180), "%%BOX%%": icon("box", 150),
       "%%ARROWR%%": ARR, "%%DOLLAR%%": icon("dollar", 170), "%%ARROWD%%": arrow(False, "#FF7A5A", 110)}
out = HTML
for a, b in rep.items():
    out = out.replace(a, b)
(V / "index.html").write_text(out, encoding="utf-8")
print("เขียน", V / "index.html", "ยาว", timing["total"], "วินาที", "(เวลาซับประมาณการ)" if timing.get("estimated") else "")
