"""ฉากอธิบายพร้อมตัวละคร ep.068 — คืน (PANELS html, HOOKMAN svg, JS) ให้ build.py ใส่ลง template
ทุกการเคลื่อนไหวผูกกับ tl (GSAP) ตามเวลาซีน SC/SCE จึง seek ได้แน่นอน"""
import math, random

INK = "#06101f"
SKIN = "#ffd9b0"
DUST = "#d9dde2"


def person(p, x, y, s=1.0, shirt="#4cc3ff", hair="", extra="", face="smile"):
    """ตัวละครหัวกลม เท้าอยู่ที่ (x,y) สูงราว 250*s; id ย่อย: p-ll p-rl p-al p-ar p-head p-eyes p-mouth p-body"""
    mouth = {"smile": "M-16,-182 Q0,-168 16,-182", "o": "M-8,-178 a8,9 0 1,0 16,0 a8,9 0 1,0 -16,0",
             "sad": "M-16,-172 Q0,-186 16,-172", "flat": "M-14,-176 H14"}[face]
    hair_svg = {"": "", "kid": f'<path d="M-46,-214 Q-30,-262 0,-252 Q34,-262 46,-214 Q20,-236 -10,-232 Q-30,-232 -46,-214Z" fill="{INK}"/>',
                "old": f'<path d="M-50,-200 Q-56,-250 -20,-250 M50,-200 Q56,-250 20,-250" stroke="#eef1f4" stroke-width="16" fill="none"/>'
                       f'<path d="M-24,-224 H-6 M6,-224 H24" stroke="{INK}" stroke-width="4"/>',
                "boy": f'<path d="M-48,-206 Q-44,-256 0,-252 Q44,-256 48,-206 Q30,-230 0,-232 Q-30,-230 -48,-206Z" fill="#3a2a20"/>'}[hair]
    return (f'<g id="{p}" transform="translate({x},{y}) scale({s})">'
            f'<g id="{p}-ll"><path d="M-14,-72 L-26,0 H-44" stroke="{INK}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
            f'<g id="{p}-rl"><path d="M14,-72 L26,0 H44" stroke="{INK}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
            f'<g id="{p}-al"><path d="M-36,-136 L-72,-82" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><circle cx="-74" cy="-79" r="11" fill="{SKIN}" stroke="{INK}" stroke-width="5"/></g>'
            f'<rect id="{p}-body" x="-42" y="-152" width="84" height="92" rx="32" fill="{shirt}" stroke="{INK}" stroke-width="6"/>'
            f'<g id="{p}-ar"><path d="M36,-136 L72,-82" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><circle cx="74" cy="-79" r="11" fill="{SKIN}" stroke="{INK}" stroke-width="5"/></g>'
            f'<g id="{p}-head"><circle cx="0" cy="-200" r="50" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>{hair_svg}'
            f'<g id="{p}-eyes"><ellipse cx="-17" cy="-206" rx="6" ry="8" fill="{INK}"/><ellipse cx="17" cy="-206" rx="6" ry="8" fill="{INK}"/></g>'
            f'<path id="{p}-mouth" d="{mouth}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>{extra}</g></g>')


def dots(p, n, seed, x0, x1, y0, y1, r=(6, 12)):
    R = random.Random(seed)
    return "".join(f'<circle id="{p}{j}" cx="{R.randint(x0, x1)}" cy="{R.randint(y0, y1)}" r="{R.randint(*r)}" fill="{DUST}" opacity=".9"/>' for j in range(n))


def stamp(i, x, y, txt, col, ok):
    mark = "✓" if ok else "✗"
    return (f'<g transform="translate({x},{y})"><g id="{i}" opacity="0"><rect x="-118" y="-44" width="236" height="88" rx="20" fill="{col}" stroke="#fff" stroke-width="6"/>'
            f'<text x="0" y="16" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">{mark} {txt}</text></g></g>')


def arc(cx, cy, r, a0, a1, big=0):
    p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    return f"M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 {big} 1 {p1[0]:.1f},{p1[1]:.1f}"


def blades(i, cx, cy, r, col):
    b = "".join(f'<path d="M0,0 Q{r*0.55:.0f},{-r*0.35:.0f} {r:.0f},0 Q{r*0.55:.0f},{r*0.25:.0f} 0,0Z" fill="{col}" stroke="{INK}" stroke-width="3" transform="rotate({k*90})"/>' for k in range(4))
    return f'<g transform="translate({cx},{cy})"><g id="{i}">{b}<circle r="12" fill="{INK}"/></g></g>'


def build(colors, subs):
    S = {}
    # 1 หน้ากาก: ผ้า (ฝุ่นทะลุ) -> N95 (ฝุ่นเด้งออก)
    cloth = f'<rect id="m-cloth" x="-40" y="-196" width="80" height="40" rx="12" fill="#9aa3ad" stroke="{INK}" stroke-width="4"/>'
    n95 = (f'<g id="m-n95" opacity="0"><path d="M-50,-200 L-50,-206 M50,-200 L50,-206" stroke="#4cc3ff" stroke-width="5"/>'
           f'<path d="M-46,-204 Q0,-222 46,-204 L40,-168 Q0,-146 -40,-168 Z" fill="#fff" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M-30,-186 H30" stroke="#c4ccd6" stroke-width="4"/></g>')
    S[1] = (person("m", 470, 590, 2.0, "#4cc3ff", "boy", cloth + n95, "flat") + dots("m-p", 12, 1, 20, 120, 120, 300)
            + stamp("m-x", 720, 110, "ผ้า", "#d81f3c", False) + stamp("m-ok", 720, 110, "N95", "#16a34a", True))
    # 2 แอปเช็กค่าฝุ่น: เข็มเกจวิ่งไปส้ม/แดง
    segs = ["#4cc3ff", "#4cff9a", "#ffe34c", "#ff8a4c", "#ff2e4d"]
    gauge = "".join(f'<path d="{arc(620, 330, 120, 180 + k*36 + 2, 180 + (k+1)*36 - 2)}" stroke="{c}" stroke-width="34" fill="none"/>' for k, c in enumerate(segs))
    S[2] = (person("a", 240, 590, 1.75, "#ffe34c", "", "", "smile")
            + f'<rect x="460" y="60" width="320" height="500" rx="40" fill="#0b1424" stroke="#ffe34c" stroke-width="8"/>'
            + f'<rect x="590" y="80" width="60" height="10" rx="5" fill="#2a3550"/>{gauge}'
            + f'<g id="a-needle" transform="translate(620,330)"><path d="M-8,0 L0,-104 L8,0Z" fill="#fff"/><circle r="16" fill="#fff" stroke="{INK}" stroke-width="4"/></g>'
            + f'<text id="a-num" x="620" y="420" text-anchor="middle" font-size="64" font-weight="800" fill="#fff">25</text>'
            + f'<text x="620" y="458" text-anchor="middle" font-size="26" font-weight="600" fill="#9fb3c8">µg/m³</text>'
            + f'<g transform="translate(620,515)"><g id="a-warn" opacity="0"><rect x="-130" y="-34" width="260" height="62" rx="18" fill="#ff2e4d"/>'
            + f'<text y="10" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">ใส่หน้ากาก!</text></g></g>')
    # 3 เครื่องฟอก HEPA vs พัดลมแปะแผ่นกรอง
    S[3] = (f'<rect x="90" y="120" width="250" height="380" rx="30" fill="#e8edf2" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<path d="M120,{380+k*22} H310" stroke="#a7b3c2" stroke-width="6"/>' for k in range(5))
            + f'<circle cx="215" cy="250" r="90" fill="#cfd8e3" stroke="{INK}" stroke-width="5"/>' + blades("f-b1", 215, 250, 80, "#4cff9a")
            + f'<text x="215" y="545" text-anchor="middle" font-size="40" font-weight="800" fill="#4cff9a">HEPA</text>'
            + f'<rect x="560" y="150" width="270" height="290" rx="22" fill="#2b3a52" stroke="{INK}" stroke-width="6"/>' + blades("f-b2", 695, 295, 110, "#8fd3ff")
            + f'<rect x="575" y="165" width="240" height="260" rx="12" fill="rgba(255,255,255,.55)" stroke="#fff" stroke-width="3"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="70" height="26" rx="4" fill="#ffd23f" opacity=".95" transform="rotate({r} {x+35} {y+13})"/>' for x, y, r in [(545, 150, -35), (775, 150, 35), (545, 412, 35), (775, 412, -35)])
            + f'<rect x="660" y="440" width="70" height="40" fill="#2b3a52" stroke="{INK}" stroke-width="5"/>'
            + f'<text x="695" y="545" text-anchor="middle" font-size="36" font-weight="800" fill="#ffe34c">พัดลม+แผ่นกรอง</text>'
            + dots("f-p", 14, 3, 380, 520, 60, 480) + "".join(f'<text id="f-s{j}" x="{230 + j*230}" y="300" font-size="44" opacity="0">✨</text>' for j in range(2))
            + person("f", 450, 470, 0.85, "#4cff9a", "", "", "smile"))
    # 4 ห้องปลอดฝุ่น: ปิดหน้าต่าง + นาฬิกา 5:00->10:00 + ถูพื้นเปียก
    S[4] = (f'<rect x="40" y="30" width="820" height="540" rx="26" fill="#1c2840" stroke="{INK}" stroke-width="6"/>'
            + f'<rect x="40" y="490" width="820" height="80" fill="#3b4a66"/>'
            + f'<clipPath id="r-clip"><rect x="90" y="80" width="240" height="250"/></clipPath>'
            + f'<rect x="90" y="80" width="240" height="250" fill="#b9bec5"/><g clip-path="url(#r-clip)">{dots("r-p", 12, 4, 95, 325, 85, 325)}'
            + f'<rect id="r-w1" x="90" y="80" width="120" height="250" fill="rgba(170,220,255,.55)" stroke="#fff" stroke-width="6"/>'
            + f'<rect id="r-w2" x="210" y="80" width="120" height="250" fill="rgba(170,220,255,.55)" stroke="#fff" stroke-width="6"/></g>'
            + f'<rect x="84" y="74" width="252" height="262" fill="none" stroke="#f0e6d2" stroke-width="12"/>'
            + f'<g transform="translate(720,140)"><circle r="78" fill="#fff" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<path d="M0,-64 V-54" stroke="{INK}" stroke-width="5" transform="rotate({k*30})"/>' for k in range(12))
            + f'<g id="r-hh"><path d="M0,0 V-38" stroke="{INK}" stroke-width="9" stroke-linecap="round"/></g>'
            + f'<g id="r-mh"><path d="M0,0 V-58" stroke="#ff2e4d" stroke-width="5" stroke-linecap="round"/></g><circle r="7" fill="{INK}"/></g>'
            + f'<text id="r-time" x="720" y="262" text-anchor="middle" font-size="34" font-weight="800" fill="#ffd23f">05:00</text>'
            + person("r", 470, 540, 1.25, "#ff8a4c", "", "", "smile")
            + f'<g id="r-mop"><path d="M560,320 L600,520" stroke="#c8a37a" stroke-width="10" stroke-linecap="round"/><rect x="560" y="512" width="90" height="22" rx="8" fill="#4cc3ff" stroke="{INK}" stroke-width="4"/></g>'
            + "".join(f'<text id="r-dr{j}" x="{520 + j*60}" y="548" font-size="26" opacity="0">💧</text>' for j in range(3))
            + f'<g transform="translate(780,450)"><path d="M0,-60 V30" stroke="#c8a37a" stroke-width="9"/><path d="M-26,30 L26,30 L36,80 L-36,80Z" fill="#e0b85c" stroke="{INK}" stroke-width="4"/>'
            + f'<path d="M-46,-46 L46,80 M46,-46 L-46,80" stroke="#ff2e4d" stroke-width="12" stroke-linecap="round"/></g>')
    # 5 แอร์ + รถ: หมุนเวียนอากาศภายใน
    S[5] = (f'<g id="c-road">' + "".join(f'<rect x="{-200 + k*160}" y="540" width="90" height="14" rx="7" fill="#e8edf2"/>' for k in range(9)) + '</g>'
            + f'<g id="c-car"><path d="M150,470 L170,380 Q190,320 260,310 L560,300 Q640,300 690,370 L760,390 Q790,400 790,440 L790,470Z" fill="#b79bff" stroke="{INK}" stroke-width="7"/>'
            + f'<path d="M240,380 L270,330 L420,326 L420,380Z M440,380 L440,326 L560,322 Q620,324 650,380Z" fill="#cfe8ff" stroke="{INK}" stroke-width="5"/>'
            + f'<circle cx="360" cy="352" r="26" fill="{SKIN}" stroke="{INK}" stroke-width="5"/><path d="M350,362 Q360,368 370,362" stroke="{INK}" stroke-width="4" fill="none"/>'
            + f'<g transform="translate(270,475)"><g id="c-w1"><circle r="48" fill="#222" stroke="{INK}" stroke-width="6"/><path d="M-30,0 H30 M0,-30 V30" stroke="#aaa" stroke-width="7"/></g></g>'
            + f'<g transform="translate(660,475)"><g id="c-w2"><circle r="48" fill="#222" stroke="{INK}" stroke-width="6"/><path d="M-30,0 H30 M0,-30 V30" stroke="#aaa" stroke-width="7"/></g></g></g>'
            + dots("c-p", 12, 5, 820, 900, 260, 470)
            + f'<g transform="translate(300,140)"><g id="c-rc"><path d="{arc(0, 0, 62, 200, 470, 1)}" stroke="#b79bff" stroke-width="14" fill="none"/>'
            + f'<path d="M30,-72 L62,-50 L26,-38Z" fill="#b79bff"/></g><path d="M-34,10 Q0,-30 34,10" stroke="#fff" stroke-width="6" fill="none"/></g>'
            + f'<text x="300" y="250" text-anchor="middle" font-size="32" font-weight="800" fill="#b79bff">หมุนเวียนภายใน</text>'
            + f'<g transform="translate(650,80)"><rect x="0" y="0" width="200" height="120" rx="12" fill="#6b5a45" stroke="{INK}" stroke-width="5"/>'
            + f'<rect id="c-clean" x="0" y="0" width="200" height="120" rx="12" fill="#f4f7fb" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M{20+k*32},12 V108" stroke="#b6c2d1" stroke-width="5"/>' for k in range(6))
            + f'<text x="100" y="160" text-anchor="middle" font-size="30" font-weight="800" fill="#fff">ล้างแผ่นกรองแอร์</text></g>')
    # 6 งดวิ่ง: วิ่งแล้วสูดฝุ่นลงปอด
    lung = (f'<g transform="translate(730,220)"><path d="M0,-90 V-20" stroke="{INK}" stroke-width="10"/>'
            f'<path id="u-l1" d="M-6,-20 C-30,-70 -110,-60 -110,30 C-110,100 -40,110 -20,80 C-8,60 -6,30 -6,-20Z" fill="#ff9fb0" stroke="{INK}" stroke-width="6"/>'
            f'<path id="u-l2" d="M6,-20 C30,-70 110,-60 110,30 C110,100 40,110 20,80 C8,60 6,30 6,-20Z" fill="#ff9fb0" stroke="{INK}" stroke-width="6"/></g>')
    S[6] = (person("u", 330, 580, 1.8, "#ff4de1", "boy", "", "o") + lung + dots("u-p", 14, 6, 520, 900, 60, 420, (7, 13))
            + f'<g transform="translate(450,300)"><g id="u-x" opacity="0"><path d="M-260,-200 L260,200 M260,-200 L-260,200" stroke="#ff2e4d" stroke-width="34" stroke-linecap="round" opacity=".9"/>'
            + f'<rect x="-170" y="-50" width="340" height="100" rx="24" fill="#ff2e4d" stroke="#fff" stroke-width="7"/><text y="20" text-anchor="middle" font-size="60" font-weight="800" fill="#fff">งดวิ่ง!</text></g></g>')
    # 7 กลุ่มเสี่ยง: เด็ก คนแก่ คนเป็นหอบ + ยาพ่น + น้ำเกลือ + เตือนหาหมอ
    inh = (f'<g id="k-inh" transform="translate(30,-182)"><rect x="-8" y="-14" width="38" height="24" rx="6" fill="#4cc3ff" stroke="{INK}" stroke-width="4"/>'
           f'<rect x="18" y="-50" width="20" height="44" rx="6" fill="#ffd23f" stroke="{INK}" stroke-width="4"/></g>')
    S[7] = (person("k1", 120, 580, 1.05, "#4cff9a", "kid", "", "smile") + person("k2", 300, 580, 1.4, "#b79bff", "old", "", "flat")
            + f'<path d="M405,470 V580" stroke="#8b5e3c" stroke-width="10" stroke-linecap="round"/>'
            + person("k3", 520, 580, 1.4, "#ff5a6e", "", inh, "flat")
            + "".join(f'<circle id="k-puff{j}" cx="{575 + j*22}" cy="{318 - j*8}" r="{14 + j*6}" fill="#eaf6ff" opacity="0"/>' for j in range(3))
            + f'<g transform="translate(740,190)"><rect x="-40" y="-70" width="80" height="140" rx="18" fill="#e8f4ff" stroke="{INK}" stroke-width="5"/>'
            + f'<rect x="-16" y="-100" width="32" height="34" rx="6" fill="#4cc3ff" stroke="{INK}" stroke-width="4"/>'
            + f'<text y="16" text-anchor="middle" font-size="19" font-weight="800" fill="#0b5ea8">น้ำเกลือ</text></g>'
            + "".join(f'<path id="k-d{j}" d="M740,{300 + j*10} q-10,16 0,24 q10,-8 0,-24Z" fill="#4cc3ff" opacity="0"/>' for j in range(3))
            + f'<g transform="translate(690,470)"><g id="k-warn" opacity="0"><rect x="-180" y="-52" width="360" height="104" rx="22" fill="#d81f3c" stroke="#fff" stroke-width="6"/>'
            + f'<g transform="translate(-125,0)"><g id="k-cross"><circle r="34" fill="#fff"/><path d="M-18,0 H18 M0,-18 V18" stroke="#d81f3c" stroke-width="12"/></g></g>'
            + f'<text x="34" y="-6" text-anchor="middle" font-size="32" font-weight="800" fill="#fff">แน่นหน้าอก</text>'
            + f'<text x="34" y="34" text-anchor="middle" font-size="32" font-weight="800" fill="#ffe34c">→ ไปหาหมอ</text></g></g>')
    panels = "".join(
        f'<div class="panel" id="pn{i}" style="--c:{colors[i-1]}"><svg viewBox="0 0 900 600" width="900" height="600">{S[i]}</svg>'
        f'<div class="psub">{subs[i-1]}</div></div>' for i in range(1, 8))
    cough = "".join(f'<circle id="h-c{j}" cx="{610 + j*34}" cy="{1580 - j*22}" r="{20 + j*8}" fill="#eef0f2" stroke="{INK}" stroke-width="4" opacity="0"/>' for j in range(3))
    hookman = (f'<svg id="hookman" viewBox="0 0 1080 1920" width="1080" height="1920">'
               + person("h", 540, 1900, 1.8, "#4cc3ff", "boy", "", "o") + cough + '</svg>')
    return panels, hookman


JS = r"""
      // ---------- ฉากตัวละคร ----------
      function S_(i) { return SC[i]; } function E_(i) { return SCE[i]; }
      function loop(sel, vars, t0, t1, per) {  // เล่นวนแบบ yoyo จำนวนรอบพอดีช่วงเวลา (seek ได้)
        var n = Math.max(1, Math.floor((t1 - t0) / per)); vars.duration = per; vars.yoyo = true; vars.repeat = n - 1; vars.ease = vars.ease || "sine.inOut";
        tl.to(sel, vars, t0);
      }
      function spin(sel, t0, t1, deg) { tl.fromTo(sel, { rotation: 0 }, { rotation: deg, duration: t1 - t0, ease: "none", svgOrigin: "0 0", immediateRender: false }, t0); }
      for (var i = 1; i <= 7; i++) {
        tl.fromTo("#pn" + i, { opacity: 0, scale: 0.85, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.6)", immediateRender: false }, S_(i) + 0.25);
        tl.to("#pn" + i, { opacity: 0, scale: 0.92, duration: 0.25 }, E_(i) - 0.25);
        loop("#" + ["", "m", "a", "f", "r", "k2", "u", "k1"][i] + "-head", { rotation: 4, transformOrigin: "50% 100%" }, S_(i) + 0.4, E_(i) - 0.3, 0.6);
      }
      // ฮุก: คนไอในฝุ่น
      tl.set("#hookman", { opacity: 1 }, 0);
      loop("#h-head", { rotation: 7, y: 6, transformOrigin: "50% 100%" }, 0.1, 4.2, 0.18);
      tl.fromTo("#h-ar", { rotation: 0 }, { rotation: -115, transformOrigin: "0% 0%", duration: 0.35, immediateRender: false }, 0.3);
      tl.fromTo("#h-eyes", { scaleY: 1 }, { scaleY: 0.25, transformOrigin: "50% 50%", duration: 0.2, immediateRender: false }, 0.4);
      for (var c = 0; c < 4; c++) for (var j = 0; j < 3; j++)
        tl.fromTo("#h-c" + j, { opacity: 0, scale: 0.3, x: 0, y: 0 }, { opacity: 0.95, scale: 1, x: 40, y: -20, duration: 0.4, ease: "power2.out", immediateRender: false }, 0.5 + c * 0.9 + j * 0.08)
          .to("#h-c" + j, { opacity: 0, duration: 0.3 }, 0.9 + c * 0.9 + j * 0.08);
      tl.to("#hookman", { opacity: 0, y: 200, duration: 0.4 }, S_(1) - 0.4);
      // 1 หน้ากาก
      var a1 = S_(1), d1 = E_(1) - S_(1), mid1 = a1 + d1 * 0.45;
      for (var j = 0; j < 12; j++) {
        tl.fromTo("#m-p" + j, { x: 0, y: 0, opacity: 0 }, { x: 330, y: 200 - (j % 6) * 40 + 10, opacity: 0.95, duration: 0.9, ease: "none", immediateRender: false }, a1 + 0.6 + j * 0.12);
        tl.to("#m-p" + j, { opacity: 0, duration: 0.15 }, a1 + 1.5 + j * 0.12);
        tl.fromTo("#m-p" + j, { x: 0, y: 0, opacity: 0 }, { x: 240, y: 180 - (j % 6) * 30, opacity: 0.95, duration: 0.6, ease: "none", immediateRender: false }, mid1 + 0.4 + j * 0.1);
        tl.to("#m-p" + j, { x: 40 - (j % 4) * 30, y: -60 + (j % 5) * 60, duration: 0.6, ease: "power2.out" }, mid1 + 1.0 + j * 0.1);
        tl.to("#m-p" + j, { opacity: 0, duration: 0.2 }, mid1 + 1.5 + j * 0.1);
      }
      tl.fromTo("#m-x", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)", immediateRender: false }, a1 + 1.6);
      tl.to("#m-x", { opacity: 0, duration: 0.2 }, mid1);
      tl.to("#m-cloth", { opacity: 0, y: 40, duration: 0.3 }, mid1);
      tl.fromTo("#m-n95", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)", immediateRender: false }, mid1 + 0.1);
      tl.fromTo("#m-ok", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)", immediateRender: false }, mid1 + 1.3);
      tl.fromTo("#m-ar", { rotation: 0 }, { rotation: -100, transformOrigin: "0% 0%", duration: 0.3, yoyo: true, repeat: 1, immediateRender: false }, mid1 - 0.2);
      // 2 แอปเช็กค่าฝุ่น
      var a2 = S_(2), d2 = E_(2) - S_(2);
      tl.fromTo("#a-ar", { rotation: 0 }, { rotation: -70, transformOrigin: "0% 0%", duration: 0.4, immediateRender: false }, a2 + 0.5);
      tl.fromTo("#a-needle", { rotation: -80 }, { rotation: 52, svgOrigin: "620 330", duration: d2 * 0.45, ease: "power2.inOut", immediateRender: false }, a2 + 0.8);
      tl.set("#a-needle", { rotation: -80, svgOrigin: "620 330" }, 0);
      var g2 = { v: 25 };
      tl.to(g2, { v: 168, duration: d2 * 0.45, ease: "power2.inOut", onUpdate: function () { document.getElementById("a-num").textContent = Math.round(g2.v); } }, a2 + 0.8);
      tl.fromTo("#a-warn", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)", immediateRender: false }, a2 + 0.9 + d2 * 0.45);
      loop("#a-warn", { opacity: 0.75 }, a2 + 1.3 + d2 * 0.45, E_(2) - 0.3, 0.3);
      tl.fromTo("#a-eyes", { scale: 1 }, { scale: 1.5, transformOrigin: "50% 50%", duration: 0.2, immediateRender: false }, a2 + 0.9 + d2 * 0.45);
      // 3 เครื่องฟอก
      var a3 = S_(3), e3 = E_(3);
      spin("#f-b1", a3, e3, 360 * 9); spin("#f-b2", a3, e3, 360 * 6);
      for (var j = 0; j < 14; j++) {
        var tx = j % 2 ? 215 - 450 + (j % 3) * 10 : 695 - 450; tx = (j % 2 ? -235 : 245);
        tl.fromTo("#f-p" + j, { x: 0, y: 0, opacity: 0.95 }, { x: tx * 0.6, y: (j % 2 ? 250 : 295) - 270, opacity: 0, duration: 1.4, ease: "power1.in", immediateRender: false }, a3 + 0.6 + j * 0.3);
      }
      for (var j = 0; j < 2; j++) loop("#f-s" + j, { opacity: 1, y: -30 }, a3 + 1.2, e3 - 0.3, 0.5);
      loop("#f-body", { scaleY: 1.06, transformOrigin: "50% 100%" }, a3 + 0.5, e3 - 0.3, 0.9);
      // 4 ห้องปลอดฝุ่น
      var a4 = S_(4), e4 = E_(4), d4 = e4 - a4;
      for (var j = 0; j < 12; j++) loop("#r-p" + j, { x: 26 + (j % 3) * 8, y: 14 }, a4, e4, 0.9 + (j % 4) * 0.2);
      tl.fromTo("#r-w1", { x: -125 }, { x: 0, duration: 0.5, ease: "power3.in", immediateRender: false }, a4 + 0.9);
      tl.fromTo("#r-w2", { x: 125 }, { x: 0, duration: 0.5, ease: "power3.in", immediateRender: false }, a4 + 0.9);
      tl.set("#r-w1", { x: -125 }, 0); tl.set("#r-w2", { x: 125 }, 0);
      tl.fromTo("#r-hh", { rotation: 150 }, { rotation: 300, svgOrigin: "0 0", duration: d4 * 0.5, ease: "power1.inOut", immediateRender: false }, a4 + 1.6);
      tl.set("#r-hh", { rotation: 150, svgOrigin: "0 0" }, 0);
      spin("#r-mh", a4 + 1.6, a4 + 1.6 + d4 * 0.5, 360 * 5);
      var hr = { v: 5 };
      tl.to(hr, { v: 10, duration: d4 * 0.5, ease: "power1.inOut", onUpdate: function () { var h = Math.floor(hr.v); document.getElementById("r-time").textContent = (h < 10 ? "0" : "") + h + ":00"; } }, a4 + 1.6);
      loop("#r-mop", { x: -110 }, a4 + d4 * 0.55, e4 - 0.3, 0.45);
      loop("#r-ar", { rotation: 25, transformOrigin: "0% 0%" }, a4 + d4 * 0.55, e4 - 0.3, 0.45);
      for (var j = 0; j < 3; j++) tl.fromTo("#r-dr" + j, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, a4 + d4 * 0.6 + j * 0.4);
      // 5 แอร์ + รถ
      var a5 = S_(5), e5 = E_(5), d5 = e5 - a5;
      tl.fromTo("#c-road", { x: 0 }, { x: -640, duration: d5, ease: "none", immediateRender: false }, a5);
      spin("#c-w1", a5, e5, 360 * 8); spin("#c-w2", a5, e5, 360 * 8);
      loop("#c-car", { y: -6 }, a5, e5, 0.25);
      spin("#c-rc", a5 + 0.5, e5, 360 * 3);
      for (var j = 0; j < 12; j++) {
        tl.fromTo("#c-p" + j, { x: 0, y: 0, opacity: 0.9 }, { x: -60, y: -20, duration: 0.8, ease: "power1.out", immediateRender: false }, a5 + 0.6 + j * 0.35);
        tl.to("#c-p" + j, { x: 120, y: -80, opacity: 0, duration: 0.6 }, a5 + 1.4 + j * 0.35);
      }
      tl.fromTo("#c-clean", { scaleX: 0 }, { scaleX: 1, transformOrigin: "0% 50%", duration: 0.9, ease: "power2.inOut", immediateRender: false }, a5 + d5 * 0.12);
      tl.set("#c-clean", { scaleX: 0, transformOrigin: "0% 50%" }, 0);
      // 6 งดวิ่ง
      var a6 = S_(6), e6 = E_(6), d6 = e6 - a6, x6 = a6 + d6 * 0.55;
      loop("#u-ll", { rotation: 38, transformOrigin: "100% 0%" }, a6, x6, 0.22);
      loop("#u-rl", { rotation: -38, transformOrigin: "0% 0%" }, a6, x6, 0.22);
      loop("#u-al", { rotation: -40, transformOrigin: "100% 0%" }, a6, x6, 0.22);
      loop("#u-ar", { rotation: 40, transformOrigin: "0% 0%" }, a6, x6, 0.22);
      loop("#u", { y: "+=-14" }, a6, x6, 0.11);
      for (var j = 0; j < 14; j++)
        tl.fromTo("#u-p" + j, { x: 0, y: 0, opacity: 0.95 }, { x: -380 + (j % 5) * 20, y: 40 - (j % 4) * 30, opacity: 0, duration: 0.9, ease: "power1.in", immediateRender: false }, a6 + 0.3 + j * 0.2);
      tl.to("#u-l1, #u-l2", { fill: "#7a7f86", duration: d6 * 0.5 }, a6 + 0.5);
      tl.set("#u-l1, #u-l2", { fill: "#ff9fb0" }, 0);
      tl.fromTo("#u-x", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)", immediateRender: false }, x6);
      // 7 กลุ่มเสี่ยง
      var a7 = S_(7), e7 = E_(7), d7 = e7 - a7;
      tl.fromTo("#k3-ar", { rotation: 0 }, { rotation: -105, transformOrigin: "0% 0%", duration: 0.4, immediateRender: false }, a7 + 0.8);
      for (var c = 0; c < 2; c++) for (var j = 0; j < 3; j++)
        tl.fromTo("#k-puff" + j, { opacity: 0, scale: 0.3 }, { opacity: 0.9, scale: 1.2, x: 20, duration: 0.5, ease: "power2.out", transformOrigin: "50% 50%", immediateRender: false }, a7 + 1.3 + c * 1.2 + j * 0.08)
          .to("#k-puff" + j, { opacity: 0, duration: 0.3 }, a7 + 1.9 + c * 1.2 + j * 0.08);
      for (var c = 0; c < 3; c++) for (var j = 0; j < 3; j++)
        tl.fromTo("#k-d" + j, { opacity: 0, y: 0 }, { opacity: 1, y: 90, duration: 0.6, ease: "power2.in", immediateRender: false }, a7 + 2.2 + c * 0.7 + j * 0.2)
          .to("#k-d" + j, { opacity: 0, duration: 0.1 }, a7 + 2.8 + c * 0.7 + j * 0.2);
      tl.fromTo("#k-warn", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)", immediateRender: false }, a7 + d7 * 0.62);
      loop("#k-cross", { opacity: 0.5 }, a7 + d7 * 0.62 + 0.4, e7 - 0.3, 0.3);
      loop("#k2-body", { x: "+=4" }, a7 + d7 * 0.62, e7 - 0.3, 0.12);
      // ตอนจบ: ติ๊กถูกทีละข้อ
      for (var k = 0; k < 7; k++) tl.fromTo("#chk" + k, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }, SC[8] + 1.1 + k * 0.28);
"""
