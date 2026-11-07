"""ตอน 068 What if ฝุ่น PM2.5 รุนแรง — แผนที่กรุงเทพแบน 2D + พายุฝุ่นสีขาวโพลน + หมุด 7 ข้อ  python build.py -> video/index.html"""
import json, math, random, re, sys
from pathlib import Path
import scenes
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L = T["total"], T["lines"]
N = len(L)  # 9
SC = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]

# ---------- ซับ (เวลาจากตัวอักษร แล้วค่อยเปลี่ยนคำอ่านเป็นคำเขียน) ----------
SHOW = [("วอทอิฟ", "What if"), ("พีเอ็มสองจุดห้า", "PM2.5"), ("เอ็นเก้าห้า", "N95"), ("แอร์โฟร์ไทย", "Air4Thai"), ("เฮปป้า", "HEPA")]
CAPS = []
for i, ln in enumerate(L):
    chars = json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8"))
    text = ln["text"]; assert len(chars) == len(text), (i, len(chars), len(text))
    words, pos = [], 0
    for w in text.split(" "):
        words.append((w, pos)); pos += len(w) + 1
    chunks, cur = [], None
    for w, p in words:
        if cur and len(cur[0]) + len(w) <= 22: cur = (cur[0] + " " + w, cur[1], p + len(w) - 1)
        else:
            if cur: chunks.append(cur)
            cur = (w, p, p + len(w) - 1)
    chunks.append(cur)
    off, out = ln["start"], []
    for k, (s, a, b) in enumerate(chunks):
        t0 = off + chars[a]["t"]
        t1 = off + (chars[chunks[k + 1][1]]["t"] if k + 1 < len(chunks) else chars[b]["t"] + chars[b]["d"] + 0.2)
        for x, y in SHOW: s = s.replace(x, y)
        s = re.sub(r"(PM2\.5|N95|Air4Thai|HEPA|What if|หน้ากาก\S*|สีส้ม\S*|แดง|พัดลม|ห้องปลอดฝุ่น\S*|หมุนเวียน\S*|งดวิ่ง\S*|ยาพ่น\S*|น้ำเกลือ\S*|หาหมอ\S*|ครบยัง)", r"<y>\1</y>", s)
        out.append([s, round(t0, 2), round(t1, 2)])
    CAPS.append(out)

# ---------- แผนที่ (ภาพดาวเทียมกรุงเทพ 1600x1600) ----------
X0, Y0, ZZ = map(int, (V / "assets" / "map-origin.txt").read_text().split())
def ll(lon, lat):
    n = 2 ** ZZ
    tx = (lon + 180) / 360 * n
    ty = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    return round((tx - X0) * 256 * 1600 / 1536), round((ty - Y0) * 256 * 1600 / 1536)
MAP = '<img src="assets/bkk-map.jpg" width="1600" height="1600" style="display:block"/>'
PINS = [  # (x, y, emoji, label)
    (*ll(100.535, 13.746), "😷", "หน้ากาก N95"),        # สยาม
    (*ll(100.5373, 13.765), "📱", "แอปเช็กค่าฝุ่น"),     # อนุสาวรีย์ชัยฯ
    (*ll(100.553, 13.803), "🌀", "เครื่องฟอกอากาศ"),     # จตุจักร
    (*ll(100.5018, 13.7566), "🏠", "ห้องปลอดฝุ่น"),       # ราชดำเนิน
    (*ll(100.517, 13.737), "🚗", "กรองแอร์ · รถ"),       # หัวลำโพง
    (*ll(100.5415, 13.7314), "🏃", "งดวิ่งกลางแจ้ง"),     # สวนลุมฯ
    (*ll(100.4855, 13.7592), "💊", "คนในบ้านที่เสี่ยง"),  # ศิริราช
]
SUBS = ["ใส่ให้แนบหน้า ไม่มีช่องลม", "ส้ม/แดง = ใส่หน้ากาก", "งบน้อย: พัดลม + แผ่นกรอง", "ปิดหน้าต่าง · ถูพื้นเปียก",
        "ในรถกดหมุนเวียนภายใน", "หายใจแรง = ฝุ่นลงปอด", "ยาพ่น · น้ำเกลือล้างจมูก"]
ICONS = [  # วาดในกล่อง 100x100
 '<path d="M14 40 C30 28 70 28 86 40 L80 66 C66 80 34 80 20 66 Z"/><path d="M14 44 L4 38 M86 44 L96 38 M20 62 L6 70 M80 62 L94 70"/><path d="M34 50 H66 M36 60 H64"/>',
 '<rect x="28" y="8" width="44" height="84" rx="8"/><path d="M38 70 V60 M48 70 V50 M58 70 V40"/><circle cx="50" cy="82" r="3" fill="currentColor"/><path d="M38 24 H62"/>',
 '<rect x="18" y="14" width="64" height="72" rx="8"/><circle cx="50" cy="50" r="22"/><path d="M50 50 L50 30 M50 50 L68 58 M50 50 L32 58"/><path d="M26 90 H74"/>',
 '<path d="M10 48 L50 14 L90 48"/><path d="M20 42 V88 H80 V42"/><rect x="38" y="52" width="24" height="22"/><path d="M50 52 V74 M38 63 H62"/>',
 '<path d="M10 64 L20 40 H80 L90 64 V78 H10 Z"/><circle cx="28" cy="80" r="9"/><circle cx="72" cy="80" r="9"/><path d="M40 52 A10 10 0 1 1 52 62 L46 58"/>',
 '<circle cx="56" cy="16" r="8"/><path d="M52 26 L42 54 L58 66 L52 90 M42 54 L24 76 M48 36 L66 44 L76 34 M48 36 L30 40"/><path d="M8 8 L92 92" stroke="#ff2e4d" stroke-width="9"/>',
 '<path d="M50 14 V44"/><path d="M50 44 C38 30 16 32 14 56 C12 78 26 90 40 82 C48 78 48 66 48 56"/><path d="M50 44 C62 30 84 32 86 56 C88 78 74 90 60 82 C52 78 52 66 52 56"/>',
]
COLORS = ["#4cf2ff", "#ffe34c", "#4cff9a", "#ff8a4c", "#b79bff", "#ff4de1", "#ff5a6e"]
pins_html = ""
for k, (x, y, e, lab) in enumerate(PINS):
    c = COLORS[k]
    pins_html += f'<div class="ring" id="ring{k}" style="--c:{c};left:{x}px;top:{y}px"></div>'
    pins_html += (f'<div class="stand pin" id="pin{k}" style="--c:{c};left:{x}px;top:{y}px"><div class="dot"></div><div class="up">'
                  f'<div class="nlab"><b>{lab}</b><small>{SUBS[k]}</small></div>'
                  f'<div class="ico"><svg viewBox="0 0 120 120" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" style="color:{c}">'
                  f'<circle cx="60" cy="60" r="55" stroke-width="4"/><g transform="translate(22,22) scale(.76)">{ICONS[k]}</g></svg><i>{k+1}</i></div>'
                  f'<div class="beam"></div><div class="chk" id="chk{k}">✓</div></div></div>')

# ---------- ฝุ่นขาว: ก้อนหมอกบนแผนที่ + ชั้นบนจอ ----------
R = random.Random(68)
blobs = ""
for j in range(26):
    x, y, r = R.randint(-200, 1800), R.randint(-100, 1700), R.randint(260, 520)
    blobs += f'<div class="blob" id="b{j}" style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;opacity:{R.uniform(.35,.7):.2f}"></div>'
sky = ""
for j in range(12):
    x, y, r = R.randint(-300, 1380), R.randint(-200, 2100), R.randint(300, 600)
    sky += f'<div class="sblob" id="s{j}" style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px"></div>'
DRIFT = [R.uniform(60, 180) for _ in range(26)]
SDRIFT = [R.uniform(120, 320) for _ in range(12)]

TAGS = ["What if · <r>ฝุ่นรุนแรง</r>", "1 · <r>หน้ากาก N95</r>", "2 · <r>เช็กค่าฝุ่น</r>", "3 · <r>เครื่องฟอกอากาศ</r>", "4 · <r>ห้องปลอดฝุ่น</r>",
        "5 · <r>แอร์ · รถ</r>", "6 · <r>งดวิ่งกลางแจ้ง</r>", "7 · <r>กลุ่มเสี่ยง</r>", "เตรียมของ · <r>ครบยัง?</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
dots_html = "".join(f'<div class="dot" id="dot{k}">{p[2]}</div>' for k, p in enumerate(PINS))

# ---------- กล้อง 2D: จุดโฟกัสอยู่ที่จอ (540, 820) ห้ามเห็นขอบภาพ ----------
def clamp(fx, fy, s):
    hx = 540 / s - 200
    return (round(min(max(fx, hx), 1600 - hx)), round(min(max(fy, 820 / s - 300), 1600 - 1100 / s + 300)), s)
cx = sum(p[0] for p in PINS) / 7; cy = sum(p[1] for p in PINS) / 7
S0, S1 = 1.3, 1.65
CAM = [clamp(cx, cy, S0)]
for (x, y, *_) in PINS:
    CAM.append(clamp(x, y + 230, S1))  # หมุดอยู่บนจอ ใต้หัวข้อ แผงฉากอยู่ด้านล่าง
CAM.append(clamp(cx, cy, S0))
F = CAM[-1]
GRID = []  # ตำแหน่งหมุดตอนสรุป (พิกัดแผนที่) 4 บน 3 ล่าง
for k in range(7):
    gx = F[0] + ((k - 1.5) * 192 if k < 4 else (k - 5) * 215)
    gy = F[1] + (-60 if k < 4 else 260)
    GRID.append([round(gx - PINS[k][0]), round(gy - PINS[k][1])])

PANELS, HOOKMAN = scenes.build(COLORS, SUBS)
DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, TOTAL=TOTAL, CAM=CAM, GRID=GRID, DRIFT=DRIFT, SDRIFT=SDRIFT)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAP, "%%BLOBS%%": blobs, "%%SKY%%": sky, "%%PINS%%": pins_html, "%%TAGS%%": tags_html,
             "%%DOTS%%": dots_html, "%%PANELS%%": PANELS, "%%HOOKMAN%%": HOOKMAN, "%%SCENEJS%%": scenes.JS, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที", CAM)
