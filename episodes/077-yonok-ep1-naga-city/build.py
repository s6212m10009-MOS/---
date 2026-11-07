"""ตอน 077 เมืองล่มในคืนเดียว EP1 พญานาคสร้างเมือง — คลิปเต็ม (ฮุกจาก build_hook.py + ฉาก 2–8)
แผนที่ดาวเทียมภาคเหนือ z9 ย้อมแผนที่โบราณโทนมรกต + น้องกกชุดล้านนาโบราณในกรอบฉาก
python build.py -> video/index.html (ต้องมี video/timing_gm.json, video/audio_gm/NN.json จาก make_voice_el.py)"""
import json, re, math as _m
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L, TEMPO = T["total"], T["lines"], T.get("tempo", 1.0)
N = len(L)
SC = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
INK, SKIN, SEAL, GOLD, PAPER = "#1c1a0c", "#ffd9b0", "#b3261e", "#e8b23a", "#e9e2bd"
SHAN, MON = "#2e8b57", "#2c5fb3"
NAGA, NAGA_D, NAGA_B = "#1f9a63", "#0b4a2e", "#c8f0a8"
CHS = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]
def W(i, word):
    t = L[i]["text"]; k = t.find(word); assert k >= 0, (i, word)
    return round(L[i]["start"] + CHS[i][k]["t"] / TEMPO, 2)
END0 = round(L[0]["start"] + (CHS[0][-1]["t"] + CHS[0][-1]["d"]) / TEMPO, 2)
K = dict(sink=W(0, "จมหาย"), night0=W(0, "ในคืนเดียว"), notman=W(0, "ไม่ใช่คน"), naga=W(0, "พญานาค"), end=END0,
         prince=W(1, "เจ้าชาย"), south=W(1, "พาผู้คน"), forest=W(1, "ข้ามป่า"), newc=W(1, "หาที่"),
         mekong=W(2, "ริมแม่น้ำโขง"), rich=W(2, "ผืนดิน"), thick=W(2, "แต่ป่า"), year=W(2, "ต้องใช้เวลา"),
         night=W(3, "คืนนั้น"), man=W(3, "มีชาย"), naga3=W(3, "พญานาค"), name=W(3, "ชื่อพันธุ"), help=W(3, "และจะช่วย"),
         snake=W(4, "กลายร่าง"), coil=W(4, "เลื้อยวน"), plow=W(4, "ตัวไถ"), moat=W(4, "ดินแยก"), onenight=W(4, "เสร็จใน"),
         name5=W(5, "เวียงโยนก"), built=W(5, "เมืองที่นาค"), long=W(5, "รุ่งเรือง"),
         warn=W(6, "ฝากไว้"), sila=W(6, "ศีลธรรม"), decay=W(6, "ถ้าวันไหน"), fall=W(6, "เมืองก็จะ"),
         later=W(7, "หลายร้อยปี"), eel=W(7, "ปลาไหลเผือก"), palm=W(7, "ยาวเท่า"), start=W(7, "แล้วเรื่อง"),
         ep2=W(7, "EP2"), follow=W(7, "กดติดตาม"), eat=W(7, "ถ้าเป็นคุณ"), cmt=W(7, "คอมเมนต์"))

# ---------- ซับ ----------
HI = (r"(จมหาย\S*|คืนเดียว\S*|พญานาค!?|ไม่ใช่คน|สิงหนวัติ|แม่น้ำโขง|เป็นปี|พันธุนาคราช|งูยักษ์|คูเมือง|เวียงโยนกนาคพันธุ์|หลายร้อยปี|"
      r"ศีลธรรม|อยู่ไม่ได้|ปลาไหลเผือก|ต้นตาล!?|EP2|กดติดตาม\S*|คอมเมนต์\S*)")
CAPS = []
for i, ln_ in enumerate(L):
    chars, text = CHS[i], ln_["text"]; assert len(chars) == len(text), (i, len(chars), len(text))
    words, pos = [], 0
    for w in text.split(" "): words.append((w, pos)); pos += len(w) + 1
    chunks, cur = [], None
    for w, p in words:
        if cur and len(cur[0]) + len(w) <= 24: cur = (cur[0] + " " + w, cur[1], p + len(w) - 1)
        else:
            if cur: chunks.append(cur)
            cur = (w, p, p + len(w) - 1)
    chunks.append(cur)
    for k, (s, a, b) in enumerate(chunks):
        t0 = ln_["start"] + chars[a]["t"] / TEMPO
        t1 = ln_["start"] + (chars[chunks[k + 1][1]]["t"] if k + 1 < len(chunks) else chars[b]["t"] + chars[b]["d"] + 0.2) / TEMPO
        last = k + 1 == len(chunks)
        CAPS.append([re.sub(HI, r"<y>\1</y>", s), round(0 if (i == 0 and k == 0) else t0, 2),
                     round((SCE[i] - 0.05 if i < N - 1 else TOTAL) if last else t1, 2)])

exec((HERE / "_helpers_chars.py").read_text(encoding="utf-8"))

# ---------- ตัวละคร ----------
def lanna(p, x, y, s, face="o", extra="", left=""):
    return chibi(p, x, y, s, top="#1f2a44", pants="#1f2a44", style="long", hat="turban", belt="#c0392b", face=face, extra=extra, left=left)
def villager(p, x, y, s, top, face="o", extra="", pants="#3a2a1a", style="long"):
    return chibi(p, x, y, s, top=top, pants=pants, style=style, hat="", belt="#8a5a2a", face=face, extra=extra)
def prince(p, x, y, s, face="smile"):
    return chibi(p, x, y, s, top="#f1c40f", sash="#c0392b", pants="#8e2a2a", style="sarong", hat="crown", belt="#c0392b", face=face)
BASKET = '<g transform="translate(70,-70)"><path d="M-40,-50 H40 L30,10 H-30Z" fill="#c9a24a" stroke="#14202e" stroke-width="5"/><path d="M-36,-30 H36 M-32,-10 H32" stroke="#8a6a2a" stroke-width="4"/><circle cx="-14" cy="-58" r="14" fill="#e74c3c"/><circle cx="12" cy="-60" r="14" fill="#f39c12"/></g>'
HOE = '<path d="M70,-82 L110,-250" stroke="#7a4a1a" stroke-width="10" stroke-linecap="round"/><path d="M96,-250 L150,-232 L140,-210 L104,-226Z" fill="#9aa4ac" stroke="#14202e" stroke-width="4"/>'
SPEAR = '<path d="M74,-200 L64,40" stroke="#5a3a1a" stroke-width="8"/><path d="M74,-200 l-12,30 l24,0Z" fill="#cfd6dc" stroke="#14202e" stroke-width="3"/>'
POINT_UP = '<path d="M70,-82 L90,-170" stroke="#14202e" stroke-width="12" stroke-linecap="round"/>'
def horse(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g class="hz"><ellipse cx="0" cy="-150" rx="140" ry="56" fill="#8a5a2a" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M100,-180 L170,-290 L230,-276 L222,-246 L170,-228 L140,-150Z" fill="#8a5a2a" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M170,-290 Q150,-250 120,-200" stroke="#3a2010" stroke-width="16" fill="none"/><circle cx="200" cy="-268" r="6" fill="{INK}"/>'
            f'<path d="M-130,-170 Q-210,-150 -200,-80" stroke="#3a2010" stroke-width="18" fill="none" stroke-linecap="round"/>'
            + "".join(f'<rect x="{lx}" y="-112" width="24" height="112" rx="9" fill="#7a4a1a" stroke="{INK}" stroke-width="5"/>' for lx in (-110, -64, 56, 96))
            + f'<path d="M-60,-200 Q0,-216 60,-200 L50,-140 H-50Z" fill="#c0392b" stroke="{INK}" stroke-width="5"/></g></g>')
def tree(x, y, s=1.0, col="#1e5a32"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-12,0 V-120 H12 V0Z" fill="#5a3a1a" stroke="{INK}" stroke-width="4"/>'
            f'<circle cy="-170" r="90" fill="{col}" stroke="{INK}" stroke-width="5"/><circle cx="-60" cy="-120" r="60" fill="{col}" stroke="{INK}" stroke-width="5"/><circle cx="60" cy="-120" r="60" fill="{col}" stroke="{INK}" stroke-width="5"/></g>')
def palm(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-10,0 Q-20,-200 0,-420 L16,-420 Q0,-200 12,0Z" fill="#8a6a3a" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M8,-420 Q{dx * .6:.0f},{-470 - abs(dx) * .1:.0f} {dx},{-400 + abs(dx) * .3:.0f}" stroke="#2e7a3a" stroke-width="22" fill="none" stroke-linecap="round"/>' for dx in (-150, -90, 90, 150, -30, 40))
            + '</g>')
def lroof(x, y, s=1.0, col="#7a3a1a"):  # หลังคาล้านนา
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-120" width="240" height="120" fill="#d9b779" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-160,-110 L-80,-200 L80,-200 L160,-110Z" fill="{col}" stroke="{INK}" stroke-width="6"/><path d="M-110,-190 L0,-270 L110,-190Z" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M0,-270 q-6,-40 10,-62" stroke="{GOLD}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M-160,-110 q-26,-24 -14,-54 M160,-110 q26,-24 14,-54" stroke="{GOLD}" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
def chedi(x, y, s=1.0, col="#e0b048"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,0 V-50 H80 V0Z M-60,-50 V-90 H60 V-50Z" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-50,-90 Q-56,-190 0,-230 Q56,-190 50,-90Z" fill="{col}" stroke="{INK}" stroke-width="5"/><path d="M0,-230 L-10,-330 L10,-330Z M0,-330 V-370" fill="{col}" stroke="{INK}" stroke-width="5"/></g>')
def flame(i, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g {f"id=\"{i}\"" if i else ""} class="fl">'
            f'<path d="M0,0 C-60,-10 -70,-90 -20,-150 C-24,-100 0,-90 4,-120 C20,-80 70,-70 40,-10 Z" fill="#ff7a1a" stroke="#7a2a06" stroke-width="4"/>'
            f'<path d="M0,-6 C-30,-14 -34,-60 -8,-92 C-6,-64 14,-60 16,-80 C30,-50 36,-30 18,-8 Z" fill="#ffd23f"/></g></g>')
def sky(i, a, b, c):
    return (f'<defs><linearGradient id="sky{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>'
            f'<rect y="100" width="1080" height="1000" fill="url(#sky{i})"/>')
def bubble(i, x, y, txt, fs=110, col="#ffd23f"):
    return f'<g transform="translate({x},{y})"><g id="{i}" style="opacity:0"><text text-anchor="middle" font-size="{fs}" font-weight="800" fill="{col}" stroke="#08201a" stroke-width="10" paint-order="stroke">{txt}</text></g></g>'
def stars(n=26, seed=0):
    return "".join(f'<circle class="tw" cx="{(k * 151 + seed) % 1080}" cy="{160 + (k * 67 + seed) % 360}" r="{2 + k % 3}" fill="#fff8d8"/>' for k in range(n))
MOON = '<circle cx="220" cy="300" r="140" fill="url(#moonG)"/><circle cx="220" cy="300" r="56" fill="#fff6d0"/>'
MOONDEF = '<defs><radialGradient id="moonG"><stop offset="0" stop-color="#fff8d8"/><stop offset=".6" stop-color="#fff2b0" stop-opacity=".5"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></radialGradient></defs>'
def naga_head_svg(i, x, y, s=1.0, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx},{s})"><g id="{i}">'
            f'<path d="M-60,260 C-80,140 -20,40 50,0 C110,-30 170,0 180,60 L200,260Z" fill="{NAGA}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-30,260 C-40,160 0,80 50,40" stroke="{NAGA_B}" stroke-width="22" fill="none" opacity=".8"/>'
            f'<path d="M0,20 q-30,-90 20,-150 q0,60 30,70 q10,-70 60,-90 q-16,60 10,90 q40,-50 90,-40 q-50,40 -50,90" fill="{GOLD}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M20,40 Q-10,0 -40,10 Q-80,30 -50,60 Q-20,70 20,60Z" fill="{NAGA}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-38,52 l8,22 l8,-20 M-14,58 l6,18 l8,-18" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<g class="neye"><ellipse cx="50" cy="30" rx="20" ry="14" fill="#ffe066" stroke="{INK}" stroke-width="5"/><ellipse cx="52" cy="30" rx="5" ry="12" fill="#14202e"/></g>'
            + "".join(f'<path d="M{80 + (k % 3) * 30},{100 + (k // 3) * 46} q14,-18 28,0" stroke="{NAGA_D}" stroke-width="5" fill="none"/>' for k in range(9))
            + '</g></g>')

S = {}
# 0 ฮุก: ริมหนองน้ำยามค่ำ ยอดวัดโผล่น้ำ หัวนาคโผล่
ripples = "".join(f'<ellipse class="rp" cx="700" cy="842" rx="{60 + k * 70}" ry="{12 + k * 14}" fill="none" stroke="#bfeee0" stroke-width="4" opacity="0"/>' for k in range(4))
roof0 = ('<g id="s0-roof"><path d="M560,850 L640,760 L760,760 L840,850Z" fill="#7a3a1a" stroke="' + INK + '" stroke-width="6"/>'
         '<path d="M600,770 L700,690 L800,770Z" fill="#8e4a20" stroke="' + INK + '" stroke-width="6"/>'
         '<path d="M700,690 q-6,-40 10,-62" stroke="#e8b23a" stroke-width="9" fill="none" stroke-linecap="round"/>'
         '<path d="M560,850 q-26,-24 -14,-54 M840,850 q26,-24 14,-54" stroke="#e8b23a" stroke-width="8" fill="none" stroke-linecap="round"/>'
         '<path d="M900,850 L900,760 Q920,720 930,640 L936,560 L942,640 Q952,720 972,760 L972,850Z" fill="#c9a24a" stroke="' + INK + '" stroke-width="6"/></g>')
WATERDEF = '<defs><linearGradient id="wat0" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f5a5a"/><stop offset="1" stop-color="#0a2a2e"/></linearGradient></defs>'
S[0] = (sky(0, "#06141a", "#0f3a3a", "#2f6a5a") + MOONDEF + WATERDEF + stars() + MOON
        + '<path d="M0,700 L160,560 L300,650 L480,520 L660,640 L820,540 L1080,680 L1080,760 L0,760Z" fill="#0b2626" opacity=".9"/>'
        + '<rect x="0" y="740" width="1080" height="360" fill="url(#wat0)"/>'
        + '<path d="M80,800 q100,10 200,0 M420,900 q120,12 240,0 M120,960 q160,10 300,0" stroke="#7fd6c0" stroke-width="4" fill="none" opacity=".45"/>'
        + roof0 + ripples + '<g id="s0-ng">' + naga_head_svg("s0-naga", 750, 760, 1.0) + '</g>'
        + '<path d="M0,900 Q200,860 420,920 L420,1100 L0,1100Z" fill="#2a3a1a" stroke="' + INK + '" stroke-width="6"/>'
        + '<g id="k0j">' + lanna("k0", 220, 1000, 1.3) + '</g>'
        + bubble("s0-ex", 420, 560, "!!", 150))
# 1 ขบวนอพยพ: เจ้าชายบนหลังม้า ชาวบ้านเดินตาม ข้ามป่าข้ามเขา
S[1] = (sky(1, "#9fd3e6", "#d6eccf", "#eaf3d0")
        + '<path d="M0,640 L180,420 L340,560 L520,360 L700,540 L880,400 L1080,600 V1000 H0Z" fill="#5e8f5a" stroke="' + INK + '" stroke-width="5"/>'
        + '<path d="M0,760 L240,560 L460,720 L700,600 L1080,780 V1000 H0Z" fill="#3f7a46" stroke="' + INK + '" stroke-width="5"/>'
        + tree(90, 960, .8) + tree(980, 960, .9, "#2a6a3a")
        + '<path d="M0,940 Q540,900 1080,950 V1100 H0Z" fill="#a9845a" stroke="' + INK + '" stroke-width="5"/>'
        + '<g id="s1-pr">' + horse(660, 1010, .8) + prince("p1", 650, 880, .7) + '</g>'
        + '<g id="s1-folk">' + villager("v1a", 120, 1010, .62, "#7a5a3a", "o", SPEAR) + lanna("k1", 320, 1010, .8, "smile", BASKET) + '</g>'
        + bubble("s1-go", 540, 360, "ลงใต้!", 96, "#fff7e6"))
# 2 ริมโขง ป่ารก: น้องกกถือจอบมองป่า "เป็นปี?!"
S[2] = (sky(2, "#cfe8d8", "#e8f0c8", "#f2ecc0")
        + '<rect x="0" y="560" width="1080" height="180" fill="#5f9aa8"/><path d="M60,620 q80,-10 160,0 M480,680 q100,10 200,0 M800,610 q80,-8 160,0" stroke="#d8f4f0" stroke-width="5" fill="none"/>'
        + '<path d="M0,730 H1080 V1100 H0Z" fill="#6a7a3a"/>'
        + '<g id="s2-jg">' + "".join(tree(x, y, s, c) for x, y, s, c in [(520, 900, 1.0, "#1e5a32"), (700, 930, 1.2, "#164a2a"), (880, 900, 1.0, "#1e5a32"), (1020, 940, 1.1, "#164a2a"),
                                                                       (600, 1010, .9, "#2a6a3a"), (800, 1020, 1.0, "#1e5a32"), (980, 1030, .9, "#2a6a3a")]) + '</g>'
        + '<g id="s2-kid">' + lanna("k2", 260, 1010, 1.05, "sad", HOE) + '</g>'
        + '<g id="s2-sw" style="opacity:0"><path d="M340,690 q-10,22 0,30 q10,-8 0,-30Z" fill="#8fd8ff" stroke="#14202e" stroke-width="3"/></g>'
        + bubble("s2-yr", 330, 470, "เป็นปี?!", 100, "#fff7e6"))
# 3 คืนนั้น ชายแปลกหน้าชุดขาว (เงาหางนาคด้านหลัง) กองไฟ น้องกกแอบ
TAIL = (f'<g id="s3-tail" style="opacity:0"><path d="M900,1000 C1060,900 1040,700 900,640 C800,600 760,520 820,440" stroke="{INK}" stroke-width="64" fill="none" stroke-linecap="round" opacity=".9"/>'
        f'<path d="M900,1000 C1060,900 1040,700 900,640 C800,600 760,520 820,440" stroke="{NAGA}" stroke-width="50" fill="none" stroke-linecap="round" opacity=".8"/>'
        f'<path d="M900,1000 C1060,900 1040,700 900,640 C800,600 760,520 820,440" stroke="{GOLD}" stroke-width="10" fill="none" stroke-dasharray="14 22" opacity=".9"/></g>')
S[3] = (sky(3, "#04101a", "#0b2a30", "#173f3a") + MOONDEF + stars(30, 40) + MOON
        + '<path d="M0,760 L200,620 L420,720 L640,600 L880,700 L1080,640 V800 H0Z" fill="#081e1e"/>'
        + '<path d="M0,800 H1080 V1100 H0Z" fill="#1f2a14"/>' + TAIL
        + '<g id="s3-man">' + chibi("m3", 760, 1010, 1.0, top="#f4f4ec", pants="#e8e8dc", style="long", hat="", belt=GOLD, face="smile") + '</g>'
        + '<g opacity=".9">' + flame("", 500, 1000, 1.3) + flame("", 540, 1005, .9) + '</g><path d="M430,1000 L580,1010 M450,1012 L590,996" stroke="#5a3a1a" stroke-width="14" stroke-linecap="round"/>'
        + '<g id="s3-kid">' + lanna("k3", 200, 1010, .95, "o") + '</g><path d="M60,1010 Q120,880 300,900 Q340,940 330,1010Z" fill="#3a4a2a" stroke="' + INK + '" stroke-width="5"/>'
        + bubble("s3-ex", 230, 470, "พญานาค!?", 92, "#7dffb0"))
# 4 นาคไถดิน: ดินแยก น้ำทะลัก ลำตัวนาคผ่าน น้องกกกระโดดหลบ
S[4] = (sky(4, "#06141a", "#0f3030", "#1f4a3a") + stars(20, 90)
        + '<path d="M0,700 H1080 V1100 H0Z" fill="#6a4a2a" stroke="' + INK + '" stroke-width="5"/>'
        + f'<path id="s4-crack" d="M0,860 Q200,800 400,880 T760,850 T1080,880" pathLength="1" stroke="#1a0e06" stroke-width="40" fill="none" stroke-linecap="round"/>'
        + f'<path id="s4-water" d="M0,860 Q200,800 400,880 T760,850 T1080,880" pathLength="1" stroke="#4fb3c8" stroke-width="26" fill="none" stroke-linecap="round"/>'
        + '<g id="s4-spl" style="opacity:0">' + "".join(f'<path d="M{x},860 q-20,-80 -50,-110 M{x},860 q20,-90 50,-120" stroke="#bff0ff" stroke-width="10" fill="none" stroke-linecap="round"/>' for x in (260, 560, 860)) + '</g>'
        + f'<g id="s4-body"><path d="M-400,600 C-200,420 0,780 200,600 S600,420 800,600" stroke="{INK}" stroke-width="110" fill="none" stroke-linecap="round"/>'
          f'<path d="M-400,600 C-200,420 0,780 200,600 S600,420 800,600" stroke="{NAGA}" stroke-width="92" fill="none" stroke-linecap="round"/>'
          f'<path d="M-400,600 C-200,420 0,780 200,600 S600,420 800,600" stroke="{GOLD}" stroke-width="14" fill="none" stroke-dasharray="20 30"/></g>'
        + '<g id="s4-kj">' + lanna("k4", 180, 1040, .95, "o") + '</g>'
        + bubble("s4-1n", 760, 360, "1 คืน!", 120, "#ffcf4a"))
# 5 เวียงโยนกรุ่งเรือง: ตลาด เจดีย์ทอง น้องกกขายผลไม้
STALL = '<g transform="translate({x},1000)"><path d="M-110,-150 L0,-210 L110,-150Z" fill="{c}" stroke="#14202e" stroke-width="5"/><path d="M-90,-150 V0 M90,-150 V0" stroke="#5a3a1a" stroke-width="10"/><rect x="-100" y="-70" width="200" height="40" fill="#c9a24a" stroke="#14202e" stroke-width="4"/>{fr}</g>'
FR = "".join(f'<circle cx="{-70 + k * 28}" cy="-82" r="14" fill="{["#e74c3c", "#f39c12", "#f1c40f", "#27ae60"][k % 4]}" stroke="#14202e" stroke-width="3"/>' for k in range(6))
S[5] = (sky(5, "#ffe7a8", "#f7d08a", "#f3e0b0") + '<circle cx="860" cy="300" r="90" fill="#fff2b0" opacity=".85"/>'
        + chedi(540, 800, 1.1) + lroof(220, 800, .9) + lroof(880, 810, .8, "#8e4a20")
        + '<path d="M0,800 H1080 V1100 H0Z" fill="#c9a26a" stroke="' + INK + '" stroke-width="5"/>'
        + STALL.format(x=780, c="#c0392b", fr=FR) + villager("v5a", 980, 1010, .6, "#2e8b57", "smile") + villager("v5b", 600, 1010, .62, "#8e44ad", "smile", "", "#2c3e66", "sarong")
        + '<g id="s5-kid">' + lanna("k5", 330, 1010, 1.0, "smile", BASKET) + '</g>'
        + bubble("s5-yr", 540, 360, "หลายร้อยปี", 90, "#fff7e6"))
# 6 คำเตือน: เงานาคยักษ์บนฟ้าเหนือเมือง น้องกกเงยหน้า
S[6] = (sky(6, "#1a1030", "#4a2a3a", "#c06a3a")
        + f'<g id="s6-ng" opacity=".0"><path d="M-100,560 C100,200 400,520 600,300 S900,160 1000,330" stroke="#04140a" stroke-width="134" fill="none" stroke-linecap="round"/><path d="M-100,560 C100,200 400,520 600,300 S900,160 1000,330" stroke="#1f7a4a" stroke-width="116" fill="none" stroke-linecap="round"/><path d="M-100,560 C100,200 400,520 600,300 S900,160 1000,330" stroke="#e8b23a" stroke-width="12" fill="none" stroke-dasharray="18 30" opacity=".7"/>'
          f'<g transform="translate(1000,330)"><path d="M-40,-80 Q60,-120 120,-40 Q130,0 100,30 Q30,80 -40,60Z" fill="#1f7a4a" stroke="#04140a" stroke-width="6"/>'
          f'<path d="M-30,-70 q-10,-80 40,-110 q0,50 20,60 q20,-60 70,-60 q-20,50 0,80" fill="#e8b23a" stroke="#04140a" stroke-width="5"/>'
          f'<ellipse class="s6eye" cx="40" cy="-30" rx="18" ry="12" fill="#ffe066"/></g></g>'
        + chedi(300, 900, .8, "#5a3a2a") + lroof(640, 900, .8, "#3a2010") + lroof(900, 910, .6, "#3a2010")
        + '<path d="M0,900 H1080 V1100 H0Z" fill="#2a1a10"/>'
        + '<g id="s6-kid">' + lanna("k6", 160, 1010, .95, "o") + '</g>'
        + f'<g transform="translate(540,250)"><g id="s6-sila" style="opacity:0"><rect x="-210" y="-60" width="420" height="100" rx="14" fill="{PAPER}" stroke="{GOLD}" stroke-width="6"/>'
          f'<text y="16" text-anchor="middle" font-size="60" font-weight="800" fill="#0b4a2e">ศีลธรรม</text></g></g>')
# 7 ปลาไหลเผือก: ชาวบ้านลากแห ปลาไหลขาวโผล่ เทียบต้นตาล + น้องกกชี้ปุ่มติดตาม
EEL = ('<g id="s7-eel"><path d="M520,1000 C480,820 620,760 600,620 C590,520 660,450 720,470" stroke="#14202e" stroke-width="96" fill="none" stroke-linecap="round"/>'
       '<path d="M520,1000 C480,820 620,760 600,620 C590,520 660,450 720,470" stroke="#f6f6f0" stroke-width="80" fill="none" stroke-linecap="round"/>'
       '<path d="M520,1000 C480,820 620,760 600,620 C590,520 660,450 720,470" stroke="#e6ece8" stroke-width="30" fill="none" stroke-dasharray="6 26" opacity=".9"/>'
       '<circle cx="726" cy="466" r="12" fill="#e02020" stroke="#14202e" stroke-width="4"/></g>')
S[7] = (sky(7, "#f2c48a", "#e8a86a", "#d8b07a") + '<rect x="0" y="720" width="1080" height="400" fill="#4f8a98"/>'
        + palm(900, 1000, 1.0) + EEL
        + '<path d="M0,920 Q300,880 480,940 L480,1100 H0Z" fill="#7a6a3a" stroke="' + INK + '" stroke-width="5"/>'
        + '<path id="s7-rope" d="M120,820 L540,880" stroke="#c9a24a" stroke-width="10"/>'
        + '<g id="s7-pull">' + villager("v7a", 120, 1000, .62, "#7a5a3a", "mad") + villager("v7b", 260, 1000, .62, "#8e44ad", "mad") + '</g>'
        + '<g id="s7-kid">' + lanna("k7", 390, 1000, .8, "o") + '</g>'
        + f'<g transform="translate(900,330)"><g id="s7-cmp" style="opacity:0"><rect x="-150" y="-50" width="300" height="80" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>'
          f'<text y="10" text-anchor="middle" font-size="44" font-weight="800" fill="{INK}">= ต้นตาล!</text></g></g>')

# ---------- แผนที่ ----------
TX0, TY0, TZ, TW, TH = map(int, (V / "assets" / "north-map-origin.txt").read_text().split())
MAPW, MAPH = TW * 256, TH * 256
def P(lon, lat):
    n = 2 ** TZ
    tx = (lon + 180) / 360 * n; ty = (1 - _m.asinh(_m.tan(_m.radians(lat))) / _m.pi) / 2 * n
    return round((tx - TX0) * 256), round((ty - TY0) * 256)
def pth(pts): return "M" + " L".join(f"{x},{y}" for x, y in (P(*q) for q in pts))
def ink(i, pts, col, w, op=1, dash="", extra=""):
    return f'<path class="ln" id="{i}" data-w="{w}" d="{pth(pts)}" pathLength="1" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round" {f"stroke-dasharray=\"{dash}\"" if dash else ""} {extra}/>'
def pin(i, lon, lat, inner):
    x, y = P(lon, lat)
    return f'<g class="pin" id="{i}" data-x="{x}" data-y="{y}">{inner}</g>'
def city(txt, dx=0, dy=-34, fs=34):
    return (f'<circle r="8" fill="{INK}"/><circle r="14" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<text x="{dx}" y="{dy}" text-anchor="middle" font-size="{fs}" font-weight="600" fill="{INK}" stroke="{PAPER}" stroke-width="7" paint-order="stroke">{txt}</text>')
def seal(i, txt, r=70, sub="", col=SEAL, extra=""):
    return (f'<g id="{i}" {extra}><circle r="{r}" fill="{col}" stroke="#3a0a06" stroke-width="6"/>'
            f'<circle r="{r-12}" fill="none" stroke="#f3c9a8" stroke-width="3" stroke-dasharray="6 5"/>'
            f'<text y="{-6 if sub else 14}" text-anchor="middle" font-size="{r*0.5:.0f}" font-weight="800" fill="#fff3e0">{txt}</text>'
            + (f'<text y="{r*0.42:.0f}" text-anchor="middle" font-size="{r*0.3:.0f}" font-weight="600" fill="#fff3e0">{sub}</text>' if sub else "") + '</g>')
def arrow(i, pts, col, t, d=1.0, w=10, dash=""):
    (x1, y1), (x2, y2) = P(*pts[-2]), P(*pts[-1]); ang = _m.degrees(_m.atan2(y2 - y1, x2 - x1))
    return (ink(i, pts, col, w, 1, "", f'data-t="{t}" data-k="draw" data-d="{d}"')
            + pin(i + "h", *pts[-1], f'<g transform="rotate({ang:.1f})"><path style="opacity:0" data-t="{t + d - 0.05}" data-k="fade" data-d="0.1" d="M10,0 L-26,-20 L-18,0 L-26,20Z" fill="{col}" stroke="#10140a" stroke-width="3"/></g>'))
def label(i, lon, lat, txt, t, col="#f6fff2", bg=INK, fs=36, dx=0, dy=0):
    w = len(txt) * fs * 0.6 + 36
    return pin(i, lon, lat, f'<g transform="translate({dx},{dy})"><g style="opacity:0" data-t="{t}" data-k="pop"><rect x="{-w/2}" y="{-fs*0.85}" width="{w}" height="{fs*1.45}" rx="10" fill="{bg}" stroke="{GOLD}" stroke-width="3"/>'
                          f'<text y="{fs*0.3:.0f}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{col}">{txt}</text></g></g>')

YONOK = (99.97, 20.20)
MEKONG = [(99.95, 20.62), (100.03, 20.45), (100.08, 20.36), (100.10, 20.27), (100.18, 20.20), (100.30, 20.21), (100.41, 20.27), (100.55, 20.20), (100.70, 20.05)]
KOK = [(99.45, 19.98), (99.65, 19.95), (99.83, 19.92), (99.97, 19.98), (100.08, 20.06), (100.18, 20.17)]
GRID = "".join(ink(f"g{k}", [(lon / 2, 18.0), (lon / 2, 22.6)], INK, 1.5, .35, "0.004 0.006") for k, lon in enumerate(range(196, 204))) + \
       "".join(ink(f"h{k}", [(97.7, lat / 2), (102.0, lat / 2)], INK, 1.5, .35, "0.004 0.006") for k, lat in enumerate(range(36, 46)))
RIVERS = ink("rvM", MEKONG, "#1d4a6a", 7, .7) + ink("rvK", KOK, "#1d4a6a", 5, .6)
CITIES = pin("cCR", 99.83, 19.91, city("เชียงราย", -130, 12, 32)) + pin("lblM", 100.62, 20.36, f'<text text-anchor="middle" font-size="30" font-weight="600" fill="#123a5a" font-style="italic" stroke="{PAPER}" stroke-width="6" paint-order="stroke" transform="rotate(-18)">แม่น้ำโขง</text>')
def stup(x, y, s=1):
    return f'<path transform="translate({x},{y}) scale({s})" d="M-16,0 L-16,-18 Q-16,-30 -6,-34 L0,-64 L6,-34 Q16,-30 16,-18 L16,0Z" fill="#c9a24a" stroke="{INK}" stroke-width="3"/>'
def city_in(i, extra=""):
    return (f'<g id="{i}" {extra}><circle r="150" fill="#d9c08a" stroke="{INK}" stroke-width="6"/>'
            f'<circle r="168" fill="none" stroke="#1d4a6a" stroke-width="10" opacity=".8"/>'
            f'<circle r="132" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"/>'
            + "".join(f'<rect x="{(k % 5) * 44 - 100}" y="{(k // 5) * 40 - 70}" width="24" height="18" fill="#8a5a2a" stroke="{INK}" stroke-width="2"/>' for k in range(20) if k not in (7, 12))
            + stup(-10, 40, 1.3) + stup(50, -10, .9) + stup(-70, 10, .9) + '</g>')
def spiral(r0=330, r1=250, turns=1.8, start=-_m.pi / 2):
    pts = []
    for k in range(121):
        a = start + k / 120 * turns * 2 * _m.pi
        r = r0 - k / 120 * (r0 - r1)
        pts.append((r * _m.cos(a), r * _m.sin(a) * 0.86))
    return pts
def naga_map(p, pts):
    d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    hx, hy = pts[-1]; ang = _m.degrees(_m.atan2(pts[-1][1] - pts[-3][1], pts[-1][0] - pts[-3][0]))
    return (f'<g id="{p}G"><path id="{p}bO" class="nbody" d="{d}" pathLength="1" fill="none" stroke="{INK}" stroke-width="54" stroke-linecap="round"/>'
            f'<path id="{p}b" class="nbody" d="{d}" pathLength="1" fill="none" stroke="{NAGA}" stroke-width="42" stroke-linecap="round"/>'
            f'<path id="{p}bS" d="{d}" pathLength="1" fill="none" stroke="#e8b23a" stroke-width="10" stroke-linecap="round" stroke-dasharray="0.006 0.01" opacity="0"/>'
            f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({ang:.0f})"><g id="{p}h" style="opacity:0">'
            f'<path d="M-20,-34 Q60,-60 104,-14 Q118,0 104,14 Q60,60 -20,34Z" fill="{NAGA}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-10,-30 q-10,-60 34,-84 q-4,40 20,50 q10,-44 50,-52 q-14,40 6,60" fill="#e8b23a" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="52" cy="-14" r="11" fill="#ffe066" stroke="{INK}" stroke-width="4"/><ellipse cx="54" cy="-14" rx="3" ry="8" fill="#14202e"/>'
            f'<circle class="eyeglow" cx="52" cy="-14" r="34" fill="url(#eyeG)" opacity="0"/>'
            f'<path d="M100,-4 l18,-8 M100,4 l18,8" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/></g></g></g>')
LAKE = ('<g id="lakeG" opacity="0"><path d="M-190,-20 C-200,-120 -60,-170 40,-150 C160,-130 210,-40 190,40 C170,140 40,180 -60,160 C-160,140 -180,70 -190,-20Z" fill="url(#lakeF)" stroke="#0f3a4a" stroke-width="6"/>'
        + "".join(f'<ellipse class="mrp" rx="{60 + k * 45}" ry="{30 + k * 22}" fill="none" stroke="#d8fff0" stroke-width="5" opacity="0"/>' for k in range(4))
        + f'<text y="230" text-anchor="middle" font-size="40" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="9" paint-order="stroke">หนองน้ำ</text></g>')
CITY0 = city_in("cityG") .replace('</g>', f'<text y="-188" text-anchor="middle" font-size="44" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="9" paint-order="stroke">เวียงโยนก</text></g>', 0)
CITY0 = city_in("cityG")[:-4] + f'<text y="-188" text-anchor="middle" font-size="44" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="9" paint-order="stroke">เวียงโยนก</text></g>'

OV = {}
# 0 ฮุก
OV[0] = pin("yon", *YONOK, f'<circle id="aura" r="420" fill="url(#auraG)" opacity="0"/>{LAKE}{CITY0}{naga_map("n0", spiral())}')
# 1 ขบวนอพยพลงใต้จากทางเหนือ
MIG = [(100.3, 21.95), (100.2, 21.75), (100.05, 21.6), (99.95, 21.15), (99.9, 20.75), (99.97, 20.35)]
OV[1] = (arrow("a1", MIG, "#ff3b2a", K["south"], 2.6, 14)
         + label("l1p", 100.2, 21.2, "ขบวนเจ้าชายสิงหนวัติ", K["prince"] + 0.2, "#f6fff2", SEAL, 32, 190, 0)
         + label("l1f", 99.75, 21.1, "ข้ามป่า · ข้ามเขา", K["forest"], "#10140a", GOLD, 30, -40, 0)
         + pin("q1", *YONOK, f'<g style="opacity:0" data-t="{K["newc"]}" data-k="pop"><circle r="40" fill="none" stroke="{GOLD}" stroke-width="6" stroke-dasharray="10 8"/>'
                             f'<text y="16" text-anchor="middle" font-size="48" font-weight="800" fill="{GOLD}" stroke="{INK}" stroke-width="6" paint-order="stroke">?</text></g>'))
# 2 ริมโขง ป่ารก ใช้เวลาเป็นปี
TREES = "".join(f'<g transform="translate({dx},{dy})"><g style="opacity:0" data-t="{K["thick"] + j * 0.08:.2f}" data-k="pop">'
                f'<circle r="26" fill="#1e5a32" stroke="{INK}" stroke-width="4"/><circle cx="-16" cy="12" r="18" fill="#2a6a3a" stroke="{INK}" stroke-width="4"/></g></g>'
                for j, (dx, dy) in enumerate([(-120, -60), (-60, -120), (20, -110), (100, -70), (130, 10), (90, 90), (-10, 120), (-100, 80), (-140, 10), (40, 40), (-50, -20)]))
OV[2] = (ink("rvMg", MEKONG, "#7de8ff", 14, .9, "", f'data-t="{K["mekong"]}" data-k="draw" data-d="1.2"')
         + pin("t2", *YONOK, TREES)
         + label("l2r", 100.12, 20.42, "ริมแม่น้ำโขง", K["mekong"] + 0.4, "#f6fff2", "#1d4a6a", 32, 60, -20)
         + label("l2y", *YONOK, "⌛ ขุดคู = เป็นปี?", K["year"], "#10140a", GOLD, 34, 0, 190))
# 3 คืนนั้น ดวงตาทองใต้แม่น้ำโขง
OV[3] = (pin("e3", 100.12, 20.24, f'<g style="opacity:0" data-t="{K["naga3"]}" data-k="pop"><ellipse cx="-34" rx="22" ry="14" fill="#ffe066" stroke="{INK}" stroke-width="4"/><ellipse cx="34" rx="22" ry="14" fill="#ffe066" stroke="{INK}" stroke-width="4"/>'
                                     f'<ellipse cx="-34" rx="5" ry="12" fill="#14202e"/><ellipse cx="34" rx="5" ry="12" fill="#14202e"/><circle class="eyeglow3" r="90" fill="url(#auraG)"/></g>')
         + label("l3n", 100.12, 20.24, "พญาพันธุนาคราช", K["name"], "#7dffb0", "#0b2a1a", 36, 0, 90))
# 4 นาคเลื้อยวน -> คูเมือง ในคืนเดียว
OV[4] = pin("y4", *YONOK, naga_map("n4", spiral(260, 200, 1.15))
                         + f'<ellipse id="moat4" rx="190" ry="165" fill="none" stroke="#4fb3c8" stroke-width="22" pathLength="1" style="opacity:0"/>'
                         + f'<g transform="translate(0,250)"><g style="opacity:0" data-t="{K["onenight"]}" data-k="pop"><rect x="-150" y="-46" width="300" height="80" rx="12" fill="{GOLD}" stroke="{INK}" stroke-width="5"/>'
                           f'<text y="12" text-anchor="middle" font-size="46" font-weight="800" fill="{INK}">⌛ 1 คืน!</text></g></g>')
# 5 เวียงโยนกนาคพันธุ์
OV[5] = pin("y5", *YONOK, city_in("city5", f'style="opacity:0" data-t="{K["name5"] - 0.3}" data-k="pop"')
                         + f'<g transform="translate(170,-170)">{seal("s5s", "โยนก", 74, "นาคพันธุ์", "#0b6a3e", f"style=\"opacity:0\" data-t=\"{K["name5"] + 0.4}\" data-k=\"stamp\"")}</g>'
                         + f'<g transform="translate(0,240)"><g style="opacity:0" data-t="{K["long"]}" data-k="pop"><rect x="-200" y="-46" width="400" height="80" rx="12" fill="{INK}" stroke="{GOLD}" stroke-width="4"/>'
                           f'<text y="12" text-anchor="middle" font-size="42" font-weight="800" fill="{GOLD}">รุ่งเรืองหลายร้อยปี</text></g></g>')
# 6 คำเตือน
OV[6] = pin("y6", *YONOK, city_in("city6") + f'<circle id="dark6" r="260" fill="#04100a" opacity="0"/>'
                         + f'<g transform="translate(0,-230)"><g style="opacity:0" data-t="{K["sila"]}" data-k="pop"><rect x="-170" y="-50" width="340" height="86" rx="12" fill="{PAPER}" stroke="{GOLD}" stroke-width="5"/>'
                           f'<text y="12" text-anchor="middle" font-size="48" font-weight="800" fill="#0b4a2e">📜 ศีลธรรม</text></g></g>'
                         + f'<g transform="translate(0,240)"><g style="opacity:0" data-t="{K["fall"]}" data-k="pop"><rect x="-210" y="-46" width="420" height="80" rx="12" fill="{SEAL}" stroke="{INK}" stroke-width="4"/>'
                           f'<text y="12" text-anchor="middle" font-size="40" font-weight="800" fill="#fff3e0">เมืองเสื่อม = อยู่ไม่ได้</text></g></g>')
# 7 ปลาไหลเผือกในแม่น้ำ
EELP = [(99.84, 20.03), (99.89, 20.07), (99.93, 20.04), (99.97, 20.08), (100.01, 20.05), (100.05, 20.09)]
OV[7] = (pin("y7", *YONOK, city_in("city7"))
         + ink("eelO", EELP, INK, 30, 1, "", f'data-t="{K["eel"]}" data-k="draw" data-d="0.9"')
         + ink("eel", EELP, "#f6f6f0", 22, 1, "", f'data-t="{K["eel"]}" data-k="draw" data-d="0.9"')
         + label("l7e", 99.95, 20.06, "ปลาไหลเผือก", K["eel"] + 0.5, "#10140a", "#f6f6f0", 36, 0, 70)
         + label("l7p", 99.95, 20.06, "🌴 ยาวเท่าต้นตาล", K["palm"], "#10140a", GOLD, 32, 0, 130))
OVHTML = "".join(f'<g id="ov{i}" style="opacity:{1 if i == 0 else 0}">{OV[i]}</g>' for i in range(N))
DEFS = ('<defs><radialGradient id="lakeF" cx=".45" cy=".4"><stop offset="0" stop-color="#3f8f8a"/><stop offset=".7" stop-color="#1f5a6a"/><stop offset="1" stop-color="#123a4a"/></radialGradient>'
        '<radialGradient id="eyeG"><stop offset="0" stop-color="#fff6a0" stop-opacity="1"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="auraG"><stop offset="0" stop-color="#7dffb0" stop-opacity=".55"/><stop offset=".6" stop-color="#2fd07a" stop-opacity=".2"/><stop offset="1" stop-color="#2fd07a" stop-opacity="0"/></radialGradient></defs>')
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/north-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">'
           f'{DEFS}{GRID}{RIVERS}{CITIES}{OVHTML}</svg></div>')

def camf(lon, lat, s):
    x, y = P(lon, lat); hw = 540 / s
    return [min(max(x, hw), MAPW - hw), y, s]
CAM0 = camf(YONOK[0] + 0.02, YONOK[1] - 0.06, 1.55)
CAM1 = camf(YONOK[0] + 0.02, YONOK[1] - 0.05, 1.15)
FOC = [None, (100.05, 21.0, 1.25), (100.03, 20.3, 1.75), (100.08, 20.25, 2.1), (99.98, 20.18, 1.55), (99.98, 20.18, 1.75), (99.98, 20.18, 1.45), (99.97, 20.12, 1.55)]
CAM = [CAM1] + [camf(*f) for f in FOC[1:]]
MIST = "".join(f'<div class="mi" style="left:{-200 + (k * 233) % 1200}px;top:{300 + (k * 197) % 900}px;width:{520 + k % 3 * 160}px;height:{180 + k % 2 * 80}px"></div>' for k in range(8))
HTAGS = ["เมืองทั้งเมือง <r>จมในคืนเดียว</r>", '<span class="band">ไม่ใช่คน…</span>', "ผู้สร้าง = <g>พญานาค!</g>"]
TAGS = [None, ("ตำนาน<y>สิงหนวัติ</y>", "ขบวนอพยพลงใต้"), ("ริม<y>แม่น้ำโขง</y>", "ป่ารก · ขุดคูต้องใช้เวลาเป็นปี"),
        ("ชายแปลกหน้า = <g>พญานาค</g>", "พญาพันธุนาคราช"), ("<g>ขุดคูเมือง</g>ในคืนเดียว!", "ตัวไถไปตรงไหน ดินแยกเป็นคู"),
        ("<y>เวียงโยนกนาคพันธุ์</y>", "เมืองที่นาคช่วยสร้าง"), ("คำเตือนของ<g>พญานาค</g>", "เมืองเสื่อม = เมืองอยู่ไม่ได้"),
        ("<r>ปลาไหลเผือก</r> ยาวเท่าต้นตาล!", "ตำนานเวียงหนองล่ม")]
tags_html = ("\n".join(f'<div id="h{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(HTAGS))
             + "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{a}<div class="yr">{b}</div></div>' for i, (a, b) in list(enumerate(TAGS))[1:]))
SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515" style="opacity:{1 if i == 0 else 0}">{S[i]}</svg>' for i in range(N))

exec((HERE / "js_part.py").read_text(encoding="utf-8"))
TPL = (HERE / "template.html").read_text(encoding="utf-8")
DATA = dict(CAPS=CAPS, TOTAL=TOTAL, SC=SC, SCE=SCE, CAM0=CAM0, CAM=CAM, K=K)
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAPHTML, "%%SCENES%%": SCENES, "%%MIST%%": MIST, "%%TAGS%%": tags_html, "%%JS%%": JS,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    TPL = TPL.replace(k, v)
(V / "index.html").write_text(TPL, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
