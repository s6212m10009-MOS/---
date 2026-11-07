"""สร้าง video/index.html ของตอน 126 — What if หาดใหญ่ซ้ำรอยน้ำท่วม: แผนที่โลก + เส้นเรืองแสง + ฉากโมชั่นลอยบนแผนที่ + ลายน้ำช่อง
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

TAGS = ["ฝนหนักมาก <r>กลับมาสงขลา</r>", "21 พ.ย. 69 · <r>อุตุฯ ฉบับ 13</r>", "พ.ย. 68 · <r>น้ำท่วมใต้</r>", "ทำไม <r>หาดใหญ่?</r>", "ถ้าซ้ำรอย <r>(สมมติ)</r>", "คืนนี้ <r>ทำอะไรก่อน?</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
INK = "#1E1E24"
# id, lon, lat, ป้าย, ฉากที่เปิด
PINS = [("nk", 99.96, 8.43, "นครศรีธรรมราช", 1), ("pt", 100.07, 7.62, "พัทลุง", 1), ("sk", 100.60, 7.19, "สงขลา", 1, 1),
        ("hy", 100.474, 7.008, "หาดใหญ่", 2, 1), ("ut", 100.445, 6.90, "คลองอู่ตะเภา", 3, 1), ("lk", 100.44, 7.19, "ทะเลสาบสงขลา", 3),
        ("hy4", 100.474, 7.008, "หาดใหญ่ (สมมติ)", 4, 1), ("hy5", 100.474, 7.008, "หาดใหญ่", 5, 1)]
# กล้อง: lon, lat, k, y ของหมุดบนวิวพอร์ต
CAM = [(100.47, 7.03, 280, 620), (100.3, 7.6, 28, 950), (100.474, 7.008, 420, 800), (100.45, 7.0, 230, 800), (100.474, 7.008, 360, 800), (100.47, 7.03, 260, 800)]
# คลองอู่ตะเภา (แนวโดยประมาณ) ไหลจากใต้ขึ้นเหนือ ลงทะเลสาบสงขลา
BORDER = [(100.425, 6.74), (100.435, 6.80), (100.44, 6.86), (100.448, 6.92), (100.455, 6.97), (100.462, 7.01), (100.458, 7.05), (100.452, 7.09), (100.447, 7.12), (100.443, 7.15)]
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


def stat(x, big, small, col, idn, bs=None):
    return W(idn, f'<rect x="{x}" y="120" width="290" height="260" rx="22" fill="#fff" stroke="{col}" stroke-width="10"/>'
             f'<text x="{x+145}" y="265" font-size="{bs or (96 if len(big) < 5 else 72)}" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{big}</text>'
             f'<text x="{x+145}" y="340" font-size="42" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{small}</text>')


def bar(idn, s, col="#ffd23f", size=48):
    return W(idn, f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, s, size, col))


BLUE, RED, ORG, GRN = "#2f9fe0", "#e0243a", "#ff7a1a", "#1f9d55"
VIG = {
    1: W("v1h", txt(480, 70, "ประกาศกรมอุตุฯ ฉบับ 13", 58))
       + stat(20, "13", "ฉบับที่", BLUE, "v1a") + stat(335, "21–22", "พ.ย. 69", ORG, "v1b", 80) + stat(650, "หนักมาก", "ฝนตก", RED, "v1c", 66)
       + bar("v1k", "ระวังน้ำท่วมฉับพลัน · น้ำป่า"),
    2: W("v2h", txt(480, 70, "น้ำท่วมภาคใต้ พ.ย. 68", 58, "#fff"))
       + W("v2a", stat(20, "9", "จังหวัด", BLUE, "") + stat(335, "3.17ล้าน", "คนเดือดร้อน", ORG, "", 64) + stat(650, "110+", "สงขลา เสียชีวิต", RED, "", 88))
       + bar("v2b", "ข้อมูล สธ. ณ 28 พ.ย. 68", "#fff", 44),
    3: W("v3h", txt(480, 70, "ทำไมต้องหาดใหญ่?", 60, "#ffd23f"))
       + W("v3r", stat(20, "ที่ลุ่ม", "เมืองตั้งอยู่", GRN, "", 76) + stat(335, "อู่ตะเภา", "คลองหลัก", BLUE, "", 62) + stat(650, "×2", "สถิติปี 53", RED, ""))
       + bar("v3k", "น้ำทั้งหมด → ทะเลสาบสงขลา", "#7fdcff"),
    4: W("v4h", txt(480, 70, "ถ้าซ้ำรอยคืนนี้ (สมมติ)", 56, "#ffd23f"))
       + stat(20, "ดับ", "ไฟฟ้า", "#31343d", "v4a") + stat(335, "0%", "แบตมือถือ", RED, "v4b") + stat(650, "ขาด", "ถนนออกเมือง", ORG, "v4c")
       + W("v4k", txt(480, 470, "รอเรือบนหลังคา", 62, "#7fdcff")),
    5: W("v5r", txt(480, 160, "ถ้าน้ำเข้าบ้านคืนนี้", 70, "#fff"))
       + W("v5q", txt(480, 330, "คุณทำอะไรก่อน?", 84, "#ffd23f")),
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
HOOK0 = [round(540 - mx(100.47) * 6, 1), round(960 - my(7.02) * 6, 1), 6]
HOOKD = [round(540 - mx(100.47) * 300, 1), round(960 - my(7.02) * 300, 1), 300]
PULSE = [540, 960]
BOOMS = []
DATA = dict(HOOKD=HOOKD, PULSE=PULSE, HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4]] for p in PINS], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, BOOMS=BOOMS)


def drop(sc):
    return (f'<g transform="scale({sc})"><path d="M0,-150 C40,-90 95,-30 95,25 C95,85 50,125 0,125 C-50,125 -95,85 -95,25 C-95,-30 -40,-90 0,-150Z" fill="#4fc3ff" stroke="#fff" stroke-width="10"/>'
            f'<ellipse cx="-38" cy="10" rx="16" ry="34" fill="#fff" opacity=".6"/></g>')
# ฝนเฉียงเต็มจอ + น้ำท่วมขึ้นจากล่าง
import random
random.seed(5)
LINES_R = "".join(f'<path d="M{random.randint(-100, 1180)},{random.randint(-300, 1920)} l-26,90" />' for _ in range(140))
RAIN = f'<g id="rain" opacity="0" stroke="#cfefff" stroke-width="4" stroke-linecap="round" stroke-opacity=".7">{LINES_R}</g>'
WATER = ('<g id="water" opacity="0"><path d="M-200,40 Q-50,0 100,40 T400,40 T700,40 T1000,40 T1300,40 V2200 H-200Z" fill="#2a7fb8" fill-opacity=".62"/>'
         '<path d="M-200,40 Q-50,0 100,40 T400,40 T700,40 T1000,40 T1300,40" fill="none" stroke="#dff6ff" stroke-width="10" stroke-opacity=".8"/></g>')
DAMS = (RAIN + WATER + "".join(f'<g id="m{k+1}">{drop(s)}</g>' for k, s in enumerate((0.6, 0.6, 0.9)))
        + '<g id="pulse" opacity="0"><circle r="60" fill="none" stroke="#4fc3ff" stroke-width="10"/><circle r="16" fill="#e0243a" stroke="#fff" stroke-width="5"/></g>'
        + '<g id="hlab" opacity="0"><rect x="190" y="1230" width="700" height="120" rx="30" fill="#fff" stroke="#2f9fe0" stroke-width="8"/>'
        + '<text x="540" y="1280" font-size="40" font-weight="800" fill="#1E1E24" text-anchor="middle" font-family="Kanit">หาดใหญ่ · พ.ย. 68</text>'
        + '<text x="540" y="1328" font-size="40" font-weight="800" fill="#e0243a" text-anchor="middle" font-family="Kanit">ฝนวันเดียว 350 มม.</text></g>')
PM = json.loads((V / "hatyai.json").read_text(encoding="utf-8"))[0]
PATCH = f'<image href="assets/hatyai.webp" x="{mx(PM["lon0"])}" y="{my(PM["lat1"])}" width="{round((PM["lon1"] - PM["lon0"]) * 10, 3)}" height="{round((PM["lat1"] - PM["lat0"]) * 10, 3)}" preserveAspectRatio="none"/>'
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ROBOTS%%": DAMS, "%%PATCH%%": PATCH, "%%MEKONG%%": MEKONG_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
