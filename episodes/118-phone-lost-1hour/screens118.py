"""ep.118 จอมือถือ "มือถือหาย 1 ชั่วโมงแรก" (helper จาก scenes/screens_base)"""
from scenes import tx, bg, card, call_screen, bank, dialer, SW, SH, INK
from screens_base import CX, RED, GRN, app, red_head, no

BLUE = "#1d4e8f"


def lock(col=GRN, s=1.0):
    return (f'<g transform="scale({s})"><path d="M-26,-6 V-30 Q-26,-56 0,-56 Q26,-56 26,-30 V-6" stroke="{col}" stroke-width="10" fill="none"/>'
            f'<rect x="-40" y="-8" width="80" height="64" rx="12" fill="{col}"/><circle cy="20" r="9" fill="#fff"/></g>')


def sim():
    return (f'<path d="M-60,-80 H30 L60,-50 V80 H-60Z" fill="#f2f4f7" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-34" y="-30" width="68" height="70" rx="8" fill="#e6b84a" stroke="#8a6a10" stroke-width="3"/>'
            f'<path d="M-34,-6 H34 M-34,16 H34 M0,-30 V40" stroke="#8a6a10" stroke-width="3"/>')


def mapview():
    roads = "".join(f'<path d="{d}" stroke="#fff" stroke-width="{w}" fill="none"/>' for d, w in
                    [("M0,260 Q120,230 312,300", 16), ("M140,110 V672", 12), ("M0,470 H312", 10), ("M40,110 L260,672", 8)])
    return (bg("#dfeccf", "#cfe2bb") + f'<rect width="{SW}" height="110" fill="{BLUE}"/>' + tx(CX, 84, "ค้นหาอุปกรณ์", 24, "#fff")
            + roads + f'<rect x="200" y="150" width="80" height="60" fill="#bcd6f0"/>'
            + f'<g transform="translate({CX + 20},380)"><circle r="60" fill="{BLUE}" opacity=".15"/><g id="%%ID%%-pin">'
            f'<path d="M0,0 C-30,-40 -30,-80 0,-80 C30,-80 30,-40 0,0Z" fill="{RED}" stroke="#fff" stroke-width="4"/><circle cy="-56" r="10" fill="#fff"/></g></g>'
            + tx(CX, 600, "มือถือของฉัน · 2 นาทีที่แล้ว", 18, "#333", 600))


def screens():
    S = {}
    # 0 ฮุก: ยอดเงินลดฮวบ (ผลก่อน) -> โทรหาเครื่อง -> 1 ชม.แรก ทำอะไรก่อน?
    S[0, "a"] = bank("385,240")
    S[0, "b"] = call_screen("มือถือของฉัน", "ไม่มีผู้รับสาย...", tx(0, 18, "?", 56), "#6b4a8f", "กำลังโทรออก...")
    S[0, "c"] = card(150, 330, f'<g id="q0" transform="translate({CX},280)"><circle r="70" fill="{RED}"/>' + tx(0, 26, "?", 80, "#fff") + '</g>'
                     + tx(CX, 404, "1 ชม.แรก", 40, RED) + tx(CX, 450, "ต้องทำอะไรก่อน?", 26, "#111"))
    # 1 ธนาคาร
    S[1, "a"] = call_screen("คอลเซ็นเตอร์ธนาคาร", "เบอร์หลังบัตร ATM", tx(0, 22, "฿", 60), BLUE, "กำลังโทรออก...")
    S[1, "b"] = card(130, 230, f'<g transform="translate(80,250)">{lock(RED, .9)}</g>' + tx(CX + 40, 236, "ระงับ", 34, RED) + tx(CX + 40, 280, "แอปธนาคาร", 26, "#111"))
    S[1, "c"] = card(380, 160, "".join(f'<rect x="{34 + k * 86}" y="400" width="72" height="72" rx="16" fill="{c}"/>' + tx(70 + k * 86, 450, t, 34, "#fff")
                                       for k, (t, c) in enumerate([("ก", "#2f7d4f"), ("ข", "#6b4a8f"), ("ค", "#c98a10")]))
                     + tx(CX, 516, "ทุกธนาคาร!", 30, RED))
    # 2 ซิม
    S[2, "a"] = app("ค่ายมือถือ", None, "#6b4a8f") + f'<g transform="translate({CX},330)">{sim()}</g>' + tx(CX, 470, "ซิมในเครื่องที่หาย", 24, "#333", 600)
    S[2, "b"] = card(130, 200, f'<rect x="36" y="160" width="{SW - 120}" height="80" rx="18" fill="#e3e5ea"/>' + tx(52, 210, "รหัส OTP: 48•••", 22, "#222", 800, "start")
                     + f'<g transform="translate({SW - 58},200)">{no(34)}</g>' + tx(CX, 296, "คนร้ายรับไม่ได้", 26, RED))
    S[2, "c"] = card(540, 100, tx(CX, 604, "ระงับซิมแล้ว ✓", 32, GRN), stroke=GRN)
    # 3 ค้นหาอุปกรณ์
    S[3, "a"] = mapview()
    S[3, "b"] = card(150, 110, f'<g transform="translate(70,214) scale(.55)">{lock(INK)}</g>' + tx(CX + 30, 222, "ล็อกเครื่อง", 32, "#111"), stroke=BLUE)
    S[3, "c"] = card(280, 110, f'<g transform="translate(70,334)"><rect x="-22" y="-26" width="44" height="54" rx="6" fill="{RED}"/><rect x="-30" y="-36" width="60" height="10" rx="4" fill="{RED}"/></g>'
                     + tx(CX + 30, 352, "ลบข้อมูล", 32, RED))
    # 4 รหัสผ่าน
    S[4, "a"] = (app("บัญชีของฉัน", None, BLUE) + "".join(
        f'<rect x="24" y="{150 + k * 100}" width="{SW - 48}" height="80" rx="16" fill="#fff" stroke="#c9d0dc" stroke-width="3"/>'
        f'<circle cx="64" cy="{190 + k * 100}" r="22" fill="{c}"/>' + tx(64, 200 + k * 100, g, 24, "#fff") + tx(100, 200 + k * 100, t, 28, "#111", 800, "start")
        for k, (t, c, g) in enumerate([("อีเมล", RED, "@"), ("แอปแชท", GRN, "…")])))
    S[4, "b"] = card(380, 130, tx(40, 420, "รหัสผ่านใหม่", 22, "#555", 600, "start")
                     + f'<rect x="34" y="436" width="{SW - 68}" height="54" rx="10" fill="#f4f6f9" stroke="{BLUE}" stroke-width="3"/>'
                     + f'<text id="pw4" x="50" y="474" font-size="30" font-weight="800" fill="{INK}" style="stroke:none"></text>', stroke=BLUE)
    S[4, "c"] = card(536, 104, tx(CX, 580, "ออกจากระบบ", 30, RED) + tx(CX, 620, "ทุกเครื่อง", 26, "#111"))
    # 5 ขอยืมเงิน
    S[5, "a"] = (bg("#e9edf2", "#dfe5ec") + f'<rect width="{SW}" height="104" fill="#2f7d4f"/>' + tx(CX, 84, "แชทจาก: ลูก", 24, "#fff")
                 + f'<rect x="16" y="140" width="{SW - 60}" height="130" rx="20" fill="#fff"/>' + tx(36, 186, "แม่ ขอยืมเงินด่วน", 22, "#111", 800, "start")
                 + tx(36, 222, "โอนเข้าบัญชีเพื่อน", 20, "#333", 600, "start") + tx(36, 252, "นะ เดี๋ยวคืน", 20, "#333", 600, "start"))
    S[5, "b"] = f'<g transform="translate({CX},205)"><g transform="scale(1.4)">{no(46)}</g></g>' + card(310, 100, tx(CX, 376, "ห้ามโอน!", 40, RED))
    S[5, "c"] = card(530, 90, tx(CX, 586, "☎ โทรถามเจ้าตัวก่อน", 24, GRN), stroke=GRN)
    # 6 1441 + แจ้งความ
    S[6, "a"] = dialer()
    S[6, "b"] = card(450, 100, tx(CX, 494, "แจ้งความ", 30, BLUE) + tx(CX, 530, "สถานี / ออนไลน์", 20, "#333", 600), stroke=BLUE)
    S[6, "c"] = card(130, 150, tx(CX, 176, "เก็บหลักฐาน", 28, RED) + tx(CX, 214, "สลิป · ข้อความ", 22, "#111") + tx(CX, 250, "เลขอ้างอิงธนาคาร", 22, "#111"))
    # 7 ตั้งรหัส
    S[7, "a"] = (bg("#141826", "#0b0e17") + f'<g transform="translate({CX},200)">{lock("#fff", .9)}</g>' + tx(CX, 290, "ใส่รหัสปลดล็อก", 22, "#b9c4dc", 600)
                 + "".join(f'<circle id="%%ID%%-d{k}" cx="{CX - 75 + k * 30}" cy="330" r="10" fill="#fff" opacity=".25"/>' for k in range(6))
                 + "".join(f'<g transform="translate({66 + (k % 3) * 90},{410 + (k // 3) * 66})"><circle r="28" fill="#2a2f40"/>{tx(0, 10, c, 28, "#fff")}</g>'
                           for k, c in enumerate("123456789")))
    S[7, "b"] = card(130, 110, f'<g transform="translate(70,188) scale(.5)">{lock(GRN)}</g>' + tx(CX + 34, 196, "รหัสแอปธนาคาร ✓", 22, GRN), stroke=GRN)
    S[7, "c"] = card(540, 110, tx(CX, 586, "ห้ามจดรหัส", 32, RED) + tx(CX, 626, "ไว้ในเครื่อง", 24, "#111"))
    # 8 CTA
    S[8, "a"] = (bg("#103a2a", "#07170f") + tx(CX, 120, "มือถือหาย ทำตามนี้", 24, "#b9f0cf", 600)
                 + "".join(f'<rect x="28" y="{170 + k * 120}" width="{SW - 56}" height="96" rx="20" fill="{GRN}" stroke="#fff" stroke-width="3"/>'
                           f'<circle cx="74" cy="{218 + k * 120}" r="28" fill="#fff"/>' + tx(74, 230 + k * 120, str(k + 1), 32, GRN)
                           + tx(116, 230 + k * 120, t, 30, "#fff", 800, "start") for k, t in enumerate(["โทรธนาคาร", "ระงับซิม", "ล็อกเครื่อง"])))
    return S
