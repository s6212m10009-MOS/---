"""ep.107 จอ "เช็กอาการหน้าหนาว" บนมือถือจอใหญ่ (helper จาก screens_base / screens099 / screens105)"""
from scenes import tx, bg, card, SW, SH, SKIN, INK
from screens_base import CX, RED, GRN, app, red_head, no, clock, dialer, NEEDLE
from screens099 import thermo, torso
from screens105 import bottle

BLUE = "#2f7fd0"
DEFS = '<defs><filter id="glw" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter></defs>'
SHIELD = '<path d="M0,-40 L34,-26 Q34,22 0,42 Q-34,22 -34,-26Z" fill="#2f7fd0" stroke="#fff" stroke-width="4"/><path d="M-14,0 l10,10 l18,-20" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>'


def temp_path(w=SW - 40):
    pts = [(0, -190), (40, -184), (70, -150), (110, -146), (140, -100), (180, -94), (210, -40), (250, -36), (w, 0)]
    return "M" + " L".join(f"{x},{y}" for x, y in pts)


def temp_monitor(idp=""):
    col = "#5cc8ff"
    return (bg("#04111d", "#020810") + f'<rect width="{SW}" height="110" fill="#0b2a44"/>' + tx(CX, 84, "อุณหภูมิวันนี้", 24, "#bfe6ff")
            + "".join(f'<path d="M0,{150 + k * 40} H{SW}" stroke="#0f2a3a" stroke-width="2"/>' for k in range(12))
            + tx(30, 190, "32°", 18, "#9fd3ff", 600, "start") + tx(30, 390, "9°", 18, "#9fd3ff", 600, "start")
            + f'<g transform="translate(20,400)"><path d="{temp_path()}" stroke="{col}" stroke-width="12" fill="none" opacity=".45" filter="url(#glw)"/>'
            + f'<path {idp} d="{temp_path()}" stroke="{col}" stroke-width="5" fill="none" stroke-linejoin="round"/></g>'
            + f'<g transform="translate(80,560) scale(.45)">{thermo()}</g>' + tx(200, 590, "ลด 3°C", 50, col)
            + tx(200, 630, "ลมหนาวมาแล้ว", 18, "#bfe6ff", 600))


def vessel(narrow=False):
    w = 26 if narrow else 60
    return (f'<path d="M-130,{-w} Q0,{-w - 10} 130,{-w} V{w} Q0,{w + 10} -130,{w}Z" fill="#ffb3b3" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-130,{-w + 12} Q0,{-w + 4} 130,{-w + 12} V{w - 12} Q0,{w - 4} -130,{w - 12}Z" fill="#d0142c"/>'
            + (f'<path d="M-60,-90 L-40,-50 M60,-90 L40,-50 M-60,90 L-40,50 M60,90 L40,50" stroke="{BLUE}" stroke-width="8" stroke-linecap="round"/>' if narrow else ""))


def bp_meter(sys_="160", dia="100"):
    return (f'<rect x="-110" y="-80" width="220" height="170" rx="22" fill="#eef3f8" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-90" y="-60" width="180" height="100" rx="10" fill="#c9e6d2"/>'
            + tx(0, -10, sys_, 46, RED) + tx(0, 30, dia, 30, "#333") + f'<circle cx="0" cy="66" r="14" fill="{BLUE}"/>')


def bed():
    return (f'<rect x="-120" y="0" width="240" height="60" rx="10" fill="#c98a5a" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-120" y="-30" width="240" height="34" rx="12" fill="#e8f0ff" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-120" y="-70" width="20" height="130" fill="#8a5a2b"/><ellipse cx="-70" cy="-38" rx="34" ry="18" fill="#fff" stroke="{INK}" stroke-width="3"/>')


def wind():
    return "".join(f'<path d="M-130,{y} Q-30,{y - 30} 40,{y} T130,{y}" stroke="#9fd3ff" stroke-width="8" fill="none" stroke-linecap="round"/>' for y in (-50, 0, 50))


def jacket():
    return (f'<path d="M-70,-80 L-30,-100 Q0,-80 30,-100 L70,-80 L100,60 L60,70 L50,0 L50,90 H-50 L-50,0 L-60,70 L-100,60Z" fill="{BLUE}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M0,-86 V90" stroke="#fff" stroke-width="5" stroke-dasharray="10 8"/>')


def shower(col="#9fd3ff"):
    drops = "".join(f'<path d="M{x},{y} q6,12 0,18 q-6,-6 0,-18Z" fill="{col}"/>' for x in (-50, -20, 10, 40) for y in (-10, 40, 90))
    return (f'<path d="M0,-150 V-110 M0,-110 Q0,-80 -50,-70" stroke="#9aa4b4" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-10" cy="-60" rx="80" ry="22" fill="#c9ced6" stroke="{INK}" stroke-width="5"/>{drops}')


def stove():
    smoke = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5b5f66" opacity=".6"/>' for x, y, r in [(-20, -110, 26), (14, -150, 32), (-10, -200, 38), (30, -240, 30)])
    return (smoke + f'<path d="M-70,-50 H70 L50,60 H-50Z" fill="#7a4a2a" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<circle cx="{x}" cy="-56" r="16" fill="#ff5a1a" stroke="#ffd23f" stroke-width="4"/>' for x in (-36, 0, 36)))


def shiver():
    return (f'<path d="M-60,40 Q-80,-60 0,-70 Q80,-60 60,40 Z" fill="#8fb8e8" stroke="{INK}" stroke-width="5"/>'
            f'<circle cy="-110" r="46" fill="#cfe0f0" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-20,-96 q10,-8 20,0 q10,8 20,0" stroke="#3c5a8a" stroke-width="5" fill="none"/>'
            + "".join(f'<path d="M{s * 70},{y} l{s * 18},-8 l-{s * 12},-8 l{s * 18},-8" stroke="{BLUE}" stroke-width="5" fill="none"/>' for s in (-1, 1) for y in (-120, -60)))


def blanket():
    return (f'<path d="M-110,-40 Q0,-90 110,-40 L120,90 Q0,120 -120,90Z" fill="#e0884a" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M{x},-60 V100" stroke="#c96a2a" stroke-width="8"/>' for x in (-60, 0, 60))
            + f'<circle cy="-90" r="40" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>')


def screens():
    S = {}
    # 0 ฮุก: อุณหภูมิดิ่ง -> ความดันพุ่ง -> หน้าหนาว อันตราย
    S[0, "a"] = DEFS + temp_monitor(idp='id="ecg0"')
    S[0, "b"] = card(130, 170, tx(CX, 180, "⚠ ความดันพุ่ง!", 28, RED) + f'<g transform="translate({CX},250) scale(.55)">{bp_meter()}</g>')
    S[0, "c"] = (DEFS + temp_monitor() + card(130, 170, tx(CX, 186, "หน้าหนาว อันตราย!", 26, RED)
                 + tx(CX, 220, "อุณหภูมิยอดดอย", 18, "#555", 600)
                 + f'<text id="cd0" x="{CX}" y="276" text-anchor="middle" font-size="44" font-weight="800" fill="{BLUE}" style="stroke:none">32°C</text>'))
    # 1 เส้นเลือดหดตัว ความดัน
    S[1, "a"] = app("เส้นเลือดตอนหนาว") + f'<g transform="translate({CX},300)">{vessel(False)}</g>'
    S[1, "b"] = (f'<g id="wt"><rect x="0" y="150" width="{SW}" height="300" fill="#fff7f2"/><g transform="translate({CX},300)">{vessel(True)}</g></g>'
                 + card(470, 90, tx(CX, 526, "หดตัว → ความดันขึ้น", 24, RED)))
    S[1, "c"] = card(500, 140, f'<g transform="translate(80,570) scale(.5)">{bp_meter()}</g>' + tx(CX + 40, 560, "วัดเช้า-เย็น", 28, BLUE), stroke=BLUE)
    # 2 ตื่นเช้า
    S[2, "a"] = app("ตื่นเช้าหน้าหนาว") + f'<g transform="translate({CX - 60},250) scale(.6)">{clock(6, 0)}</g>' + f'<g transform="translate({CX},440) scale(.9)">{bed()}</g>'
    S[2, "b"] = card(150, 230, f'<g transform="translate({CX},265)"><g id="pain">{wind()}</g></g>' + tx(CX, 360, "อย่าเจอลมหนาวทันที", 22, RED))
    S[2, "c"] = card(400, 230, f'<g transform="translate({CX},500) scale(.8)">{jacket()}</g>' + tx(CX, 600, "ใส่เสื้อกันหนาวก่อน", 22, GRN), stroke=GRN)
    # 3 อาบน้ำ
    S[3, "a"] = app("อาบน้ำหน้าหนาว", None, BLUE) + f'<g transform="translate({CX},330)">{shower()}</g>'
    S[3, "b"] = card(440, 110, tx(CX, 482, "✕ เย็นจัด  ✕ ร้อนจัด", 24, RED) + tx(CX, 528, "✓ น้ำอุ่น", 28, GRN))
    S[3, "c"] = card(126, 80, tx(CX, 178, "ระวังหน้ามืด!", 30, RED))
    # 4 เหล้า
    S[4, "a"] = app("เหล้าแก้หนาว?", None, "#7a1020") + f'<g transform="translate({CX},300) scale(1.3)">{bottle("เหล้า", "#8a5a2b", False)}</g>'
    S[4, "b"] = card(430, 130, f'<g transform="translate(76,500) scale(.5)">{thermo()}</g>' + tx(CX + 40, 486, "เสียความร้อน", 24, BLUE) + tx(CX + 40, 526, "ตัวเย็นเกิน", 24, BLUE), stroke=BLUE)
    S[4, "c"] = card(580, 70, tx(CX, 626, "ตายได้!", 32, RED))
    # 5 เตาถ่าน
    S[5, "a"] = red_head("เตาถ่านในห้องปิด!") + f'<g transform="translate({CX},400)">{stove()}</g>' + f'<g transform="translate({CX},360) scale(2.4)">{no(50)}</g>'
    S[5, "b"] = card(440, 110, tx(CX, 484, "ควันพิษ CO", 28, RED) + tx(CX, 526, "ไม่มีกลิ่น ไม่มีสี", 22, "#333"))
    S[5, "c"] = card(126, 80, tx(CX, 178, "หลับแล้วไม่ตื่น!", 30, RED))
    # 6 วัคซีน
    S[6, "a"] = app("วัคซีนไข้หวัดใหญ่", None, GRN) + f'<g transform="translate({CX},320) scale(1.6)">{NEEDLE}</g>'
    S[6, "b"] = card(440, 100, tx(CX, 502, "ปีละ 1 ครั้ง", 34, GRN), stroke=GRN)
    S[6, "c"] = card(560, 90, tx(CX, 616, "คนมีโรคประจำตัว", 24, RED))
    # 7 ตัวเย็นเกิน
    S[7, "a"] = red_head("สั่นมาก พูดไม่ชัด!") + f'<g transform="translate({CX},330)"><g id="cpr">{shiver()}</g></g>'
    S[7, "b"] = card(400, 200, f'<g transform="translate({CX},500) scale(.75)">{blanket()}</g>' + tx(CX, 590, "ห่มผ้าให้อุ่น", 24, GRN), stroke=GRN)
    S[7, "c"] = dialer()
    # 8 CTA
    S[8, "a"] = (bg("#0b2a44", "#04111d") + tx(CX, 120, "หนาวนี้ห่วงพ่อแม่", 28, "#bfe6ff", 600)
                 + f'<g transform="translate({CX},270) scale(2.2)"><g id="hb8">{SHIELD}</g></g>' + tx(CX, 440, "โทรไปเตือนด้วย", 40, "#ffd23f")
                 + f'<rect x="40" y="520" width="{SW - 80}" height="80" rx="40" fill="{GRN}"/>' + tx(CX, 574, "☎ 1669", 40, "#fff"))
    return S
