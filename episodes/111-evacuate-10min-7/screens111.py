"""ep.111 จอมือถือ "ประกาศอพยพ 10 นาที" (helper จาก screens_base)"""
from scenes import tx, bg, card, SW, SH, SKIN, INK
from screens_base import CX, RED, GRN, app, red_head, no, PILL

BLUE = "#1d4e8f"
ORANGE = "#ff8a1c"
SHIELD = '<path d="M0,-40 L34,-26 Q34,22 0,42 Q-34,22 -34,-26Z" fill="#1f9d55" stroke="#fff" stroke-width="4"/><path d="M-14,0 l10,10 l18,-20" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>'


def alert_screen():
    return (bg("#5a0b14", "#1a0306") + f'<rect width="{SW}" height="110" fill="{RED}"/>' + tx(CX, 86, "⚠ แจ้งเตือนฉุกเฉิน", 24, "#fff")
            + card(140, 170, tx(CX, 196, "ประกาศอพยพ!", 36, RED) + tx(CX, 236, "น้ำกำลังเข้าพื้นที่", 20, "#333", 600) + tx(CX, 276, "ออกจากบ้านทันที", 22, RED))
            + tx(CX, 380, "เหลือเวลา", 22, "#ffb3b3", 600)
            + f'<text id="cd0" x="{CX}" y="470" text-anchor="middle" font-size="86" font-weight="800" fill="#fff" style="stroke:none">10:00</text>'
            + f'<rect id="ecg0" x="40" y="510" width="{SW - 80}" height="16" rx="8" fill="#ffd23f"/>')


def bag():
    return (f'<path d="M-90,-60 Q-90,-110 0,-110 Q90,-110 90,-60 V100 Q90,120 70,120 H-70 Q-90,120 -90,100Z" fill="{ORANGE}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-40,-110 Q-40,-150 0,-150 Q40,-150 40,-110" stroke="{INK}" stroke-width="10" fill="none"/>'
            f'<rect x="-60" y="10" width="120" height="70" rx="12" fill="#ffb15c" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-14" y="-50" width="28" height="56" fill="#fff"/><rect x="-28" y="-36" width="56" height="28" fill="#fff"/>')


def doc(label, col, x, y, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-70" y="-46" width="140" height="92" rx="10" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            + tx(0, 10, label, 22, INK) + '</g>')


def ziplock():
    return (f'<rect x="-120" y="-90" width="240" height="190" rx="14" fill="#cfe9ff" fill-opacity=".55" stroke="#4a8ac8" stroke-width="5"/>'
            f'<rect x="-120" y="-90" width="240" height="22" fill="#4a8ac8"/>' + doc("บัตร ปชช.", "#bfe3ff", -30, 0, -6) + doc("โฉนด", "#fff3c4", 30, 30, 5))


def phone_batt(pct="12%"):
    return (f'<rect x="-70" y="-130" width="140" height="260" rx="22" fill="#16181e" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-36" y="-40" width="72" height="110" rx="8" fill="none" stroke="#fff" stroke-width="6"/><rect x="-14" y="-52" width="28" height="12" fill="#fff"/>'
            f'<rect x="-28" y="50" width="56" height="12" fill="{RED}"/>' + tx(0, -70, pct, 28, RED))


def powerbank():
    return (f'<rect x="-110" y="-50" width="140" height="100" rx="16" fill="#3a4a6b" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<circle cx="{-80 + k * 22}" cy="30" r="6" fill="#5cff8a"/>' for k in range(4))
            + f'<path d="M30,0 C80,0 70,-60 110,-60" stroke="{INK}" stroke-width="10" fill="none"/><rect x="100" y="-74" width="30" height="28" rx="4" fill="#9aa4b4"/>')


def valve():
    return (f'<rect x="-130" y="-14" width="260" height="28" fill="#c9ced6" stroke="{INK}" stroke-width="4"/>'
            f'<circle r="44" fill="#ffd23f" stroke="{INK}" stroke-width="5"/><rect x="-70" y="-14" width="140" height="28" rx="10" fill="{RED}" stroke="{INK}" stroke-width="4" transform="rotate(90)"/>')


def breaker():
    return (f'<rect x="-110" y="-120" width="220" height="240" rx="14" fill="#e8ebf0" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-40" y="-70" width="80" height="140" rx="10" fill="#2b2f3a"/>'
            f'<rect id="brk" x="-26" y="0" width="52" height="56" rx="8" fill="{RED}"/>' + tx(0, -84, "MAIN", 20, INK) + tx(0, 104, "OFF", 26, RED))


def shoe():
    return (f'<path d="M-110,20 Q-110,-40 -60,-50 L0,-50 Q20,-10 70,0 Q120,10 120,40 V60 H-110Z" fill="#6b4530" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-114" y="56" width="238" height="18" rx="6" fill="{INK}"/>' + "".join(f'<path d="M{x},-40 l14,10" stroke="#fff" stroke-width="5"/>' for x in (-40, -20, 0)))


def hazards():
    return (f'<path d="M-100,40 l30,-50 l14,30 l20,-40 l16,60Z" fill="#bfe6ff" stroke="#4a8ac8" stroke-width="4"/>'
            f'<path d="M10,40 V-30 M-4,-30 H24" stroke="#5a6475" stroke-width="8"/>'
            f'<path d="M50,30 q20,-30 40,0 t40,0" stroke="#2f7d3a" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="130" cy="28" r="10" fill="#2f7d3a"/>')


def call_child():
    return (bg("#103a2a", "#07170f") + tx(CX, 110, "กำลังโทร...", 22, "#b9f0cf", 600)
            + f'<circle cx="{CX}" cy="230" r="72" fill="#5b8bd8" stroke="#fff" stroke-width="4"/>' + tx(CX, 254, "👦", 60, "#fff")
            + tx(CX, 370, "ลูก", 54, "#fff") + tx(CX, 410, "\"แม่ไปวัดใกล้บ้านนะ\"", 20, "#b9f0cf", 600)
            + f'<g transform="translate({CX},{SH - 100})"><circle r="38" fill="{RED}"/></g>')


def meet_map():
    return (f'<rect x="20" y="150" width="{SW - 40}" height="300" rx="18" fill="#e8f1e4" stroke="{INK}" stroke-width="4"/>'
            + "".join(f'<path d="{d}" stroke="#fff" stroke-width="18" fill="none"/>' for d in ("M20,300 H292", "M150,150 V450"))
            + f'<path d="M70,400 L70,300 L230,300 L230,210" stroke="{RED}" stroke-width="6" stroke-dasharray="14 10" fill="none"/>'
            + tx(70, 430, "🏠", 40) + f'<circle cx="230" cy="200" r="30" fill="{GRN}" stroke="#fff" stroke-width="4"/>' + tx(230, 212, "★", 30, "#fff")
            + tx(CX, 490, "จุดนัดเจอ", 28, GRN))


def door():
    return (f'<rect x="-90" y="-150" width="180" height="300" rx="8" fill="#8a5a2b" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="54" cy="10" r="10" fill="#ffd23f"/><rect x="-140" y="90" width="280" height="80" fill="#4a8ac8" opacity=".7"/>'
            + "".join(f'<path d="M{x},96 q14,-10 28,0" stroke="#fff" stroke-width="4" fill="none"/>' for x in (-120, -60, 0, 60)))


def screens():
    S = {}
    # 0 ฮุก
    S[0, "a"] = alert_screen()
    S[0, "b"] = card(130, 120, tx(CX, 186, "น้ำกำลังมา!", 36, BLUE) + tx(CX, 226, "ออกภายใน 10 นาที", 22, RED), stroke=BLUE)
    S[0, "c"] = card(560, 90, tx(CX, 618, "ลืมของสำคัญ!", 32, RED))
    # 1 กระเป๋า + ยา
    S[1, "a"] = app("หยิบก่อน!", None, ORANGE) + f'<g transform="translate({CX},330)">{bag()}</g>'
    S[1, "b"] = (f'<g id="wt"><rect x="0" y="150" width="{SW}" height="300" fill="#fff7f2"/>'
                 + "".join(f'<g transform="translate({x},{y}) scale(1.6) rotate({r})">{PILL}</g>' for x, y, r in [(100, 260, -20), (200, 300, 15), (130, 370, 30)])
                 + tx(CX, 440, "ยาประจำตัว", 28, RED) + '</g>')
    S[1, "c"] = card(480, 100, tx(CX, 524, "บางตัวหาซื้อไม่ได้", 24, RED) + tx(CX, 560, "ที่ศูนย์พักพิง", 20, "#555", 600))
    # 2 เอกสาร
    S[2, "a"] = (app("เอกสารสำคัญ", None, BLUE) + doc("บัตร ปชช.", "#bfe3ff", CX - 40, 230, -6) + doc("สมุดบัญชี", "#ffd6d6", CX + 30, 330, 5)
                 + doc("โฉนด", "#fff3c4", CX - 20, 440, -3))
    S[2, "b"] = card(150, 260, f'<g transform="translate({CX},280)">{ziplock()}</g>', stroke=BLUE)
    S[2, "c"] = card(450, 110, tx(CX, 500, "📷 ถ่ายรูปเก็บ", 30, GRN) + tx(CX, 540, "ไว้ในมือถือด้วย", 20, "#555", 600), stroke=GRN)
    # 3 แบต
    S[3, "a"] = red_head("แบตใกล้หมด!") + f'<g transform="translate({CX},330)">{phone_batt()}</g>'
    S[3, "b"] = card(150, 230, f'<g transform="translate({CX - 10},270)"><g id="pain">{powerbank()}</g></g>' + tx(CX, 360, "สายชาร์จ + พาวเวอร์แบงก์", 20, GRN), stroke=GRN)
    S[3, "c"] = card(470, 90, tx(CX, 528, "ไม่มีแบต = ติดต่อไม่ได้", 22, RED))
    # 4 แก๊ส + ไฟ
    S[4, "a"] = app("ก่อนออกจากบ้าน", None, "#7a1020") + f'<g transform="translate({CX},300)">{valve()}</g>' + tx(CX, 420, "ปิดวาล์วแก๊ส", 28, RED)
    S[4, "b"] = card(150, 300, f'<g transform="translate({CX},300) scale(.95)">{breaker()}</g>')
    S[4, "c"] = card(480, 110, tx(CX, 526, "มือแห้ง พื้นไม่เปียก", 26, BLUE) + tx(CX, 566, "น้ำเข้าแล้ว ห้ามแตะ!", 22, RED), stroke=BLUE)
    # 5 รองเท้า
    S[5, "a"] = app("แต่งตัวออกจากบ้าน", None, GRN) + f'<g transform="translate({CX},320)">{shoe()}</g>' + tx(CX, 440, "รองเท้าหุ้มส้น", 28, GRN)
    S[5, "b"] = card(150, 230, f'<rect x="16" y="250" width="{SW - 32}" height="130" rx="20" fill="#4a8ac8" opacity=".35"/><g transform="translate({CX - 20},300) scale(.95)">{hazards()}</g>'
                     + tx(CX, 210, "ในน้ำมี…", 26, RED))
    S[5, "c"] = card(470, 90, tx(CX, 526, "ห้ามเท้าเปล่า!", 30, RED))
    # 6 ญาติ + จุดนัด
    S[6, "a"] = call_child()
    S[6, "b"] = meet_map()
    S[6, "c"] = card(560, 80, tx(CX, 612, "ถ้าพลัดหลง เจอกันที่นี่", 22, BLUE), stroke=BLUE)
    # 7 ห้ามกลับเข้าไป
    S[7, "a"] = red_head("ออกมาแล้ว!") + f'<g transform="translate({CX},340)">{door()}</g>'
    S[7, "b"] = card(150, 260, f'<g transform="translate({CX},280) scale(.7)">{door()}</g><g transform="translate({CX},280) scale(2.6)">{no(50)}</g>')
    S[7, "c"] = card(470, 100, tx(CX, 516, "ชีวิตสำคัญกว่า", 30, GRN) + tx(CX, 554, "ทรัพย์สิน", 22, "#555", 600), stroke=GRN)
    # 8 CTA
    S[8, "a"] = (bg("#103a2a", "#07170f") + tx(CX, 120, "10 นาที", 44, "#ffd23f") + tx(CX, 170, "ผ่านไปเร็วมาก", 28, "#b9f0cf", 600)
                 + f'<g transform="translate({CX},310) scale(2.2)"><g id="hb8">{SHIELD}</g></g>'
                 + f'<g transform="translate({CX},470) scale(.5)">{bag()}</g>'
                 + f'<rect x="40" y="560" width="{SW - 80}" height="70" rx="35" fill="{GRN}"/>' + tx(CX, 606, "เตรียมตั้งแต่วันนี้", 26, "#fff"))
    return S
