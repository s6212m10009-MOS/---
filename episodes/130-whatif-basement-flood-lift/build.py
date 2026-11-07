"""สร้าง video/index.html ของตอน 130 — WHAT IF น้ำท่วมลิฟต์ชั้นใต้ดิน: ดาวเทียมกรุงเทพฯ + ไฟเมืองดับ + จุดแดงมีวง + การ์ด + ตรา 1-2-3
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav, NN.json จาก make_voice_el.py)"""
import json, re, subprocess, random
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES, TEMPO = timing["total"], timing["lines"], timing.get("tempo", 1.0)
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


def kw(i, word, nth=0):
    """เวลา (วินาทีในคลิป) ที่คำ word เริ่มพูดในบรรทัด i (นับจาก 0) จากเวลาตัวอักษรของ ElevenLabs"""
    ch = json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8"))
    s = "".join(c["w"] for c in ch)
    k = -1
    for _ in range(nth + 1):
        k = s.index(word, k + 1)
    return round(LINES[i]["start"] + ch[k]["t"] / TEMPO, 2)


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

TAGS = ["สมมติ · <r>น้ำลงลานจอดใต้ดิน</r>", "เกิดขึ้นจริง · <r>เกาหลีใต้ 2565</r>", "ห้ามที่ 1 · <r>ลิฟต์</r>", "ห้ามที่ 2 · <r>ย้ายรถ</r>", "ห้ามที่ 3 · <r>แตะไฟ</r>", "ตึกคุณ <r>มีลานจอดใต้ดินไหม?</r>"]

mx = lambda lon: round((lon + 180) * 10, 2)
my = lambda lat: round((90 - lat) * 10, 2)
INK = "#1E1E24"
# id, lon, lat, ป้าย, ฉากที่เปิด, ป้ายอยู่ล่าง, สีวง
PINS = [("c0", 100.5655, 13.7575, "ลานจอดใต้ดิน", 0, 1), ("ph", 129.365, 36.019, "โพฮัง เกาหลีใต้", 1, 1), ("c2", 100.5655, 13.7575, "ลิฟต์ ✕", 2, 1),
        ("c3", 100.5655, 13.7575, "ย้ายรถ ✕", 3, 1), ("c4", 100.5655, 13.7575, "ตู้ไฟ ✕ · 199", 4, 1), ("c5", 100.5655, 13.7575, "ตึกคุณ", 5, 1)]
RING = {0: "#4fc3ff", 1: "#ff4b3a", 2: "#4fc3ff", 3: "#4fc3ff", 4: "#ffd23f", 5: "#4fc3ff"}
# กล้อง: lon, lat, k, y ของจุดบนวิวพอร์ต (−340)
CAM = [(100.5655, 13.7575, 260, 650), (129.365, 36.019, 26, 800), (100.5655, 13.7575, 560, 800), (100.5655, 13.7575, 640, 800), (100.5655, 13.7575, 560, 800), (100.5655, 13.7575, 320, 900)]
# BTS สายสุขุมวิท หมอชิต → อ่อนนุช (แนวโดยประมาณ)
BTS = [(100.5537, 13.8026), (100.5498, 13.7937), (100.5446, 13.7797), (100.5383, 13.7627), (100.5338, 13.7569), (100.5341, 13.7519), (100.5343, 13.7456),
       (100.5431, 13.7441), (100.5491, 13.7430), (100.5551, 13.7406), (100.5604, 13.7372), (100.5697, 13.7305), (100.5784, 13.7243), (100.5851, 13.7196), (100.5915, 13.7152), (100.6013, 13.7056)]
LINE_D = "M0,0"


def cam_xy(i):
    lon, lat, k, py = CAM[i]
    return [round(540 - mx(lon) * k, 1), round(py + 340 - my(lat) * k, 1), k]


def txt(x, y, s, size=44, col="#fff", idn="", anchor="middle"):
    t = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{size*0.28:.1f}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
    return f'<g id="{idn}">{t}</g>' if idn else t


def W(idn, inner):
    return f'<g id="{idn}">{inner}</g>' if idn else inner


def stat(x, big, small, col, idn, bs=None):
    return W(idn, f'<rect x="{x}" y="120" width="290" height="260" rx="22" fill="#fff" stroke="{col}" stroke-width="10"/>'
             f'<text x="{x+145}" y="265" font-size="{bs or (96 if len(big) < 5 else 72)}" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{big}</text>'
             f'<text x="{x+145}" y="340" font-size="40" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{small}</text>')


def bar(idn, s, col="#ffd23f", size=48):
    return W(idn, f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, s, size, col))


BLUE, RED, ORG, GRN, GRY = "#2f9fe0", "#e0243a", "#ff7a1a", "#1f9d55", "#31343d"
VIG = {
    1: W("v1h", txt(480, 70, "เกิดขึ้นจริง · โพฮัง เกาหลีใต้", 54, "#ffd23f"))
       + stat(20, "6 ก.ย. 65", "ไต้ฝุ่นเข้า", BLUE, "v1a", 60) + stat(335, "7", "เสียชีวิต", RED, "v1b") + stat(650, "2", "รอดชีวิต", GRN, "v1c")
       + bar("v1k", "ลงไปย้ายรถในลานจอดใต้ดิน", "#ffd23f", 46),
    2: W("v2h", txt(480, 70, "ห้ามใช้ลิฟต์ลงชั้นใต้ดิน", 56, "#ff4b3a"))
       + W("v2a", stat(20, "ช็อต", "น้ำเข้าบ่อลิฟต์", BLUE, "") + stat(335, "ค้าง", "ลิฟต์หยุด", ORG, "") + stat(650, "ไม่เปิด", "ประตู", RED, "", 74))
       + bar("v2b", "ขณะที่น้ำขึ้นเรื่อยๆ", "#fff", 48),
    3: W("v3h", txt(480, 70, "ห้ามลงไปย้ายรถ", 60, "#ff4b3a"))
       + W("v3r", stat(20, "เข่า", "น้ำแค่นี้", BLUE, "") + stat(335, "ผลัก", "ประตูไม่ออก", ORG, "") + stat(650, "ชีวิต", "สำคัญกว่ารถ", GRN, "", 80))
       + bar("v3k", "รถเปลี่ยนได้ ชีวิตเปลี่ยนไม่ได้", "#ffd23f", 46),
    4: W("v4h", txt(480, 70, "ห้ามแตะไฟที่แช่น้ำ", 60, "#ffd23f"))
       + stat(20, "สวิตช์", "ห้ามแตะ", RED, "v4a", 76) + stat(335, "ปลั๊ก", "ห้ามแตะ", RED, "v4b") + stat(650, "199", "ติดลิฟต์ โทรเลย", BLUE, "v4c")
       + W("v4k", txt(480, 470, "ติดลิฟต์ + น้ำเข้า = กดปุ่มฉุกเฉิน", 46, "#ffd23f")),
    5: W("v5r", txt(480, 160, "จำไว้", 80, "#fff"))
       + W("v5q", txt(480, 330, "3 ห้าม", 130, "#ff4b3a")),
}
VGS = "\n".join(f'<div id="vg{i}" class="vg"><svg viewBox="0 0 960 520" width="960" height="520">{VIG[i]}</svg></div>' for i in VIG)

pin_html = ""
for pid, lon, lat, label, sc, *below in PINS:
    wlab = len(label) * 24 + 40
    dy = 150 if below else 0
    rc = RING.get(sc, "#ff4b3a")
    pin_html += (f'<g id="pin_{pid}" transform="translate({mx(lon)},{my(lat)})"><g class="pi" style="opacity:0">'
                 f'<circle class="pring" r="16" fill="none" stroke="{rc}" stroke-width="6" opacity="0"/>'
                 f'<circle class="pring2" r="16" fill="none" stroke="{rc}" stroke-width="4" opacity="0"/>'
                 f'<circle class="pdot" r="16" fill="#e0243a" stroke="#fff" stroke-width="5"/>'
                 f'<g class="plab" opacity="0"><rect x="{-wlab/2}" y="{-100 + dy}" width="{wlab}" height="50" rx="25" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<text y="{-64 + dy}" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{label}</text></g></g></g>')

tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))

# ไฟเมือง: จุดสว่างหลายร้อยจุด หนาแน่นกลางเมือง (หน่วยแผนที่)
random.seed(11)
LT = []
for _ in range(420):
    lon, lat = random.gauss(100.55, 0.075), random.gauss(13.75, 0.07)
    r = random.choice((0.012, 0.016, 0.022))
    LT.append(f'<circle cx="{mx(lon)}" cy="{my(lat)}" r="{r}" />')
LIGHTS = f'<g id="lights" fill="#ffe08a" style="filter:drop-shadow(0 0 0.04px #ffb200)">{"".join(LT)}</g>'
NIGHT = '<rect id="night" x="0" y="0" width="3600" height="1800" fill="#020814" opacity="0.3"/>'

HOOK0 = [round(540 - mx(100.5655) * 170, 1), round(990 - my(13.7575) * 170, 1), 170]
LINES_R = "".join(f'<path d="M{random.randint(-100, 1180)},{random.randint(-300, 1920)} l-26,90" />' for _ in range(160))
RAIN = f'<g id="rain" opacity="0" stroke="#cfefff" stroke-width="4" stroke-linecap="round" stroke-opacity=".7">{LINES_R}</g>'
WATERFX = ('<g id="water" opacity="0"><path d="M-200,40 Q-50,0 100,40 T400,40 T700,40 T1000,40 T1300,40 V2200 H-200Z" fill="#2a7fb8" fill-opacity=".62"/>'
           '<path d="M-200,40 Q-50,0 100,40 T400,40 T700,40 T1000,40 T1300,40" fill="none" stroke="#dff6ff" stroke-width="10" stroke-opacity=".8"/></g>')
ST = [kw(5, "ห้ามใช้ลิฟต์"), kw(5, "ห้ามย้ายรถ"), kw(5, "ห้ามแตะไฟ"), kw(5, "มีลานจอด")]
DATA = dict(HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4]] for p in PINS], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL,
            ST=ST, WATER=kw(4, "ห้ามที่สาม"), BLACK=1.35, BOOMS=[], BOOMXY=[540, CAM[0][3] + 340])
PM = json.loads((V / "bkk.json").read_text(encoding="utf-8"))[0]
PATCH = (f'<image href="assets/bkk.webp" x="{mx(PM["lon0"])}" y="{my(PM["lat1"])}" width="{round((PM["lon1"] - PM["lon0"]) * 10, 3)}" height="{round((PM["lat1"] - PM["lat0"]) * 10, 3)}" preserveAspectRatio="none"/>'
         + NIGHT + LIGHTS)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ROBOTS%%": RAIN + WATERFX, "%%PATCH%%": PATCH, "%%MEKONG%%": LINE_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
(V / "cues.json").write_text(json.dumps(dict(SC=SC, SCE=SCE, ST=ST, WATER=DATA["WATER"], BLACK=1.35), ensure_ascii=False), encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที · stamps", ST, "water", DATA["WATER"])
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
