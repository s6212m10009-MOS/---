"""ผังฮอลล์คอนเสิร์ตมุมบน (วาดเอง ไม่มีโลโก้/ชื่องาน) ใช้เป็นฉากหลังแทนแผนที่ใน build.py
พิกัดเดียวกับ #mapg (1080 กว้าง): เวทีบน โซนยืนรูปตัว U วงที่นั่ง 2 ชั้น ทางเข้าล่าง ทางออกซ้าย/ขวา จุดนัดพบ"""
import math
import numpy as np

CX, TOP, BOT, HW = 540, 380, 790, 210   # โซนยืน: x 330..750, ด้านข้างจาก y 380 ลง 790 แล้วโค้งครึ่งวงกลมรัศมี 210
LEN_SIDE = BOT - TOP
LEN = 2 * LEN_SIDE + math.pi * HW


def pt(s, d):
    """จุดบนเส้นขอบโซนยืนที่ระยะ s (เริ่มบนซ้าย วนผ่านล่าง ไปบนขวา) ขยับออกด้านนอก d"""
    if s <= LEN_SIDE:
        return CX - HW - d, TOP + s
    s -= LEN_SIDE
    arc = math.pi * HW
    if s <= arc:
        a = math.pi - s / HW          # 180° -> 0° ผ่านด้านล่าง
        r = HW + d
        return CX + r * math.cos(a), BOT + r * math.sin(a) * 1  # sin ของมุม 180..0 ใช้ค่าบวกให้โค้งลงล่าง
    s -= arc
    return CX + HW + d, BOT - s


def _pt(s, d):
    x, y = pt(s, d)
    if LEN_SIDE < s <= LEN_SIDE + math.pi * HW:
        a = math.pi - (s - LEN_SIDE) / HW
        r = HW + d
        return CX + r * math.cos(a), BOT + r * abs(math.sin(a))
    return x, y


def section(s0, s1, d0, d1, col, lab="", fs=26):
    n = 8
    outer = [_pt(s0 + (s1 - s0) * k / n, d1) for k in range(n + 1)]
    inner = [_pt(s1 - (s1 - s0) * k / n, d0) for k in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in outer + inner) + "Z"
    mx, my = _pt((s0 + s1) / 2, (d0 + d1) / 2)
    t = f'<text x="{mx:.0f}" y="{my + fs * .35:.0f}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="#fff" fill-opacity=".85">{lab}</text>' if lab else ""
    return f'<path d="{d}" fill="{col}" stroke="#1a0f0c" stroke-width="5" stroke-linejoin="round"/>{t}'


def ring(n, d0, d1, cols, labels, gap=10, fs=26):
    out = ""
    w = LEN / n
    for k in range(n):
        out += section(k * w + gap / 2, (k + 1) * w - gap / 2, d0, d1, cols[k % len(cols)], labels[k] if labels else "", fs)
    return out


def heads(x0, y0, x1, y1, n, seed, col="#f7f0df", r=7):
    rg = np.random.default_rng(seed)
    return "".join(f'<circle cx="{rg.uniform(x0, x1):.0f}" cy="{rg.uniform(y0, y1):.0f}" r="{r}" fill="{col}" fill-opacity=".55"/>' for _ in range(n))


def build():
    g = []
    g.append('<rect x="-2000" y="-2000" width="5080" height="5920" fill="#120c10"/>')
    # พื้นฮอลล์
    g.append('<path d="M40,300 H1040 V1250 Q1040,1400 900,1400 H180 Q40,1400 40,1250Z" fill="#2a1a16" stroke="#4a3028" stroke-width="10"/>')
    # วงที่นั่งชั้น 3 (นอก) + ชั้น 2 (ใน)
    outer_lab = [chr(65 + k) for k in range(20)]
    g.append(ring(20, 110, 220, ["#b3242e", "#e2671f", "#c23a26", "#e88a2a"], outer_lab, 12, 30))
    inner_lab = ["S" + chr(66 + k) for k in range(12)]
    g.append(ring(12, 22, 82, ["#d9a43a", "#5f8f96"], inner_lab, 10, 20))
    # โซนยืน
    g.append(f'<path d="M{CX - HW},{TOP} V{BOT} A{HW},{HW} 0 0 0 {CX + HW},{BOT} V{TOP}Z" fill="#7d6660" stroke="#1a0f0c" stroke-width="6"/>')
    g.append(heads(345, 640, 735, 900, 170, 4) + heads(380, 900, 700, 990, 40, 5))
    g.append(f'<text x="{CX}" y="760" text-anchor="middle" font-size="40" font-weight="800" fill="#fff" fill-opacity=".8">STANDING</text>')
    # เวที + ลำโพง
    g.append('<rect x="415" y="420" width="250" height="200" rx="8" fill="#141418" stroke="#fff" stroke-width="5"/>'
             '<text x="540" y="535" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">STAGE</text>')
    g.append('<rect x="372" y="440" width="34" height="80" rx="6" fill="#2a2d3a" stroke="#fff" stroke-width="3"/><rect x="674" y="440" width="34" height="80" rx="6" fill="#2a2d3a" stroke="#fff" stroke-width="3"/>')
    # ทางเข้า + จุดตรวจ (ล่างกลาง)
    g.append('<rect x="440" y="1265" width="200" height="70" rx="10" fill="#1f9d55" stroke="#fff" stroke-width="5"/>'
             '<text x="540" y="1313" text-anchor="middle" font-size="38" font-weight="800" fill="#fff">ทางเข้า</text>'
             + "".join(f'<rect x="{452 + k * 46}" y="1345" width="12" height="40" rx="3" fill="#ffd23f"/>' for k in range(5)))
    # ทางออกซ้าย/ขวา
    for x in (70, 900):
        g.append(f'<rect x="{x}" y="1200" width="110" height="56" rx="8" fill="#1f9d55" stroke="#fff" stroke-width="4"/>'
                 f'<text x="{x + 55}" y="1240" text-anchor="middle" font-size="32" font-weight="800" fill="#fff">EXIT</text>')
    # ร้านค้า / จุดนัดพบ
    g.append('<rect x="60" y="1300" width="150" height="70" rx="10" fill="#e0a020" stroke="#fff" stroke-width="4"/>'
             '<text x="135" y="1346" text-anchor="middle" font-size="32" font-weight="800" fill="#1e1e24">ร้านค้า</text>')
    g.append('<g transform="translate(905,1330)"><path d="M0,40 Q-34,0 -34,-20 A34,34 0 1 1 34,-20 Q34,0 0,40Z" fill="#ffd23f" stroke="#fff" stroke-width="4"/><circle cx="0" cy="-20" r="12" fill="#1e1e24"/></g>'
             '<text x="905" y="1395" text-anchor="middle" font-size="28" font-weight="800" fill="#ffd23f">จุดนัดพบ</text>')
    arena = "\n".join(g)
    # ไฟเวที (#cities: ฮุกสั่งดับ แล้วเปิดกลับ) + วงไฟรอบเวที (#outTh)
    lights = ('<defs><linearGradient id="lbA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff4fd8" stop-opacity=".55"/><stop offset="1" stop-color="#ff4fd8" stop-opacity="0"/></linearGradient>'
              '<linearGradient id="lbB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4cf0ff" stop-opacity=".5"/><stop offset="1" stop-color="#4cf0ff" stop-opacity="0"/></linearGradient>'
              '<radialGradient id="stg"><stop offset="0" stop-color="#c04cff" stop-opacity=".6"/><stop offset="1" stop-color="#c04cff" stop-opacity="0"/></radialGradient></defs>'
              '<g id="cities"><ellipse cx="540" cy="560" rx="330" ry="260" fill="url(#stg)"/>'
              '<path d="M440,620 L340,1000 L470,1000Z" fill="url(#lbA)"/><path d="M500,620 L470,1000 L580,1000Z" fill="url(#lbB)"/>'
              '<path d="M580,620 L560,1000 L680,1000Z" fill="url(#lbA)"/><path d="M640,620 L640,1000 L750,1000Z" fill="url(#lbB)"/></g>'
              '<rect id="outTh" x="412" y="417" width="256" height="206" rx="10" fill="none" stroke="#ff4fd8" stroke-width="6" opacity="0"/>')
    return arena, lights


def cam(px, py, s, sy=720):
    return [round(540 - s * px, 1), round(sy - s * py, 1), s]


CAM = [cam(540, 760, 1.0), cam(540, 1250, 1.6, 880), cam(540, 850, 1.7), cam(540, 560, 1.9), cam(190, 1290, 1.7, 860),
       cam(540, 1300, 1.9, 880), cam(540, 820, 0.95), cam(850, 950, 1.5), cam(860, 1300, 1.6, 860), cam(540, 1180, 1.15),
       cam(540, 820, 0.95)]
