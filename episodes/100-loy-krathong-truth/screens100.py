"""ep.100 จอมือถือ "ลอยกระทงปีนี้ ระวังสารหนู" (helper จาก screens_base = ep.098/099)"""
from scenes import tx, bg, card, SW, SH, SKIN, INK
from screens_base import CX, RED, GRN, app, red_head, no

TOX = "#7fd64a"
DEFS = ('<defs><radialGradient id="moonG"><stop offset="0" stop-color="#fff8d8"/><stop offset=".5" stop-color="#fff2b0" stop-opacity=".5"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="riv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d4a7a"/><stop offset="1" stop-color="#081a33"/></linearGradient>'
        '<linearGradient id="rivT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a8a2a"/><stop offset="1" stop-color="#1f3a10"/></linearGradient></defs>')


def krathong(s=1.0, lit=True):
    pet = "".join(f'<path d="M{k * 22 - 11},-8 L{k * 22},-44 L{k * 22 + 11},-8Z" fill="#5aaa4a" stroke="#1e4a1a" stroke-width="3"/>' for k in range(-3, 4))
    fl = ('<path d="M0,-92 q-10,-14 0,-30 q10,16 0,30Z" fill="#ffd23f"/><circle cy="-100" r="16" fill="#ffd23f" opacity=".35"/>' if lit else "")
    return (f'<g transform="scale({s})"><ellipse cy="0" rx="86" ry="20" fill="#3f8a3a" stroke="#1e4a1a" stroke-width="4"/>{pet}'
            f'<circle cx="-30" cy="-46" r="11" fill="#ff7aa8"/><circle cx="26" cy="-48" r="11" fill="#ffd23f"/><circle cx="0" cy="-54" r="11" fill="#fff"/>'
            f'<rect x="-6" y="-90" width="12" height="40" fill="#fff8e8" stroke="#aa9" stroke-width="2"/>{fl}'
            f'<path d="M14,-56 L22,-104 M20,-56 L32,-100" stroke="#8a3a1a" stroke-width="3"/></g>')


def river(toxic=False, y0=300, moon=True, idw=""):
    waves = "".join(f'<path d="M{(k * 57) % 260 - 20},{y0 + 30 + k * 34} q20,-10 40,0 t40,0" stroke="#9fd8ff" stroke-opacity=".45" stroke-width="3" fill="none"/>' for k in range(10))
    m = f'<circle cx="{CX + 70}" cy="170" r="110" fill="url(#moonG)"/><circle cx="{CX + 70}" cy="170" r="44" fill="#fff6d0"/>' if moon else ""
    return (DEFS + bg("#0b1430", "#1a2550") + m
            + "".join(f'<circle cx="{(k * 97) % SW}" cy="{60 + (k * 53) % 200}" r="2" fill="#fff8d8"/>' for k in range(14))
            + f'<rect {idw} y="{y0}" width="{SW}" height="{SH - y0}" fill="url(#{"rivT" if toxic else "riv"})"/>{waves}')


def kettle():
    return (f'<path d="M-70,60 Q-80,-30 0,-40 Q80,-30 70,60Z" fill="#c9d2dc" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M66,0 Q120,-20 126,-50" stroke="#c9d2dc" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M-30,-40 Q0,-70 30,-40" stroke="{INK}" stroke-width="8" fill="none"/>'
            f'<rect x="-90" y="60" width="180" height="20" rx="8" fill="#444"/>'
            f'<g id="steam5" opacity=".8"><path d="M120,-70 q-14,-24 0,-48 q14,-24 0,-48 M140,-60 q-12,-20 0,-40" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def hand(y=0):
    return (f'<g transform="translate(0,{y})"><path d="M-34,-260 L-26,-40 Q0,-10 26,-40 L34,-260Z" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-46" y="-290" width="92" height="50" rx="10" fill="#c94f7c" stroke="{INK}" stroke-width="4"/></g>')


def screens():
    S = {}
    # 0 ฮุก: คืนลอยกระทงสวยๆ -> อย่าจุ่มมือ -> น้ำเป็นพิษ
    S[0, "a"] = (river(idw='id="w0"') + f'<rect x="20" y="64" width="128" height="104" rx="14" fill="#fff" stroke="{RED}" stroke-width="4"/>'
                 + f'<rect x="20" y="64" width="128" height="34" rx="14" fill="{RED}"/>' + tx(84, 90, "อังคาร", 18, "#fff") + tx(84, 150, "24 พ.ย.", 28, "#111")
                 + "".join(f'<g transform="translate({x},{y}) scale({s})">{krathong(1, True)}</g>' for x, y, s in [(60, 520, .45), (250, 600, .5), (170, 470, .35)])
                 + f'<g id="kt0"><g transform="translate({CX + 40},300) scale(.7)">{hand()}</g><g transform="translate({CX},330)">{krathong(.8)}</g></g>')
    S[0, "b"] = card(190, 120, tx(CX, 244, "⚠ อย่าจุ่มมือ!", 34, RED) + tx(CX, 288, "แม่น้ำสาย · แม่น้ำกก", 22, "#333", 600))
    S[0, "c"] = (f'<rect y="300" width="{SW}" height="{SH - 300}" fill="{TOX}" opacity=".55"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#d8ff9a" stroke-width="3"/>' for x, y, r in [(40, 600, 10), (120, 560, 14), (230, 620, 9), (280, 520, 12), (80, 500, 8)])
                 + card(420, 170, tx(CX, 494, "As", 64, RED) + tx(CX, 560, "พบสารหนู!", 38, RED)))
    # 1 ข่าว คพ. แม่น้ำสาย 3 จุด
    RIVER = f'<path d="M30,180 C110,240 60,330 150,380 S230,520 290,600" stroke="#3c8fc2" stroke-width="22" fill="none" stroke-linecap="round"/>'
    S[1, "a"] = (app("ข่าวด่วน · กรมควบคุมมลพิษ", None, "#c0263a") + bg("#eef3e8", "#dfe8d4").replace("<rect", '<rect y="110"', 1)
                 + f'<path d="M0,250 L{SW},420" stroke="#888" stroke-width="3" stroke-dasharray="10 8"/>' + tx(70, 230, "เมียนมา", 20, "#666", 600) + tx(SW - 60, 470, "ไทย", 22, "#666", 600)
                 + RIVER + tx(200, 300, "แม่น้ำสาย", 24, "#1d4e8f"))
    pins = [(95, 270, "0.017"), (160, 400, "0.013"), (250, 540, "0.012")]
    S[1, "b"] = ("".join(f'<g transform="translate({x},{y})"><circle r="24" fill="{RED}" stroke="#fff" stroke-width="4"/>{tx(0, 9, "!", 26, "#fff")}'
                         f'<rect x="-46" y="28" width="92" height="30" rx="8" fill="#fff" stroke="{RED}" stroke-width="2"/>{tx(0, 50, v, 18, RED)}</g>' for x, y, v in pins)
                 + card(600, 56, tx(CX, 636, "มาตรฐาน 0.010 มก./ล.", 20, "#333", 600), stroke="#888"))
    S[1, "c"] = card(126, 96, tx(CX, 166, "เกินครบ 3 จุด!", 30, RED) + tx(CX, 202, "คาดว่ามาจากเหมืองฝั่งเมียนมา", 16, "#555", 600))
    # 2 สธ. แม่น้ำกก-รวก
    S[2, "a"] = (app("กระทรวงสาธารณสุข", None, "#1d4e8f")
                 + f'<path d="M-10,220 C80,180 200,280 {SW + 10},230" stroke="#3c8fc2" stroke-width="26" fill="none"/>' + tx(CX, 190, "แม่น้ำกก", 28, "#1d4e8f")
                 + f'<path d="M-10,380 C90,340 210,430 {SW + 10},380" stroke="#3c8fc2" stroke-width="22" fill="none"/>' + tx(CX, 350, "แม่น้ำรวก", 26, "#1d4e8f"))
    S[2, "b"] = card(430, 120, "".join(f'<g transform="translate({60 + k * 96},490)"><circle r="38" fill="#3a3d46" stroke="{RED}" stroke-width="4"/>{tx(0, 12, e, 32, "#fff")}</g>'
                                       for k, e in enumerate(["As", "Pb", "Cd"])))
    S[2, "c"] = card(570, 84, tx(CX, 624, "สะสมนาน = อันตราย", 28, RED))
    # 3 อย่าสัมผัสน้ำ/ตะกอน
    S[3, "a"] = (red_head("อย่าสัมผัสน้ำ!") + DEFS + f'<rect y="330" width="{SW}" height="{SH - 330}" fill="url(#riv)"/>'
                 + f'<g transform="translate({CX},400) scale(.8)">{hand()}</g><g transform="translate({CX},250)">{no(70)}</g>')
    S[3, "b"] = card(420, 130, f'<path d="M30,520 Q{CX},490 {SW - 30},520 V540 H30Z" fill="#6b4a2a"/>'
                     + f'<path d="M110,470 h60 q20,0 20,20 v14 h-90Z" fill="{SKIN}" stroke="{INK}" stroke-width="3"/><g transform="translate({SW - 70},490)">{no(34)}</g>'
                     + tx(CX - 30, 452, "ห้ามเหยียบโคลน", 22, RED))
    S[3, "c"] = card(570, 84, tx(CX, 622, "สารพิษอยู่ในตะกอน", 26, RED))
    # 4 ห้ามลงเก็บกระทง/เหรียญ
    S[4, "a"] = (red_head("ห้ามลงเก็บกระทง!") + DEFS + f'<rect y="300" width="{SW}" height="{SH - 300}" fill="url(#riv)"/>'
                 + f'<g transform="translate(90,330)">{krathong(.6)}</g>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="#f1c40f" stroke="#a07a10" stroke-width="3"/>' for x, y in [(200, 420), (240, 450), (180, 470)])
                 + f'<g transform="translate({CX},230)">{no(60)}</g>')
    S[4, "b"] = card(380, 140, tx(CX, 430, "10 ปี (2559–68)", 22, "#333", 600) + tx(CX, 488, "จมน้ำตาย 28 คน", 34, RED))
    S[4, "c"] = card(560, 90, tx(CX, 616, "วัย 45+ เสี่ยง!", 34, RED))
    # 5 ต้มน้ำไม่ช่วย
    S[5, "a"] = app("ต้มน้ำ = ปลอดภัย?", None, "#7a1020") + f'<g transform="translate({CX - 20},330)">{kettle()}</g>'
    S[5, "b"] = card(440, 120, tx(CX, 490, "สารหนู ยังอยู่!", 32, RED) + tx(CX, 530, "ต้มเดือดก็ไม่หาย", 22, "#333", 600))
    S[5, "c"] = card(580, 76, tx(CX, 628, "ขอตรวจประปาหมู่บ้าน", 22, GRN), stroke=GRN)
    # 6 อาการ -> หาหมอ
    S[6, "a"] = (app("อาการเตือน") + "".join(f'<g transform="translate({60 + k * 96},260)"><circle r="42" fill="#fff" stroke="{RED}" stroke-width="5"/>{tx(0, 16, e, 46, "#111")}</g>'
                                            for k, e in enumerate(["🔴", "🤢", "🚽"]))
                 + tx(60, 340, "ผื่นคัน", 20, "#333", 600) + tx(156, 340, "คลื่นไส้", 20, "#333", 600) + tx(252, 340, "ท้องเสีย", 20, "#333", 600))
    S[6, "b"] = card(400, 110, tx(CX, 446, "หลังโดนน้ำ", 22, "#333", 600) + tx(CX, 490, "อาเจียน · ท้องเสียหนัก", 22, RED))
    S[6, "c"] = card(540, 110, f'<rect x="40" y="566" width="56" height="56" rx="10" fill="{RED}"/><path d="M68,574 V614 M48,594 H88" stroke="#fff" stroke-width="10"/>'
                     + tx(CX + 30, 606, "รีบไปหาหมอ!", 30, RED))
    # 7 CTA ลอยปลอดภัย
    S[7, "a"] = (river(False, 360) + tx(CX, 120, "ลอยกระทงปลอดภัย", 28, "#ffd23f")
                 + f'<g transform="translate({CX},470)"><path d="M-120,-10 H120 Q114,80 0,84 Q-114,80 -120,-10Z" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<g transform="translate(0,-6)">{krathong(.6)}</g></g>' + tx(CX, 610, "🛁 อ่าง · 🏊 สระ · 📱 ออนไลน์", 20, "#fff", 600))
    return S
