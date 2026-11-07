"""ep.117 ฉาก: ในลิฟต์ (แทนห้องนั่งเล่น ep.097) + ปล่องลิฟต์สำหรับฮุก "ลิฟต์ร่วง"
พิกัดเวที viewBox 0 0 1080 760 (เหมือน scenes.py)"""
from scenes import tx, INK

FLOOR_H = 300          # ระยะห่างชั้นในปล่อง (px)
CAR_Y0, CAR_Y1 = 150, 600  # กรอบตัวลิฟต์ในปล่อง
CAR_X0, CAR_X1 = 330, 750


def room():
    """ภายในลิฟต์ตอนไฟดับ: ผนังสแตนเลส ราวจับ แผงปุ่ม ไฟฉุกเฉินแดงอมส้ม"""
    panels = "".join(
        f'<rect x="{x}" y="70" width="{w}" height="520" fill="url(#steel)" stroke="#5d6470" stroke-width="4"/>'
        f'<path d="M{x + 18},90 V570" stroke="#ffffff" stroke-width="6" opacity=".12"/>'
        for x, w in [(0, 250), (250, 330), (580, 280), (860, 220)])
    granite = "".join(f'<circle cx="{(k * 137) % 1080}" cy="{612 + (k * 53) % 140}" r="{2 + k % 3}" fill="#8a8f99" opacity=".5"/>' for k in range(60))
    buttons = "".join(
        f'<circle cx="{92 + (k % 2) * 46}" cy="{262 + (k // 2) * 44}" r="16" fill="#2a2e36" stroke="#9aa3b2" stroke-width="3"/>'
        + tx(92 + (k % 2) * 46, 269 + (k // 2) * 44, str(20 - k), 16, "#c9d0dc", 600) for k in range(6))
    return (
        '<defs><linearGradient id="steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d949f"/><stop offset=".5" stop-color="#b9c0ca"/><stop offset="1" stop-color="#7f8691"/></linearGradient>'
        '<radialGradient id="emg" cx=".5" cy="0" r=".9"><stop offset="0" stop-color="#ffb070" stop-opacity=".55"/><stop offset=".6" stop-color="#ff6a3a" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient>'
        '<clipPath id="stclip"><rect width="1080" height="760"/></clipPath></defs>'
        '<rect width="1080" height="760" fill="#2b2f37"/>'
        + panels
        # เพดาน + โคมไฟดับ + ไฟฉุกเฉิน
        + '<rect width="1080" height="70" fill="#1d2027"/><rect x="300" y="18" width="480" height="34" rx="8" fill="#3a3f4a" stroke="#555c69" stroke-width="3"/>'
        + '<g id="emlamp"><rect x="500" y="56" width="80" height="22" rx="6" fill="#ff8a3a" stroke="#7a2a10" stroke-width="3"/>'
        + '<circle cx="540" cy="66" r="70" fill="#ffb070" opacity=".35"/></g>'
        + '<rect width="1080" height="760" fill="url(#emg)"/>'
        # ราวจับ
        + '<rect x="0" y="420" width="1080" height="16" rx="8" fill="#d9dee6" stroke="#5d6470" stroke-width="3"/>'
        + "".join(f'<rect x="{x}" y="426" width="12" height="30" fill="#9aa3b2"/>' for x in (240, 560, 880))
        # พื้นหินแกรนิต
        + f'<rect y="590" width="1080" height="170" fill="#4a4e57"/>{granite}<path d="M0,590 H1080" stroke="#20232a" stroke-width="6"/>'
        # แผงปุ่ม (ผนังซ้าย)
        + '<rect x="58" y="150" width="110" height="420" rx="12" fill="#c7ccd4" stroke="#4a505c" stroke-width="4"/>'
        + '<rect x="72" y="166" width="82" height="56" rx="6" fill="#120606" stroke="#4a505c" stroke-width="3"/>'
        + '<text id="lfl" x="113" y="208" text-anchor="middle" font-size="40" font-weight="800" fill="#ff3a2a" style="stroke:none">20</text>'
        + buttons
        + '<g id="bellbtn"><circle cx="113" cy="414" r="24" fill="#ffd23f" stroke="#7a5a00" stroke-width="4"/>'
        + '<path d="M101,422 q0,-22 12,-22 q12,0 12,22 Z M108,426 h10" stroke="#7a5a00" stroke-width="4" fill="#ffe680"/></g>'
        + '<g><circle cx="113" cy="472" r="22" fill="#3fbf6f" stroke="#145a30" stroke-width="4"/>'
        + '<path d="M104,464 q-2,14 12,20 l5,-5 l-5,-6 l-4,2 q-4,-3 -5,-8 l3,-4 l-5,-5Z" fill="#fff"/></g>'
        + '<rect x="78" y="510" width="70" height="40" rx="6" fill="#2a2e36"/>' + tx(113, 538, "◀▶", 20, "#c9d0dc", 600)
    )


def sofa_back():
    return ""


def sofa_front():
    """เงาใต้ตัวละครที่นั่งพื้นลิฟต์"""
    return '<ellipse cx="330" cy="624" rx="200" ry="24" fill="#000" opacity=".35"/>'


def shaft():
    """ปล่องลิฟต์สำหรับฮุก: โลกขยับขึ้น (#floors) = ลิฟต์ร่วงลง"""
    slabs = ""
    for k in range(-3, 22):
        y = CAR_Y1 + k * FLOOR_H
        n = 20 - k
        slabs += (f'<rect x="0" y="{y}" width="1080" height="34" fill="#5a5d63" stroke="#2a2c31" stroke-width="3"/>'
                  f'<rect x="0" y="{y + 34}" width="1080" height="10" fill="#000" opacity=".35"/>'
                  # ประตูชั้น (ผนังขวา)
                  f'<rect x="{CAR_X1 + 60}" y="{y - 250}" width="150" height="250" fill="#6d7480" stroke="#30343b" stroke-width="4"/>'
                  f'<path d="M{CAR_X1 + 135},{y - 250} V{y}" stroke="#30343b" stroke-width="4"/>'
                  + tx(150, y - 50, f"ชั้น {n}", 54, "#ffd23f", 800, extra='opacity=".9"')
                  + "".join(f'<rect x="{x}" y="{y - 210 + j * 70}" width="18" height="10" fill="#9aa3b2"/>' for x in (CAR_X0 - 28, CAR_X1 + 10) for j in range(3)))
    streaks = "".join(f'<rect x="{x}" y="{(k * 233) % 760}" width="4" height="{120 + (k * 37) % 140}" fill="#fff" opacity=".35"/>'
                      for k, x in enumerate([40, 120, 230, 290, 790, 860, 950, 1030, 180, 1000, 300, 820]))
    people = ""
    for cx, col, hair in ((470, "#c94f7c", "#2b2120"), (610, "#3f6fb5", "#3b3330")):
        people += (f'<path d="M{cx - 46},{CAR_Y0 + 420} V{CAR_Y0 + 300} Q{cx - 44},{CAR_Y0 + 250} {cx},{CAR_Y0 + 248} Q{cx + 44},{CAR_Y0 + 250} {cx + 46},{CAR_Y0 + 300} V{CAR_Y0 + 420}Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'
                   f'<path d="M{cx - 40},{CAR_Y0 + 280} L{cx - 74},{CAR_Y0 + 190} M{cx + 40},{CAR_Y0 + 280} L{cx + 74},{CAR_Y0 + 190}" stroke="#f2c9a2" stroke-width="20" stroke-linecap="round"/>'
                   f'<circle cx="{cx}" cy="{CAR_Y0 + 200}" r="42" fill="#f2c9a2" stroke="{INK}" stroke-width="4"/>'
                   f'<path d="M{cx - 42},{CAR_Y0 + 196} Q{cx - 40},{CAR_Y0 + 150} {cx},{CAR_Y0 + 150} Q{cx + 40},{CAR_Y0 + 150} {cx + 42},{CAR_Y0 + 196} Q{cx},{CAR_Y0 + 170} {cx - 42},{CAR_Y0 + 196}Z" fill="{hair}"/>'
                   f'<circle cx="{cx - 14}" cy="{CAR_Y0 + 196}" r="6" fill="#2b1d14"/><circle cx="{cx + 14}" cy="{CAR_Y0 + 196}" r="6" fill="#2b1d14"/>'
                   f'<ellipse cx="{cx}" cy="{CAR_Y0 + 222}" rx="10" ry="14" fill="#6b2a2a"/>')
    cw = CAR_X1 - CAR_X0
    car = (f'<g id="car">'
           # สลิง (ก่อนขาด)
           f'<g id="cab">' + "".join(f'<path d="M{CAR_X0 + cw / 2 - 30 + k * 20},{CAR_Y0 - 30} V-40" stroke="#c9ccd2" stroke-width="5"/>' for k in range(4)) + '</g>'
           # สลิงขาดสะบัด
           f'<g id="cabsnap" opacity="0">' + "".join(
               f'<path d="M{CAR_X0 + cw / 2 - 30 + k * 20},{CAR_Y0 - 30} q{(-1) ** k * 40},-60 {(-1) ** k * 10},-130 q{(-1) ** k * -30},-40 {(-1) ** k * 20},-90" stroke="#c9ccd2" stroke-width="5" fill="none"/>'
               for k in range(4)) + '</g>'
           # คานบน
           f'<rect x="{CAR_X0 + 40}" y="{CAR_Y0 - 40}" width="{cw - 80}" height="30" fill="#3a3d44" stroke="#111" stroke-width="3"/>'
           # ตัวลิฟต์ (ผ่าให้เห็นข้างใน)
           f'<rect x="{CAR_X0}" y="{CAR_Y0}" width="{cw}" height="{CAR_Y1 - CAR_Y0}" fill="#8d949f" stroke="#1b1d22" stroke-width="8"/>'
           f'<rect x="{CAR_X0 + 16}" y="{CAR_Y0 + 16}" width="{cw - 32}" height="{CAR_Y1 - CAR_Y0 - 32}" fill="#3a2a2a"/>'
           f'<rect id="carglow" x="{CAR_X0 + 16}" y="{CAR_Y0 + 16}" width="{cw - 32}" height="{CAR_Y1 - CAR_Y0 - 32}" fill="#ff3a2a" opacity=".25"/>'
           f'<rect x="{CAR_X0 + cw / 2 - 30}" y="{CAR_Y0 + 18}" width="60" height="14" fill="#ff8a3a"/>'
           + people +
           f'<rect x="{CAR_X0 - 10}" y="{CAR_Y1 - 12}" width="{cw + 20}" height="24" fill="#2a2c31"/>'
           # แผ่นเบรกที่ราง
           + "".join(f'<rect x="{x}" y="{CAR_Y1 - 70}" width="30" height="70" fill="#d23a2a" stroke="#111" stroke-width="3"/>' for x in (CAR_X0 - 34, CAR_X1 + 4))
           + '</g>')
    sparks = "".join(
        f'<path d="M{x},{CAR_Y1 - 10} l{dx},{dy}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
        for x in (CAR_X0 - 20, CAR_X1 + 20)
        for dx, dy, c, w in [(-60, -40, "#fff6a0", 6), (-30, -90, "#ffd23f", 5), (40, -70, "#ffb020", 5), (70, -20, "#fff6a0", 4),
                             (-80, 10, "#ffd23f", 4), (20, -110, "#fff", 4), (60, 30, "#ffb020", 3)])
    brlbl = (f'<g id="brlbl" opacity="0"><path d="M{CAR_X1 + 30},{CAR_Y1 - 40} L{CAR_X1 + 110},{CAR_Y1 - 150}" stroke="#ffd23f" stroke-width="6"/>'
             f'<rect x="{CAR_X1 + 60}" y="{CAR_Y1 - 230}" width="270" height="84" rx="16" fill="#1f9d55" stroke="#fff" stroke-width="5"/>'
             + tx(CAR_X1 + 195, CAR_Y1 - 174, "เบรกนิรภัย", 42, "#fff") + '</g>')
    return (f'<g id="shaft"><rect width="1080" height="760" fill="#1a1c21"/>'
            f'<g id="floors">{slabs}</g>'
            # รางนำ
            f'<rect x="{CAR_X0 - 30}" y="0" width="22" height="760" fill="#9aa3b2" stroke="#4a505c" stroke-width="3"/>'
            f'<rect x="{CAR_X1 + 8}" y="0" width="22" height="760" fill="#9aa3b2" stroke="#4a505c" stroke-width="3"/>'
            f'<g id="streaks" opacity="0">{streaks}</g>'
            f'{car}<g id="sparks" opacity="0">{sparks}</g>{brlbl}'
            # ตัวเลขชั้นใหญ่
            f'<g transform="translate(40,30)"><rect width="230" height="120" rx="14" fill="#120606" stroke="#ff3a2a" stroke-width="5"/>'
            f'<text id="bigfl" x="115" y="98" text-anchor="middle" font-size="96" font-weight="800" fill="#ff3a2a" style="stroke:none">20</text>'
            f'<path id="flarrow" d="M200,20 v40 l-14,-14 M200,60 l14,-14" stroke="#ff3a2a" stroke-width="6" fill="none" opacity="0"/></g>'
            + tx(1040, 740, "ภาพจำลอง", 26, "#cfd5de", 600, "end")
            + '</g>')
