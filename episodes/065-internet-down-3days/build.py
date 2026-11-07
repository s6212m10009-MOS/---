"""ตอน 065 เน็ตล่ม 3 วัน — แผนที่กรุงเทพ 2.5D (เอียง 58°) ตึกสัญญาณดับทีละหลัง + หมุดไอเทม 7 ข้อ  python build.py -> video/index.html"""
import json, math, random, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L = T["total"], T["lines"]
N = len(L)  # 9
SC = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]

# ---------- ซับ ----------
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
        s = re.sub(r"(เงินสด\S*|วิทยุ\S*|เบอร์\S*|แผนที่\S*|จุดนัดพบ|ชาร์จ\S*|เน็ตล่ม|สามวัน)", r"<y>\1</y>", s)
        out.append([s, round(t0, 2), round(t1, 2)])
    CAPS.append(out)

# ---------- แผนที่ (พิกัดบนระนาบ 1600x1600) ----------
R = random.Random(65)
RIVER = [(1060, -40), (1000, 250), (850, 420), (800, 600), (900, 760), (850, 940), (650, 1060), (600, 1250), (760, 1400), (700, 1650)]
def dist_river(x, y):
    d = 1e9
    for (ax, ay), (bx, by) in zip(RIVER, RIVER[1:]):
        dx, dy = bx - ax, by - ay
        t = max(0, min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)))
        d = min(d, math.hypot(x - ax - t * dx, y - ay - t * dy))
    return d
import math as _m
X0, Y0, ZZ = map(int, (HERE / "video" / "assets" / "map-origin.txt").read_text().split())
def ll(lon, lat):  # OSM z14 6x6 tiles -> plane 1600px
    n = 2 ** ZZ
    tx = (lon + 180) / 360 * n
    ty = (1 - _m.asinh(_m.tan(_m.radians(lat))) / _m.pi) / 2 * n
    return round((tx - X0) * 256 * 1600 / 1536), round((ty - Y0) * 256 * 1600 / 1536)
MAP = '<img src="assets/bkk-map.jpg" width="1600" height="1600" style="display:block"/>'
PINS = [  # (x, y, emoji, label, props) พิกัดจริงกรุงเทพ
    (*ll(100.535, 13.746), "💵", "เงินสดย่อย", ["💴", "🪙"]),          # สยาม
    (*ll(100.4855, 13.7592), "📝", "เบอร์สำคัญ", ["🏥", "📞"]),      # ศิริราช
    (*ll(100.5018, 13.7566), "📻", "วิทยุถ่าน", ["🔋", "📢"]),       # อนุสาวรีย์ประชาธิปไตย
    (*ll(100.553, 13.803), "🗺️", "แผนที่ออฟไลน์", ["📱", "📍"]),    # จตุจักร
    (*ll(100.5415, 13.7314), "👨‍👩‍👧", "จุดนัดพบ", ["🚩", "🌳"]),     # สวนลุมฯ
    (*ll(100.5373, 13.765), "🔋", "ชาร์จเต็ม", ["⚡", "🔌"]),          # อนุสาวรีย์ชัยฯ
    (*ll(100.517, 13.737), "🗣️", "ช่องทางติดต่อ", ["💬", "📞"]),    # หัวลำโพง
]
TOWERS = []
tw_html = ""
off_times = []
SUBS = ["แอปธนาคารอาจใช้ไม่ได้", "ครอบครัว · รพ. · ปภ.", "ฟังข่าวโดยไม่ใช้เน็ต", "ดาวน์โหลด/แคปไว้ก่อน", "นัดกับครอบครัวไว้ก่อน", "ชาร์จเต็ม + แบตสำรอง", "โทรไม่ติด ไปหากันที่ไหน"]

ICONS = [
 '<rect x="10" y="30" width="80" height="44" rx="6"/><circle cx="50" cy="52" r="11"/><circle cx="22" cy="52" r="3" fill="currentColor"/><circle cx="78" cy="52" r="3" fill="currentColor"/>',
 '<path d="M26 12 H62 L76 26 V88 H26 Z"/><path d="M62 12 V26 H76"/><path d="M36 44 H66 M36 58 H66 M36 72 H54"/>',
 '<rect x="12" y="34" width="76" height="48" rx="8"/><path d="M30 34 L62 14"/><circle cx="34" cy="58" r="12"/><path d="M56 50 H78 M56 60 H78 M56 70 H70"/>',
 '<path d="M12 24 L36 16 L64 26 L88 18 V76 L64 84 L36 74 L12 82 Z"/><path d="M36 16 V74 M64 26 V84"/>',
 '<path d="M50 90 C50 90 22 60 22 40 A28 28 0 0 1 78 40 C78 60 50 90 50 90 Z"/><circle cx="50" cy="40" r="10"/>',
 '<rect x="26" y="22" width="48" height="66" rx="7"/><rect x="40" y="12" width="20" height="10" rx="2"/><path d="M54 36 L40 58 H52 L46 76 L62 50 H50 Z"/>',
 '<path d="M12 18 H62 V50 H34 L22 62 V50 H12 Z"/><path d="M48 60 H88 V84 H78 L68 94 V84 H48 Z"/>',
]
COLORS = ["#4cf2ff", "#ff4de1", "#ffe34c", "#4cff9a", "#ff8a4c", "#b79bff", "#4cf2ff"]
pins_html = ""
for k, (x, y, e, lab, props) in enumerate(PINS):
    c = COLORS[k]
    pins_html += f'<div class="ring" id="ring{k}" style="--c:{c};left:{x}px;top:{y}px"></div>'
    pins_html += (f'<div class="stand pin" id="pin{k}" style="--c:{c};left:{x}px;top:{y}px"><div class="dot"></div><div class="up">'
                  f'<div class="nlab"><b>{lab}</b><small>{SUBS[k]}</small></div>'
                  f'<div class="ico"><svg viewBox="0 0 120 120" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" style="color:{c}">'
                  f'<circle cx="60" cy="60" r="55" stroke-width="4"/><g transform="translate(22,22) scale(.76)">{ICONS[k]}</g></svg><i>{k+1}</i></div>'
                  f'<div class="beam"></div></div></div>')
lines_svg = '<svg id="links" width="1600" height="1600" viewBox="0 0 1600 1600" style="position:absolute;left:0;top:0">' + "".join(
    f'<path class="lk" d="M{PINS[a][0]},{PINS[a][1]} L{PINS[6][0]},{PINS[6][1]}" stroke="#ffd23f" stroke-width="8" stroke-dasharray="18 14" fill="none" opacity="0"/>' for a in range(6)) + "</svg>"

TAGS = ["เน็ตล่ม <r>3 วัน</r>", "1 · <r>เงินสดย่อย</r>", "2 · <r>เบอร์สำคัญ</r>", "3 · <r>วิทยุถ่าน</r>", "4 · <r>แผนที่ออฟไลน์</r>",
        "5 · <r>จุดนัดพบ</r>", "6 · <r>ชาร์จเต็ม</r>", "7 · <r>ช่องทางติดต่อ</r>", "บ้านคุณ · <r>ครบกี่ข้อ?</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
dots_html = "".join(f'<div class="dot" id="dot{k}">{p[2]}</div>' for k, p in enumerate(PINS))

# กล้อง: (fx, fy, scale, rotZ) ต่อซีน
CAM = [(sum(p[0] for p in PINS)//7, sum(p[1] for p in PINS)//7, 0.6, 0)]
for k, (x, y, *_ ) in enumerate(PINS):
    CAM.append((x, y + 20, 1.3, -9 if k % 2 == 0 else 9))
CAM.append((sum(p[0] for p in PINS)//7, sum(p[1] for p in PINS)//7, 0.62, 0))

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, TOTAL=TOTAL, CAM=CAM, OFF=off_times, PINX=[[p[0], p[1]] for p in PINS])
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAP, "%%TOWERS%%": tw_html, "%%PINS%%": pins_html + lines_svg, "%%TAGS%%": tags_html,
             "%%DOTS%%": dots_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที", len(TOWERS), "ตึก")
