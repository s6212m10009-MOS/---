"""ep.099 จอ "เช็กอาการหัวใจ" บนมือถือจอใหญ่ (helper จาก screens_base = screens098)"""
from scenes import tx, bg, card, SW, SH, SKIN, INK
from screens_base import CX, RED, GRN, app, red_head, stick, no, dialer

DEFS = '<defs><filter id="glw" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter></defs>'
HEART = '<path d="M0,30 C-50,-6 -36,-48 0,-22 C36,-48 50,-6 0,30Z" fill="#ff3049" stroke="#fff" stroke-width="4"/>'


def ecg_path(w=SW - 40, flat=False):
    if flat:
        return f"M0,0 H{w}"
    d, x = "M0,0", 0
    while x < w - 70:
        d += f" H{x + 18} l8,-10 l8,10 H{x + 40} l6,14 l10,-78 l10,92 l8,-28 H{x + 92} q10,-16 20,0"
        x += 112
    return d + f" H{w}"


def monitor(bpm="148", flat=False, idp=""):
    col = "#ff3049" if flat else "#39ff88"
    return (bg("#04110a", "#020805") + f'<rect width="{SW}" height="110" fill="#0b2a18"/>' + tx(CX, 84, "เครื่องวัดหัวใจ", 24, "#9ff5c4")
            + "".join(f'<path d="M0,{150 + k * 40} H{SW}" stroke="#0f3a22" stroke-width="2"/>' for k in range(12))
            + f'<g transform="translate(20,360)"><path d="{ecg_path(flat=flat)}" stroke="{col}" stroke-width="12" fill="none" opacity=".45" filter="url(#glw)"/>'
            + f'<path {idp} d="{ecg_path(flat=flat)}" stroke="{col}" stroke-width="5" fill="none" stroke-linejoin="round"/></g>'
            + f'<g transform="translate(70,560) scale(.9)">{HEART}</g>' + tx(200, 588, "--" if flat else bpm, 64, col)
            + tx(200, 628, "ครั้ง/นาที", 18, "#9ff5c4", 600))


def torso(col="#c94f7c"):
    return (f'<path d="M-90,150 L-80,-40 Q-76,-90 -30,-96 L30,-96 Q76,-90 80,-40 L90,150Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-80,-40 Q-120,40 -110,140 M80,-40 Q120,40 110,140" stroke="{SKIN}" stroke-width="30" stroke-linecap="round" fill="none"/>'
            f'<rect x="-18" y="-130" width="36" height="40" fill="{SKIN}"/><circle cy="-170" r="50" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>')


PAIN_D = "M20,-20 Q70,-50 96,40 L110,130 M20,-20 Q10,-80 0,-128 M0,-128 Q20,-150 34,-140"


def pain_lines():
    return (f'<g filter="url(#glw)" opacity=".85"><path d="{PAIN_D}" stroke="#ff2040" stroke-width="18" fill="none"/></g>'
            f'<path d="{PAIN_D}" stroke="#ffd0d6" stroke-width="5" fill="none" stroke-dasharray="14 8"/>'
            f'<circle cx="20" cy="-20" r="24" fill="#ff2040" stroke="#fff" stroke-width="3"/>')


def sweaty_face():
    drops = "".join(f'<path d="M{x},{y} q10,16 0,25 q-10,-9 0,-25Z" fill="#9fdcff" stroke="#3c8fc2" stroke-width="2"/>'
                    for x, y in [(-72, -40), (66, -36), (-56, 26), (76, 20), (0, -92), (40, -70)])
    return (f'<circle r="86" fill="#efd6c0" stroke="{INK}" stroke-width="5"/><path d="M-46,-30 Q-30,-42 -14,-28 M14,-28 Q30,-42 46,-30" stroke="#2b1d14" stroke-width="6" fill="none"/>'
            f'<circle cx="-30" cy="-10" r="8" fill="#2b1d14"/><circle cx="30" cy="-10" r="8" fill="#2b1d14"/>'
            f'<path d="M-24,42 Q0,24 24,42" stroke="#8a3a32" stroke-width="7" fill="none" stroke-linecap="round"/>{drops}')


def thermo():
    return (f'<rect x="-18" y="-110" width="36" height="170" rx="18" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            f'<circle cy="80" r="34" fill="#3c8fc2" stroke="{INK}" stroke-width="4"/><rect x="-8" y="-20" width="16" height="100" fill="#3c8fc2"/>')


def lungs():
    return (f'<path d="M-10,-80 V-10 M10,-80 V-10" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-14,-40 Q-80,-60 -86,40 Q-80,90 -24,70 Q-10,30 -14,-40Z" fill="#ff9aa8" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M14,-40 Q80,-60 86,40 Q80,90 24,70 Q10,30 14,-40Z" fill="#ff9aa8" stroke="{INK}" stroke-width="4"/>')


def stomach():
    return (f'<path d="M-30,-70 Q-34,-20 -60,0 Q-90,60 -20,80 Q60,96 70,30 Q76,-20 20,-20 Q0,-20 -4,-70Z" fill="#ffb37a" stroke="{INK}" stroke-width="4"/>'
            + tx(0, 30, "?", 64, "#8a3a32"))


def sitting():
    return (f'<path d="M-60,40 V-80 M-60,40 H40 V110 M-60,40 V110" stroke="#7a5236" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M-36,-60 L-10,30 H60 V110" stroke="#c94f7c" stroke-width="17" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-26,-40 L30,0" stroke="#c94f7c" stroke-width="15" stroke-linecap="round"/><circle cx="-44" cy="-92" r="28" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>')


def car():
    return (f'<path d="M-100,20 L-80,-30 Q-70,-50 -40,-50 H40 Q70,-50 80,-30 L100,20 V50 H-100Z" fill="#3f6fb5" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-62,-30 L-50,-44 H-6 V-30Z M6,-30 V-44 H50 L62,-30Z" fill="#bfe6ff"/>'
            f'<circle cx="-56" cy="52" r="20" fill="#222"/><circle cx="56" cy="52" r="20" fill="#222"/>')


def lying_cpr():
    return (f'<rect x="-130" y="40" width="260" height="20" rx="6" fill="#b07f52"/>'
            f'<path d="M-90,30 H100" stroke="#c94f7c" stroke-width="30" stroke-linecap="round"/><circle cx="-112" cy="22" r="26" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
            f'<g id="cpr"><path d="M-10,8 V-80 M10,8 V-80" stroke="#3f6fb5" stroke-width="16" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="10" rx="26" ry="12" fill="{SKIN}" stroke="{INK}" stroke-width="3"/></g>')


def screens():
    """คืน {(ฉาก, ขั้น): svg} ขั้น a=ตั้งต้น b,c=ป๊อปทับ"""
    S = {}
    # 0 ฮุก: ECG ปี๊บรัว -> เตือน -> เส้นตรง
    S[0, "a"] = DEFS + monitor("148", idp='id="ecg0"')
    S[0, "b"] = card(130, 150, tx(CX, 192, "⚠ เจ็บแน่นหน้าอก", 28, RED) + tx(CX, 246, "เหงื่อแตก หายใจไม่ออก", 22, "#111"))
    S[0, "c"] = (DEFS + monitor(flat=True) + card(130, 170, tx(CX, 186, "อาจเป็นหัวใจวาย!", 26, RED)
                 + tx(CX, 220, "ขาดเลือดมาแล้ว", 18, "#555", 600)
                 + f'<text id="cd0" x="{CX}" y="276" text-anchor="middle" font-size="44" font-weight="800" fill="{RED}" style="stroke:none">00:00</text>'))
    # 1 แน่นอก
    S[1, "a"] = app("เจ็บตรงไหน?") + f'<g transform="translate({CX},360) scale(.95)">{torso()}</g>'
    S[1, "b"] = (f'<g id="wt"><path d="M{CX - 70},240 h140 l20,90 h-180Z" fill="#3a3d46" stroke="#111" stroke-width="4"/>'
                 + tx(CX, 302, "100 kg", 30, "#fff") + '</g>' + f'<rect x="0" y="110" width="{SW}" height="0"/>')
    S[1, "c"] = card(530, 100, tx(CX, 594, "หลายนาที ไม่หาย!", 30, RED))
    # 2 ร้าว
    S[2, "a"] = app("ปวดร้าวไหม?") + f'<g transform="translate({CX},360) scale(.95)">{torso("#3f6fb5")}</g>'
    S[2, "b"] = DEFS + f'<g transform="translate({CX},360) scale(.95)"><g id="pain">{pain_lines()}</g></g>'
    S[2, "c"] = card(520, 120, tx(CX, 570, "แขนซ้าย · ไหล่", 26, RED) + tx(CX, 612, "คอ · กราม", 26, RED))
    # 3 เหงื่อ
    S[3, "a"] = red_head("เหงื่อแตก!") + f'<g transform="translate({CX},280)">{sweaty_face()}</g>'
    S[3, "b"] = card(400, 130, f'<g transform="translate(80,466) scale(.45)">{thermo()}</g>' + tx(CX + 40, 482, "ตัวเย็น", 34, "#3c8fc2"), stroke="#3c8fc2")
    S[3, "c"] = card(550, 90, tx(CX, 608, "ใจสั่น หน้ามืด", 30, RED))
    # 4 หายใจ / กระเพาะ
    S[4, "a"] = app("หายใจไม่อิ่ม") + f'<g transform="translate({CX},280)">{lungs()}</g>' + tx(CX, 410, "หอบเหนื่อย", 24, RED)
    S[4, "b"] = card(430, 120, f'<g transform="translate(70,490) scale(.55)">{stomach()}</g>' + tx(CX + 40, 480, "แค่โรคกระเพาะ?", 20, "#333")
                     + tx(CX + 40, 518, "คลื่นไส้", 26, RED))
    S[4, "c"] = card(570, 76, tx(CX, 620, "อย่าชะล่าใจ!", 30, RED))
    # 5 นั่งพัก
    S[5, "a"] = app("หยุดทุกอย่าง!", None, GRN) + f'<g transform="translate({CX},300)">{sitting()}</g>' + tx(CX, 456, "นั่งพิงพัก", 28, GRN)
    S[5, "b"] = card(490, 120, f'<g transform="translate(78,560) scale(.42)">{stick("down", 0)}</g><g transform="translate(78,552)">{no(44)}</g>'
                     + tx(CX + 40, 564, "ห้ามเดิน", 30, RED))
    S[5, "c"] = card(126, 80, tx(CX, 178, "ห้ามออกแรง!", 30, RED))
    # 6 ห้ามขับ + 1669
    S[6, "a"] = app("ห้ามขับรถเอง!", None, "#7a1020") + f'<g transform="translate({CX},320)">{car()}<g transform="scale(1.4)">{no(80)}</g></g>'
    S[6, "b"] = dialer()
    S[6, "c"] = card(470, 120, tx(CX, 514, "บอกว่า", 22, "#333", 600) + tx(CX, 562, "เจ็บแน่นหน้าอก", 30, RED))
    # 7 CPR
    S[7, "a"] = red_head("หมดสติ ไม่หายใจ!") + f'<g transform="translate({CX},290)">{lying_cpr()}</g>'
    S[7, "b"] = card(400, 140, tx(CX, 446, "กดกลางอก แรง เร็ว", 24, "#111") + tx(CX, 502, "100–120 ครั้ง/นาที", 28, RED))
    S[7, "c"] = card(560, 90, tx(CX, 616, "จนกว่ารถพยาบาลมา", 24, GRN), stroke=GRN)
    # 8 CTA
    S[8, "a"] = (bg("#103a2a", "#07170f") + tx(CX, 120, "ยิ่งถึงโรงพยาบาลเร็ว", 24, "#b9f0cf", 600)
                 + f'<g transform="translate({CX},270) scale(2.2)"><g id="hb8">{HEART}</g></g>' + tx(CX, 440, "หัวใจยิ่งรอด", 44, "#ffd23f")
                 + f'<rect x="40" y="520" width="{SW - 80}" height="80" rx="40" fill="{GRN}"/>' + tx(CX, 574, "☎ 1669", 40, "#fff"))
    return S
