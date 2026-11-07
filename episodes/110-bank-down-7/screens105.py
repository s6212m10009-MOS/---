"""ep.105 จอ "เช็กอาการไข้เลือดออก" บนมือถือจอใหญ่ (helper จาก screens_base / screens099)"""
from scenes import tx, bg, card, SW, SH, SKIN, INK
from screens_base import CX, RED, GRN, app, red_head, no, PILL, GLASS
from screens099 import sweaty_face, thermo, torso

DEFS = '<defs><filter id="glw" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter></defs>'
SHIELD = '<path d="M0,-40 L34,-26 Q34,22 0,42 Q-34,22 -34,-26Z" fill="#1f9d55" stroke="#fff" stroke-width="4"/><path d="M-14,0 l10,10 l18,-20" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>'


def fever_path(w=SW - 40):
    """กราฟไข้ขึ้นเป็นขั้น ๆ (วาดวนด้วย #ecg0)"""
    pts = [(0, 0), (40, -8), (70, -40), (110, -36), (140, -90), (180, -84), (210, -150), (250, -146), (w, -190)]
    return "M" + " L".join(f"{x},{y}" for x, y in pts)


def fever_monitor(idp=""):
    col = "#ff7a1a"
    return (bg("#1a0a04", "#0c0502") + f'<rect width="{SW}" height="110" fill="#3a1608"/>' + tx(CX, 84, "บันทึกไข้ 3 วัน", 24, "#ffd0a8")
            + "".join(f'<path d="M0,{150 + k * 40} H{SW}" stroke="#3a1a0c" stroke-width="2"/>' for k in range(12))
            + tx(30, 190, "40°", 18, "#ffb380", 600, "start") + tx(30, 370, "37°", 18, "#ffb380", 600, "start")
            + f'<g transform="translate(20,400)"><path d="{fever_path()}" stroke="{col}" stroke-width="12" fill="none" opacity=".45" filter="url(#glw)"/>'
            + f'<path {idp} d="{fever_path()}" stroke="{col}" stroke-width="5" fill="none" stroke-linejoin="round"/></g>'
            + f'<g transform="translate(80,560) scale(.45)">{thermo()}</g>' + tx(200, 590, "39.8°C", 54, "#ff4b3a")
            + tx(200, 630, "ไข้ไม่ลด", 18, "#ffd0a8", 600))


def mosquito(s=1.0):
    legs = "".join(f'<path d="M{x},6 q{d * 14},18 {d * 30},30" stroke="#111" stroke-width="3" fill="none"/>' for x, d in [(-10, -1), (0, -1), (10, -1), (-6, 1), (4, 1), (14, 1)])
    stripes = "".join(f'<rect x="{-28 + k * 14}" y="-8" width="6" height="16" fill="#fff"/>' for k in range(4))
    return (f'<g transform="scale({s})"><ellipse cx="-24" cy="-26" rx="28" ry="12" fill="#cfe9ff" opacity=".8" stroke="#555" stroke-width="2" transform="rotate(-25 -24 -26)"/>'
            f'<ellipse cx="6" cy="-28" rx="28" ry="12" fill="#cfe9ff" opacity=".8" stroke="#555" stroke-width="2" transform="rotate(20 6 -28)"/>'
            f'{legs}<ellipse cx="-14" cy="0" rx="34" ry="10" fill="#222"/>{stripes}<circle cx="26" cy="-2" r="11" fill="#222"/>'
            f'<path d="M36,0 L64,8" stroke="#111" stroke-width="3"/></g>')


def jar(water=True):
    w = '<path d="M-44,-20 Q0,-30 44,-20 L40,60 Q0,72 -40,60Z" fill="#7cc3ff" opacity=".7"/>' if water else ""
    return (f'<path d="M-56,-50 Q-70,20 -44,70 Q0,86 44,70 Q70,20 56,-50Z" fill="#a9583a" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-50" rx="56" ry="14" fill="#3b2a20" stroke="{INK}" stroke-width="5"/>{w}')


def bottle(label, col, ok):
    mark = (f'<circle cx="34" cy="-50" r="22" fill="{GRN}"/><path d="M24,-50 l8,8 l14,-16" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
            if ok else f'<g transform="translate(34,-56) scale(.5)">{no(44)}</g>')
    return (f'<rect x="-40" y="-50" width="80" height="110" rx="14" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-30" y="-72" width="60" height="26" rx="6" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-40" y="-4" width="80" height="34" fill="{col}"/>' + tx(0, 20, label, 18, "#fff") + mark)


def arm_spots(spots=True):
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#d0142c"/>' for x, y in
                   [(-60, -12), (-30, 8), (-4, -6), (20, 12), (44, -10), (-46, 20), (6, 22), (60, 6), (32, -2), (-18, -18)]) if spots else ""
    return (f'<path d="M-130,-30 Q0,-56 130,-26 L130,34 Q0,52 -130,30Z" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>{dots}')


def eye_pain():
    return (f'<g filter="url(#glw)" opacity=".85"><circle cx="-30" cy="-20" r="30" fill="none" stroke="#ff2040" stroke-width="14"/>'
            f'<circle cx="30" cy="-20" r="30" fill="none" stroke="#ff2040" stroke-width="14"/></g>'
            + "".join(f'<path d="M{x},{-20} l{dx},{dy}" stroke="#ff2040" stroke-width="6" stroke-linecap="round"/>' for x in (-30, 30)
                      for dx, dy in [(-34, -24), (0, -42), (34, -24)]))


def red_face():
    return (f'<circle r="86" fill="#f2a08c" stroke="{INK}" stroke-width="5"/><ellipse cx="-50" cy="24" rx="22" ry="14" fill="#e0243a" opacity=".45"/>'
            f'<ellipse cx="50" cy="24" rx="22" ry="14" fill="#e0243a" opacity=".45"/>'
            f'<path d="M-46,-18 Q-30,-8 -14,-18 M14,-18 Q30,-8 46,-18" stroke="#2b1d14" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<path d="M-22,46 Q0,34 22,46" stroke="#8a3a32" stroke-width="7" fill="none" stroke-linecap="round"/>')


def towel():
    return (f'<rect x="-90" y="-50" width="180" height="100" rx="14" fill="#7cc3ff" stroke="{INK}" stroke-width="4"/>'
            + "".join(f'<path d="M-90,{y} H90" stroke="#fff" stroke-width="6"/>' for y in (-30, 30))
            + "".join(f'<path d="M{x},60 q8,14 0,22 q-8,-8 0,-22Z" fill="#7cc3ff" stroke="#3c8fc2" stroke-width="2"/>' for x in (-50, 0, 50)))


def screens():
    """คืน {(ฉาก, ขั้น): svg} ขั้น a=ตั้งต้น b,c=ป๊อปทับ"""
    S = {}
    # 0 ฮุก: กราฟไข้พุ่ง -> เตือน + ยุงลาย -> อาจเป็นไข้เลือดออก
    S[0, "a"] = DEFS + fever_monitor(idp='id="ecg0"')
    S[0, "b"] = card(130, 170, tx(CX, 180, "⚠ ไข้สูง 3 วันไม่ลด", 26, RED) + f'<g transform="translate({CX},250) scale(.9)">{mosquito()}</g>')
    S[0, "c"] = (DEFS + fever_monitor() + card(130, 170, tx(CX, 186, "อาจเป็นไข้เลือดออก!", 24, RED)
                 + tx(CX, 220, "ไข้สูงขึ้นเรื่อย ๆ", 18, "#555", 600)
                 + f'<text id="cd0" x="{CX}" y="276" text-anchor="middle" font-size="44" font-weight="800" fill="{RED}" style="stroke:none">37.0°C</text>'))
    # 1 ไข้สูงลอย
    S[1, "a"] = app("วัดไข้") + f'<g transform="translate({CX},300) scale(1.3)">{thermo()}</g>'
    S[1, "b"] = (f'<g id="wt">' + card(150, 110, tx(CX, 222, "39–40°C", 50, RED)) + '</g>')
    S[1, "c"] = card(500, 110, tx(CX, 548, "กินยาลดไข้", 22, "#333", 600) + tx(CX, 592, "ก็ไม่ค่อยลง!", 30, RED))
    # 2 ปวดหัว ปวดกระบอกตา
    S[2, "a"] = app("ปวดตรงไหน?") + f'<g transform="translate({CX},300)">{red_face()}</g>'
    S[2, "b"] = DEFS + f'<g transform="translate({CX},300)"><g id="pain">{eye_pain()}</g></g>'
    S[2, "c"] = card(470, 140, tx(CX, 520, "ปวดกระบอกตา", 28, RED) + tx(CX, 566, "ปวดเมื่อยตัว · หน้าแดง", 22, "#333"))
    # 3 จุดเลือดออก
    S[3, "a"] = red_head("เช็กผิวหนัง") + f'<g transform="translate({CX},300)">{arm_spots(False)}</g>'
    S[3, "b"] = f'<g transform="translate({CX},300)">{arm_spots(True)}</g>' + card(400, 80, tx(CX, 452, "จุดแดง เลือดออก", 28, RED))
    S[3, "c"] = card(500, 120, tx(CX, 548, "เลือดกำเดาไหล", 26, RED) + tx(CX, 592, "เลือดออกตามไรฟัน", 26, RED))
    # 4 ห้ามแอสไพริน / ไอบูฯ
    S[4, "a"] = app("ยาลดไข้", None, "#7a1020") + f'<g transform="translate({CX - 70},300)">{bottle("แอสไพริน", "#c0263a", False)}</g>' \
        + f'<g transform="translate({CX + 70},300)">{bottle("ไอบูฯ", "#7a4fb5", False)}</g>'
    S[4, "b"] = card(400, 90, tx(CX, 458, "ห้ามกิน! เลือดออกง่าย", 24, RED))
    S[4, "c"] = card(510, 120, f'<g transform="translate(76,580) scale(.6)">{bottle("พารา", GRN, True)}</g>'
                     + tx(CX + 40, 566, "ใช้พาราเซตามอล", 22, GRN) + tx(CX + 40, 600, "ตามฉลาก", 20, "#333", 600), stroke=GRN)
    # 5 เช็ดตัว + ORS
    S[5, "a"] = app("ดูแลที่บ้าน", None, GRN) + f'<g transform="translate({CX},280)">{towel()}</g>' + tx(CX, 420, "เช็ดตัวน้ำธรรมดา", 26, GRN)
    S[5, "b"] = card(450, 120, f'<g transform="translate(80,510) scale(1.3)">{GLASS}</g>' + tx(CX + 40, 500, "น้ำเกลือแร่", 26, "#3c8fc2")
                     + tx(CX + 40, 540, "ORS", 26, "#3c8fc2"), stroke="#3c8fc2")
    S[5, "c"] = card(126, 80, tx(CX, 178, "จิบบ่อย ๆ", 30, GRN), stroke=GRN)
    # 6 ช่วงไข้ลด อันตราย
    S[6, "a"] = red_head("ไข้ลดแล้ว = หาย?") + f'<g transform="translate({CX},300)">{sweaty_face()}</g>'
    S[6, "b"] = card(400, 150, tx(CX, 446, "ซึม · มือเท้าเย็น", 26, RED) + tx(CX, 494, "ปวดท้องมาก", 26, RED) + tx(CX, 530, "เสี่ยงช็อก!", 22, "#333"))
    S[6, "c"] = (bg("#103a2a", "#07170f") + tx(CX, 140, "รีบไปโรงพยาบาล", 30, "#fff")
                 + f'<g transform="translate({CX},300)"><rect x="-90" y="-80" width="180" height="160" rx="16" fill="#fff" stroke="#fff"/>'
                 + f'<path d="M-20,-50 h40 v30 h30 v40 h-30 v30 h-40 v-30 h-30 v-40 h30Z" fill="{RED}"/></g>'
                 + tx(CX, 470, "หรือโทร 1669", 34, "#ffd23f"))
    # 7 กำจัดน้ำขัง
    S[7, "a"] = red_head("ยุงลายวางไข่!") + f'<g transform="translate({CX},360)">{jar(True)}</g>' + f'<g transform="translate({CX + 30},210)"><g id="cpr">{mosquito(1.3)}</g></g>'
    S[7, "b"] = card(420, 120, tx(CX, 470, "คว่ำภาชนะ", 28, GRN) + tx(CX, 512, "ปิดฝาโอ่ง", 28, GRN), stroke=GRN)
    S[7, "c"] = card(560, 90, tx(CX, 616, "เปลี่ยนน้ำทุก 7 วัน", 24, GRN), stroke=GRN)
    # 8 CTA
    S[8, "a"] = (bg("#103a2a", "#07170f") + tx(CX, 120, "ไข้สูงเกิน 2 วัน", 28, "#b9f0cf", 600)
                 + f'<g transform="translate({CX},270) scale(2.2)"><g id="hb8">{SHIELD}</g></g>' + tx(CX, 440, "อย่ารอ ไปหาหมอ", 40, "#ffd23f")
                 + f'<rect x="40" y="520" width="{SW - 80}" height="80" rx="40" fill="{GRN}"/>' + tx(CX, 574, "☎ 1669", 40, "#fff"))
    return S
