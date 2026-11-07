"""ตอน 070 ข้อมูลผู้โดยสารการบินไทยถูกเข้าถึง ผ่านระบบ Amadeus — แผนที่ดาวเทียมจริงเต็มจอ + ฉาก chibi ในกรอบเล็ก (แบบ ep.069)
python build.py -> video/index.html  (ต้องมี video/timing_gm.json, video/audio_gm/NN.json จาก make_voice_el.py)"""
import json, re, math as _m
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L, TEMPO = T["total"], T["lines"], T.get("tempo", 1.0)
N = len(L)
SC = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
INK, SKIN = "#14202e", "#ffd9b0"
PUR, GOLD = "#6b2c91", "#d4a62a"

# ---------- ซับ ----------
SHOW = [("หกหมื่นห้าร้อยยี่สิบเก้า", "60,529"), ("สามร้อยเจ็ดสิบหก", "376"), ("สองพันห้าร้อยหกสิบหก", "2566"), ("โอทีพี", "OTP")]
HI = r"(การบินไทย|Amadeus|60,529|376|พาสปอร์ต|บัตรเครดิต|มิจฉาชีพ|OTP|ลิงก์|โอนเงิน|คนแปลกหน้า|สามปี|แชร์\S*|ทางการ\S*)"
CAPS = []
for i, ln_ in enumerate(L):
    chars = json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8"))
    text = ln_["text"]; assert len(chars) == len(text), (i, len(chars), len(text))
    words, pos = [], 0
    for w in text.split(" "):
        words.append((w, pos)); pos += len(w) + 1
    chunks, cur = [], None
    for w, p in words:
        if cur and len(cur[0]) + len(w) <= 24: cur = (cur[0] + " " + w, cur[1], p + len(w) - 1)
        else:
            if cur: chunks.append(cur)
            cur = (w, p, p + len(w) - 1)
    chunks.append(cur)
    out = []
    for k, (s, a, b) in enumerate(chunks):
        t0 = ln_["start"] + chars[a]["t"] / TEMPO
        t1 = ln_["start"] + (chars[chunks[k + 1][1]]["t"] if k + 1 < len(chunks) else chars[b]["t"] + chars[b]["d"] + 0.2) / TEMPO
        for x, y in SHOW: s = s.replace(x, y)
        out.append([re.sub(HI, r"<y>\1</y>", s), round(t0, 2), round(min(t1, ln_["end"] + 0.3), 2)])
    CAPS.append(out)

# ---------- ตัวละคร chibi (เหมือน ep.069) ----------
def kid(p, x, y, s=1.0, shirt="#4cc3ff", face="smile", hat="", extra=""):
    mouth = {"smile": "M-22,26 Q0,46 22,26", "o": "M-10,32 a10,12 0 1,0 20,0 a10,12 0 1,0 -20,0",
             "sad": "M-22,40 Q0,22 22,40", "flat": "M-18,34 H18"}[face]
    eye = {"smile": '<ellipse cx="-26" cy="4" rx="8" ry="11" fill="#14202e"/><ellipse cx="26" cy="4" rx="8" ry="11" fill="#14202e"/><circle cx="-23" cy="0" r="3" fill="#fff"/><circle cx="29" cy="0" r="3" fill="#fff"/>',
           "o": '<ellipse cx="-26" cy="4" rx="9" ry="13" fill="#14202e"/><ellipse cx="26" cy="4" rx="9" ry="13" fill="#14202e"/><circle cx="-23" cy="-1" r="4" fill="#fff"/><circle cx="29" cy="-1" r="4" fill="#fff"/>',
           "sad": '<ellipse cx="-26" cy="8" rx="8" ry="10" fill="#14202e"/><ellipse cx="26" cy="8" rx="8" ry="10" fill="#14202e"/><path d="M-40,-14 L-14,-6 M40,-14 L14,-6" stroke="#14202e" stroke-width="5" stroke-linecap="round"/>',
           "flat": '<ellipse cx="-26" cy="4" rx="8" ry="10" fill="#14202e"/><ellipse cx="26" cy="4" rx="8" ry="10" fill="#14202e"/><path d="M-40,-12 L-14,-8 M40,-12 L14,-8" stroke="#14202e" stroke-width="5" stroke-linecap="round"/>'}[face]
    hair = ('<g fill="none" stroke="#14202e" stroke-width="7" stroke-linecap="round">'
            '<path d="M-14,-72 Q-24,-100 -30,-112"/><path d="M0,-74 Q0,-104 4,-120"/><path d="M14,-72 Q26,-98 36,-108"/></g>') if not hat else ""
    return (f'<g id="{p}" transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="4" rx="70" ry="16" fill="rgba(0,0,0,.28)"/>'
            f'<path d="M-18,-70 L-20,-6 M18,-70 L20,-6" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            f'<ellipse cx="-22" cy="-4" rx="18" ry="9" fill="{INK}"/><ellipse cx="22" cy="-4" rx="18" ry="9" fill="{INK}"/>'
            f'<g id="{p}-al"><path d="M-44,-132 L-68,-86" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="-70" cy="-82" r="12" fill="{SKIN}" stroke="{INK}" stroke-width="4"/></g>'
            f'<rect x="-48" y="-152" width="96" height="94" rx="38" fill="{shirt}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-30" y="-140" width="30" height="40" rx="14" fill="#fff" opacity=".25"/>'
            f'<g id="{p}-ar"><path d="M44,-132 L68,-86" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="70" cy="-82" r="12" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>{extra}</g>'
            f'<g id="{p}-head" transform="translate(0,-226)"><defs><radialGradient id="{p}-g" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff0dc"/><stop offset=".6" stop-color="{SKIN}"/><stop offset="1" stop-color="#e8a878"/></radialGradient></defs>'
            f'{hair}<circle r="86" fill="url(#{p}-g)" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="-52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/><ellipse cx="52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/>'
            f'<g id="{p}-eyes">{eye}</g><path id="{p}-mouth" d="{mouth}" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>{hat}</g></g>')

def label(x, y, txt, col="#fff", bg="#14202e", size=44, w=None, i=""):
    w = w or (len(txt) * size * 0.62 + 40)
    return (f'<g transform="translate({x},{y})"><g {f"id=\"{i}\"" if i else ""}><rect x="{-w/2}" y="{-size*0.8}" width="{w}" height="{size*1.35}" rx="16" fill="{bg}" stroke="{col}" stroke-width="4"/>'
            f'<text x="0" y="{size*0.28}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{txt}</text></g></g>')

def bg(top, bot): return f'<defs><linearGradient id="bg{top[1:]}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="1080" height="1100" fill="url(#bg{top[1:]})"/>'

def plane(i, x, y, s=1.0, body=PUR, tail=GOLD, rot=0):
    """เครื่องบินการ์ตูน (ไม่ใช่โลโก้จริง) หัวไปทางขวา"""
    # id อยู่ชั้นนอก (ไม่มี transform) เพื่อให้ GSAP x/y ไม่ทับตำแหน่ง
    return (f'<g id="{i}"><g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M-30,-6 L-80,-70 H-50 L20,-6Z" fill="{tail}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-150,0 Q-150,-30 -110,-30 H120 Q170,-30 175,0 Q170,30 120,30 H-110 Q-150,30 -150,0Z" fill="#f4f4f8" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-150,0 Q-150,-30 -110,-30 H-60 L-60,30 H-110 Q-150,30 -150,0Z" fill="{body}"/>'
            f'<path d="M-160,-4 L-196,-62 H-160 L-120,-20Z" fill="{body}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-40,14 L-90,84 H-56 L30,14Z" fill="{tail}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-40,8 H110" stroke="{body}" stroke-width="7"/>'
            + "".join(f'<circle cx="{cx}" cy="-10" r="6" fill="#4cc3ff" stroke="{INK}" stroke-width="2"/>' for cx in range(-30, 120, 26))
            + f'<path d="M140,-18 Q160,-16 166,-4 H140Z" fill="#4cc3ff" stroke="{INK}" stroke-width="3"/></g></g>')

def xmark(c="#ff4d4d"):
    return f'<circle r="44" fill="{c}" stroke="{INK}" stroke-width="6"/><path d="M-18,-18 L18,18 M18,-18 L-18,18" stroke="#fff" stroke-width="11" stroke-linecap="round"/>'
def check(c="#16a34a"):
    return f'<circle r="44" fill="{c}" stroke="{INK}" stroke-width="6"/><path d="M-20,2 L-6,18 L22,-16" fill="none" stroke="#fff" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'

def card(i, x, y, w, h, ic, txt, size=40, fill="#fff"):
    return (f'<g id="{i}" transform="translate({x},{y})"><g class="pp"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="28" fill="{fill}" stroke="{INK}" stroke-width="7"/>'
            f'<g transform="translate(0,{-h*0.12})">{ic}</g><text y="{h/2-30}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{INK}">{txt}</text></g></g>')

IC_USER = f'<circle cy="-26" r="26" fill="{SKIN}" stroke="{INK}" stroke-width="5"/><path d="M-44,40 Q-44,0 0,0 Q44,0 44,40Z" fill="#4cc3ff" stroke="{INK}" stroke-width="5"/>'
IC_CODE = f'<rect x="-62" y="-30" width="124" height="60" rx="10" fill="#ffe34c" stroke="{INK}" stroke-width="5"/><text y="14" text-anchor="middle" font-size="36" font-weight="800" fill="{INK}">PNR</text>'
IC_CAL = f'<rect x="-46" y="-40" width="92" height="84" rx="10" fill="#fff" stroke="{INK}" stroke-width="5"/><rect x="-46" y="-40" width="92" height="24" fill="#ff4d4d" stroke="{INK}" stroke-width="5"/>' + "".join(f'<rect x="{-30+c*22}" y="{-6+r*20}" width="14" height="12" fill="{INK}"/>' for c in range(4) for r in range(2))
IC_ROUTE = f'<circle cx="-46" cy="20" r="12" fill="#ff4d4d" stroke="{INK}" stroke-width="4"/><circle cx="46" cy="-20" r="12" fill="#16a34a" stroke="{INK}" stroke-width="4"/><path d="M-46,20 Q0,-50 46,-20" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="10 8"/>'
IC_SEAT = f'<path d="M-30,-44 V20 H34" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><rect x="-26" y="-6" width="56" height="26" rx="8" fill="{GOLD}" stroke="{INK}" stroke-width="5"/><path d="M-30,-44 V10" stroke="{PUR}" stroke-width="7" stroke-linecap="round"/>'
IC_MAIL = f'<rect x="-62" y="-40" width="124" height="80" rx="10" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="M-62,-40 L0,8 L62,-40" fill="none" stroke="{INK}" stroke-width="6"/>'
IC_PHONE = f'<rect x="-30" y="-56" width="60" height="112" rx="12" fill="#2c3e57" stroke="{INK}" stroke-width="6"/><rect x="-22" y="-42" width="44" height="74" rx="4" fill="#4cc3ff"/><circle cy="44" r="5" fill="#fff"/>'
IC_PASS = f'<rect x="-50" y="-62" width="100" height="124" rx="10" fill="#7a1f2e" stroke="{INK}" stroke-width="6"/><circle cy="-14" r="22" fill="none" stroke="{GOLD}" stroke-width="5"/><text y="40" text-anchor="middle" font-size="20" font-weight="800" fill="{GOLD}">XXXX</text>'

S = {}
# 0 ฮุก: สนามบิน เครื่องบินขึ้น เด็กถือตั๋ว ข้อมูลหลุดลอยออก
S[0] = (bg("#5aa9ff", "#d8eeff")
        + '<path d="M0,820 H1080 V1100 H0Z" fill="#6f7a86"/><path d="M0,900 H1080" stroke="#fff" stroke-width="10" stroke-dasharray="70 50"/>'
        + '<rect x="620" y="560" width="420" height="260" fill="#cfd8e2" stroke="#14202e" stroke-width="6"/><rect x="640" y="590" width="380" height="90" fill="#4cc3ff" opacity=".7"/><rect x="760" y="480" width="70" height="80" fill="#9aa7b4" stroke="#14202e" stroke-width="6"/><rect x="730" y="440" width="130" height="50" rx="10" fill="#4cc3ff" stroke="#14202e" stroke-width="6"/>'
        + plane("s0-plane", 300, 760, 1.0, rot=-12)
        + kid("k0", 200, 1000, 1.25, "#ff7a45", "o", extra='<g transform="translate(78,-96) rotate(-10)"><rect x="-10" y="-40" width="110" height="60" rx="8" fill="#fff" stroke="#14202e" stroke-width="5"/><rect x="-10" y="-40" width="110" height="18" fill="' + PUR + '"/><path d="M6,-6 H80 M6,8 H60" stroke="#14202e" stroke-width="4"/></g>')
        + label(470, 330, "ชื่อ", "#14202e", "#ffe34c", 40, 130, "s0-d0") + label(700, 250, "เส้นทางบิน", "#14202e", "#ffe34c", 40, 240, "s0-d1") + label(880, 360, "รหัสจอง", "#14202e", "#ffe34c", 40, 200, "s0-d2"))
# 1 ระบบจองตั๋ว กุญแจแตก + ไทม์ไลน์ 3 ปี
rack = "".join(f'<rect x="400" y="{360+j*95}" width="280" height="70" rx="10" fill="#2c3e57" stroke="#4cc3ff" stroke-width="4"/><circle id="s1-led{j}" cx="440" cy="{395+j*95}" r="10" fill="#4cff9a"/><path d="M480,{395+j*95} H640" stroke="#4cc3ff" stroke-width="5" stroke-dasharray="14 10"/>' for j in range(5))
S[1] = (bg("#162234", "#2c3e57") + '<rect x="370" y="330" width="340" height="510" rx="20" fill="#0e1622" stroke="#14202e" stroke-width="7"/>' + rack
        + '<g transform="translate(800,520)"><g id="s1-lock"><path d="M-40,-20 V-60 Q-40,-100 0,-100 Q40,-100 40,-60 V-20" fill="none" stroke="#d7dde6" stroke-width="16"/><rect x="-62" y="-24" width="124" height="104" rx="16" fill="' + GOLD + '" stroke="#14202e" stroke-width="7"/><circle cy="18" r="12" fill="#14202e"/>'
        + '<path id="s1-crack" d="M-20,-24 L6,10 L-12,34 L14,80" fill="none" stroke="#ff4d4d" stroke-width="8" stroke-linecap="round" pathLength="1"/></g></g>'
        + '<rect x="90" y="905" width="900" height="34" rx="17" fill="#0e1622" stroke="#fff" stroke-width="4"/><rect id="s1-bar" x="94" y="909" width="892" height="26" rx="13" fill="#ff4d4d"/>'
        + label(170, 980, "ส.ค. 66", "#fff", "#14202e", 34, 160) + label(910, 980, "ก.ย. 69", "#fff", "#14202e", 34, 160)
        + label(540, 240, "ระบบจองตั๋ว", "#14202e", "#ffe34c", 62, 460, "s1-lab"))
# 2 60,529 + ข้อมูล 5 อย่าง
S[2] = (bg("#fff3d0", "#ffe3a0")
        + '<text id="s2-num" x="540" y="420" text-anchor="middle" font-size="200" font-weight="800" fill="#ff4d4d" stroke="#14202e" stroke-width="10" paint-order="stroke fill">60,529</text>'
        + '<text x="540" y="490" text-anchor="middle" font-size="48" font-weight="800" fill="#14202e">รายการ</text>'
        + "".join(card(f"s2-c{k}", x, y, 290, 190, ic, t, 34) for k, (x, y, ic, t) in enumerate([(200, 640, IC_USER, "ชื่อ"), (540, 640, IC_CODE, "รหัสจอง"), (880, 640, IC_CAL, "วันเดินทาง"), (370, 860, IC_ROUTE, "เส้นทาง"), (710, 860, IC_SEAT, "ชั้นโดยสาร")])))
# 3 376 + อีเมล เบอร์ พาสปอร์ต
S[3] = (bg("#3a1520", "#7a2a3a")
        + '<text id="s3-num" x="540" y="430" text-anchor="middle" font-size="220" font-weight="800" fill="#ff4d4d" stroke="#fff" stroke-width="10" paint-order="stroke fill">376</text>'
        + '<text x="540" y="505" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">รายการ · อาจมีเพิ่ม</text>'
        + "".join(card(f"s3-c{k}", x, 760, 300, 330, ic, t, 40) for k, (x, ic, t) in enumerate([(200, IC_MAIL, "อีเมล"), (540, IC_PHONE, "เบอร์โทร"), (880, IC_PASS, "พาสปอร์ต")])))
# 4 บัตรเครดิตปลอดภัย
S[4] = (bg("#bff3c8", "#effff2")
        + plane("s4-plane", -200, 300, 0.7)
        + '<g id="s4-shield" transform="translate(600,620)"><path d="M0,-230 L190,-160 Q190,90 0,220 Q-190,90 -190,-160Z" fill="#16a34a" stroke="#14202e" stroke-width="8"/>'
        + '<rect x="-120" y="-90" width="240" height="150" rx="18" fill="#2c3e57" stroke="#fff" stroke-width="6"/><rect x="-120" y="-56" width="240" height="30" fill="#14202e"/><rect x="-96" y="0" width="50" height="36" rx="6" fill="' + GOLD + '"/>'
        + '<g id="s4-ok" transform="translate(120,120)">' + check("#4cff9a") + '</g></g>'
        + kid("k4", 190, 1000, 1.15, "#ff7a45", "smile")
        + label(540, 225, "บัตรเครดิต ไม่กระทบ", "#fff", "#16a34a", 54, 600, "s4-lab"))
# 5 หลายสายการบินโดน
cols = [(PUR, GOLD), ("#c8102e", "#fff"), ("#0b6e4f", "#d7dde6"), ("#003a70", "#ffcc00"), ("#2c3e57", "#ff7a45")]
ppos = [(270, 380), (810, 380), (230, 700), (850, 700), (540, 880)]
S[5] = (bg("#162234", "#2c3e57")
        + '<g transform="translate(540,560)"><rect x="-110" y="-130" width="220" height="260" rx="20" fill="#0e1622" stroke="#4cc3ff" stroke-width="6"/>' + "".join(f'<rect x="-80" y="{-100+j*62}" width="160" height="42" rx="8" fill="#2c3e57"/><circle cx="-56" cy="{-79+j*62}" r="8" fill="#ff4d4d"/>' for j in range(4)) + '</g>'
        + "".join(f'<path id="s5-l{k}" d="M540,560 L{x},{y}" stroke="#ff4d4d" stroke-width="6" stroke-dasharray="14 12" opacity="0"/>' for k, (x, y) in enumerate(ppos))
        + "".join(f'<g id="s5-p{k}" transform="translate({x},{y})"><g class="pp">{plane(f"s5-pl{k}", 0, 0, 0.62, b, t)}<g transform="translate(70,-60)"><circle r="30" fill="#ff4d4d" stroke="#fff" stroke-width="5"/><text y="14" text-anchor="middle" font-size="42" font-weight="800" fill="#fff">!</text></g></g></g>' for k, ((x, y), (b, t)) in enumerate(zip(ppos, cols)))
        + label(540, 225, "ไม่ใช่แค่การบินไทย", "#fff", "#c8102e", 56, 600, "s5-lab"))
# 6 มิจฉาชีพโทร/อีเมล
S[6] = (bg("#2a1e3a", "#4a2a5a")
        + '<g id="s6-phone" transform="translate(320,600)"><rect x="-150" y="-280" width="300" height="540" rx="40" fill="#14202e" stroke="#d7dde6" stroke-width="8"/><rect x="-128" y="-240" width="256" height="450" rx="16" fill="#2c3e57"/>'
        + '<text y="-150" text-anchor="middle" font-size="36" font-weight="800" fill="#fff">สายเข้า...</text><circle cy="-40" r="56" fill="#9aa7b4"/><text y="60" text-anchor="middle" font-size="34" font-weight="800" fill="#ffe34c">ฝ่ายสายการบิน?</text>'
        + '<circle cx="-60" cy="150" r="36" fill="#ff4d4d"/><circle cx="60" cy="150" r="36" fill="#16a34a"/></g>'
        + '<g id="s6-mail" transform="translate(780,430)"><g class="pp"><rect x="-230" y="-120" width="460" height="240" rx="22" fill="#fff" stroke="#14202e" stroke-width="7"/><text x="-200" y="-56" font-size="34" font-weight="800" fill="#14202e">คืนเงินค่าตั๋ว!</text>'
        + '<text x="-200" y="-6" font-size="28" font-weight="600" fill="#5a6676">รหัสจอง: ABC123</text><text x="-200" y="66" font-size="38" font-weight="800" fill="#1d6fe0" text-decoration="underline">คลิกที่นี่</text></g></g>'
        + '<g id="s6-warn" transform="translate(800,800)"><g class="pp"><path d="M0,-120 L130,100 H-130Z" fill="#ffd23f" stroke="#14202e" stroke-width="9" stroke-linejoin="round"/><text y="80" text-anchor="middle" font-size="150" font-weight="800" fill="#14202e">!</text></g></g>')
# 7 สามอย่า + ช่องทางทางการ
rows = [("ห้ามกดลิงก์", xmark()), ("ห้ามโอนเงิน", xmark()), ("ห้ามบอก OTP", xmark()), ("ติดต่อช่องทางทางการ", check())]
S[7] = (bg("#fff8e6", "#ffe9b8")
        + "".join(f'<g id="s7-r{k}" transform="translate(540,{280+k*175})"><g class="pp"><rect x="-430" y="-70" width="860" height="140" rx="34" fill="{"#fff" if k < 3 else "#dcfce7"}" stroke="#14202e" stroke-width="7"/><g transform="translate(-340,0)">{ic}</g>'
                  f'<text x="-270" y="16" font-size="{46 if k < 3 else 40}" font-weight="800" fill="#14202e">{t}</text></g></g>' for k, (t, ic) in enumerate(rows)))
# 8 ปิด แชร์
S[8] = (bg("#7cc6ff", "#e8f7ff") + plane("s8-plane", -250, 330, 0.75)
        + '<path d="M0,900 H1080 V1100 H0Z" fill="#6f7a86"/>' + kid("k8", 230, 1000, 1.4, "#ff7a45", "smile")
        + '<g id="s8-share" transform="translate(720,760)"><rect x="-260" y="-70" width="520" height="140" rx="70" fill="#16a34a" stroke="#fff" stroke-width="7"/><text y="22" text-anchor="middle" font-size="58" font-weight="800" fill="#fff">แชร์เตือนเพื่อน</text></g>')

# ---------- แผนที่ดาวเทียมจริง ----------
TX0, TY0, TZ, TW, TH = map(int, (V / "assets" / "thai-map-origin.txt").read_text().split())
MAPW, MAPH = TW * 256, TH * 256
def P(lon, lat):
    n = 2 ** TZ
    tx = (lon + 180) / 360 * n; ty = (1 - _m.asinh(_m.tan(_m.radians(lat))) / _m.pi) / 2 * n
    return round((tx - TX0) * 256), round((ty - TY0) * 256)
def pth(pts): return "M" + " L".join(f"{x},{y}" for x, y in (P(*q) for q in pts))
def ln(i, pts, col, w, dash=""):
    return f'<path class="ln" id="{i}" data-w="{w}" d="{pth(pts)}" pathLength="1" fill="none" stroke="{col}" stroke-linecap="round" stroke-linejoin="round"/>'
def mpin(i, lon, lat, txt="", ic="", col="#ff4d4d", r=26, dy=-60, fs=32, dx=0):
    x, y = P(lon, lat)
    lab = (f'<g transform="translate({dx},{dy})"><rect x="{-len(txt)*fs*0.34-18}" y="{-fs*0.8}" width="{len(txt)*fs*0.68+36}" height="{fs*1.5}" rx="12" fill="#14202e" stroke="{col}" stroke-width="3"/>'
           f'<text y="{fs*0.32}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="#fff">{txt}</text></g>') if txt else ""
    return f'<g class="pin" id="{i}" data-x="{x}" data-y="{y}"><circle class="pc" r="{r}" fill="{col}" stroke="#fff" stroke-width="5"/>{ic}{lab}</g>'
BKK = (100.75, 13.69)
CITY = [("m5-th", 100.6, 13.75, "ไทย 60,529", "#ff4d4d", -46, 0), ("m5-jp", 139.7, 35.7, "ญี่ปุ่น ~92,000", "#ff4d4d", 50, -60), ("m5-hk", 114.17, 22.3, "ฮ่องกง ~53,000", "#ff4d4d", -46, 0),
        ("m5-sg", 103.82, 1.35, "สิงคโปร์ ~46,000", "#ff4d4d", 50, 120), ("m5-kr", 126.98, 37.57, "เกาหลี 2 สาย", "#ffa94d", 0, -170), ("m5-my", 101.69, 3.14, "มาเลเซีย", "#ffa94d", -50, 70)]
HUB = (92.4, 24.0)
OV = {}
OV[0] = mpin("m0-p", *BKK, "สุวรรณภูมิ", "", "#ff4d4d", 16, -50)
OV[1] = mpin("m1-p", *BKK, "ระบบจองตั๋ว Amadeus", "", "#ffd23f", 16, -50)
OV[2] = mpin("m2-p", *BKK, "60,529 รายการ", "", "#ff4d4d", 22, -64, 44)
OV[3] = mpin("m3-p", *BKK, "376 รายการ · พาสปอร์ต", "", "#ff4d4d", 22, -64, 40)
OV[4] = "".join(ln(f"m4-{k}", [BKK, c], "#4cff9a", 5) for k, c in enumerate([(98.3, 7.9), (98.97, 18.77), (102.79, 17.39), (100.6, 7.0), (104.9, 11.55)])) + mpin("m4-p", *BKK, "บินปกติ", "", "#16a34a", 16, -50)
OV[5] = ("".join(ln(f"m5-l{k}", [HUB, (lon, lat)], "#ff4d4d", 4) for k, (_, lon, lat, *_r) in enumerate(CITY))
         + mpin("m5-hub", *HUB, "ระบบ Amadeus", "", "#ffd23f", 16, -50, 30, 120)
         + "".join(mpin(i, lon, lat, t, "", c, 14, dy, 30, dx) for i, lon, lat, t, c, dy, dx in CITY))
OV[6] = mpin("m6-p", 100.52, 13.75, "ระวังมิจฉาชีพ", "", "#ff4d4d", 18, -54, 36)
OV[7] = mpin("m7-p", *BKK, "ติดต่อช่องทางทางการ", "", "#16a34a", 16, -50)
OV[8] = mpin("m8-p", *BKK, "การบินไทย", "", "#d4a62a", 16, -50)
OVHTML = "".join(f'<g id="ov{i}" style="opacity:0">{OV[i]}</g>' for i in range(N))
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/thai-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">{OVHTML}</svg></div>')
# กล้อง (lon, lat, scale) ต่อฉาก; ฉาก 5 ซูมออกทั้งเอเชีย (ใช้ fy ตามที่ตั้ง ไม่ clamp)
FOC = [(100.75, 13.9, 2.4), (100.75, 14.3, 1.4), (100.9, 13.4, 0.95), (100.9, 13.4, 1.05), (100.9, 13.4, 0.9), (118.5, 24.4, 0.205), (100.55, 13.9, 2.0), (100.9, 13.4, 1.0), (100.9, 14.4, 0.9)]
CAM = [[*P(a, b), c] for a, b, c in FOC]
# ฉาก 5: ภาพกว้างพอดีจอ 1080 (s=1080/MAPW) เลื่อนให้สิงคโปร์อยู่เหนือคำบรรยาย (~y 960)
_s5 = round(1080 / MAPW, 4); CAM[5] = [MAPW / 2, P(103.82, 1.35)[1] - (960 - 660) / _s5, _s5]

SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515">{S[i]}</svg>' for i in range(N))
TAGS = ["ข้อมูลผู้โดยสาร · <r>ถูกเข้าถึง</r>", "ระบบจองตั๋ว · <r>โดนเจาะ 3 ปี</r>", "<r>60,529</r> รายการ", "<r>376</r> รายการ · พาสปอร์ต", "บัตรเครดิต · <g>ไม่กระทบ</g>",
        "", "ระวัง · <r>มิจฉาชีพ</r>", "3 ข้อ · <r>ห้ามทำ</r>", "แชร์ · <r>เตือนกัน</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(TAGS))

JS = r'''
      for (var i = 0; i < N; i++) {
        var s = SC[i], e = SCE[i];
        tl.set("#sc" + i, { opacity: 1 }, s); tl.set("#sc" + i, { opacity: 0 }, e);
        if (i > 0) tl.fromTo("#sc" + i, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.45, ease: "power2.out", immediateRender: false }, s);
        tl.to("#sc" + i, { scale: 1.05, duration: Math.max(0.5, e - s), ease: "none", transformOrigin: "50% 60%" }, s + 0.4);
        if (i > 0) tl.fromTo("#t" + i, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, s + 0.05);
        if (i < N - 1) tl.set("#t" + i, { opacity: 0 }, e - 0.05);
        var kk = document.querySelectorAll("#sc" + i + " g[id^=\"k\"]");
        for (var q = 0; q < kk.length; q++) if (/^k\d+$/.test(kk[q].id)) tl.fromTo("#" + kk[q].id + "-head", { rotation: -4, transformOrigin: "50% 100%" }, { rotation: 4, duration: 0.7, yoyo: true, repeat: Math.ceil((e - s) / 0.7), ease: "sine.inOut", immediateRender: false }, s);
      }
      var at = function (i, f) { return SC[i] + f * (SCE[i] - SC[i]); };
      var pop = function (sel, t) { tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2.5)", immediateRender: false }, t); };

      // ---- แผนที่จริง (กล้องซูมต่อฉาก) ----
      var plane = document.getElementById("mapplane"), CY = 660, cam = { fx: D.CAM[0][0], fy: D.CAM[0][1], s: D.CAM[0][2] };
      function clamp(v, lo, hi) { return lo <= hi ? Math.min(Math.max(v, lo), hi) : v; }
      function applyCam() {
        var MW = D.MAPW, MH = D.MAPH; var fx = clamp(cam.fx, 540 / cam.s, MW - 540 / cam.s), fy = clamp(cam.fy, CY / cam.s, MH - (1920 - CY) / cam.s);
        plane.style.transform = "translate(" + (540 - fx * cam.s) + "px," + (CY - fy * cam.s) + "px) scale(" + cam.s + ")";
        var pins = document.querySelectorAll(".pin"); for (var q = 0; q < pins.length; q++) { var el = pins[q]; el.setAttribute("transform", "translate(" + el.dataset.x + "," + el.dataset.y + ") scale(" + (1 / cam.s).toFixed(4) + ")"); }
        var lns = document.querySelectorAll(".ln"); for (var q2 = 0; q2 < lns.length; q2++) lns[q2].setAttribute("stroke-width", (lns[q2].dataset.w / cam.s).toFixed(2));
      }
      applyCam();
      for (var i = 0; i < N; i++) {
        var c = D.CAM[i];
        tl.set("#ov" + i, { opacity: 1 }, SC[i]); tl.set("#ov" + i, { opacity: 0 }, SCE[i]);
        tl.to(cam, { fx: c[0], fy: c[1], s: c[2], duration: i === 0 ? 0.01 : (i === 5 || i === 6 ? 1.6 : 1.2), ease: "power2.inOut", onUpdate: applyCam }, i === 0 ? 0 : SC[i] - 0.1);
        if (i !== 5) tl.to(cam, { s: c[2] * 1.08, duration: Math.max(0.5, SCE[i] - SC[i] - 1.7), ease: "none", onUpdate: applyCam }, SC[i] + 1.6);
      }
      // ชีพจรหมุด
      ["#m0-p", "#m2-p", "#m3-p", "#m6-p"].forEach(function (id, k) { var ii = [0, 2, 3, 6][k]; tl.fromTo(id + " .pc", { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.6, duration: 0.5, yoyo: true, repeat: Math.ceil((SCE[ii] - SC[ii]) / 0.5), ease: "sine.inOut", immediateRender: false }, SC[ii]); });
      for (var r4 = 0; r4 < 5; r4++) { tl.set("#m4-" + r4, { strokeDasharray: 1, strokeDashoffset: 1 }, 0); tl.to("#m4-" + r4, { strokeDashoffset: 0, duration: 1.0, ease: "power1.inOut" }, SC[4] + 1.0 + r4 * 0.25); }
      // ฉาก 5 เส้นเรืองแดงจากระบบไปทุกเมือง แล้วหมุดเด้ง
      var cities = ["m5-th", "m5-jp", "m5-hk", "m5-sg", "m5-kr", "m5-my"];
      tl.fromTo("#m5-hub", { opacity: 0 }, { opacity: 1, duration: 0.4, immediateRender: false }, SC[5] + 1.3);
      cities.forEach(function (id, k) {
        tl.set("#m5-l" + k, { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
        tl.to("#m5-l" + k, { strokeDashoffset: 0, duration: 0.8, ease: "power1.inOut" }, SC[5] + 1.6 + k * 0.7);
        tl.fromTo("#" + id, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, SC[5] + 2.3 + k * 0.7);
      });

      // 0 ฮุก: เครื่องบินขึ้น + ข้อมูลลอยออกจากตั๋ว
      tl.fromTo("#s0-plane", { x: 0, y: 0 }, { x: 760, y: -420, duration: 3.2, ease: "power1.in" }, 0.2);
      for (var d = 0; d < 3; d++) tl.fromTo("#s0-d" + d, { x: -260 + d * -80, y: 420 - d * 40, opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { x: 0, y: 0, opacity: 1, scale: 1, duration: 0.7, ease: "power2.out", immediateRender: false }, 1.6 + d * 0.5);
      for (var d2 = 0; d2 < 3; d2++) tl.to("#s0-d" + d2, { x: 300, y: -260, opacity: 0, duration: 0.9, ease: "power2.in" }, SCE[0] - 1.4 + d2 * 0.15);
      tl.fromTo("#k0-ar", { rotation: 0, transformOrigin: "44px -132px" }, { rotation: -30, duration: 0.5, ease: "power2.out", immediateRender: false }, 1.0);
      // 1 กุญแจแตก + ไฟแดงกระพริบ + แถบเวลา
      tl.set("#s1-crack", { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
      tl.to("#s1-crack", { strokeDashoffset: 0, duration: 0.5, ease: "power3.in" }, SC[1] + 1.4);
      tl.fromTo("#s1-lock", { x: -8 }, { x: 8, duration: 0.05, yoyo: true, repeat: 7, immediateRender: false }, SC[1] + 1.9);
      for (var lj = 0; lj < 5; lj++) tl.to("#s1-led" + lj, { fill: "#ff4d4d", duration: 0.1 }, SC[1] + 2.0 + lj * 0.12);
      tl.fromTo("#s1-bar", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 3.6, ease: "power1.inOut", immediateRender: false }, at(1, 0.45));
      tl.fromTo("#s1-lab", { scale: 0.5, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, SC[1] + 0.3);
      // 2 ตัวเลขตบ + การ์ด 5 ใบ
      var cnt = { v: 0 }, num = document.getElementById("s2-num");
      tl.to(cnt, { v: 60529, duration: 1.4, ease: "power2.out", onUpdate: function () { num.textContent = Math.round(cnt.v).toLocaleString("en-US"); } }, SC[2] + 0.4);
      tl.fromTo("#s2-num", { scale: 1.3, transformOrigin: "540px 380px" }, { scale: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }, SC[2] + 1.8);
      for (var c2 = 0; c2 < 5; c2++) pop("#s2-c" + c2 + " .pp", at(2, 0.42) + c2 * 0.55);
      // 3 376 + การ์ดเตือน
      tl.fromTo("#s3-num", { scale: 2.2, opacity: 0, transformOrigin: "540px 360px" }, { scale: 1, opacity: 1, duration: 0.35, ease: "power3.in", immediateRender: false }, SC[3] + 0.3);
      for (var c3 = 0; c3 < 3; c3++) pop("#s3-c" + c3 + " .pp", at(3, 0.35) + c3 * 0.7);
      tl.fromTo("#s3-c2 .pp", { rotation: -4, transformOrigin: "0px 0px" }, { rotation: 4, duration: 0.12, yoyo: true, repeat: 9, immediateRender: false }, at(3, 0.35) + 2.2);
      // 4 โล่ + เครื่องบินผ่าน
      tl.fromTo("#s4-shield", { scale: 0.3, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2)", immediateRender: false }, SC[4] + 0.3);
      pop("#s4-ok", at(4, 0.4));
      tl.fromTo("#s4-plane", { x: 0 }, { x: 1500, duration: SCE[4] - SC[4], ease: "none", immediateRender: false }, SC[4]);
      tl.fromTo("#s4-lab", { scale: 0.5, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, SC[4] + 0.2);
      // 5 เครื่องบินหลายสายโดน
      for (var p5 = 0; p5 < 5; p5++) { pop("#s5-p" + p5 + " .pp", SC[5] + 1.5 + p5 * 0.7); tl.fromTo("#s5-l" + p5, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, SC[5] + 1.4 + p5 * 0.7); }
      tl.fromTo("#s5-lab", { scale: 0.5, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, SC[5] + 0.2);
      // 6 มือถือสั่น + อีเมล + ป้ายเตือน
      tl.fromTo("#s6-phone", { rotation: -3, transformOrigin: "0px 0px" }, { rotation: 3, duration: 0.06, yoyo: true, repeat: 30, immediateRender: false }, SC[6] + 0.3);
      pop("#s6-mail .pp", at(6, 0.35)); pop("#s6-warn .pp", at(6, 0.7));
      tl.fromTo("#s6-warn .pp", { scale: 1 }, { scale: 1.12, duration: 0.3, yoyo: true, repeat: 7, immediateRender: false }, at(6, 0.7) + 0.5);
      // 7 สามอย่า (ประทับ) ตามคำพูด
      var t7 = [0.04, 0.2, 0.36, 0.6];
      for (var r7 = 0; r7 < 4; r7++) tl.fromTo("#s7-r" + r7 + " .pp", { scale: 1.8, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, at(7, t7[r7]));
      // 8 เครื่องบิน + ปุ่มแชร์
      tl.fromTo("#s8-plane", { x: 0, y: 0 }, { x: 1600, y: -120, duration: SCE[8] - SC[8] + 0.5, ease: "none", immediateRender: false }, SC[8]);
      tl.fromTo("#s8-share", { scale: 0.3, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2.5)", immediateRender: false }, SC[8] + 0.5);
      tl.fromTo("#s8-share", { scale: 1 }, { scale: 1.08, duration: 0.4, yoyo: true, repeat: 5, immediateRender: false, transformOrigin: "0px 0px" }, SC[8] + 1.0);
'''
DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, TOTAL=TOTAL, CAM=CAM, MAPW=MAPW, MAPH=MAPH)
tpl = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%SCENES%%": SCENES, "%%LOW%%": "", "%%MAP%%": MAPHTML, "%%TAGS%%": tags_html, "%%SCENEJS%%": JS, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    tpl = tpl.replace(k, v)
(V / "index.html").write_text(tpl, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
