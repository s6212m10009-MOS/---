"""สร้าง video/index.html ของตอน 052 (เรือน้ำมัน 4 ลำไฟลุกกลางฮอร์มุซ) — แผนที่โลกสีกรมท่า-ทอง + ซับขาว/เหลือง + การ์ดลอย
ทุกอย่างคำนวณจากเวลา t ในฟังก์ชัน R(t) (ไม่มีแอนิเมชันอิสระ) เพื่อให้ render.py จับเฟรมทีละเฟรมได้ตรงเป๊ะ
  python build.py   (ต้องมี video/timing.json จาก make_voice_eleven.py)"""
import json, re
from pathlib import Path
from lines import CAPS, SCENES

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing.json").read_text(encoding="utf-8"))
WORLD = (HERE.parent / "051-robot-takeover-whatif" / "video" / "world-line.txt").read_text()


def cap_html(c):
    return re.sub(r"\[(.+?)\]", r'<b>\1</b>', c)


CAPH = [[cap_html(c) for c in line] for line in CAPS]
TAGS = ["ประเด็นวันนี้: <b>ไฟลุกกลางฮอร์มุซ</b>", "อิหร่านอ้าง: <b>เกิดอะไรขึ้น?</b>", "คำอ้าง <b>ยังไม่ได้รับการยืนยัน</b>",
        "ตลาดน้ำมัน <b>ตอบสนองทันที</b>", "มองภาพใหญ่ <b>ก่อนตกใจ</b>", "คนไทย <b>ต้องทำอะไร?</b>"]

DATA = {"timing": timing, "caps": CAPH, "tags": TAGS, "scenes": SCENES}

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
#vign{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(5,13,31,0) 40%,rgba(5,13,31,.85) 100%);pointer-events:none}
#head{position:absolute;left:60px;right:60px;top:110px}
#date{display:inline-block;font-weight:700;font-size:34px;color:#050D1F;background:#D9A53A;padding:4px 22px;border-radius:8px;letter-spacing:.5px}
#chan{display:inline-block;font-weight:600;font-size:30px;color:#A9B3C9;margin-left:18px;vertical-align:middle}
#tag{margin-top:18px;font-weight:800;font-size:62px;line-height:1.15;color:#F2E6C9;text-shadow:0 4px 18px rgba(0,0,0,.7)}
#tag b{color:#FFD45A}
#cap{position:absolute;left:40px;right:40px;top:1330px;text-align:center;font-weight:900;font-size:92px;line-height:1.12;color:#fff;
 -webkit-text-stroke:16px #050D1F;paint-order:stroke fill;text-shadow:0 8px 24px rgba(0,0,0,.6)}
#cap b{color:#FFD45A;font-weight:900}
.card{position:absolute;background:rgba(10,26,60,.92);border:3px solid #D9A53A;border-radius:22px;box-shadow:0 0 50px rgba(217,165,58,.25),0 20px 60px rgba(0,0,0,.6)}
.lbl{position:absolute;font-weight:800;white-space:nowrap;-webkit-text-stroke:9px #050D1F;paint-order:stroke fill}
.chip{position:absolute;font-weight:700;font-size:34px;padding:8px 22px;border-radius:12px;white-space:nowrap}
</style></head><body><div id="stage">
<svg id="map" width="1080" height="1920" viewBox="0 0 1080 1920">
 <defs>
  <radialGradient id="glow"><stop offset="0" stop-color="#FFD45A" stop-opacity=".9"/><stop offset="1" stop-color="#FFD45A" stop-opacity="0"/></radialGradient>
  <radialGradient id="fireg"><stop offset="0" stop-color="#FFF3B0"/><stop offset=".45" stop-color="#FF9A2E"/><stop offset="1" stop-color="#E0401A" stop-opacity="0"/></radialGradient>
  <g id="tanker"><path d="M-60 0 L60 0 L48 18 L-52 18 Z" fill="#C9CED8" stroke="#050D1F" stroke-width="3"/>
   <rect x="-58" y="-6" width="116" height="7" fill="#7D8597"/><rect x="34" y="-26" width="20" height="21" fill="#E8ECF2" stroke="#050D1F" stroke-width="3"/>
   <rect x="-40" y="-11" width="64" height="6" rx="3" fill="#9AA2B2"/></g>
 </defs>
 <g id="cam">
  <rect x="0" y="0" width="3600" height="1800" fill="none"/>
  <g id="grid" stroke="#1B3366" stroke-width="1" opacity=".55"></g>
  <g id="detail" fill="#1B3878" stroke="#D9A53A" stroke-linejoin="round"></g>
  <path id="world" d="%%WORLD%%" fill="none" stroke="#D9A53A" stroke-opacity=".75" stroke-linejoin="round"/>
  <path id="route" fill="none" stroke="#FFD45A" stroke-dasharray="8 8" stroke-linecap="round"/>
  <path id="block" fill="none" stroke="#FF5A3C" stroke-linecap="round"/>
  <g id="flows"></g>
  <g id="pins"></g>
  <g id="ships"></g>
 </g>
</svg>
<div id="vign"></div>
<div id="labels"></div>
<div id="cards"></div>
<div id="head"><span id="date">16 ธ.ค. 2569</span><span id="chan">เล่าไม่รู้บ้าง...รู้บ้าง</span><div id="tag"></div></div>
<div id="cap"></div>
<div id="flash" class="abs" style="inset:0;background:#FFF3D0;opacity:0"></div>
</div>
<script>
const D = %%DATA%%;
const L = D.timing.lines, TOTAL = D.timing.total, N = L.length;
const SC = L.map((l, i) => i ? l.start - 0.2 : 0), SCE = SC.slice(1).concat([TOTAL]);
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const P = (t, a, d) => cl((t - a) / d);
const eo = x => 1 - Math.pow(1 - x, 3);
const eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const eb = x => { const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const mx = lon => (lon + 180) * 10, my = lat => (90 - lat) * 10;
const $ = id => document.getElementById(id);
const ns = "http://www.w3.org/2000/svg";
const capAt = (i, k) => L[i].caps[k][0];

// ----- ชายฝั่งละเอียดบริเวณฮอร์มุซ (วาดมือแบบประมาณ ใช้ตอนซูมใกล้ แผนที่โลกหยาบเกินไป)
const IRAN = [[44,31],[48.5,30.0],[50.0,29.8],[50.8,28.8],[51.5,27.9],[52.6,27.4],[53.5,26.85],[54.3,26.68],[54.88,26.56],[55.3,26.75],[55.65,26.98],[56.0,27.08],[56.28,27.18],[56.6,27.14],[56.95,27.08],[57.08,26.6],[57.2,26.2],[57.35,25.9],[57.77,25.64],[58.3,25.58],[59.2,25.4],[60.5,25.3],[61.6,25.15],[64,25.3],[66.5,25.4],[70,24],[70,40],[44,40]];
const ARAB = [[44,29],[47.8,29.3],[48.5,28.2],[49.6,27.0],[50.3,25.8],[50.8,24.8],[51.5,24.2],[52.6,24.2],[53.6,24.1],[54.4,24.45],[54.9,24.98],[55.3,25.27],[55.55,25.55],[55.95,25.79],[56.08,26.05],[56.17,26.22],[56.27,26.32],[56.37,26.38],[56.46,26.25],[56.42,26.05],[56.35,25.85],[56.27,25.62],[56.36,25.12],[56.4,24.8],[56.75,24.35],[57.5,23.85],[58.6,23.6],[59.4,22.8],[59.8,22.4],[58.5,20.5],[57.8,19],[55,17],[52,16],[44,12.5],[44,10]];
const QESHM = [[55.28,26.55],[55.7,26.68],[56.05,26.8],[56.27,26.96],[56.15,27.0],[55.8,26.93],[55.4,26.72]];
const poly = pts => "M" + pts.map(p => `${mx(p[0]).toFixed(2)} ${my(p[1]).toFixed(2)}`).join("L") + "Z";
$("detail").innerHTML = [IRAN, ARAB, QESHM].map(q => `<path d="${poly(q)}"/>`).join("");

// ----- กริดละติจูด/ลองจิจูด
let g = "";
for (let lo = -180; lo <= 180; lo += 10) g += `<line x1="${mx(lo)}" y1="0" x2="${mx(lo)}" y2="1800"/>`;
for (let la = -80; la <= 80; la += 10) g += `<line x1="0" y1="${my(la)}" x2="3600" y2="${my(la)}"/>`;
$("grid").innerHTML = g;

// ----- กล้อง [lon, lat, zoom] ต่อฉาก (จุดนี้อยู่ที่ x=540, y=CY)
const HZ = [56.5, 26.62];
const HK = [56.42, 26.35, 34]; // จุดจบของการซูมในฮุก
const CAM = [[60, 22, 0.55], [56.4, 26.3, 34], [56.42, 26.45, 26], [56.42, 26.3, 14], [56.8, 30.6, 5.2], [80, 20, 1.9]];
const CY = 820;
function camAt(t) {
  let i = 0; while (i + 1 < N && t >= SC[i + 1]) i++;
  if (i === 0) { // ฮุก: โลกทั้งใบ -> ฮอร์มุซ
    const p = eio(P(t, 0.15, 2.3));
    const a = CAM[0], b = HK;
    return [a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p, Math.exp(Math.log(a[2]) + (Math.log(b[2]) - Math.log(a[2])) * p)];
  }
  const prev = i === 1 ? HK : CAM[i - 1], cur = CAM[i];
  const p = eio(P(t, SC[i], i === 5 ? 1.8 : 1.1));
  return [prev[0] + (cur[0] - prev[0]) * p, prev[1] + (cur[1] - prev[1]) * p, Math.exp(Math.log(prev[2]) + (Math.log(cur[2]) - Math.log(prev[2])) * p)];
}

// ----- เรือ 4 ลำ: ตะวันออก 2 ลำ (ถ่ายน้ำมันลำต่อลำ) ตะวันตก 2 ลำ (ทุ่นระเบิด) — ตำแหน่งเป็นภาพประกอบ ไม่ใช่พิกัดจริง
const SHIPS = [[56.76, 26.08, "e"], [56.76, 25.94, "e"], [55.72, 26.22, "w"], [56.0, 26.5, "w"]];
let sh = "";
SHIPS.forEach((s, k) => {
  sh += `<g id="s${k}"><g class="sb"><circle class="gl" r="70" fill="url(#glow)" opacity="0"/><use href="#tanker"/>` +
    `<g class="fire" opacity="0"><ellipse class="f1" cx="-10" cy="-18" rx="34" ry="44" fill="url(#fireg)"/><ellipse class="f2" cx="18" cy="-30" rx="22" ry="34" fill="url(#fireg)"/>` +
    `<circle class="sm" cx="0" cy="-80" r="26" fill="#3B4255" opacity=".55"/></g>` +
    `<g class="burst" opacity="0">${Array.from({length: 10}, (_, j) => { const a = j * Math.PI / 5; return `<line x1="${Math.cos(a) * 30}" y1="${Math.sin(a) * 30}" x2="${Math.cos(a) * 95}" y2="${Math.sin(a) * 95}" stroke="#FFD45A" stroke-width="8" stroke-linecap="round"/>`; }).join("")}</g>` +
    (s[2] === "w" ? `<g class="mine" opacity="0" transform="translate(-85,24)"><circle r="16" fill="#2A2F3A" stroke="#FF5A3C" stroke-width="4"/>${[0,1,2,3,4,5].map(j => { const a = j * Math.PI / 3; return `<line x1="${Math.cos(a)*16}" y1="${Math.sin(a)*16}" x2="${Math.cos(a)*25}" y2="${Math.sin(a)*25}" stroke="#FF5A3C" stroke-width="5"/>`; }).join("")}</g>` : "") +
    `</g></g>`;
});
$("ships").innerHTML = sh;

// ----- หมุด
$("pins").innerHTML = `<g id="pinH"><circle class="pr" r="40" fill="none" stroke="#FFD45A" stroke-width="5"/><circle r="12" fill="#FFD45A"/></g>` +
  `<g id="pinT"><circle class="pr" r="40" fill="none" stroke="#FFD45A" stroke-width="5"/><circle r="12" fill="#FFD45A"/></g>`;

// ----- เส้นทางน้ำมัน อ่าวเปอร์เซีย -> ฮอร์มุซ -> ทะเลอาหรับ (ฉาก 5) และ ฮอร์มุซ -> ไทย (ฉาก 6)
const FLOW = [[50.2, 28.6], [52.5, 27.0], [54.8, 26.3], [56.0, 26.45], [56.6, 26.4], [57.4, 25.4], [59.5, 23.8], [62.5, 22.5]];
const ROUTE = [[56.6, 26.3], [58.5, 24.3], [65, 19], [75, 9], [80.5, 5.5], [88, 5.5], [95.5, 6.2], [98.5, 7.8], [100.5, 13.4]];
const toPath = pts => "M" + pts.map(p => `${mx(p[0]).toFixed(1)} ${my(p[1]).toFixed(1)}`).join("L");
$("route").setAttribute("d", toPath(ROUTE));
const RLEN = $("route").getTotalLength();
const fp = document.createElementNS(ns, "path"); fp.setAttribute("d", toPath(FLOW));
const FLEN = fp.getTotalLength();
let fl = ""; for (let k = 0; k < 14; k++) fl += `<circle class="fd" r="6" fill="#FFD45A"/>`;
$("flows").innerHTML = fl;
$("block").setAttribute("d", toPath([[56.05, 27.05], [56.45, 26.1]]));

// ----- การ์ด (HTML)
$("cards").innerHTML = `
<div id="cPump" class="card" style="left:640px;top:880px;width:360px;height:330px">
 <svg width="360" height="330" viewBox="0 0 360 330"><g transform="translate(70,40)">
  <rect x="0" y="20" width="120" height="200" rx="14" fill="#12295A" stroke="#D9A53A" stroke-width="6"/>
  <rect x="18" y="42" width="84" height="56" rx="6" fill="#050D1F" stroke="#D9A53A" stroke-width="4"/>
  <rect x="-12" y="220" width="144" height="20" rx="6" fill="#D9A53A"/>
  <path d="M120 80 L150 80 L160 100 L160 180 Q160 196 172 196 Q184 196 184 180 L184 110" fill="none" stroke="#D9A53A" stroke-width="8" stroke-linecap="round"/>
  <text x="60" y="84" text-anchor="middle" font-family="K" font-weight="800" font-size="40" fill="#FFD45A">ไทย</text></g>
  <text id="pumpQ" x="290" y="120" text-anchor="middle" font-family="K" font-weight="900" font-size="120" fill="#FFD45A" stroke="#050D1F" stroke-width="10" paint-order="stroke">?</text>
 </svg></div>
<div id="cIRGC" class="chip" style="left:60px;top:315px;background:#F0B456;color:#050D1F">ที่มา: แถลงการณ์ IRGC · 16 ธ.ค.</div>
<div id="cPhase" class="card" style="left:90px;top:470px;width:900px;height:170px;border-color:#FF5A3C;text-align:center">
 <div style="font-weight:700;font-size:36px;color:#A9B3C9;margin-top:16px">อิหร่านประกาศ</div>
 <div style="font-weight:900;font-size:60px;color:#FFD45A;line-height:1.1">การจัดการช่องแคบ "ระยะใหม่"</div></div>
<div id="cStamp" class="abs" style="left:140px;top:720px;width:800px;text-align:center;border:10px solid #F0B456;border-radius:26px;padding:10px 0 18px;background:rgba(5,13,31,.88)">
 <div style="font-weight:900;font-size:104px;color:#F0B456;line-height:1.1">ยังยืนยันไม่ได้</div>
 <div style="font-weight:700;font-size:36px;color:#F2E6C9">รอยเตอร์ส: ตรวจสอบอิสระไม่ได้ในทันที</div></div>
<div id="cBrent" class="card" style="left:90px;top:400px;width:900px;height:820px">
 <div style="position:absolute;left:44px;top:28px;font-weight:800;font-size:46px">น้ำมันดิบเบรนท์ <span style="color:#A9B3C9;font-size:34px;font-weight:600">(ดอลลาร์/บาร์เรล · ราคาปิด)</span></div>
 <svg class="abs" style="left:0;top:110px" width="900" height="600" viewBox="0 0 900 600">
  <line x1="60" y1="540" x2="840" y2="540" stroke="#A9B3C9" stroke-width="3"/>
  <rect id="bar0" x="150" width="220" fill="#8D9BBA"/>
  <rect id="bar1" x="530" width="220" fill="#FFD45A"/>
  <text x="260" y="585" text-anchor="middle" font-family="K" font-weight="700" font-size="38" fill="#A9B3C9">15 ธ.ค.</text>
  <text x="640" y="585" text-anchor="middle" font-family="K" font-weight="800" font-size="38" fill="#FFD45A">16 ธ.ค.</text>
  <text id="v0" x="260" text-anchor="middle" font-family="K" font-weight="800" font-size="60" fill="#F2E6C9">$83.17</text>
  <text id="v1" x="640" text-anchor="middle" font-family="K" font-weight="900" font-size="72" fill="#FFD45A">$86.18</text>
 </svg>
 <div id="bPct" class="abs" style="right:40px;top:104px;font-weight:900;font-size:84px;color:#050D1F;background:#FFD45A;border-radius:16px;padding:0 24px">+3.6%</div>
 <div id="b6w" class="abs" style="left:44px;top:730px;font-weight:800;font-size:42px;color:#FFD45A">▲ วันเดียว แรงสุดในรอบ 6 สัปดาห์</div>
 <div class="abs" style="right:30px;bottom:-56px;font-weight:600;font-size:26px;color:#A9B3C9">ที่มา: รอยเตอร์ส · ไม่ใช่สเกลเต็ม</div></div>
<div id="cDrop" class="card" style="left:90px;top:400px;width:900px;height:400px">
 <div style="position:absolute;left:44px;top:24px;font-weight:800;font-size:42px">เบรนท์ ตั้งแต่ปลาย ต.ค. <span style="color:#A9B3C9;font-size:28px;font-weight:600">(ภาพประกอบแนวโน้ม)</span></div>
 <svg class="abs" style="left:0;top:90px" width="900" height="300" viewBox="0 0 900 300">
  <path id="dropLine" d="M60 40 C200 60 260 120 360 150 S560 240 700 250 L760 222" fill="none" stroke="#FFD45A" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="60" y="290" font-family="K" font-weight="700" font-size="32" fill="#A9B3C9">ปลาย ต.ค.</text>
  <text x="840" y="290" text-anchor="end" font-family="K" font-weight="700" font-size="32" fill="#A9B3C9">16 ธ.ค.</text>
 </svg>
 <div id="dPct" class="abs" style="left:420px;top:110px;font-weight:900;font-size:96px;color:#FF7A5A;-webkit-text-stroke:10px #0A1A3C;paint-order:stroke fill">-20%+</div></div>
<div id="cFlow" class="chip" style="left:60px;top:1190px;background:#74C79A;color:#050D1F">น้ำมันจากอ่าวเปอร์เซีย ไหลใกล้ระดับก่อนสงคราม</div>
<div id="cDiesel" class="card" style="left:190px;top:420px;width:700px;height:380px;border-color:#74C79A;text-align:center">
 <div style="font-weight:700;font-size:40px;color:#A9B3C9;margin-top:26px">ดีเซลหน้าปั๊มไทย วันนี้</div>
 <div style="font-weight:900;font-size:150px;color:#74C79A;line-height:1.05">= ทรงตัว</div>
 <div style="font-weight:600;font-size:30px;color:#A9B3C9">ข้อมูลประกาศผู้ค้าน้ำมัน 16 ธ.ค. 69</div></div>
<div id="cRise" class="card" style="left:90px;top:420px;width:900px;height:300px;border-color:#F0B456">
 <svg class="abs" style="left:40px;top:40px" width="220" height="220" viewBox="0 0 220 220">
  <path d="M110 200 L110 40 M50 100 L110 30 L170 100" fill="none" stroke="#F0B456" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="26 18"/></svg>
 <div class="abs" style="left:280px;top:50px;font-weight:700;font-size:40px;color:#A9B3C9">ถ้าราคาโลกยืนสูงหลายวัน</div>
 <div class="abs" style="left:280px;top:110px;font-weight:900;font-size:84px;color:#F0B456;line-height:1.1">หน้าปั๊มอาจขยับ</div></div>
<div id="cTip" class="card" style="left:90px;top:760px;width:900px;height:210px">
 <svg class="abs" style="left:40px;top:30px" width="150" height="150" viewBox="0 0 150 150">
  <rect x="10" y="22" width="130" height="118" rx="14" fill="#12295A" stroke="#D9A53A" stroke-width="7"/><rect x="10" y="22" width="130" height="34" rx="10" fill="#D9A53A"/>
  <text x="75" y="120" text-anchor="middle" font-family="K" font-weight="900" font-size="60" fill="#FFD45A">1</text>
  <line x1="42" y1="8" x2="42" y2="34" stroke="#F2E6C9" stroke-width="8" stroke-linecap="round"/><line x1="108" y1="8" x2="108" y2="34" stroke="#F2E6C9" stroke-width="8" stroke-linecap="round"/></svg>
 <div class="abs" style="left:220px;top:36px;font-weight:700;font-size:38px;color:#A9B3C9">เดินทางช่วงปีใหม่?</div>
 <div class="abs" style="left:220px;top:88px;font-weight:900;font-size:62px;color:#F2E6C9">เช็กประกาศราคา<span style="color:#FFD45A">ก่อนเติม</span></div></div>
<div id="cQ" class="card" style="left:70px;top:430px;width:940px;height:560px;border-width:5px;text-align:center">
 <div style="font-weight:800;font-size:52px;color:#A9B3C9;margin-top:50px">คุณคิดว่า...</div>
 <div style="font-weight:900;font-size:120px;color:#FFD45A;line-height:1.15">ฮอร์มุซ<br>จะปิดอีกรอบไหม?</div>
 <div style="font-weight:800;font-size:44px;color:#F2E6C9;margin-top:26px">ปิด / ไม่ปิด · พิมพ์บอกในคอมเมนต์</div></div>`;

// ----- ป้ายบนแผนที่ (HTML วางตามพิกัดจอ)
$("labels").innerHTML = `<div id="lH" class="lbl" style="font-size:46px;color:#FFD45A">ช่องแคบฮอร์มุซ</div>
<div id="l4" class="lbl" style="font-size:150px;color:#FFD45A;font-weight:900">4 ลำ</div>
<div id="lE" class="lbl" style="font-size:40px;color:#F2E6C9">ตะวันออก: ระเบิด<br><span style="color:#FFD45A">ขณะถ่ายน้ำมันลำต่อลำ</span></div>
<div id="lW" class="lbl" style="font-size:40px;color:#F2E6C9">ตะวันตก:<br><span style="color:#FF7A5A">ชนทุ่นระเบิด</span></div>
<div id="lIran" class="lbl" style="font-size:44px;color:#A9B3C9">อิหร่าน</div>
<div id="lOman" class="lbl" style="font-size:34px;color:#A9B3C9;text-align:center;line-height:1.05">โอมาน<br><span style="font-size:26px">(มูซันดัม)</span></div>
<div id="lUAE" class="lbl" style="font-size:36px;color:#A9B3C9">ยูเออี</div>
<div id="lTH" class="lbl" style="font-size:50px;color:#FFD45A">ไทย</div>
<div id="lIll" class="lbl" style="font-size:26px;color:#A9B3C9;-webkit-text-stroke:6px #050D1F">*ตำแหน่งเรือเป็นภาพประกอบ</div>`;

function show(id, on, extra = "") { const e = $(id); e.style.opacity = on; e.style.transform = extra; e.style.display = on > 0.001 ? "" : "none"; }
function pop(t, a, b, dIn = .35, dOut = .3) { // ค่า [0..1] เข้า-ออก
  if (t < a || t > b + dOut) return 0;
  return Math.min(eo(P(t, a, dIn)), 1 - P(t, b, dOut));
}
const scr = (lon, lat, c) => [540 + (mx(lon) - mx(c[0])) * c[2], CY + (my(lat) - my(c[1])) * c[2]];
function place(id, lon, lat, c, dx, dy, op, sc = 1) {
  const [x, y] = scr(lon, lat, c); const e = $(id);
  e.style.left = (x + dx) + "px"; e.style.top = (y + dy) + "px"; e.style.opacity = op; e.style.display = op > .001 ? "" : "none";
  e.style.transform = `translate(-50%,-50%) scale(${sc})`;
}

function R(t) {
  let si = 0; while (si + 1 < N && t >= SC[si + 1]) si++;
  const c = camAt(t), k = c[2];
  $("cam").setAttribute("transform", `translate(${540 - mx(c[0]) * k},${CY - my(c[1]) * k}) scale(${k})`);
  $("world").setAttribute("stroke-width", 2.2 / k);
  const dt = cl((k - 15) / 9); $("detail").style.opacity = dt; $("detail").setAttribute("stroke-width", 3 / k);
  $("world").style.opacity = 1 - dt;
  $("grid").setAttribute("stroke-width", 1 / k);

  // หัวเรื่อง
  const tp = eo(P(t, SC[si] + .05, .4));
  $("tag").innerHTML = D.tags[si];
  $("tag").style.opacity = tp; $("tag").style.transform = `translateX(${(1 - tp) * -60}px)`;

  // ซับ
  let ci = -1, li = -1;
  for (let i = 0; i < N; i++) L[i].caps.forEach((cc, j) => { if (t >= cc[0] - .05 && t < cc[1] + (j === L[i].caps.length - 1 ? .2 : 0)) { li = i; ci = j; } });
  const cap = $("cap");
  if (li >= 0) {
    const a = L[li].caps[ci][0], p = P(t, a - .05, .18);
    cap.innerHTML = D.caps[li][ci]; cap.style.opacity = 1;
    const len = cap.textContent.length; cap.style.fontSize = (len > 20 ? 76 : len > 16 ? 84 : 92) + "px"; cap.style.transform = `scale(${.86 + .14 * eb(p)})`;
  } else cap.style.opacity = 0;

  // หมุดฮอร์มุซ
  const pinOn = si === 0 ? eo(P(t, .9, .4)) * (1 - P(t, capAt(0, 1) - .2, .3)) : si === 4 ? eo(P(t, SC[4] + .5, .4)) : si === 5 ? 1 - P(t, SC[5] + 1.2, .5) : 0;
  const ph = $("pinH"); ph.setAttribute("transform", `translate(${mx(HZ[0])},${my(HZ[1]) - 0}) scale(${1 / k})`);
  ph.style.opacity = pinOn;
  ph.querySelector(".pr").setAttribute("r", 30 + 30 * ((t * 1.2) % 1)); ph.querySelector(".pr").style.opacity = 1 - ((t * 1.2) % 1);
  place("lH", HZ[0], HZ[1], c, 0, si === 0 ? -95 : -70, si === 0 ? eo(P(t, 1.0, .4)) * (1 - P(t, capAt(0, 1) - .2, .3)) : (si === 4 ? pop(t, SC[4] + .6, capAt(4, 5) - .35) : 0));

  // ป้ายประเทศ
  const geo = si >= 1 && si <= 4 ? Math.min(eo(P(t, SC[1] + .6, .5)), 1 - P(t, SCE[4] - .4, .4)) : 0;
  const gL = si === 0 ? eo(P(t, 2.0, .5)) : geo * (si >= 3 ? 0 : 1);
  place("lIran", 56.55, 27.45, c, 0, 0, gL);
  place("lOman", 56.27, 25.98, c, 0, 0, gL, .9);
  place("lUAE", 55.55, 25.25, c, 0, 0, gL);
  const ill = (si === 0 ? eo(P(t, capAt(0, 4), .4)) : 1) * (si <= 2 ? 1 : 0) * (si === 2 ? 1 - P(t, capAt(2, 3), .3) : 1);
  $("lIll").style.left = "540px"; $("lIll").style.top = "1250px"; $("lIll").style.transform = "translate(-50%,-50%)"; $("lIll").style.opacity = ill * .9; $("lIll").style.display = ill > 0 ? "" : "none";

  // เรือ
  SHIPS.forEach((s, j) => {
    const e = $("s" + j), side = s[2];
    const appear = eb(P(t, capAt(0, 1) + j * .18, .4));
    const vis = si <= 3 ? appear * (si === 3 ? 1 - P(t, SC[3] + .2, .5) : 1) : 0;
    const sk = (si === 0 ? .8 : si === 1 ? .9 : .75) / k * (k < 4 ? 0 : 1);
    e.setAttribute("transform", `translate(${mx(s[0])},${my(s[1])}) scale(${sk * vis})`);
    e.style.display = vis > .001 ? "" : "none";
    const fireOn = P(t, capAt(0, 2) + j * .12, .3);
    const fr = e.querySelector(".fire"); fr.setAttribute("opacity", fireOn);
    const fl1 = 1 + .12 * Math.sin(t * 23 + j * 2), fl2 = 1 + .15 * Math.sin(t * 31 + j);
    fr.querySelector(".f1").setAttribute("transform", `translate(-10,-18) scale(${fl1}) translate(10,18)`);
    fr.querySelector(".f2").setAttribute("transform", `translate(18,-30) scale(${fl2}) translate(-18,30)`);
    const sm = fr.querySelector(".sm"); const sp = (t * .6 + j * .3) % 1;
    sm.setAttribute("cy", -60 - sp * 90); sm.setAttribute("r", 18 + sp * 30); sm.setAttribute("opacity", .55 * (1 - sp));
    // เน้นทีละฝั่งในฉาก 2
    const hiT = side === "e" ? capAt(1, 3) : capAt(1, 5);
    const bp = P(t, hiT, .5);
    e.querySelector(".burst").setAttribute("opacity", si === 1 && bp > 0 && bp < 1 ? 1 - bp : 0);
    e.querySelector(".burst").setAttribute("transform", `scale(${.6 + bp * .9})`);
    const dim = si === 1 ? (t < capAt(1, 3) ? 1 : (side === "e" ? (t < capAt(1, 5) ? 1 : .45) : (t < capAt(1, 5) ? .35 : 1))) : 1;
    e.querySelector(".sb").setAttribute("opacity", dim);
    e.querySelector(".gl").setAttribute("opacity", si === 1 && dim === 1 && t > capAt(1, 3) ? .5 + .3 * Math.sin(t * 6) : 0);
    const mine = e.querySelector(".mine"); if (mine) mine.setAttribute("opacity", si >= 1 ? P(t, capAt(1, 5) - .1, .3) : 0);
  });
  place("l4", 56.4, 26.3, c, 0, 330, si === 0 ? eb(P(t, capAt(0, 1) + .1, .35)) * (1 - P(t, capAt(0, 4) - .3, .3)) : 0, 1);
  place("lE", 56.76, 26.0, c, 60, 140, si === 1 ? pop(t, capAt(1, 3), SCE[1] - .3) : 0);
  place("lW", 55.85, 26.36, c, -40, -190, si === 1 ? pop(t, capAt(1, 5), SCE[1] - .3) : 0);

  // ฉาก 1: ปั๊ม ?
  show("cPump", si === 0 ? pop(t, capAt(0, 4) - .1, SCE[0] - .25) : 0, `scale(${.7 + .3 * eb(P(t, capAt(0, 4) - .1, .4))})`);
  $("pumpQ").setAttribute("transform", `translate(290,90) scale(${1 + .08 * Math.sin(t * 8)}) translate(-290,-90)`);
  // ฉาก 2: ป้ายที่มา
  show("cIRGC", si === 1 ? pop(t, SC[1] + .5, SCE[1] - .3) : 0, `translateX(${(1 - eo(P(t, SC[1] + .5, .4))) * -80}px)`);
  // ฉาก 3
  show("cPhase", si === 2 ? pop(t, SC[2] + .15, SCE[2] - .3) : 0, `translateY(${(1 - eo(P(t, SC[2] + .15, .4))) * -50}px)`);
  const bl = si === 2 ? P(t, capAt(2, 1), .6) * (1 - P(t, SCE[2] - .3, .3)) : 0;
  $("block").setAttribute("stroke-width", 10 / k); $("block").setAttribute("stroke-dasharray", `${22 / k} ${14 / k}`);
  $("block").style.opacity = bl; $("block").setAttribute("stroke-dashoffset", -t * 40 / k);
  const st = si === 2 ? P(t, capAt(2, 3) + .05, .3) : 0;
  show("cStamp", si === 2 ? st * (1 - P(t, SCE[2] - .3, .3)) : 0, `rotate(-7deg) scale(${1.7 - .7 * eo(st)})`);
  if (si === 2 && st > 0 && st < .25) { $("flash").style.opacity = .0; }
  // ฉาก 4: เบรนท์
  const bA = si === 3 ? pop(t, SC[3] + .25, SCE[3] - .3) : 0;
  show("cBrent", bA, `translateY(${(1 - eo(P(t, SC[3] + .25, .45))) * 80}px)`);
  const H0 = 260, H1 = 260 * 86.18 / 83.17 * 1.18; // ยืดให้เห็นความต่าง (ระบุใต้กราฟว่าไม่ใช่สเกลเต็ม)
  const g0 = eo(P(t, SC[3] + .5, .6)), g1 = eo(P(t, capAt(3, 2), .8));
  $("bar0").setAttribute("y", 540 - H0 * g0); $("bar0").setAttribute("height", H0 * g0);
  $("bar1").setAttribute("y", 540 - H0 * g1 - (H1 - H0) * eb(P(t, capAt(3, 2) + .3, .6)) * g1); $("bar1").setAttribute("height", H0 * g1 + (H1 - H0) * eb(P(t, capAt(3, 2) + .3, .6)) * g1);
  $("v0").setAttribute("y", 520 - H0 * g0); $("v0").style.opacity = g0;
  const yb1 = parseFloat($("bar1").getAttribute("y"));
  $("v1").setAttribute("y", yb1 - 20); $("v1").style.opacity = g1;
  $("v1").textContent = "$" + (83.17 + 3.01 * eo(P(t, capAt(3, 3) - .4, 1))).toFixed(2);
  show("bPct", si === 3 ? eb(P(t, capAt(3, 2) + .25, .35)) : 0, `scale(${.5 + .5 * eb(P(t, capAt(3, 2) + .25, .35))}) rotate(-4deg)`);
  show("b6w", si === 3 ? eo(P(t, capAt(3, 4) - .05, .35)) : 0, `translateX(${(1 - eo(P(t, capAt(3, 4) - .05, .35))) * -40}px)`);
  // ฉาก 5
  const dA = si === 4 ? pop(t, SC[4] + .2, capAt(4, 5) - .35) : 0;
  show("cDrop", dA, `translateY(${(1 - eo(P(t, SC[4] + .2, .4))) * 60}px)`);
  const dl = $("dropLine"), dlen = 900; dl.setAttribute("stroke-dasharray", dlen); dl.setAttribute("stroke-dashoffset", dlen * (1 - eio(P(t, SC[4] + .5, capAt(4, 2) - SC[4]))));
  show("dPct", si === 4 ? eb(P(t, capAt(4, 1) + .3, .35)) : 0, `scale(${.6 + .4 * eb(P(t, capAt(4, 1) + .3, .35))})`);
  const flowOn = si === 4 ? P(t, capAt(4, 3) - .2, .4) * (1 - P(t, SCE[4] - .3, .3)) : 0;
  show("cFlow", si === 4 ? pop(t, capAt(4, 3), capAt(4, 5) - .35) : 0, `translateX(${(1 - eo(P(t, capAt(4, 3), .4))) * -60}px)`);
  document.querySelectorAll(".fd").forEach((d, j) => {
    const u = ((t * .16 + j / 14) % 1), pt = fp.getPointAtLength(u * FLEN);
    d.setAttribute("cx", pt.x); d.setAttribute("cy", pt.y); d.setAttribute("r", 7 / k * 1.6); d.style.opacity = flowOn * Math.sin(Math.PI * u);
  });
  show("cDiesel", si === 4 ? pop(t, capAt(4, 5) - .15, SCE[4] - .3) : 0, `scale(${.75 + .25 * eb(P(t, capAt(4, 5) - .15, .4))})`);
  // ฉาก 6
  const rr = si === 5 ? eio(P(t, SC[5] + .3, 1.8)) : 0;
  $("route").setAttribute("stroke-width", 7 / k); $("route").style.opacity = si === 5 ? 1 : 0;
  $("route").setAttribute("stroke-dasharray", `${RLEN * rr} ${RLEN}`);
  const pT = $("pinT"); pT.setAttribute("transform", `translate(${mx(100.5)},${my(13.6)}) scale(${(si === 5 ? eb(P(t, SC[5] + 1.9, .4)) : 0) / k})`);
  pT.querySelector(".pr").setAttribute("r", 30 + 30 * ((t * 1.2) % 1)); pT.querySelector(".pr").style.opacity = 1 - ((t * 1.2) % 1);
  place("lTH", 100.5, 13.6, c, 0, -70, si === 5 ? eo(P(t, SC[5] + 2.0, .4)) * (1 - P(t, capAt(5, 4) - .3, .3)) : 0);
  show("cRise", si === 5 ? pop(t, capAt(5, 1) - .25, capAt(5, 4) - .3) : 0, `translateY(${(1 - eo(P(t, capAt(5, 1) - .25, .4))) * 60}px)`);
  show("cTip", si === 5 ? pop(t, capAt(5, 2) - .1, capAt(5, 4) - .3) : 0, `translateX(${(1 - eo(P(t, capAt(5, 2) - .1, .4))) * 80}px)`);
  show("cQ", si === 5 ? eb(P(t, capAt(5, 4) - .1, .45)) : 0, `scale(${.7 + .3 * eb(P(t, capAt(5, 4) - .1, .45))})`);

  // แฟลชตอนเปลี่ยนฉาก/ไฟลุก
  const fT = [capAt(0, 2), capAt(1, 3), capAt(1, 5)];
  let fo = 0; fT.forEach(x => { const q = P(t, x, .25); if (q > 0 && q < 1) fo = Math.max(fo, .35 * (1 - q)); });
  $("flash").style.opacity = fo;
}
window.R = R; window.TOTAL = TOTAL;
window.EVENTS = { // ให้ make_sfx.py ใช้วาง SFX ตรงเฟรม
  whoosh: [0.15, ...SC.slice(1)], pop: [capAt(0, 1), capAt(0, 1) + .18, capAt(0, 1) + .36, capAt(0, 1) + .54, capAt(0, 4) - .1, capAt(3, 2) + .25, capAt(4, 5) - .15, capAt(5, 4) - .1],
  boom: [capAt(0, 2), capAt(1, 3), capAt(1, 5)], stamp: [capAt(2, 3) + .05, capAt(4, 1) + .3], ding: [capAt(3, 4) - .05, capAt(5, 2) - .1], rise: [capAt(3, 2)]
};
document.fonts.ready.then(() => { R(0); window.READY = true; });
</script></body></html>"""

out = HTML.replace("%%WORLD%%", WORLD).replace("%%DATA%%", json.dumps(DATA, ensure_ascii=False))
(V / "index.html").write_text(out, encoding="utf-8")
print("เขียน", V / "index.html", "ยาว", timing["total"], "วินาที")
