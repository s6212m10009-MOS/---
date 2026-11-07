"""ep.117 จอมือถือ "ติดลิฟต์ตอนไฟดับ" (helper จาก screens_base)"""
from scenes import tx, bg, card, call_screen, SW, SH, SKIN, INK
from screens_base import CX, RED, GRN, app, red_head, stick, no

DEFS = '<defs><filter id="glw" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter></defs>'


def door(w=200, h=280):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#b9c0ca" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M0,{-h / 2} V{h / 2}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{-w / 2 + 14},{-h / 2 + 10} V{h / 2 - 10} M{w / 2 - 14},{-h / 2 + 10} V{h / 2 - 10}" stroke="#fff" stroke-width="4" opacity=".4"/>')


def hands_pry():
    return (f'<path d="M-46,-20 Q-30,-40 -6,-30 L-4,30 Q-30,40 -46,20Z" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M46,-20 Q30,-40 6,-30 L4,30 Q30,40 46,20Z" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-46,-6 H-90 M46,-6 H90" stroke="{SKIN}" stroke-width="26" stroke-linecap="round"/>')


def ropes():
    return (f'<circle cy="-150" r="40" fill="#5a5d63" stroke="{INK}" stroke-width="5"/><circle cy="-150" r="10" fill="{INK}"/>'
            + "".join(f'<path d="M{-30 + k * 20},-150 V-40" stroke="#6b7280" stroke-width="6"/>' for k in range(4))
            + f'<rect x="-80" y="-40" width="160" height="150" rx="8" fill="#b9c0ca" stroke="{INK}" stroke-width="5"/>'
            + tx(0, 50, "สลิง ×4", 30, "#1d3a7a"))


def brake():
    return (f'<rect x="-14" y="-70" width="28" height="140" fill="#9aa3b2" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-50,-30 L-14,-10 V20 L-50,40Z M50,-30 L14,-10 V20 L50,40Z" fill="{RED}" stroke="{INK}" stroke-width="4"/>')


def bulb():
    return (f'<circle cy="-14" r="40" fill="#ffd23f" stroke="{INK}" stroke-width="5"/><rect x="-18" y="24" width="36" height="26" fill="#9aa3b2" stroke="{INK}" stroke-width="4"/>'
            + "".join(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#ffb020" stroke-width="6" stroke-linecap="round"/>'
                      for x1, y1, x2, y2 in [(-56, -14, -76, -14), (56, -14, 76, -14), (0, -70, 0, -90), (-42, -56, -56, -70), (42, -56, 56, -70)]))


def panel():
    btn = "".join(f'<circle cx="{-46 + (k % 3) * 46}" cy="{-120 + (k // 3) * 50}" r="18" fill="#2a2e36" stroke="#9aa3b2" stroke-width="3"/>'
                  + tx(-46 + (k % 3) * 46, -113 + (k // 3) * 50, str(20 - k), 16, "#c9d0dc", 600) for k in range(6))
    return (f'<rect x="-90" y="-170" width="180" height="340" rx="16" fill="#c7ccd4" stroke="{INK}" stroke-width="5"/>{btn}'
            f'<g id="%%ID%%-bell"><circle cx="-36" cy="70" r="34" fill="#ffd23f" stroke="#7a5a00" stroke-width="5"/>'
            f'<path d="M-52,82 q0,-30 16,-30 q16,0 16,30 Z M-44,88 h16" stroke="#7a5a00" stroke-width="5" fill="#ffe680"/></g>'
            f'<circle cx="40" cy="70" r="32" fill="#3fbf6f" stroke="#145a30" stroke-width="5"/>'
            f'<path d="M28,58 q-3,20 16,28 l7,-7 l-7,-9 l-6,3 q-6,-4 -7,-11 l4,-6 l-7,-7Z" fill="#fff"/>')


def dial(num, label):
    return (bg("#103a2a", "#07170f") + tx(CX, 110, "กำลังโทร...", 22, "#b9f0cf", 600)
            + f'<circle cx="{CX}" cy="230" r="72" fill="{GRN}" stroke="#fff" stroke-width="4"/>' + tx(CX, 252, "☎", 60, "#fff")
            + tx(CX, 370, num, 76, "#fff") + tx(CX, 410, label, 20, "#b9f0cf", 600)
            + f'<g transform="translate({CX},{SH - 100})"><circle r="38" fill="{RED}"/></g>')


def hatch():
    return (f'<rect x="-110" y="-60" width="220" height="24" fill="#5a5d63"/><rect x="-40" y="-60" width="80" height="24" fill="#111"/>'
            f'<g transform="translate(0,40) scale(.7)">{stick("up", 0, "#3f6fb5")}</g>')


def updown():
    return (f'<g id="%%ID%%-mv"><rect x="-50" y="-60" width="100" height="120" rx="8" fill="#b9c0ca" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-90,-40 l20,-30 l20,30 M-90,40 l20,30 l20,-30 M50,-40 l20,-30 l20,30 M50,40 l20,30 l20,-30" stroke="{RED}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def vent():
    slots = "".join(f'<rect x="-100" y="{-60 + k * 26}" width="200" height="12" rx="6" fill="#2a2e36"/>' for k in range(5))
    arrows = "".join(f'<path d="M{-80 + k * 54},90 q10,30 0,60 m-10,-12 l10,12 l10,-12" stroke="#4cc3ff" stroke-width="6" fill="none" stroke-linecap="round"/>' for k in range(4))
    return f'<rect x="-120" y="-80" width="240" height="150" rx="12" fill="#c7ccd4" stroke="{INK}" stroke-width="4"/>{slots}{arrows}'


def fan():
    blades = "".join(f'<path d="M0,0 Q{30},-60 0,-80 Q-24,-50 0,0Z" fill="#9aa3b2" stroke="{INK}" stroke-width="3" transform="rotate({a})"/>' for a in (0, 120, 240))
    return f'<circle r="90" fill="#eef1f5" stroke="{INK}" stroke-width="5"/><g id="%%ID%%-fan">{blades}</g><circle r="12" fill="{INK}"/>'


def battery(pct=15):
    w = int(200 * pct / 100)
    return (f'<rect x="-110" y="-50" width="220" height="100" rx="14" fill="none" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="112" y="-18" width="16" height="36" rx="4" fill="{INK}"/>'
            f'<rect id="%%ID%%-bat" x="-100" y="-40" width="{w}" height="80" rx="8" fill="{RED}"/>' + tx(0, 20, f"{pct}%", 48, INK))


def torch():
    return (f'<path d="M-20,-10 L-60,-70 H60 L20,-10Z" fill="#3a3d46" stroke="{INK}" stroke-width="4"/><rect x="-20" y="-10" width="40" height="110" rx="8" fill="#3a3d46" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-60,-70 L-140,-250 H140 L60,-70Z" fill="#fff6a0" opacity=".55"/><circle cy="40" r="10" fill="{GRN}"/>')


def fist():
    return (f'<g id="%%ID%%-fist"><rect x="-40" y="-36" width="80" height="72" rx="24" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-20,-36 V-6 M0,-36 V-6 M20,-36 V-6" stroke="{INK}" stroke-width="3"/><path d="M40,0 H110" stroke="{SKIN}" stroke-width="30" stroke-linecap="round"/></g>')


def stairs():
    return (f'<path d="M-110,90 V50 H-60 V10 H-10 V-30 H40 V-70 H90 V90Z" fill="#ffd23f" stroke="{INK}" stroke-width="5"/>'
            f'<g transform="translate(10,-60) scale(.55)">{stick("down", 0, "#1d3a7a")}</g>')


def screens():
    """คืน {(ฉาก, ขั้น): svg} ขั้น a=ตั้งต้น b,c=ป๊อปทับ"""
    S = {}
    # 0 ฮุก: (จอโผล่หลังภาพปล่องลิฟต์) ไฟดับ ชั้น 20 -> งัดประตู -> ✕
    S[0, "a"] = (bg("#120606", "#050202") + tx(CX, 120, "⚠ ไฟดับ", 34, "#ff8a3a") + tx(CX, 300, "20", 170, "#ff3a2a")
                 + tx(CX, 360, "ลิฟต์ค้าง", 30, "#ffb3a8", 600))
    S[0, "b"] = (bg("#2b2f37", "#1a1c21") + f'<g transform="translate({CX},330)">{door(230, 360)}<g id="pry0">{hands_pry()}</g></g>'
                 + tx(CX, 580, "จะงัดประตู...", 30, "#fff"))
    S[0, "c"] = (f'<g transform="translate({CX},330)"><g transform="scale(2.6)">{no(46)}</g></g>'
                 + card(540, 100, tx(CX, 606, "อย่าเพิ่งงัด!", 40, RED)))
    # 1 ตั้งสติ: สลิงหลายเส้น -> เบรก -> ไฟฉุกเฉิน
    S[1, "a"] = app("ลิฟต์จะร่วงไหม?", None, "#1d4e8f") + f'<g transform="translate({CX},400)">{ropes()}</g>'
    S[1, "b"] = card(150, 230, f'<g transform="translate({CX - 70},266)">{brake()}</g>' + tx(CX + 50, 256, "เบรก", 34, RED) + tx(CX + 50, 300, "จับราง", 30, "#111"))
    S[1, "c"] = card(520, 130, f'<g transform="translate(78,590) scale(.62)">{bulb()}</g>' + tx(CX + 40, 576, "ไฟฉุกเฉิน", 28, "#111") + tx(CX + 40, 618, "ติดเอง", 30, GRN), stroke=GRN)
    # 2 กระดิ่ง
    S[2, "a"] = app("แผงปุ่มในลิฟต์", None, "#1d4e8f") + f'<g transform="translate({CX},360)">{panel()}</g>'
    S[2, "b"] = (DEFS + f'<g transform="translate({CX},360)"><circle id="%%ID%%-ring" cx="-36" cy="70" r="48" fill="none" stroke="#ffd23f" stroke-width="10" filter="url(#glw)"/>'
                 f'<circle cx="40" cy="70" r="46" fill="none" stroke="#3fbf6f" stroke-width="8"/></g>' + card(120, 80, tx(CX, 172, "🔔 กระดิ่ง / ☎", 28, "#111")))
    S[2, "c"] = card(560, 90, tx(CX, 618, "กดค้างไว้!", 38, RED))
    # 3 โทร รปภ.
    S[3, "a"] = call_screen("รปภ. / นิติบุคคล", "เบอร์ติดลิฟต์ / มือถือ", tx(0, 22, "รปภ", 34), "#1d4e8f", "กำลังโทรออก...")
    S[3, "b"] = card(120, 330, "".join(f'<rect x="34" y="{150 + k * 100}" width="{SW - 68}" height="80" rx="16" fill="#eef4ff" stroke="#1d4e8f" stroke-width="3"/>'
                                       + tx(64, 202 + k * 100, f"{k + 1}", 34, "#1d4e8f", 800, "start") + tx(104, 202 + k * 100, t, 30, "#111", 800, "start")
                                       for k, t in enumerate(["ชื่อตึก", "ลิฟต์ตัวไหน", "ค้างชั้นไหน"])), stroke="#1d4e8f")
    S[3, "c"] = dial("191", "ไม่มีใครรับ โทรแจ้งเหตุ")
    # 4 ห้ามงัด ห้ามปีน
    S[4, "a"] = red_head("ห้ามงัดประตู!") + f'<g transform="translate({CX},330)">{door()}{hands_pry()}<g transform="scale(2.4)">{no(46)}</g></g>'
    S[4, "b"] = card(380, 170, f'<g transform="translate(90,476) scale(.75)">{hatch()}<g transform="translate(0,-10)">{no(70)}</g></g>' + tx(CX + 50, 470, "ห้ามปีน", 30, RED) + tx(CX + 50, 510, "ออกเพดาน", 28, "#111"))
    S[4, "c"] = card(560, 110, f'<g transform="translate(70,615) scale(.42)">{updown()}</g>' + tx(CX + 40, 606, "ลิฟต์อาจขยับ", 26, "#111") + tx(CX + 40, 642, "ได้ทุกเมื่อ!", 26, RED))
    # 5 อากาศ / พัดลม / หายใจ
    S[5, "a"] = app("อากาศไม่หมด", None, GRN) + f'<g transform="translate({CX},280)">{vent()}</g>' + tx(CX, 500, "ลิฟต์มีช่องลม", 28, GRN)
    S[5, "b"] = card(150, 260, f'<g transform="translate({CX},270) scale(.9)">{fan()}</g>' + tx(CX, 390, "พัดลมอาจดับ", 28, RED))
    S[5, "c"] = card(540, 110, tx(CX, 586, "หายใจช้าๆ", 34, GRN) + tx(CX, 626, "พูดให้น้อย", 26, "#111"), stroke=GRN)
    # 6 แบต + ไฟฉาย
    S[6, "a"] = app("แบตเหลือน้อย!") + f'<g transform="translate({CX},300)">{battery(15)}</g>' + tx(CX, 420, "ปิดแอป · ลดแสงจอ", 26, "#333", 600)
    S[6, "b"] = card(450, 80, tx(CX, 502, "ประหยัดไว้โทร!", 32, RED))
    S[6, "c"] = (bg("#0b0d12", "#050608") + f'<g transform="translate({CX},430)">{torch()}</g>' + tx(CX, 600, "เปิดเท่าที่จำเป็น", 30, "#fff6a0"))
    # 7 เคาะ + ตะโกน
    S[7, "a"] = red_head("เคาะประตูแรงๆ!") + f'<g transform="translate({CX},340)">{door()}<g transform="translate(-30,0)">{fist()}</g></g>'
    S[7, "b"] = (f'<path d="M60,236 l-20,40 l56,-34Z" fill="#fff" stroke="{RED}" stroke-width="5"/>'
                 f'<rect x="24" y="130" width="{SW - 48}" height="110" rx="30" fill="#fff" stroke="{RED}" stroke-width="6"/>' + tx(CX, 202, "ติดชั้น 20!", 44, RED))
    S[7, "c"] = card(540, 110, tx(CX, 586, "เป็นระยะ", 34, "#111") + tx(CX, 626, "ไม่ต้องตลอดเวลา", 24, "#555", 600))
    # 8 CTA
    S[8, "a"] = (bg("#103a2a", "#07170f") + tx(CX, 120, "ไฟดับ · ไฟไหม้ · แผ่นดินไหว", 22, "#b9f0cf", 600)
                 + f'<g transform="translate({CX},280)"><rect x="-70" y="-90" width="140" height="180" rx="10" fill="#b9c0ca" stroke="#fff" stroke-width="4"/>'
                 f'<path d="M0,-90 V90" stroke="#555" stroke-width="4"/><g transform="scale(2.1)">{no(46)}</g></g>'
                 + f'<g transform="translate({CX},500) scale(.9)">{stairs()}</g>' + tx(CX, 630, "ใช้บันได", 40, "#ffd23f"))
    return S
