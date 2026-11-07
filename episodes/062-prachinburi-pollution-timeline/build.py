"""สร้าง video/index.html ของตอน 062 (ไทม์ไลน์มลพิษปราจีนบุรี) — แผนที่ไม่มีเมฆ + เส้นแม่น้ำปราจีน-บางปะกง + การ์ดโมชั่น + ลายน้ำช่อง
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
WORLDLINE = (V / "world-line.txt").read_text()
N = 7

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

SC = [0.0] + [round(LINES[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]

TAGS = ["ถ้าแหล่งน้ำไทย... <r>สมมติ</r>", "8 ก.ค. – 28 ก.ย. <r>ศรีมหาโพธิ</r>", "5 – 9 ต.ค. <r>ซากหมู · ขยะ</r>", "12 – 24 ต.ค. <r>ผลตรวจ</r>",
        "27 – 30 ต.ค. <r>รัฐ · ชาวบ้าน</r>", "เส้นทางน้ำ <r>→ อ่าวไทย</r>", "คุณคิดว่า <r>เฝ้าระวังพอไหม?</r>"]

mx = lambda lon: round((lon + 180) * 10, 2)
my = lambda lat: round((90 - lat) * 10, 2)
INK = "#1E1E24"

# แม่น้ำปราจีนบุรี -> บางปะกง (พิกัดโดยประมาณ ใช้เป็นเส้นประกอบ) + ต่อออกอ่าวไทย
RIVER = [(101.78, 13.99), (101.66, 13.99), (101.56, 13.97), (101.47, 13.97), (101.38, 14.03), (101.29, 14.0), (101.2, 13.96), (101.14, 13.88),
         (101.1, 13.79), (101.07, 13.69), (101.03, 13.6), (100.99, 13.51), (100.95, 13.44), (100.9, 13.34), (100.85, 13.22)]
RIVER_D = "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in RIVER)
seg = [math.hypot(RIVER[i + 1][0] - RIVER[i][0], RIVER[i + 1][1] - RIVER[i][1]) for i in range(len(RIVER) - 1)]
cum = [0]
for s in seg:
    cum.append(cum[-1] + s)


def frac_at(idx):
    return round(cum[idx] / cum[-1], 3)



# แม่น้ำสายหลักทั้งประเทศ (พิกัดโดยประมาณ ใช้เป็นภาพประกอบตอนฮุกสมมติ)
MAINS = {
    "mekong": [(100.08, 20.35), (100.4, 20.27), (100.6, 19.9), (101.2, 17.85), (101.7, 17.9), (102.74, 17.88), (103.65, 18.37), (104.2, 17.9), (104.78, 17.4), (104.73, 16.54), (105.2, 15.8), (105.5, 15.32)],
    "chaophraya": [(100.12, 15.7), (100.13, 15.19), (100.4, 14.6), (100.55, 14.35), (100.5, 13.9), (100.5, 13.7), (100.58, 13.5), (100.56, 13.38)],
    "ping": [(98.99, 18.79), (99.0, 17.6), (99.1, 16.85), (99.6, 16.2), (100.1, 15.7)],
    "nan": [(100.77, 18.78), (100.6, 18.0), (100.1, 17.63), (100.26, 16.82), (100.35, 16.44), (100.12, 15.7)],
    "yom": [(100.2, 19.0), (100.15, 18.15), (100.0, 17.3), (100.1, 16.6), (100.26, 16.2)],
    "mun": [(101.6, 14.4), (102.2, 15.0), (103.2, 15.2), (104.0, 15.1), (104.7, 15.2), (105.5, 15.32)],
    "chi": [(101.4, 16.4), (102.0, 16.5), (102.8, 16.4), (103.5, 16.0), (104.2, 15.7), (104.6, 15.25)],
    "thachin": [(100.13, 15.19), (100.1, 14.4), (100.3, 13.9), (100.3, 13.5), (100.28, 13.42)],
    "maeklong": [(99.4, 14.6), (99.5, 14.0), (99.6, 13.5), (99.9, 13.4), (99.95, 13.36)],
    "prachin": RIVER,
    "tapi": [(98.8, 8.9), (99.1, 9.0), (99.35, 9.15), (99.42, 9.1)],
    "pattani": [(101.3, 6.1), (101.2, 6.8), (101.25, 6.87), (101.3, 6.92)],
}
rb = ""
for name, pts in MAINS.items():
    d = "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in pts)
    rb += f'<path class="rg" d="{d}" pathLength="1" fill="none" stroke="url(#oil)" stroke-opacity=".45" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>'
    rb += f'<path class="rm" d="{d}" pathLength="1" fill="none" stroke="url(#oil)" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>'
MOUTHS = [(100.56, 13.38), (100.28, 13.42), (99.95, 13.36), (100.95, 13.44), (99.42, 9.1), (101.3, 6.92)]
rb += ''.join(f'<circle class="mouth" cx="{mx(a)}" cy="{my(c)}" r="1" fill="#b9ff8f" stroke="#fff" stroke-width="0.1" opacity="0"/>' for a, c in MOUTHS)
RAINBOW = ('<defs><linearGradient id="oil" gradientUnits="userSpaceOnUse" x1="2770" y1="690" x2="2800" y2="720" spreadMethod="repeat">'
           '<stop offset="0" stop-color="#8a3cff"/><stop offset=".2" stop-color="#18c8ff"/><stop offset=".4" stop-color="#46e26a"/>'
           '<stop offset=".6" stop-color="#ffe23f"/><stop offset=".8" stop-color="#ff4b8a"/><stop offset="1" stop-color="#8a3cff"/></linearGradient></defs>'
           f'<g id="rainbow">{rb}</g>')

# id, lon, lat, ป้าย, ฉากที่เปิด, ด้านป้าย (1 ขวา / -1 ซ้าย), ฉากที่ปิด, ตำแหน่งบนเส้นแม่น้ำ (index) สำหรับฉาก 5
PINS = [
    ("pr0", 101.37, 14.05, "ปราจีนบุรี", 0, 1, 0, None),
    ("sm", 101.51, 13.95, "ศรีมหาโพธิ", 1, 1, 1, None),
    ("kb", 101.72, 13.99, "กบินทร์บุรี", 2, 1, 2, None),
    ("kp", 101.47, 13.97, "โคกปีบ", 5, 1, 5, 3),
    ("bs", 101.2, 13.96, "บ้านสร้าง", 5, -1, 5, 6),
    ("bn", 101.1, 13.79, "บางน้ำเปรี้ยว", 5, -1, 5, 8),
    ("cc", 101.07, 13.69, "ฉะเชิงเทรา", 5, 1, 5, 9),
    ("bp", 100.97, 13.47, "ปากอ่าวบางปะกง", 5, 1, 5, 12),
    ("gt", 100.87, 13.26, "อ่าวไทย", 5, 1, 5, 14),
]
# กล้อง: lon, lat, k, y ของหมุดบนวิวพอร์ต
CAM = [(101.5, 14.5, 9.6, 800), (101.5, 13.96, 50.0, 800), (101.55, 14.0, 38.0, 800), (101.45, 13.95, 46.0, 800), (101.4, 13.9, 16.0, 800),
       (101.28, 13.72, 62.0, 800), (101.5, 14.5, 9.6, 800)]


def cam_xy(i):
    lon, lat, k, py = CAM[i]
    return [round(540 - mx(lon) * k, 1), round(py + 340 - my(lat) * k, 1), k]


def vp(i, lon, lat):
    x, y, k = cam_xy(i)
    return [round(x + mx(lon) * k, 1), round(y + my(lat) * k, 1)]


def txt(x, y, s, size=44, col="#fff", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{size*0.28:.1f}" paint-order="stroke" stroke-linejoin="round">{s}</text>'


def W(idn, inner):
    return f'<g id="{idn}">{inner}</g>'


def chip(x, y, date, label, col, idn):
    return W(idn, f'<rect x="{x}" y="{y}" width="430" height="150" rx="22" fill="#fff" stroke="{col}" stroke-width="10"/>'
             f'<text x="{x+215}" y="{y+72}" font-size="72" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{date}</text>'
             f'<text x="{x+215}" y="{y+126}" font-size="40" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{label}</text>')


def stat(x, big, l1, l2, col, idn):
    return W(idn, f'<rect x="{x}" y="90" width="300" height="300" rx="22" fill="#fff" stroke="{col}" stroke-width="10"/>'
             f'<text x="{x+150}" y="205" font-size="{92 if len(big) < 5 else 70}" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{big}</text>'
             f'<text x="{x+150}" y="282" font-size="34" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{l1}</text>'
             f'<text x="{x+150}" y="334" font-size="30" font-weight="800" fill="#6b6f7a" text-anchor="middle" font-family="Kanit">{l2}</text>')


def pig(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="62" ry="40" fill="#ffb3c1" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="-62" cy="-6" r="26" fill="#ffb3c1" stroke="{INK}" stroke-width="7"/><ellipse cx="-84" cy="-2" rx="11" ry="9" fill="#ff8fa3" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-62,-30 L-50,-52 L-40,-26Z" fill="#ff8fa3" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-66,-14 l10,10 m0,-10 l-10,10" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M-34,34 v22 M-8,36 v22 M26,36 v22 M50,30 v22" stroke="{INK}" stroke-width="9" stroke-linecap="round"/></g>')


def truck(x, y, idn):
    return W(idn, f'<g transform="translate({x},{y})"><rect x="-190" y="-80" width="240" height="130" rx="10" fill="#6d7480" stroke="#fff" stroke-width="7"/>'
             f'<rect x="60" y="-48" width="110" height="98" rx="12" fill="#e0243a" stroke="#fff" stroke-width="7"/><rect x="95" y="-36" width="60" height="40" fill="#9fd8ff" stroke="#fff" stroke-width="5"/>'
             f'<circle cx="-120" cy="62" r="30" fill="#2b2f38" stroke="#fff" stroke-width="7"/><circle cx="-30" cy="62" r="30" fill="#2b2f38" stroke="#fff" stroke-width="7"/><circle cx="120" cy="62" r="30" fill="#2b2f38" stroke="#fff" stroke-width="7"/>'
             f'<rect x="-168" y="-56" width="56" height="40" rx="6" fill="#2f9fe0"/><rect x="-100" y="-56" width="56" height="40" rx="6" fill="#ffd23f"/><rect x="-32" y="-56" width="56" height="40" rx="6" fill="#1f9d55"/></g>')


VIG = {
    1: W("v1h", txt(480, 62, "โรงงาน–บ่อฝังกลบ ศรีมหาโพธิ", 52))
       + chip(30, 100, "8 ก.ค.", "สั่งระงับโรงงาน", "#ff7a1a", "v1a") + chip(500, 100, "28 ก.ย.", "น้ำท่วมบ่อฝังกลบ", "#2f9fe0", "v1b")
       + W("v1c", '<defs><linearGradient id="sl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a3cff"/><stop offset=".3" stop-color="#18c8ff"/><stop offset=".55" stop-color="#46e26a"/><stop offset=".8" stop-color="#ffd23f"/><stop offset="1" stop-color="#ff4b3a"/></linearGradient></defs>'
                  f'<rect x="40" y="290" width="880" height="200" rx="26" fill="#31343d" stroke="#fff" stroke-width="6"/><ellipse cx="480" cy="372" rx="400" ry="46" fill="url(#sl)" opacity=".9"/>'
                  + txt(480, 462, "คราบน้ำมันสีรุ้ง ยาวกว่า 1 กม.", 46, "#ffd23f")),
    2: W("v2h", txt(480, 62, "น้ำท่วม → ซากหมู · ขยะอิเล็กทรอนิกส์", 48))
       + W("v2p", pig(130, 230, 1.0) + pig(290, 260, 0.8) + pig(230, 170, 0.7) + txt(210, 380, "ซากหมู 2,000 ตัว", 48, "#ffd23f") + txt(210, 440, "5 ต.ค. · หลังท่วม 7 วัน", 34))
       + W("v2t", f'<g transform="translate(0,0)">' + "" + '</g>') + truck(700, 240, "v2k")
       + W("v2n", txt(700, 380, "~80 ตัน", 70, "#ffd23f") + txt(700, 440, "ขยะอิเล็กทรอนิกส์ 9 ต.ค.", 34)),
    3: W("v3h", txt(480, 56, "ผลตรวจ 12–24 ต.ค.", 52))
       + stat(10, "12 ต.ค.", "ไฮโดรคาร์บอนสูง", "สั่งปิดหลุมฝังกลบ", "#e0243a", "v3a")
       + stat(330, "16 ต.ค.", "ออกซิเจน ต่ำกว่า 2", "ปลาขาดอากาศ", "#2f9fe0", "v3b")
       + stat(650, "24 ต.ค.", "พบโลหะหนักสูง", "คพ.ยอมรับ ตัวเลขสลับ", "#ff7a1a", "v3c")
       + W("v3k", txt(480, 470, "ตรวจ 5 จุด · 4 อำเภอ", 44, "#ffd23f")),
    4: W("v4h", txt(480, 56, "รัฐตื่นตัว – ชาวบ้านร้อง", 52))
       + stat(10, "50", "ชุดตรวจ", "27 ต.ค.", "#2f9fe0", "v4a") + stat(330, "1,500", "โรงงานเสี่ยง", "5 จังหวัด", "#e0243a", "v4b")
       + W("v4c", f'<rect x="650" y="90" width="300" height="300" rx="22" fill="#fff" stroke="#1f9d55" stroke-width="10"/>'
                  + f'<text x="800" y="190" font-size="38" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">30 ต.ค.</text>'
                  + f'<text x="800" y="256" font-size="40" font-weight="800" fill="#1f9d55" text-anchor="middle" font-family="Kanit">ขอประกาศ</text>'
                  + f'<text x="800" y="306" font-size="40" font-weight="800" fill="#1f9d55" text-anchor="middle" font-family="Kanit">เขตควบคุม</text>'
                  + f'<text x="800" y="356" font-size="40" font-weight="800" fill="#1f9d55" text-anchor="middle" font-family="Kanit">มลพิษ</text>')
       + W("v4k", txt(480, 470, "รัฐ vs ชาวบ้าน ใครไวกว่า?", 44, "#ffd23f")),
    6: W("v6r", txt(480, 60, "แม่น้ำสายเดียว ไปไกลถึงทะเล", 54) + txt(480, 160, "ถ้าเป็นทั้งประเทศ?", 78, "#ffd23f") + txt(480, 235, "*ภาพสมมติ", 38, "#9fd8ff")),
}
VGS = "\n".join(f'<div id="vg{i}" class="vg"><svg viewBox="0 0 960 520" width="960" height="520">{VIG[i]}</svg></div>' for i in VIG)

pin_html = ""
for pid, lon, lat, label, sc, side, esc, ri in PINS:
    wlab = len(label) * 22 + 44
    dx = side * (wlab / 2 + 26)
    pin_html += (f'<g id="pin_{pid}" transform="translate({mx(lon)},{my(lat)})"><g class="pi" style="opacity:0">'
                 f'<circle class="pdot" r="14" fill="#e0243a" stroke="#fff" stroke-width="5"/>'
                 f'<g class="plab" opacity="0"><rect x="{dx - wlab/2}" y="-44" width="{wlab}" height="50" rx="25" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="{dx}" y="-9" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{label}</text></g></g></g>')

tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
DATA = dict(SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4], p[6], p[7], (frac_at(p[7]) if p[7] is not None else None)] for p in PINS],
            CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL)

HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%RIVER%%": RIVER_D, "%%RAINBOW%%": RAINBOW, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
