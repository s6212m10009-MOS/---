"""สร้าง video/index.html ของตอน 055 (ถ้าน้ำแข็งขั้วโลกละลายหมด โลกจะเป็นยังไง?)
แผนที่โลก + พื้นที่น้ำท่วมโดยประมาณ + ฉากโมชั่นลอยบนแผนที่ + ลายน้ำช่อง (engine จาก ep.052)
  python build.py   (ต้องมี video/timing_gm.json, video/audio_gm/NN_t.wav, NN.json จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np
import sys
sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
WORLDLINE = (V / "world-line.txt").read_text()
N = 6

rows = []
for l in (HERE / "script.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"\| (\d+) \| [\d–]+ \| (.*?) \| (.*?) \| .*\|$", l)
    if m:
        rows.append(m.group(3))
assert len(rows) == N, len(rows)


def chunk(text, limit=17):
    parts, cur = [], ""
    for w in re.findall(r"\S*\[[^\]]*\]\S*|\S+", text):
        if cur and len(re.sub(r"[\[\]]", "", cur + " " + w)) > limit:
            parts.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        parts.append(cur)
    return parts


CAPS = [chunk(r) for r in rows]
SR = 16000


def envelope(wav):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.abs(np.frombuffer(raw, dtype="<f4"))
    win = int(SR * 0.03)
    return np.convolve(x, np.ones(win) / win, mode="same")


SYNC = []
for i, chunks in enumerate(CAPS):
    env = envelope(V / "audio_gm" / f"{i:02}_t.wav")
    voiced = np.where(env > env.max() * 0.08)[0]
    t0, t1 = voiced[0] / SR, voiced[-1] / SR
    w = [len(re.sub(r"[\s\[\]]", "", c)) for c in chunks]
    cuts, acc = [], 0
    for k in range(len(chunks) - 1):
        acc += w[k]
        t = t0 + (t1 - t0) * acc / sum(w)
        a, b = max(int((t - .4) * SR), int(t0 * SR)), min(int((t + .4) * SR), int(t1 * SR))
        cuts.append((a + int(np.argmin(env[a:b]))) / SR if b > a else t)
    starts = [t0] + cuts
    for k in range(1, len(starts)):
        starts[k] = max(starts[k], starts[k - 1] + .5)
    off = LINES[i]["start"]
    SYNC.append([[round(off + s, 2), round(off + (starts[k + 1] if k + 1 < len(starts) else t1 + .3), 2)] for k, s in enumerate(starts)])

# เวลาที่คำในเสียงพากย์เริ่มออกเสียง (จากเวลาต่อตัวอักษรของ ElevenLabs) ใช้เป็นคิวภาพ
ALIGN = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]


def kw(i, word, nth=0):
    s = "".join(c["w"] for c in ALIGN[i])
    p = -1
    for _ in range(nth + 1):
        p = s.index(word, p + 1)
    return round(LINES[i]["start"] + ALIGN[i][p]["t"], 2)


CUE = {
    "glass": kw(1, "น้ำแข็ง"), "now": kw(1, "ละลายจริง"), "gl2": kw(1, "กรีนแลนด์", 1), "an2": kw(1, "แอนตาร์กติกา", 1), "n270": kw(1, "สองร้อยเจ็ดสิบ"), "n135": kw(1, "หนึ่งร้อยสามสิบห้า"), "six": kw(1, "หกเท่า"), "nochange": kw(1, "แทบไม่ขึ้น"), "gl": kw(1, "กรีนแลนด์"), "an": kw(1, "แอนตาร์กติกา"), "m70": kw(1, "หกสิบห้า"),
    "ny": kw(2, "นิวยอร์ก"), "ld": kw(2, "ลอนดอน"), "vn": kw(2, "เวนิส"), "sh": kw(2, "เซี่ยงไฮ้"), "nl": kw(2, "เนเธอร์แลนด์"), "bd": kw(2, "บังกลาเทศ"), "ppl": kw(2, "หนึ่งในสิบ"),
    "fl": kw(3, "ฟลอริดา"), "am": kw(3, "แอมะซอน"),
    "cur": kw(4, "กระแสน้ำ"), "weak": kw(4, "อ่อนลง"), "white": kw(4, "น้ำแข็งสีขาว"), "heat": kw(4, "ดูดความร้อน"),
    "bkk": kw(5, "กรุงเทพ"), "plain": kw(5, "ภาคกลาง"), "years": kw(5, "หลายพันปี"), "cm20": kw(5, "ยี่สิบ"), "q": kw(5, "คุณคิดว่า"),
}

SC = [0.0] + [round(LINES[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]

TAGS = ["น้ำแข็งขั้วโลกละลาย <r>WHAT IF?</r>", "ตัวจริงคือ<r>น้ำแข็งบนแผ่นดิน</r>", "<r>เมืองดัง</r>หายไปใต้ทะเล",
        "แผนที่โลก<r>เปลี่ยนรูป</r>", "อากาศทั้งโลก<r>ปั่นป่วน</r>", "แล้ว<r>ไทย</r>ล่ะ?"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
INK = "#1E1E24"
# id, lon, lat, ป้าย, ชื่อคิวที่โผล่, ฉากสุดท้ายที่ยังแสดง
LOFF = {"ny": (120, 0), "sh": (-125, 0), "ld": (-110, 25), "vn": (60, 150), "an": (-150, 0)}  # เลื่อนป้าย (หน่วยหมุด) ไม่ให้ทับกัน/ล้นขอบ
PINS = [("gl", -41, 74, "กรีนแลนด์ +7 ม.", "gl", 1), ("an", 25, -80, "แอนตาร์กติกา +58 ม.", "an", 1),
        ("ny", -74.0, 40.7, "นิวยอร์ก", "ny", 2), ("ld", -0.13, 51.5, "ลอนดอน", "ld", 2), ("vn", 12.3, 45.4, "เวนิส", "vn", 2), ("sh", 121.5, 31.2, "เซี่ยงไฮ้", "sh", 2),
        ("fl", -81.5, 28.0, "ฟลอริดา หายไป", "fl", 3), ("am", -62, -3.2, "แอมะซอน → ทะเลใน", "am", 3),
        ("bkk", 100.5, 13.75, "กรุงเทพฯ สูงแค่ 1–2 ม.", "bkk", 5)]


def rawcam(lon, lat, k, sx, sy):
    """วางจุด (lon,lat) ไว้ที่ (sx,sy) ด้วยซูม k แล้วบีบกล้องไม่ให้เห็นขอบแผนที่ (ต้องเต็มจอ 1080x1920 เสมอ ต้องใช้ k>=1.07)"""
    assert k * 1800 >= 1920 and k * 3600 >= 1080
    x = min(0, max(1080 - 3600 * k, sx - mx(lon) * k))
    y = min(0, max(1920 - 1800 * k, sy - my(lat) * k))
    return [round(x, 1), round(y, 1), k]


CAM = [rawcam(-8, 0, 1.07, 540, 960),                  # ฮุก: ใช้กล้องเดียวกับฉาก 1 (ซ่อนอยู่ใต้ลูกโลก)
       rawcam(-8, 0, 1.07, 540, 960),                  # ขั้วเหนือ + ขั้วใต้ในจอเดียว (ละติจูดเต็ม 180 องศา)
       rawcam(-32, 0, 1.07, 540, 960),                 # เมืองฝั่งแอตแลนติก: นิวยอร์ก ลอนดอน เวนิส
       rawcam(-68, 12, 1.6, 540, 1200),                # อเมริกา: ฟลอริดา + แอมะซอน
       rawcam(-38, 45, 1.2, 540, 950),                 # แอตแลนติกเหนือ: กระแสน้ำ
       rawcam(100.6, 14.6, 8.0, 540, 1180)]            # ไทย
CAM2 = [rawcam(100, 0, 1.07, 540, 960), rawcam(47, 0, 1.07, 540, 960)]  # ฉากเมือง: แพนไปเซี่ยงไฮ้ แล้วไปเนเธอร์แลนด์+บังกลาเทศ


def poly(pts):
    return "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in pts) + "Z"


# พื้นที่ทะเลใหม่ "โดยประมาณ" (ภาพประกอบ ไม่ใช่แบบจำลองความสูงจริง) อ้างอิงแผนที่ National Geographic 2013
FLOOD = {
    "nl": [(3.4, 51.2), (4.0, 53.0), (5.5, 53.5), (7.2, 53.5), (8.6, 54.0), (8.1, 55.6), (9.8, 57.3), (10.9, 56.5), (10.3, 55.0), (8.2, 53.0), (6.6, 52.0), (5.0, 51.3)],
    "bd": [(88.2, 21.6), (88.7, 23.4), (89.4, 24.8), (91.0, 25.0), (92.2, 23.2), (91.9, 21.8), (90.2, 21.7)],
    "vn": [(12.4, 45.4), (11.2, 45.8), (9.6, 45.4), (8.4, 45.1), (9.9, 44.9), (12.5, 44.4)],
    "sh": [(121.9, 31.0), (120.6, 32.6), (118.6, 33.6), (117.4, 32.5), (119.4, 31.3), (120.6, 30.3)],
    "fl": [(-80.0, 25.1), (-81.8, 25.1), (-82.8, 27.5), (-82.7, 29.0), (-83.7, 29.9), (-85.4, 29.7), (-84.5, 30.6), (-81.4, 30.7), (-80.5, 28.5), (-80.0, 26.5)],
    "am": [(-50.0, 0.5), (-52.0, -1.6), (-56.0, -2.9), (-60.0, -3.8), (-65.0, -4.0), (-70.0, -4.4), (-73.5, -5.0), (-75.0, -3.6), (-72.0, -2.2), (-67.0, -1.6),
           (-62.0, -1.4), (-57.0, -0.6), (-53.0, 0.8), (-50.6, 1.9)],
    "th": [(100.0, 13.3), (99.7, 13.8), (99.6, 14.6), (99.8, 15.4), (100.0, 16.0), (100.3, 16.6), (100.7, 16.2), (100.9, 15.2), (101.1, 14.4), (101.3, 13.8), (101.0, 13.4), (100.6, 13.5)],
}
FLOOD_SVG = "".join(f'<path id="fd_{k}" class="fd" d="{poly(p)}" fill="#29a8ff" fill-opacity=".72" stroke="#bff3ff" stroke-width="2" vector-effect="non-scaling-stroke" stroke-linejoin="round" opacity="0"/>' for k, p in FLOOD.items())
GULF = [(-80, 25), (-77, 31), (-72, 36), (-62, 40), (-48, 43), (-34, 47), (-20, 52), (-8, 57), (4, 62), (12, 67)]
GULF_D = "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in GULF)


def txt(x, y, s, size=44, col="#fff", idn="", anchor="middle"):
    t = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{size*0.28:.1f}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
    return f'<g id="{idn}">{t}</g>' if idn else t


def W(idn, inner):
    return f'<g id="{idn}">{inner}</g>' if idn else inner


def ice(x, y, s=1.0):
    """ก้อนน้ำแข็งแตก ฐานอยู่ที่ y"""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-170,0 L-150,-250 L-60,-380 L70,-340 L160,-230 L175,0Z" fill="#dff6ff" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-150,-250 L-60,-380 L70,-340 L-20,-250Z" fill="#ffffff"/>'
            f'<path d="M160,-230 L175,0 L60,0 L70,-200Z" fill="#9fd8f5"/>'
            f'<path d="M-40,-300 L-10,-200 L-60,-120 L-20,-40 M60,-260 L40,-150 L90,-80" fill="none" stroke="#6cc3ee" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>')


def person(x, y, col, idn):
    return W(idn, f'<g transform="translate({x},{y})"><circle cy="-62" r="22" fill="{col}" stroke="#fff" stroke-width="5"/>'
             f'<path d="M-30,0 V-22 Q-30,-38 -14,-38 H14 Q30,-38 30,-22 V0Z" fill="{col}" stroke="#fff" stroke-width="5"/></g>')


def box(x, y, w, h, top, sub, col, idn, tsize=46):
    return W(idn, f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#fff" stroke="{col}" stroke-width="9"/>'
             f'<text x="{x+w/2}" y="{y+h*0.47}" font-size="{tsize}" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{top}</text>'
             f'<text x="{x+w/2}" y="{y+h*0.82}" font-size="{tsize*0.95:.0f}" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{sub}</text>')


CHECK = '<circle r="34" fill="#1f9d55" stroke="#fff" stroke-width="6"/><path d="M-15,1 L-4,13 L17,-11" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'

GLASS = ('<path d="M60,120 L80,420 Q82,440 102,440 H258 Q278,440 280,420 L300,120" fill="#bfe9ff" fill-opacity=".25" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>'
         '<path id="v1w" d="M72,250 L82,420 Q84,432 102,432 H258 Q276,432 278,420 L288,250Z" fill="#2f9fe0" fill-opacity=".85"/>'
         '<path d="M70,250 H290" stroke="#e0243a" stroke-width="5" stroke-dasharray="14 10"/>'
         '<g id="v1c"><rect x="120" y="200" width="80" height="72" rx="10" fill="#eafaff" stroke="#fff" stroke-width="6" transform="rotate(-8 160 236)"/>'
         '<rect x="190" y="215" width="62" height="56" rx="9" fill="#d6f3ff" stroke="#fff" stroke-width="5" transform="rotate(10 221 243)"/></g>')

VIG = {
    1: W("v1g", GLASS + txt(640, 150, "ขั้วโลกเหนือ = น้ำแข็งลอยน้ำ", 44)
         + W("v1n", txt(640, 260, "ละลายแล้ว", 56) + txt(640, 340, "น้ำแทบไม่ขึ้น", 70, "#7fe6ff") + f'<g transform="translate(640,420)">{CHECK}</g>'))
       + box(30, 40, 430, 190, "กรีนแลนด์", "+7 เมตร", "#2f9fe0", "v1a")
       + box(500, 40, 430, 190, "แอนตาร์กติกา", "+58 เมตร", "#2f9fe0", "v1b")
       + W("v1t", txt(480, 330, "ทะเลทั้งโลกสูงขึ้นราว", 50) + txt(480, 480, "65 เมตร", 170, "#ffd23f"))
       + box(30, 40, 430, 190, "กรีนแลนด์ (ตอนนี้)", "−270 พันล้านตัน/ปี", "#2f9fe0", "v1ma", 38)
       + box(500, 40, 430, 190, "แอนตาร์กติกา (ตอนนี้)", "−135 พันล้านตัน/ปี", "#2f9fe0", "v1mb", 38)
       + W("v1x", '<rect x="110" y="270" width="740" height="270" rx="26" fill="#0a1a38" fill-opacity=".78" stroke="#fff" stroke-width="6"/>' + txt(480, 322, "รวมสองแผ่น เร็วขึ้นราว", 44) + txt(480, 462, "6 เท่า", 130, "#ffd23f") + txt(480, 520, "เทียบกับยุค 90", 40, "#9fd8ff")),
    2: W("v2h", txt(480, 80, "ต้องย้ายบ้าน: คนราว", 54))
       + "".join(person(120 + k * 80, 330, "#e0243a" if k == 0 else "#8a94a6", f"v2p{k}") for k in range(10))
       + W("v2t", txt(480, 470, "1 ใน 10 ของคนทั้งโลก", 84, "#ffd23f")),
    4: W("v4a", '<ellipse id="v4e" cx="230" cy="250" rx="170" ry="120" fill="none" stroke="#2f9fe0" stroke-width="26" stroke-dasharray="560 140" stroke-linecap="round"/>'
         '<path d="M368,190 l40,-20 l-6,46z" fill="#2f9fe0" stroke="#fff" stroke-width="4"/>' + txt(230, 262, "กระแสน้ำ", 46)
         + W("v4w", txt(230, 450, "อ่อนลง", 70, "#ff6b5a")))
       + W("v4b", '<rect x="500" y="80" width="420" height="220" rx="22" fill="#eaf8ff" stroke="#fff" stroke-width="8"/>'
           '<circle cx="580" cy="40" r="40" fill="#ffd23f" stroke="#fff" stroke-width="6"/>'
           '<path d="M620,70 L700,180 M700,180 L780,70" fill="none" stroke="#ffd23f" stroke-width="10" stroke-linecap="round"/>' + txt(800, 270, "สะท้อนแดด", 40, "#2f9fe0"))
       + W("v4d", '<rect x="500" y="80" width="420" height="220" rx="22" fill="#0d3b66" stroke="#fff" stroke-width="8"/>'
           '<circle cx="580" cy="40" r="40" fill="#ffd23f" stroke="#fff" stroke-width="6"/>'
           '<path d="M620,70 L700,200" fill="none" stroke="#ff9a2e" stroke-width="10" stroke-linecap="round"/>'
           '<rect x="850" y="110" width="34" height="170" rx="17" fill="#fff" stroke="#fff"/><rect id="v4m" x="856" y="170" width="22" height="104" rx="11" fill="#e0243a"/>'
           + txt(700, 270, "ดูดความร้อน", 44, "#ff9a2e") + txt(710, 450, "โลกยิ่งร้อน", 70, "#ff6b5a")),
    5: W("v5a", '<g transform="translate(150,250)"><path d="M-70,-170 H70 L10,0 L70,170 H-70 L-10,0Z" fill="#fff4d6" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>'
         '<path id="v5s" d="M-50,150 H50 L10,110 H-10Z" fill="#e0b84a"/><path d="M-45,-150 H45 L5,-30 H-5Z" fill="#e0b84a"/></g>'
         + txt(560, 170, "ละลายหมด ใช้เวลา", 50) + txt(560, 290, "หลายพันปี", 110, "#7fe6ff"))
       + W("v5b", box(290, 340, 560, 160, "ทะเลขึ้นมาแล้ว", "+20 ซม. (1901–2018)", "#e0243a", "", 44))
       + W("v5q", txt(480, 230, "กรุงเทพฯ จะรอด", 100, "#ffffff") + txt(480, 380, "ถึงปีไหน?", 130, "#ffd23f") + txt(480, 480, "คอมเมนต์ทายกันเลย", 50, "#9fd8ff")),
}
VGS = "\n".join(f'<div id="vg{i}" class="vg"><svg viewBox="0 0 960 520" width="960" height="520">{VIG[i]}</svg></div>' for i in VIG)

pin_html = ""
for pid, lon, lat, label, cue, last in PINS:
    wlab = len(label) * 24 + 40
    dx, dy = LOFF.get(pid, (0, 0))
    pin_html += (f'<g id="pin_{pid}" transform="translate({mx(lon)},{my(lat)})"><g class="pi" style="opacity:0">'
                 f'<circle class="pring" r="16" fill="none" stroke="#7fe6ff" stroke-width="5"/>'
                 f'<circle class="pdot" r="16" fill="#e0243a" stroke="#fff" stroke-width="5"/>'
                 f'<g class="px" opacity="0"><path d="M-14,-14 L14,14 M14,-14 L-14,14" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>'
                 f'<g class="plab" opacity="0"><g transform="translate({dx},{dy})"><rect x="{-wlab/2}" y="-100" width="{wlab}" height="50" rx="25" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<text y="-64" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{label}</text></g></g></g></g>')

tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
tags_html += '\n<div id="t1b" class="tag" style="opacity:0">ตอนนี้<r>ละลายจริงแล้ว</r></div>'
HOOK0 = [round(540 - mx(25) * 1.8, 1), -450, 1.8]
DATA = dict(HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=CAM, CAM2=CAM2, PINS=[[p[0], CUE[p[4]], p[5]] for p in PINS], CUE=CUE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL)

ICES = "".join(f'<g id="m{k+1}">{ice(0, 0, s)}</g>' for k, s in enumerate((0.8, 0.85, 1.25)))
# น้ำละลายจริง: จุดน้ำสีฟ้าซึมออกจากชายฝั่งกรีนแลนด์/แอนตาร์กติกา (lon, lat, ทิศออกทะเล dx, dy) ภาพประกอบ ไม่ใช่ข้อมูลจริงรายพื้นที่
MELTPTS = [(-52, 64, -1, 0.4), (-55, 69, -1, 0.2), (-44, 60.5, 0, 1), (-30, 68, 1, 0.4), (-22, 72, 1, 0.1), (-20, 77, 1, -0.2),
           (-50, -66, 0, -1), (-30, -70, 0, -1), (-10, -70, 0, -1), (10, -69, 0, -1), (30, -68, 0, -1)]
MELT_SVG = '<defs><radialGradient id="meltg"><stop offset="0" stop-color="#e8fbff"/><stop offset=".4" stop-color="#4cc3ff"/><stop offset="1" stop-color="#4cc3ff" stop-opacity="0"/></radialGradient></defs>'
for k, (lo, la, dx, dy) in enumerate(MELTPTS):
    X, Y = mx(lo), my(la)
    MELT_SVG += f'<circle class="mb" cx="{X}" cy="{Y}" r="75" fill="url(#meltg)" opacity="0" data-x="{X}" data-y="{Y}"/>'
    MELT_SVG += f'<circle class="md" cx="{X}" cy="{Y}" r="11" fill="#bff3ff" stroke="#fff" stroke-width="3" opacity="0" data-dx="{dx*60}" data-dy="{dy*60}"/>'
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ICE%%": ICES, "%%FLOOD%%": FLOOD_SVG, "%%GULF%%": GULF_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%MELT%%": MELT_SVG,
             "%%VGS%%": VGS, "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
(V / "cues.json").write_text(json.dumps({"SC": SC, "SCE": SCE, "CUE": CUE, "TOTAL": TOTAL}, ensure_ascii=False, indent=1), encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
print(CUE)
