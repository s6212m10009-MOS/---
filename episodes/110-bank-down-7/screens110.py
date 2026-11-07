"""ep.110 จอ "แอปธนาคาร" บนมือถือจอใหญ่ (helper จาก screens_base) — ไม่มีโลโก้/ชื่อธนาคารจริง"""
from scenes import tx, bg, card, SW, SH, SKIN, INK
from screens_base import CX, RED, GRN, app, red_head, no, clock

BLUE = "#1d4e8f"
NAVY = "#1c2a6b"
SHIELD = '<path d="M0,-40 L34,-26 Q34,22 0,42 Q-34,22 -34,-26Z" fill="#1f9d55" stroke="#fff" stroke-width="4"/><path d="M-14,0 l10,10 l18,-20" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>'


def note(val, col, x=0, y=0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-80" y="-40" width="160" height="80" rx="8" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="-42" cy="0" r="20" fill="#fff" opacity=".5"/>' + tx(36, 14, val, 36, "#fff") + '</g>')


def transfer_screen(idp=""):
    """จอโอนเงิน + แถบโหลด (id ส่งเข้า path แถบ)"""
    return (bg(NAVY, "#0b1235") + tx(CX, 100, "โอนเงิน", 26, "#fff")
            + f'<rect x="20" y="140" width="{SW - 40}" height="200" rx="22" fill="#2a3b8f" stroke="#6b82ff" stroke-width="2"/>'
            + tx(40, 186, "สแกนจ่าย: ร้านค้า", 22, "#cdd6ff", 600, "start") + tx(40, 260, "฿350.00", 50, "#fff", 800, "start")
            + tx(40, 310, "ค่าของ 6 ชิ้น", 18, "#9fb0ff", 600, "start")
            + tx(CX, 420, "กำลังทำรายการ...", 22, "#cdd6ff", 600)
            + f'<rect x="30" y="450" width="{SW - 60}" height="22" rx="11" fill="#0b1235" stroke="#6b82ff" stroke-width="2"/>'
            + f'<path {idp} d="M40,461 H{SW - 40}" stroke="#ffd23f" stroke-width="12" stroke-linecap="round" fill="none"/>')


def fail_card(y=150):
    return card(y, 200, f'<circle cx="{CX}" cy="{y + 62}" r="40" fill="{RED}"/>' + tx(CX, y + 80, "✕", 50, "#fff")
                + tx(CX, y + 146, "โอนไม่สำเร็จ", 32, RED) + tx(CX, y + 182, "ระบบขัดข้อง กรุณาลองใหม่", 17, "#555", 600))


def atm():
    return (f'<rect x="-120" y="-150" width="240" height="300" rx="18" fill="#5a6475" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-96" y="-124" width="192" height="130" rx="8" fill="#1a1f2b"/>'
            + tx(0, -70, "ขออภัย", 30, "#ff6b7a") + tx(0, -34, "ไม่สามารถทำรายการได้", 16, "#cdd6ff", 600)
            + f'<rect x="-70" y="40" width="140" height="14" rx="7" fill="#111"/>'
            + "".join(f'<rect x="{-66 + (k % 3) * 46}" y="{72 + (k // 3) * 24}" width="36" height="16" rx="4" fill="#c9ced6"/>' for k in range(6)))


def piggy():
    return (f'<ellipse cx="0" cy="0" rx="110" ry="80" fill="#ff9fb5" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="100" cy="-10" r="28" fill="#ff9fb5" stroke="{INK}" stroke-width="5"/><circle cx="96" cy="-14" r="5" fill="{INK}"/><circle cx="110" cy="-6" r="5" fill="{INK}"/>'
            f'<circle cx="54" cy="-30" r="7" fill="{INK}"/><path d="M-40,-80 L-10,-74 L-30,-60Z" fill="#ff7a9a" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-30" y="-84" width="60" height="10" rx="5" fill="{INK}"/>'
            + "".join(f'<rect x="{x}" y="66" width="22" height="34" rx="6" fill="#ff9fb5" stroke="{INK}" stroke-width="4"/>' for x in (-70, -30, 20, 56)))


def bank_app(name, col, ok):
    mark = (f'<circle r="30" fill="{GRN}"/>' + tx(0, 14, "✓", 40, "#fff")) if ok else (f'<circle r="30" fill="{RED}"/>' + tx(0, 14, "✕", 40, "#fff"))
    return (f'<rect x="-70" y="-70" width="140" height="140" rx="32" fill="{col}" stroke="#fff" stroke-width="5"/>'
            + tx(0, 18, name, 56, "#fff") + f'<g transform="translate(60,-60)">{mark}</g>')


def finger():
    return (f'<path d="M-18,60 V-40 Q-18,-62 0,-62 Q18,-62 18,-40 V10 L60,20 Q80,26 76,50 L66,120 H-30 L-50,60Z" fill="{SKIN}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')


def sms_link():
    return (bg("#f3f4f7", "#e9ebf0") + f'<rect width="{SW}" height="104" fill="#fafafa"/><path d="M0,104 H{SW}" stroke="#ddd" stroke-width="2"/>'
            + f'<circle cx="{CX}" cy="62" r="20" fill="#9aa4b4"/>' + tx(CX, 98, "ไม่รู้จัก", 16, "#333", 600)
            + f'<rect x="16" y="130" width="{SW - 50}" height="190" rx="20" fill="#e3e5ea"/>'
            + tx(32, 172, "แจ้งระบบธนาคารขัดข้อง", 19, "#222", 800, "start") + tx(32, 206, "ยืนยันตัวตนเพื่อแก้ไข", 19, "#444", 600, "start")
            + tx(32, 240, "บัญชีจะถูกระงับใน 24 ชม.", 19, RED, 800, "start") + tx(32, 290, "bank-fix.xyz/login", 20, "#1d6fd0", 800, "start", 'text-decoration="underline"'))


def pin_form():
    return (card(350, 190, tx(40, 392, "รหัสแอป / OTP", 20, "#333", 600, "start")
                 + f'<rect x="36" y="410" width="{SW - 72}" height="56" rx="10" fill="#fff" stroke="#9aa4b4" stroke-width="2"/>'
                 + tx(56, 450, "● ● ● ● ● ●", 26, "#222", 800, "start") + f'<g transform="translate({CX},505) scale(.5)">{no(50)}</g>'))


def bank_card(col="#2a3b8f", label="DEBIT"):
    return (f'<rect x="-120" y="-75" width="240" height="150" rx="16" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-96" y="-40" width="44" height="34" rx="6" fill="#ffd23f"/>'
            + tx(-96, 40, "•••• 4821", 22, "#fff", 800, "start") + tx(96, -44, label, 18, "#cdd6ff", 800, "end"))


def pos():
    return (f'<rect x="-80" y="-120" width="160" height="240" rx="20" fill="#2b2f3a" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-60" y="-100" width="120" height="80" rx="8" fill="#c9e6d2"/>' + tx(0, -48, "อนุมัติ ✓", 22, GRN)
            + "".join(f'<rect x="{-56 + (k % 3) * 40}" y="{0 + (k // 3) * 30}" width="32" height="22" rx="4" fill="#c9ced6"/>' for k in range(9)))


def calendar(day="25", circle=True):
    return (f'<rect x="-110" y="-100" width="220" height="210" rx="16" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-110" y="-100" width="220" height="56" rx="16" fill="{RED}"/>' + tx(0, -60, "ครบกำหนด", 24, "#fff")
            + tx(0, 60, day, 92, INK) + (f'<circle cx="0" cy="30" r="78" fill="none" stroke="{RED}" stroke-width="7"/>' if circle else ""))


def bill(title, amt, y, col):
    return (f'<rect x="30" y="{y}" width="{SW - 60}" height="70" rx="12" fill="#fff" stroke="{col}" stroke-width="4"/>'
            + tx(50, y + 44, title, 22, "#333", 800, "start") + tx(SW - 50, y + 44, amt, 22, col, 800, "end"))


def notebook():
    return (f'<rect x="-110" y="-130" width="220" height="260" rx="10" fill="#fff8d6" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M-90,{y} H90" stroke="#d9c98a" stroke-width="3"/>' for y in range(-70, 120, 40))
            + "".join(f'<circle cx="-110" cy="{y}" r="8" fill="{INK}"/>' for y in (-100, -40, 20, 80))
            + tx(0, -90, "เบอร์ธนาคาร", 24, BLUE) + tx(-80, -46, "☎ 02-xxx-xxxx", 22, INK, 800, "start")
            + tx(-80, -6, "☎ 1xxx", 22, INK, 800, "start"))


def screens():
    S = {}
    # 0 ฮุก: กำลังโอน -> โอนไม่สำเร็จ -> ตู้ ATM ขออภัย
    S[0, "a"] = transfer_screen('id="ecg0" pathLength="2400"')
    S[0, "b"] = fail_card(130)
    S[0, "c"] = card(360, 300, f'<g transform="translate({CX},520) scale(.85)">{atm()}</g>')
    # 1 เงินสดติดบ้าน
    S[1, "a"] = app("เงินสดติดบ้าน", None, GRN) + f'<g transform="translate({CX},330)">{piggy()}</g>'
    S[1, "b"] = (f'<g id="wt"><rect x="0" y="150" width="{SW}" height="320" fill="#f2fff6"/>'
                 + note("100", "#d0142c", CX - 20, 250, -8) + note("100", "#d0142c", CX, 290, 4) + note("20", "#2f9d55", CX + 10, 360, -4)
                 + note("20", "#2f9d55", CX - 10, 410, 6) + '</g>')
    S[1, "c"] = card(500, 110, tx(CX, 556, "พอใช้ 3 วัน", 34, GRN) + tx(CX, 594, "ร้านอาจไม่มีทอน", 20, "#555", 600), stroke=GRN)
    # 2 สองธนาคาร
    S[2, "a"] = app("แอปธนาคาร", None, NAVY) + f'<g transform="translate({CX},300) scale(1.3)">{bank_app("A", "#3a4a6b", False)}</g>' + tx(CX, 450, "ล่ม!", 40, RED)
    S[2, "b"] = card(150, 260, f'<g transform="translate({CX - 75},270)"><g id="pain">{bank_app("A", "#3a4a6b", False)}</g></g>'
                     f'<g transform="translate({CX + 75},270)">{bank_app("B", "#2f7d5a", True)}</g>', stroke=GRN)
    S[2, "c"] = card(440, 100, tx(CX, 504, "บัญชี 2 ธนาคาร", 32, GRN), stroke=GRN)
    # 3 ห้ามกดซ้ำ
    S[3, "a"] = transfer_screen() + f'<path d="M40,461 H130" stroke="#ffd23f" stroke-width="12" stroke-linecap="round"/>'
    S[3, "b"] = card(130, 230, f'<g transform="translate({CX},250) scale(.9)"><g id="tap">{finger()}</g></g>' + tx(CX + 90, 190, "×2", 44, RED))
    S[3, "c"] = card(500, 120, tx(CX, 552, "ตัดเงิน 2 รอบ!", 32, RED) + tx(CX, 592, "เช็กยอดก่อน", 22, BLUE))
    # 4 มิจฉาชีพ
    S[4, "a"] = sms_link()
    S[4, "b"] = pin_form()
    S[4, "c"] = card(560, 80, tx(CX, 612, "มิจฉาชีพ!", 36, RED))
    # 5 บัตร
    S[5, "a"] = app("บัตรเดบิต / เครดิต", None, NAVY) + f'<g transform="translate({CX},260)">{bank_card()}</g>' + f'<g transform="translate({CX + 20},300) rotate(8)">{bank_card("#7a1f3a", "CREDIT")}</g>'
    S[5, "b"] = card(150, 290, f'<g transform="translate({CX},300) scale(.9)">{pos()}</g>', stroke=GRN)
    S[5, "c"] = card(470, 100, tx(CX, 516, "บางครั้งยังรูดได้", 28, GRN) + tx(CX, 552, "ระบบบัตรแยกจากแอป", 18, "#555", 600), stroke=GRN)
    # 6 จ่ายก่อนกำหนด
    S[6, "a"] = app("ค่าใช้จ่ายเดือนนี้", None, "#7a1020") + f'<g transform="translate({CX},310)">{calendar()}</g>'
    S[6, "b"] = card(150, 260, bill("ค่างวด", "฿4,200", 170, RED) + bill("ค่าไฟ", "฿1,150", 250, RED) + bill("ค่าน้ำ", "฿320", 330, RED))
    S[6, "c"] = card(470, 100, tx(CX, 534, "จ่ายก่อน 2–3 วัน", 30, GRN), stroke=GRN)
    # 7 เบอร์ + เพจทางการ
    S[7, "a"] = app("จดไว้ก่อนล่ม", None, BLUE) + f'<g transform="translate({CX},330)">{notebook()}</g>'
    S[7, "b"] = card(150, 200, tx(CX, 220, "✓ เพจทางการ", 32, GRN) + tx(CX, 290, "✕ ข่าวลือ / ลิงก์แปลก", 24, RED))
    S[7, "c"] = (bg("#103a2a", "#07170f") + tx(CX, 110, "กำลังโทร...", 22, "#b9f0cf", 600)
                 + f'<circle cx="{CX}" cy="230" r="72" fill="{GRN}" stroke="#fff" stroke-width="4"/>' + tx(CX, 252, "☎", 60, "#fff")
                 + tx(CX, 370, "คอลเซ็นเตอร์", 38, "#fff") + tx(CX, 410, "เบอร์หลังบัตร / เว็บธนาคาร", 18, "#b9f0cf", 600)
                 + f'<g transform="translate({CX},{SH - 100})"><circle r="38" fill="{RED}"/></g>')
    # 8 CTA
    S[8, "a"] = (bg("#103a2a", "#07170f") + tx(CX, 120, "เงินในแอป", 30, "#b9f0cf", 600) + tx(CX, 170, "≠ เงินในมือ", 40, "#ffd23f")
                 + f'<g transform="translate({CX},300) scale(2.2)"><g id="hb8">{SHIELD}</g></g>'
                 + note("100", "#d0142c", CX - 40, 470, -8) + note("20", "#2f9d55", CX + 40, 490, 6)
                 + f'<rect x="40" y="560" width="{SW - 80}" height="70" rx="35" fill="{GRN}"/>' + tx(CX, 606, "แชร์ให้พ่อแม่", 28, "#fff"))
    return S
