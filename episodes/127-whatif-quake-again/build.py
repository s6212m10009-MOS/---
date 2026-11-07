"""สร้าง video/index.html ของตอน 127 — What if แผ่นดินไหว 7.7 กลับมาอีกรอบ: แผนที่โลก + เส้นเรืองแสง + ฉากโมชั่นลอยบนแผนที่ + ลายน้ำช่อง
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_gemini.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np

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
    for w in re.findall(r"\S*\[[^\]]*\]\S*|\S+", text):  # ไม่ตัดคำกลางวงเล็บไฮไลต์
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

TAGS = ["แผ่นดินไหว 7.7 <r>อีกรอบ?</r>", "ศูนย์กลาง <r>เมียนมา</r>", "ทำไมกรุงเทพ <r>ยังโยก?</r>", "ใกล้กว่า <r>เมียนมา</r>", "<r>สมมติ</r> · ถ้าเกิดซ้ำ", "ตึกโยก <r>ทำอะไรก่อน?</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
INK = "#1E1E24"
# id, lon, lat, ป้าย, ฉากที่เปิด
PINS = [("epi", 95.92, 22.01, "ศูนย์กลาง · เมียนมา", 1, 1), ("bkk", 100.52, 13.75, "กรุงเทพฯ", 1), ("sao", 100.553, 13.80, "ตึก สตง. (จตุจักร)", 2), ("kan", 99.53, 14.02, "กาญจนบุรี", 3, 1), ("bkk2", 100.52, 13.75, "กรุงเทพฯ", 3)]
# กล้อง: lon, lat, k, y ของหมุดบนวิวพอร์ต
CAM = [(100.553, 13.80, 300, 620), (97.9, 18.6, 6, 800), (100.553, 13.80, 300, 800), (99.6, 14.6, 34, 800), (100.53, 13.76, 240, 800), (100.6, 14.5, 6, 800)]
# เส้นสมมติ อู่ตะเภา -> ไต้หวัน ผ่านทะเลจีนใต้
BORDER = [(95.92, 22.01), (97.0, 19.6), (98.6, 17.0), (99.7, 15.2), (100.52, 13.75)]  # เส้นคลื่นแผ่นดินไหว มัณฑะเลย์ -> กรุงเทพ
FAULTS = [[(98.30, 15.35), (98.75, 14.95), (99.15, 14.45), (99.60, 13.95)], [(98.85, 15.30), (99.15, 14.85), (99.45, 14.40), (99.75, 14.05)]]  # เจดีย์สามองค์ / ศรีสวัสดิ์ แนวประมาณ
FAULTS_D = " ".join("M" + " L".join(f"{mx(a)},{my(b)}" for a, b in f) for f in FAULTS)
MEKONG_D = "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in BORDER)


def cam_xy(i):
    lon, lat, k, py = CAM[i]
    return [round(540 - mx(lon) * k, 1), round(py + 340 - my(lat) * k, 1), k]


def vp(i, lon, lat):
    """ตำแหน่งบนจอของพิกัดเมื่อกล้องอยู่ฉาก i"""
    x, y, k = cam_xy(i)
    return [round(x + mx(lon) * k, 1), round(y + my(lat) * k, 1)]


def txt(x, y, s, size=44, col="#fff", idn="", anchor="middle"):
    t = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{size*0.28:.1f}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
    return f'<g id="{idn}">{t}</g>' if idn else t


def W(idn, inner):
    return f'<g id="{idn}">{inner}</g>' if idn else inner


def jet(x, y, s=1.0, rot=180, idn="", flame=True):
    """F-16 มุมบน หัวชี้ขึ้นก่อนหมุน (rot=180 = ดิ่งลง)"""
    fl = '<path d="M-10,150 Q0,250 10,150Z" fill="#ffb02e" stroke="#fff6" stroke-width="3"/><path d="M-6,150 Q0,205 6,150Z" fill="#fff"/>' if flame else ""
    body = ('<path d="M0,-175 L16,-120 L22,40 L16,150 L-16,150 L-22,40 L-16,-120Z" fill="#8d99a6" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-20,-20 L-150,62 L-150,92 L-22,72Z M20,-20 L150,62 L150,92 L22,72Z" fill="#7a8694" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-14,105 L-72,150 L-72,168 L-14,150Z M14,105 L72,150 L72,168 L14,150Z" fill="#7a8694" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="0" cy="-105" rx="9" ry="30" fill="#ffd23f" stroke="#fff" stroke-width="4"/>'
            '<path d="M-150,62 V100 M150,62 V100" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    return W(idn, f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{fl}{body}</g>')


def mine(x, y, date, idn):
    prongs = "".join(f'<rect x="-7" y="-78" width="14" height="22" rx="4" fill="#4a4f5a" stroke="#fff" stroke-width="4" transform="rotate({a})"/>' for a in (-50, -20, 20, 50))
    return W(idn, f'<g transform="translate({x},{y})">{prongs}<ellipse cx="0" cy="0" rx="92" ry="62" fill="#3a3f4a" stroke="#fff" stroke-width="8"/>'
             f'<ellipse cx="0" cy="-14" rx="56" ry="26" fill="#565c69"/><circle cx="0" cy="-16" r="14" fill="#e0243a" stroke="#fff" stroke-width="4"/></g>'
             + txt(x, y + 120, date, 46, "#ffd23f"))


def store(x, y, idn):
    return W(idn, f'<g transform="translate({x},{y})">'
             f'<rect x="-150" y="-110" width="300" height="190" rx="10" fill="#fff" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="-150" y="-110" width="300" height="44" fill="#1f9d55"/><rect x="-150" y="-66" width="300" height="14" fill="#ff7a1a"/><rect x="-150" y="-52" width="300" height="10" fill="#e0243a"/>'
             f'<rect x="-120" y="-20" width="110" height="100" fill="#9fd8ff" stroke="{INK}" stroke-width="6"/><rect x="20" y="-20" width="100" height="70" fill="#9fd8ff" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M-60,-110 L-30,-40 L-70,10 L-40,80 M70,-110 L40,-30 L80,40" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M-150,-110 L150,-110" stroke="{INK}" stroke-width="8"/></g>')


def target(x, y, idn):
    return W(idn, f'<g transform="translate({x},{y})"><circle r="78" fill="none" stroke="#e0243a" stroke-width="10"/><circle r="40" fill="none" stroke="#e0243a" stroke-width="8"/>'
             f'<path d="M-110,0 H-50 M50,0 H110 M0,-110 V-50 M0,50 V110" stroke="#e0243a" stroke-width="10" stroke-linecap="round"/><circle r="10" fill="#e0243a"/></g>')


def stat(x, big, small, col, idn, bs=None):
    return W(idn, f'<rect x="{x}" y="120" width="290" height="260" rx="22" fill="#fff" stroke="{col}" stroke-width="10"/>'
             f'<text x="{x+145}" y="265" font-size="{bs or (96 if len(big) < 5 else 72)}" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{big}</text>'
             f'<text x="{x+145}" y="340" font-size="42" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{small}</text>')


def gate(x, y):
    stripes = "".join(f'<rect x="{-300 + k * 80}" y="-26" width="40" height="52" fill="#e0243a"/>' for k in range(8))
    return (f'<g transform="translate({x},{y})"><rect x="-340" y="-120" width="70" height="240" rx="10" fill="#6d7480" stroke="#fff" stroke-width="7"/>'
            f'<rect x="-300" y="-26" width="640" height="52" rx="12" fill="#fff" stroke="{INK}" stroke-width="7"/>{stripes}'
            f'<rect x="-300" y="-26" width="640" height="52" rx="12" fill="none" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="-305" cy="-70" r="24" fill="#e0243a" stroke="#fff" stroke-width="6"/></g>')


BAR = lambda idn, t, col="#ffd23f", fs=50: W(idn, f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, t, fs, col))
VIG = {
    1: W("v1h", txt(480, 70, "28 มี.ค. 68 · 13:20 น.", 58))
       + stat(20, "7.7", "แมกนิจูด", "#e0243a", "v1a") + stat(335, "1,000+", "กม. ถึงกรุงเทพ", "#ff7a1a", "v1b", 76) + stat(650, "หลายพัน", "ชีวิตในเมียนมา", "#2f9fe0", "v1c", 66),
    2: W("v2h", txt(480, 70, "ดินกรุงเทพ ขยายแรงสั่น", 58, "#fff"))
       + W("v2a", stat(20, "ดินเหนียว", "อ่อน ใต้กรุงเทพ", "#ff7a1a", "", 60) + stat(335, "ขยาย", "แรงสั่น", "#e0243a", "", 86) + stat(650, "ตึกสูง", "ยิ่งโยกนาน", "#2f9fe0", "", 76))
       + BAR("v2b", "ตึก สตง. จตุจักร ถล่มทั้งหลัง", "#ff4b3a", 48),
    3: W("v3h", txt(480, 70, "ไทยเองก็มีรอยเลื่อน", 60, "#ffd23f"))
       + W("v3r", stat(20, "16", "กลุ่มรอยเลื่อน", "#e0243a", "", 110) + stat(335, "23", "จังหวัด", "#ff7a1a", "", 110) + stat(650, "ตะวันตก", "กาญจนบุรี", "#2f9fe0", "", 70)),
    4: W("v4h", txt(480, 70, "ถ้าเกิดตอนบ่ายวันทำงาน", 58, "#ffd23f"))
       + stat(20, "หยุด", "รถไฟฟ้า", "#e0243a", "v4a", 90) + stat(335, "ค้าง", "ลิฟต์", "#ff7a1a", "v4b", 90) + stat(650, "ล่ม", "สัญญาณมือถือ", "#2f9fe0", "v4c", 90)
       + BAR("v4k", "คนนับล้าน เดินกลับบ้าน", "#fff", 52),
    5: W("v5r", txt(480, 160, "ถ้าตึกเริ่มโยก", 80, "#fff"))
       + W("v5q", txt(480, 330, "คุณทำอะไรก่อน?", 76, "#ffd23f")),
}
VGS = "\n".join(f'<div id="vg{i}" class="vg"><svg viewBox="0 0 960 520" width="960" height="520">{VIG[i]}</svg></div>' for i in VIG)

pin_html = ""
for pid, lon, lat, label, sc, *below in PINS:
    wlab = len(label) * 24 + 40
    dy = 150 if below else 0
    pin_html += (f'<g id="pin_{pid}" transform="translate({mx(lon)},{my(lat)})"><g class="pi" style="opacity:0">'
                 f'<circle class="pdot" r="16" fill="#e0243a" stroke="#fff" stroke-width="5"/>'
                 f'<g class="plab" opacity="0"><rect x="{-wlab/2}" y="{-100 + dy}" width="{wlab}" height="50" rx="25" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<text y="{-64 + dy}" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{label}</text></g></g></g>')

tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
HOOK0 = [round(540 - mx(100.553) * 360, 1), round(960 - my(13.80) * 360, 1), 360]
HOOKD = HOOK0
PULSE = [540, 960]
# ระเบิดบนแผนที่: [ฉาก, สัดส่วนเวลาในฉาก, x, y]
BOOMS = []
DATA = dict(HOOKD=HOOKD, PULSE=PULSE, HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4]] for p in PINS], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, BOOMS=BOOMS)

DAMS = ""
WIN = "".join(f'<rect x="{372 + c * 46}" y="{470 + r * 34}" width="26" height="18" fill="{"#ffd48a" if (r * 7 + c * 3) % 5 == 0 else "#3b4656"}"/>' for r in range(29) for c in range(8))
CR = "".join(f'<path class="bcr" pathLength="1" d="{d}" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>' for d in
             ["M560,460 L520,620 L585,760 L540,980 L600,1180", "M420,700 L470,820 L430,960 L480,1120", "M700,560 L650,720 L690,880 L640,1060 L700,1300"])
DUST = "".join(f'<circle class="dc" cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="0"/>' for x, y, r, c in
               [(300, 1480, 140, "#9a9187"), (540, 1500, 190, "#b3aa9e"), (780, 1480, 150, "#8f877d"), (420, 1360, 120, "#a8a094"), (660, 1350, 130, "#c2b9ad"),
                (150, 1520, 110, "#8f877d"), (930, 1520, 120, "#a8a094"), (540, 1250, 110, "#b3aa9e")])
BZ = (f'<svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs><linearGradient id="bzsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2740"/><stop offset=".7" stop-color="#7a4a52"/><stop offset="1" stop-color="#e0864a"/></linearGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#bzsky)"/>'
      f'<path d="M0,1500 V1180 H90 V1080 H170 V1240 H250 V1120 H300 V1500Z M780,1500 V1100 H860 V1220 H930 V1040 H1010 V1260 H1080 V1500Z" fill="#141a28"/>'
      f'<g id="bld"><rect x="350" y="450" width="380" height="1050" fill="#8a8f99" stroke="#1e1e24" stroke-width="8"/>{WIN}'
      f'<path d="M350,450 V380 M445,450 V380 M540,450 V380 M635,450 V380 M730,450 V380" stroke="#8a8f99" stroke-width="16"/>'
      f'<g stroke="#f2b705" stroke-width="10" fill="none"><path d="M600,380 V180 M640,380 V180"/><path d="M600,200 L640,240 M640,200 L600,240 M600,260 L640,300 M640,260 L600,300 M600,320 L640,360 M640,320 L600,360"/><path d="M380,180 H900"/></g>'
      f'<path d="M860,180 V300" stroke="#222" stroke-width="4"/><rect x="845" y="300" width="30" height="24" fill="#555"/>{CR}</g>'
      f'<rect y="1500" width="1080" height="420" fill="#2a2a2e"/>{DUST}<rect id="dfog" width="1080" height="1920" fill="#a39b90" opacity="0"/>'
      f'<g id="blk"><rect x="410" y="1290" width="260" height="70" rx="12" fill="#6b3d1f" stroke="#1e1e24" stroke-width="7"/></g>'
      f'<g id="gv"><rect x="600" y="1150" width="380" height="40" rx="16" fill="#8a5a2b" stroke="#1e1e24" stroke-width="7" transform="rotate(-20 790 1170)"/>'
      f'<rect x="470" y="1110" width="180" height="120" rx="20" fill="#5a3418" stroke="#1e1e24" stroke-width="8" transform="rotate(-20 560 1170)"/></g>'
      f'<g id="stp" opacity="0"><g transform="translate(540,900) rotate(-10)"><rect x="-430" y="-120" width="860" height="240" rx="30" fill="#fff" stroke="#e0243a" stroke-width="18"/>'
      f'<text x="0" y="62" font-size="170" font-weight="800" fill="#e0243a" text-anchor="middle" font-family="Kanit">7.7 อีกรอบ?</text></g></g></svg>')
PATCH = ""
for PM in json.loads((V / "patches.json").read_text(encoding="utf-8")) + json.loads((V / "bkk.json").read_text(encoding="utf-8")):
    href = f"assets/{PM['name']}.webp" if PM["name"] in ("reg", "west") else "assets/bkk.webp"
    PATCH += f'<image href="{href}" x="{mx(PM["lon0"])}" y="{my(PM["lat1"])}" width="{round((PM["lon1"] - PM["lon0"]) * 10, 3)}" height="{round((PM["lat1"] - PM["lat0"]) * 10, 3)}" preserveAspectRatio="none"/>'
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ROBOTS%%": DAMS, "%%BZ%%": BZ, "%%PATCH%%": PATCH, "%%MEKONG%%": MEKONG_D, "%%FAULTS%%": FAULTS_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
