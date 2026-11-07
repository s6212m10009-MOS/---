"""ep.098 จอ "เช็กอาการ BEFAST" บนมือถือจอใหญ่ (ต่อจาก scenes.py ของ ep.097)"""
import math
from scenes import tx, bg, card, SW, SH, SKIN, INK

CX = SW / 2
RED, GRN = "#e0243a", "#1f9d55"


def app(title, letter=None, col="#c0263a"):
    out = bg("#fff7f2", "#f1e4dc") + f'<rect width="{SW}" height="110" fill="{col}"/>' + tx(CX + (22 if letter else 0), 88, title, 24, "#fff")
    if letter:
        out += f'<circle cx="44" cy="76" r="26" fill="#fff"/>' + tx(44, 88, letter, 32, col)
    return out


def red_head(title):
    return bg("#fff7f2", "#f1e4dc") + f'<rect width="{SW}" height="110" fill="#c0263a"/>' + tx(CX, 88, title, 26, "#fff")


def stick(arms="down", tilt=0, col="#3f6fb5", sc=1.0):
    A = {"down": "M0,-30 L-34,22 M0,-30 L34,22", "up": "M0,-30 L-46,-86 M0,-30 L46,-86", "drop": "M0,-30 L-46,-86"}[arms]
    extra = (f'<g id="armd"><path d="M0,-30 L46,-86" stroke="{col}" stroke-width="15" stroke-linecap="round"/></g>' if arms == "drop" else "")
    return (f'<g transform="rotate({tilt}) scale({sc})">'
            f'<path d="M0,-44 V32 M0,32 L-24,96 M0,32 L24,96" stroke="{col}" stroke-width="17" stroke-linecap="round" fill="none"/>'
            f'<path d="{A}" stroke="{col}" stroke-width="15" stroke-linecap="round" fill="none"/>{extra}'
            f'<circle cy="-74" r="28" fill="{SKIN}" stroke="{INK}" stroke-width="4"/></g>')


def eye(blur=False):
    f = ' filter="url(#blr)"' if blur else ""
    return (f'<g{f}><path d="M-80,0 Q0,-56 80,0 Q0,56 -80,0Z" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<circle r="25" fill="#6b4530"/><circle r="11" fill="#111"/><circle cx="8" cy="-8" r="5" fill="#fff"/></g>')


def bigface(droop=False):
    mouth = ('<path d="M-34,22 Q-8,44 14,30 Q30,32 36,56" stroke="#8a3a32" stroke-width="7" fill="none" stroke-linecap="round"/>' if droop
             else '<path d="M-34,22 Q0,52 34,22" stroke="#8a3a32" stroke-width="7" fill="none" stroke-linecap="round"/>')
    eyer = ('<path d="M16,-24 Q30,-14 44,-22" stroke="#2b1d14" stroke-width="7" fill="none" stroke-linecap="round"/>' if droop
            else '<circle cx="30" cy="-20" r="9" fill="#2b1d14"/>')
    return (f'<circle r="86" fill="{SKIN}" stroke="{INK}" stroke-width="5"/><circle cx="-30" cy="-20" r="9" fill="#2b1d14"/>{eyer}{mouth}'
            + (f'<circle cx="36" cy="54" r="24" fill="none" stroke="{RED}" stroke-width="6"/>' if droop else ""))


def no(r=46):
    return f'<circle r="{r}" fill="none" stroke="{RED}" stroke-width="9"/><path d="M{-r * .7:.1f},{-r * .7:.1f} L{r * .7:.1f},{r * .7:.1f}" stroke="{RED}" stroke-width="9"/>'


NEEDLE = (f'<rect x="-30" y="-10" width="60" height="90" rx="28" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M-60,-70 L-6,-12" stroke="#9aa4b4" stroke-width="7" stroke-linecap="round"/><circle cx="0" cy="-4" r="7" fill="{RED}"/>')
PILL = ('<rect x="-30" y="-14" width="60" height="28" rx="14" fill="#fff" stroke="#555" stroke-width="3"/>'
        '<rect x="-30" y="-14" width="30" height="28" rx="14" fill="#ff8a8a" stroke="#555" stroke-width="3"/>')
GLASS = '<path d="M-22,-30 H22 L16,32 H-16Z" fill="#bfe6ff" stroke="#555" stroke-width="3"/>'
BOWL = ('<path d="M-34,-6 H34 Q30,30 0,32 Q-30,30 -34,-6Z" fill="#fff" stroke="#555" stroke-width="3"/>'
        '<path d="M-24,-8 Q0,-28 24,-8" fill="#f4f0e6" stroke="#bbb" stroke-width="2"/>')


def clock(hh=7, mm=42):
    ah, am = math.radians((hh % 12 + mm / 60) * 30), math.radians(mm * 6)
    ticks = "".join(f'<path d="M{80 * math.sin(math.radians(k * 30)):.1f},{-80 * math.cos(math.radians(k * 30)):.1f} '
                    f'L{68 * math.sin(math.radians(k * 30)):.1f},{-68 * math.cos(math.radians(k * 30)):.1f}" stroke="{INK}" stroke-width="5"/>' for k in range(12))
    return (f'<circle r="92" fill="#fff" stroke="{INK}" stroke-width="7"/>{ticks}'
            f'<path d="M0,0 L{48 * math.sin(ah):.1f},{-48 * math.cos(ah):.1f}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M0,0 L{72 * math.sin(am):.1f},{-72 * math.cos(am):.1f}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/><circle r="8" fill="{INK}"/>')


def dialer():
    return (bg("#103a2a", "#07170f") + tx(CX, 110, "กำลังโทร...", 22, "#b9f0cf", 600)
            + f'<circle cx="{CX}" cy="230" r="72" fill="{GRN}" stroke="#fff" stroke-width="4"/>' + tx(CX, 252, "☎", 60, "#fff")
            + tx(CX, 370, "1669", 76, "#fff") + tx(CX, 410, "สายด่วนการแพทย์ฉุกเฉิน", 20, "#b9f0cf", 600)
            + f'<g transform="translate({CX},{SH - 100})"><circle r="38" fill="{RED}"/></g>')


DEFS = '<defs><filter id="blr" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter></defs>'


def screens():
    """คืน {(ฉาก, ขั้น): svg} ขั้น a=ตั้งต้น b,c=ป๊อปทับ"""
    S = {}
    # 0 ฮุก
    S[0, "a"] = (DEFS + app("เช็กอาการด่วน") + f'<g transform="translate({CX},260) scale(1.7)"><g id="bowl0">{BOWL}</g></g>'
                 + tx(CX, 390, "19:42 · กินข้าวเย็น", 24, "#333", 600))
    S[0, "b"] = card(150, 160, tx(CX, 212, "⚠ พูดไม่ชัด", 32, RED) + tx(CX, 270, "ปากเบี้ยว", 38, "#111"))
    S[0, "c"] = card(330, 200, tx(CX, 380, "อาจเป็นเส้นเลือดสมอง!", 22, "#333", 800) + tx(CX, 420, "เวลาทองเหลือ", 19, "#555", 600)
                     + f'<text id="cd0" x="{CX}" y="494" text-anchor="middle" font-size="52" font-weight="800" fill="{RED}" style="stroke:none">4:30:00</text>')
    # 1 B
    S[1, "a"] = app("ทรงตัว", "B") + f'<g transform="translate({CX},330)">{stick("down", 0)}</g>' + tx(CX, 490, "เดินปกติไหม?", 24, "#333", 600)
    S[1, "b"] = (red_head("เดินเซ!") + f'<g transform="translate({CX + 20},330)">{stick("down", 18)}</g>'
                 + tx(CX - 50, 220, "💫", 56) + tx(CX, 490, "เวียนหัว บ้านหมุน", 24, RED))
    S[1, "c"] = card(520, 110, tx(CX, 590, "กะทันหัน!", 38, RED))
    # 2 E
    S[2, "a"] = DEFS + app("การมองเห็น", "E") + f'<g transform="translate({CX},280)">{eye()}</g>' + tx(CX, 430, "มองชัดไหม?", 24, "#333", 600)
    S[2, "b"] = (DEFS + red_head("ตามัว · ภาพซ้อน") + f'<g transform="translate({CX},260)">{eye(True)}</g>'
                 + f'<g opacity=".4">{tx(CX + 12, 438, "1 6 6 9", 56, "#111")}</g>' + tx(CX - 8, 430, "1 6 6 9", 56, "#111"))
    S[2, "c"] = card(500, 130, tx(CX, 552, "ข้างเดียว", 30, RED) + tx(CX, 600, "ขึ้นมาทันที", 26, "#111"))
    # 3 F
    S[3, "a"] = app("ให้ลองยิ้ม", "F") + f'<g transform="translate({CX},300)">{bigface()}</g>' + tx(CX, 450, "ยิ้มเท่ากันไหม?", 24, "#333", 600)
    S[3, "b"] = red_head("มุมปากตก!") + f'<g transform="translate({CX},300)">{bigface(True)}</g>' + tx(CX, 450, "ตกข้างเดียว", 26, RED)
    S[3, "c"] = card(510, 110, tx(CX, 580, "อันตราย!", 40, RED))
    # 4 A
    S[4, "a"] = app("ยกแขน 2 ข้าง", "A") + f'<g transform="translate({CX},350)">{stick("up", 0, sc=1.15)}</g>' + tx(CX, 510, "ยกค้างไว้", 24, "#333", 600)
    S[4, "b"] = (red_head("แขนตกข้างเดียว!") + f'<g transform="translate({CX},350)">{stick("drop", 0, sc=1.15)}</g>'
                 + tx(CX, 510, "อ่อนแรงซีกเดียว", 24, RED))
    S[4, "c"] = card(536, 104, tx(CX, 602, "ไปโรงพยาบาล!", 32, RED))
    # 5 S
    S[5, "a"] = (app("ให้พูดตาม", "S") + f'<rect x="30" y="170" width="{SW - 60}" height="110" rx="30" fill="#fff" stroke="{GRN}" stroke-width="5"/>'
                 + tx(CX, 238, "“วันนี้อากาศดี”", 28, "#111"))
    S[5, "b"] = (f'<path d="M80,426 l-20,40 l50,-40Z" fill="#fff" stroke="{RED}" stroke-width="5"/>'
                 f'<rect x="30" y="320" width="{SW - 60}" height="110" rx="30" fill="#fff" stroke="{RED}" stroke-width="5"/>'
                 + tx(CX, 388, "“วัน...อา...ด...”", 28, RED))
    S[5, "c"] = card(500, 110, tx(CX, 568, "พูดไม่ได้ = อันตราย", 26, RED))
    # 6 ห้ามทำ
    S[6, "a"] = app("ห้ามทำ!", None, "#7a1020") + f'<g transform="translate({CX},280)">{NEEDLE}{no(92)}</g>' + tx(CX, 420, "ห้ามเจาะปลายนิ้ว", 26, RED)
    S[6, "b"] = card(450, 120, "".join(f'<g transform="translate({64 + k * 92},510)">{ic}<g transform="scale(.85)">{no(44)}</g></g>'
                                       for k, ic in enumerate([PILL, GLASS, BOWL])))
    S[6, "c"] = card(586, 70, tx(CX, 632, "เสี่ยงสำลัก!", 30, RED))
    # 7 เวลา + 1669
    S[7, "a"] = app("เริ่มมีอาการกี่โมง?", None, "#1d4e8f") + f'<g transform="translate({CX},280)">{clock()}</g>'
    S[7, "b"] = card(410, 130, tx(CX, 458, "จดเวลาไว้", 24, "#333", 600) + tx(CX, 512, "19:42 น.", 42, "#1d4e8f"), stroke="#1d4e8f")
    S[7, "c"] = dialer()
    # 8 CTA เวลาทอง
    S[8, "a"] = (bg("#103a2a", "#07170f") + tx(CX, 120, "ถึงโรงพยาบาลภายใน", 24, "#b9f0cf", 600) + f'<g transform="translate({CX},280)">{clock(4, 30)}</g>'
                 + tx(CX, 466, "4.5 ชม.", 72, "#ffd23f") + tx(CX, 508, "นับจากเริ่มมีอาการ", 20, "#b9f0cf", 600)
                 + f'<rect x="40" y="556" width="{SW - 80}" height="70" rx="35" fill="{GRN}"/>' + tx(CX, 603, "☎ 1669", 34, "#fff"))
    return S
