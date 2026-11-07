def ticket(x, y, s=1.0):
    qr = "".join(f'<rect x="{38 + (k % 4) * 14}" y="{-30 + (k // 4) * 14}" width="12" height="12" fill="#1e1e24"/>' for k in range(16) if (k * 7) % 3)
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-110,-50 H110 V-14 A14,14 0 0 0 110,14 V50 H-110 V14 A14,14 0 0 0 -110,-14Z" fill="#ff4fd8" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M20,-50 V50" stroke="#fff" stroke-width="4" stroke-dasharray="8 8"/><rect x="32" y="-38" width="68" height="68" rx="6" fill="#fff"/>{qr}'
            f'<text x="-46" y="-6" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">TICKET</text><text x="-46" y="32" text-anchor="middle" font-size="26" font-weight="800" fill="#ffd23f">A-12</text></g>')


def phone_shot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-110" width="120" height="220" rx="18" fill="#2a2d3a" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-48" y="-94" width="96" height="188" rx="8" fill="#fff"/>{ticket(0, -20, .4)}'
            f'<path d="M-40,-86 h14 M-40,-86 v14 M40,-86 h-14 M40,-86 v14 M-40,86 h14 M-40,86 v-14 M40,86 h-14 M40,86 v-14" stroke="#1f9d55" stroke-width="5"/>'
            f'<text x="0" y="60" text-anchor="middle" font-size="22" font-weight="800" fill="#1f9d55" style="stroke:none">บันทึกแล้ว</text></g>')


def spinner(x, y, s=1.0):
    dots = "".join(f'<circle cx="{40 * np.cos(k * np.pi / 4):.1f}" cy="{40 * np.sin(k * np.pi / 4):.1f}" r="{5 + k * 1.4:.1f}" fill="#fff" fill-opacity="{.2 + k * .1:.2f}"/>' for k in range(8))
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-70" y="-70" width="140" height="140" rx="20" fill="#2a2d3a" stroke="{ST}" stroke-width="5"/>{dots}</g>'


def phone_low(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-110" width="120" height="220" rx="18" fill="#2a2d3a" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-48" y="-94" width="96" height="188" rx="8" fill="#0d1a3a"/><circle cx="0" cy="-30" r="22" fill="#e0243a"/><text x="0" y="-22" text-anchor="middle" font-size="22" font-weight="800" fill="#fff" style="stroke:none">REC</text>'
            f'<rect x="-30" y="30" width="56" height="30" rx="6" fill="none" stroke="#fff" stroke-width="4"/><rect x="26" y="38" width="6" height="14" fill="#fff"/><rect x="-26" y="34" width="8" height="22" fill="#e0243a"/></g>')


def earplug(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70,-30 Q-90,0 -70,30 L-20,22 Q-10,0 -20,-22Z" fill="#ff9a3c" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M20,-22 Q10,0 20,22 L70,30 Q90,0 70,-30Z" fill="#ff9a3c" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-20,0 Q0,40 20,0" fill="none" stroke="#4cc3ff" stroke-width="5"/></g>')


def speaker(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-80" y="-120" width="160" height="240" rx="14" fill="#2a2d3a" stroke="{ST}" stroke-width="7"/>'
            f'<circle cx="0" cy="-60" r="34" fill="#141826" stroke="#9aa4b4" stroke-width="5"/><circle cx="0" cy="40" r="56" fill="#141826" stroke="#9aa4b4" stroke-width="6"/><circle cx="0" cy="40" r="18" fill="#6b7385"/>'
            f'<path d="M100,-60 q24,40 0,80 M126,-84 q44,64 0,128" fill="none" stroke="#ffd23f" stroke-width="8" stroke-linecap="round"/></g>')


def ear(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,60 Q-60,40 -50,-10 Q-40,-70 10,-70 Q60,-66 60,-14 Q60,20 30,34 Q14,44 10,70 Q4,90 -20,84Z" fill="#ffd2a8" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M-20,20 Q-30,-30 10,-36 Q34,-34 30,-6" fill="none" stroke="#c98a6a" stroke-width="6"/>'
            f'<path d="M80,-40 l16,-10 l-6,20 l18,-6 M84,20 l20,0 l-10,14 l20,2" fill="none" stroke="#e0243a" stroke-width="6" stroke-linecap="round"/></g>')


def qrpay(x, y, s=1.0):
    q = "".join(f'<rect x="{-48 + (k % 6) * 16}" y="{-48 + (k // 6) * 16}" width="14" height="14" fill="#1e1e24"/>' for k in range(36) if (k * 5 + k // 6) % 3)
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-64" y="-64" width="128" height="128" rx="10" fill="#fff" stroke="{ST}" stroke-width="6"/>{q}</g>'


def taxi(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">{car(0, 0, 1.0, "#ffd23f")}<rect x="-30" y="-92" width="60" height="26" rx="6" fill="#1e1e24" stroke="{ST}" stroke-width="4"/>'
            f'<text x="0" y="-72" text-anchor="middle" font-size="20" font-weight="800" fill="#ffd23f" style="stroke:none">TAXI</text></g>')


def clearbag(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-70 Q0,-120 40,-70" fill="none" stroke="#ff4fd8" stroke-width="10"/>'
            f'<rect x="-80" y="-72" width="160" height="140" rx="18" fill="#cfe8ff" fill-opacity=".35" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-56" y="-20" width="40" height="70" rx="8" fill="#2a2d3a"/><rect x="0" y="0" width="56" height="34" rx="6" fill="#5bbf6a"/><circle cx="40" cy="-34" r="14" fill="#ffd23f"/></g>')


def backpack(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-100 Q0,-130 30,-100" fill="none" stroke="{ST}" stroke-width="10"/>'
            f'<rect x="-80" y="-100" width="160" height="200" rx="40" fill="#8a5a2e" stroke="{ST}" stroke-width="7"/>'
            f'<rect x="-56" y="10" width="112" height="70" rx="16" fill="#6a4320" stroke="{ST}" stroke-width="5"/></g>')


def raincoat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-100 Q0,-140 40,-100 L60,-60 L100,60 L60,70 L56,110 H-56 L-60,70 L-100,60 L-60,-60Z" fill="#ffd23f" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-30,-96 Q0,-70 30,-96" fill="#ffd2a8" stroke="{ST}" stroke-width="5"/><path d="M0,-70 V110" stroke="#e0a020" stroke-width="5"/>'
            f'<circle cx="0" cy="-30" r="5" fill="#1e1e24"/><circle cx="0" cy="10" r="5" fill="#1e1e24"/><circle cx="0" cy="50" r="5" fill="#1e1e24"/></g>')


def umbrella(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-100,0 Q-100,-90 0,-90 Q100,-90 100,0 Q80,-14 66,0 Q50,-14 33,0 Q16,-14 0,0 Q-16,-14 -33,0 Q-50,-14 -66,0 Q-80,-14 -100,0Z" fill="#2d6ae0" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M0,0 V90 Q0,110 -20,104" fill="none" stroke="{ST}" stroke-width="8" stroke-linecap="round"/></g>')


def raincloud(x, y, s=1.0):
    drops = "".join(f'<path d="M{-60 + k * 30},{40 + (k % 2) * 20} l-8,24" stroke="#4cc3ff" stroke-width="7" stroke-linecap="round"/>' for k in range(5))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,30 Q-110,24 -100,-6 Q-104,-40 -66,-40 Q-50,-80 -6,-70 Q30,-90 56,-54 Q100,-50 92,-6 Q110,30 76,32Z" fill="#6b7385" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>{drops}</g>')


def plaster(x, y, s=1.0, rot=-20):
    holes = "".join(f'<circle cx="{-10 + (k % 3) * 10}" cy="{-8 + (k // 3) * 16}" r="3" fill="#c98a5a"/>' for k in range(6))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-90" y="-28" width="180" height="56" rx="28" fill="#f0c090" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-30" y="-24" width="60" height="48" rx="6" fill="#fbe2c4"/>{holes}</g>')


def foot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,-80 Q-70,40 -40,80 Q0,100 60,90 Q90,80 80,50 Q40,40 20,-10 Q10,-80 -20,-90Z" fill="#ffd2a8" stroke="{ST}" stroke-width="6"/>'
            f'<circle cx="60" cy="62" r="18" fill="#e0243a" fill-opacity=".8"/><circle cx="-34" cy="-70" r="14" fill="#e0243a" fill-opacity=".8"/></g>')


def clock(x, y, s=1.0, lab=""):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="70" fill="#fff" stroke="{ST}" stroke-width="7"/><circle r="70" fill="none" stroke="#2a2d3a" stroke-width="4"/>'
            f'<path d="M0,0 V-46 M0,0 L34,14" stroke="#1e1e24" stroke-width="9" stroke-linecap="round"/><circle r="8" fill="#e0243a"/>'
            + (f'<text x="0" y="118" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd23f">{lab}</text>' if lab else "") + '</g>')


def mappin(x, y, s=1.0, col="#e0243a"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,60 Q-50,0 -50,-30 A50,50 0 1 1 50,-30 Q50,0 0,60Z" fill="{col}" stroke="{ST}" stroke-width="6"/>'
            f'<circle cx="0" cy="-30" r="18" fill="#fff"/></g>')


def crowdbox(x, y, w, h, n, seed=2, col="#2d6ae0"):
    r = np.random.default_rng(seed)
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#141826" stroke="{ST}" stroke-width="5"/>'
    for _ in range(n):
        cx, cy = x + 22 + r.integers(0, w - 44), y + 22 + r.integers(0, h - 44)
        out += f'<circle cx="{cx}" cy="{cy}" r="15" fill="{col}" stroke="#fff" stroke-width="3"/>'
    return out


def medbox(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-70" y="-50" width="140" height="100" rx="12" fill="#fff" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-70" y="-50" width="140" height="30" rx="12" fill="#e0243a"/><path d="M0,-6 v40 M-20,14 h40" stroke="#e0243a" stroke-width="12"/></g>')


TAGS = ["เกิดเหตุ · <r>แบตหมดกลางคอน</r>", "1 · <r>บัตร + บัตรประชาชน</r>", "2 · <r>พาวเวอร์แบงก์</r>", "3 · <r>ที่อุดหู</r>", "4 · <r>เงินสด</r>",
        "5 · <r>กระเป๋าเล็ก / ใส</r>", "6 · <r>เสื้อกันฝน</r>", "7 · <r>ยา + พลาสเตอร์</r>", "ทริก 1 · <r>นัดจุดเจอ</r>", "ทริก 2 · <r>รอ 15 นาที</r>",
        "เซฟ · <r>แท็กเพื่อนไปคอน</r>"]

CAM = [cam_xy(100.6, 14.2, 2.4, 620), cam_xy(100.6, 14.2, 2.7), cam_xy(101.0, 14.0, 2.9), cam_xy(100.2, 14.4, 2.8), cam_xy(100.8, 13.6, 3.0),
       cam_xy(100.4, 14.0, 2.8), cam_xy(101.2, 14.2, 3.0), cam_xy(100.6, 13.8, 2.9), cam_xy(100.5, 13.9, 3.1), cam_xy(100.7, 14.1, 3.0),
       cam_xy(100.6, 14.0, 2.4)]

ICON = [ticket(0, 0, .5), powerbank(0, 0, .42), earplug(0, 0, .5), cash(0, 0, .4), clearbag(0, 0, .45), raincoat(0, 0, .38), medbox(0, 0, .55)]

SCENES = {
    # 1 บัตร + บัตรประชาชน / แคปหน้าจอ ✓ / เน็ตโหลดค้าง ✗
    1: [g(ticket(190, 150, 1.4)), g(idcard(190, 330, 1.2)), t(190, 460, "บัตร + บัตรประชาชน", 38, "#fff"),
        g(phone_shot(540, 230, 1.2) + tick(610, 110, 32)), t(540, 420, "แคปจอไว้", 40, "#ffd23f"),
        g(spinner(820, 220, 1.1) + xmark(820, 220, .9)), t(820, 360, "เน็ตช้ามาก", 38, "#e0243a"),
        t(820, 440, "คนเป็นหมื่น", 36, "#fff")],
    # 2 พาวเวอร์แบงก์ / ถ่ายคลิปแบตหมด / เช็กกฎงาน
    2: [g(powerbank(200, 230, 1.5)), t(200, 470, "ชาร์จเต็มไว้", 40, "#fff"),
        g(phone_low(500, 220, 1.1)), t(500, 400, "หมดก่อนเพลงสุดท้าย", 32, "#e0243a"),
        g(warn(800, 170, 1.4)), t(800, 300, "เช็กกฎงาน", 44, "#ffd23f"), t(800, 380, "บางงานจำกัดขนาด", 32, "#fff")],
    # 3 ที่อุดหู / ลำโพง 100+ dB / หูอื้อ
    3: [g(earplug(200, 220, 1.5)), t(200, 400, "ที่อุดหู", 50, "#ffd23f"),
        g(speaker(540, 230, 1.0)), t(540, 460, "100+ เดซิเบล", 46, "#e0243a"),
        g(ear(840, 220, 1.2)), t(840, 420, "หูอื้อหลายวัน", 36, "#fff")],
    # 4 เงินสด / QR จ่ายไม่ได้ / น้ำ + แท็กซี่
    4: [g(cash(180, 260, 1.4)), t(200, 440, "พกเงินสด", 48, "#ffd23f"),
        g(qrpay(520, 200, 1.1) + xmark(520, 200, 1.1)), t(520, 340, "สแกนจ่ายไม่ได้", 36, "#e0243a"),
        g(wbottle(760, 220, .9)), g(taxi(880, 270, .6)), t(820, 400, "ซื้อน้ำ · เรียกรถ", 36, "#fff")],
    # 5 กระเป๋าเล็ก/ใส ✓ / เป้ใหญ่ ✗
    5: [g(clearbag(230, 220, 1.5) + tick(330, 110, 36)), t(230, 440, "กระเป๋าเล็ก / ใส", 42, "#fff"),
        g(arrow(400, 230, 520, "#4cff9a")), t(470, 190, "ตรวจเร็ว", 34, "#4cff9a"),
        g(backpack(760, 230, 1.1) + xmark(760, 230, 1.3)), t(760, 440, "หลายงานห้ามกระเป๋าใหญ่", 32, "#e0243a")],
    # 6 เสื้อกันฝน ✓ / ร่ม ✗ / ฝนตก
    6: [g(raincloud(480, 90, 1.0)), g(raincoat(220, 270, 1.3) + tick(320, 140, 34)), t(220, 470, "เสื้อกันฝน", 44, "#ffd23f"),
        g(umbrella(760, 280, 1.2) + xmark(760, 270, 1.2)), t(760, 470, "ห้ามเอาร่มเข้า", 40, "#e0243a")],
    # 7 ยาประจำตัว + พลาสเตอร์ / ยืนหลายชั่วโมง รองเท้ากัด
    7: [g(medbox(180, 200, 1.5)), t(180, 340, "ยาประจำตัว", 40, "#fff"),
        g(plaster(460, 200, 1.2)), t(460, 340, "พลาสเตอร์ยา", 40, "#ffd23f"),
        g(foot(780, 200, 1.0)), g(clock(900, 380, .6)), t(720, 430, "ยืนหลายชั่วโมง", 38, "#fff"), t(720, 490, "รองเท้ากัด!", 40, "#e0243a")],
    # 8 ทริก: นัดจุดเจอ / หลงกันไม่ต้องโทร
    8: [g(f'<rect x="60" y="40" width="440" height="400" rx="20" fill="#1d2a44" stroke="{ST}" stroke-width="6"/><rect x="120" y="70" width="320" height="70" rx="8" fill="#ff4fd8" fill-opacity=".6"/>'
          f'<text x="280" y="120" text-anchor="middle" font-size="40" font-weight="800" fill="#fff">เวที</text>' + crowdbox(110, 170, 340, 140, 16)),
        g(mappin(400, 360, .9, "#ffd23f")), t(280, 490, "นัดจุดเจอ", 50, "#ffd23f"),
        g(f'<g transform="translate(640,280)">{person(0, 1.0, "#e0243a")}</g><g transform="translate(860,280)">{person(0, 1.0, "#2d6ae0")}</g>' + arrow(690, 350, 735) + arrow(810, 350, 765)),
        g(phone_send(750, 120, .55) + xmark(750, 120, .7)), t(750, 440, "ไม่ต้องโทร เดินไปเลย", 36, "#fff")],
    # 9 ทริก: เลิกงาน รอ 15 นาที คนซา
    9: [g(crowdbox(40, 80, 260, 260, 34, 5, "#e0243a")), t(170, 400, "เบียดออกพร้อมกัน", 32, "#e0243a"),
        g(arrow(330, 210, 400)), g(clock(500, 200, 1.0, "15 นาที")),
        g(arrow(600, 210, 670)), g(crowdbox(700, 80, 230, 260, 6, 9, "#1f9d55") + tick(900, 90, 30)), t(815, 400, "คนซา ปลอดภัยกว่า", 32, "#4cff9a")],
    # 10 CTA: กระเป๋าคอน ของ 7 อย่างหล่นลง + เซฟ + แท็กเพื่อน
    10: [g(f'<path d="M150,235 Q215,170 280,235" fill="none" stroke="#ff4fd8" stroke-width="14"/><rect x="60" y="235" width="310" height="260" rx="30" fill="#ff4fd8" fill-opacity=".85" stroke="{ST}" stroke-width="7"/>'
           f'<text x="215" y="400" text-anchor="middle" font-size="54" font-weight="800" fill="#fff">ไปคอน!</text>')]
        + [g(f'<g transform="translate(215,95) scale(1.7)">' + ICON[k] + '</g>') for k in range(7)]
        + [g(pin_save(530, 170, 1.0)), t(530, 300, "เซฟไว้", 44, "#ffd23f"),
           g(phone_send(700, 170, .9) + '<path d="M760,170 h40" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-dasharray="4 14"/>'),
           g(family(870, 200, .8)), t(785, 300, "แท็กเพื่อน", 44, "#fff"),
           t(690, 420, "คอนไหนที่รอไปอยู่?", 54, "#ffd23f"), t(690, 490, "คอมเมนต์บอกหน่อย", 42, "#fff")],
}
