"""สร้าง video/index.html ของตอน 112 — What if 3 มหาอำนาจจับมือ: แผนที่โลก + เส้นเรืองแสง + ฉากโมชั่นลอยบนแผนที่ + ลายน้ำช่อง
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

TAGS = ["3 มหาอำนาจ <r>จับมือ</r>", "19 พ.ย. 69 · <r>เซินเจิ้น</r>", "ปฏิญญา <r>4 ข้อ</r>", "อนุทิน <r>พบปูติน</r>", "ผลกระทบไทย <r>(สมมติ)</r>", "ไทย <r>วางตัวยังไง?</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
INK = "#1E1E24"
SZ = (114.06, 22.54)
# id, lon, lat, ป้าย, ฉากที่เปิด
PINS = [("sz", *SZ, "เซินเจิ้น (APEC)", 1), ("sz2", *SZ, "เซินเจิ้น", 2), ("mos", 37.62, 55.75, "รัสเซีย", 3), ("bk", 100.52, 13.75, "ไทย", 3), ("th", 100.52, 13.75, "ไทย", 4)]
# กล้อง: lon, lat, k, y ของหมุดบนวิวพอร์ต
CAM = [(108.0, 24.0, 2.4, 620), (114.06, 22.54, 4.2, 800), (108.0, 22.0, 2.2, 800), (66.0, 34.7, 1.3, 860), (100.6, 13.6, 2.6, 800), (100.5, 13.5, 2.7, 800)]
# เส้นพลังงาน รัสเซีย -> ไทย
BORDER = [(37.62, 55.75), (48.0, 53.5), (58.0, 50.0), (68.0, 45.0), (77.0, 39.0), (85.0, 32.0), (92.0, 25.0), (97.0, 19.0), (100.52, 13.75)]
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


def stat(x, big, small, col, idn, bs=None, w=290, ss=42):
    return W(idn, f'<rect x="{x}" y="120" width="{w}" height="260" rx="22" fill="#fff" stroke="{col}" stroke-width="10"/>'
             f'<text x="{x+w/2}" y="265" font-size="{bs or (96 if len(big) < 5 else 72)}" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{big}</text>'
             f'<text x="{x+w/2}" y="340" font-size="{ss}" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{small}</text>')


BAR = lambda idn, s, col="#ffd23f": W(idn, f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, s, 50, col))
C4 = [("1", "น้ำมัน", "#ff7a1a"), ("2", "ศาลโลก", "#2f9fe0"), ("3", "นิวเคลียร์", "#e0243a"), ("4", "ยูเอ็น", "#1f9d55")]
VIG = {
    1: W("v1h", txt(480, 70, "ประชุม 3 ผู้นำ ครั้งแรก", 56))
       + stat(20, "19 พ.ย.", "วันประชุม", "#2f9fe0", "v1a", 70) + stat(335, "ครั้งแรก", "ในประวัติศาสตร์", "#e0243a", "v1b", 66, ss=36) + stat(650, "APEC", "เซินเจิ้น จีน", "#1f9d55", "v1c", 80)
       + BAR("v1k", "ทรัมป์ · สี จิ้นผิง · ปูติน"),
    2: W("v2h", txt(480, 70, "ปฏิญญาร่วม 4 ข้อ", 60, "#fff"))
       + W("v2a", "".join(stat(8 + k * 238, b, s, c, "", 100, w=222, ss=38) for k, (b, s, c) in enumerate(C4)))
       + BAR("v2b", "ปูติน: ไม่บังคับใคร"),
    3: W("v3h", txt(480, 70, "อนุทิน × ปูติน", 62, "#fff"))
       + W("v3r", stat(20, "FTA", "ไทย–ยูเรเซีย", "#2f9fe0", "", 90) + stat(335, "LNG", "น้ำมัน + ก๊าซ", "#ff7a1a", "", 90) + stat(650, "130 ปี", "สัมพันธ์ 2 ชาติ", "#1f9d55", "", 76))
       + BAR("v3k", "รัสเซียส่งพลังงานให้ไทยต่อ"),
    4: W("v4h", txt(480, 70, "ผลกระทบไทย (สมมติ)", 56, "#ffd23f"))
       + stat(20, "↓", "ดีเซล 39.99", "#1f9d55", "v4a") + stat(335, "?", "เอียงข้างไหน", "#ff7a1a", "v4b") + stat(650, "ภาษี", "อีกฝ่ายกดดัน", "#e0243a", "v4c", 80)
       + W("v4k", txt(480, 470, "ไทยต้องเดินเกมดีๆ", 60, "#ffd23f")),
    5: W("v5r", txt(480, 160, "ยักษ์ 3 ตัวจับมือ", 64, "#fff"))
       + W("v5q", txt(480, 330, "ไทยวางตัวยังไง?", 90, "#ffd23f")),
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
HOOK0 = [round(540 - mx(108) * 2.0, 1), round(960 - my(30) * 2.0, 1), 2.0]
HOOKD = [round(540 - mx(SZ[0]) * 6, 1), round(960 - my(SZ[1]) * 6, 1), 6]
PULSE = [round(HOOK0[0] + mx(SZ[0]) * 2.0, 1), round(HOOK0[1] + my(SZ[1]) * 2.0, 1)]
# ระเบิดบนแผนที่: [ฉาก, สัดส่วนเวลาในฉาก, x, y]
BOOMS = [[1, 0.12] + vp(1, *SZ)]
DATA = dict(HOOKD=HOOKD, PULSE=PULSE, HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4]] for p in PINS], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, BOOMS=BOOMS)

ORB = [("#2f7fff", "สหรัฐฯ"), ("#ff2a2a", "จีน"), ("#ffffff", "รัสเซีย")]


def orb(col):
    return (f'<rect x="-340" y="-12" width="320" height="24" rx="12" fill="{col}" opacity=".55"/>'
            f'<circle r="46" fill="{col}" opacity=".35"/><circle r="28" fill="{col}" stroke="#fff" stroke-width="6"/>')


DAMS = ("".join(f'<g id="d{k+1}" opacity="0">{orb(c)}</g>' for k, (c, _) in enumerate(ORB))
        + "".join(f'<g id="ol{k+1}" opacity="0">' + txt(0, 0, n, 50, c if c != "#ffffff" else "#fff") + '</g>' for k, (c, n) in enumerate(ORB))
        + "".join(f'<g id="mb{k}" opacity="0"><circle r="120" fill="url(#fire)"/><circle r="70" fill="none" stroke="#fff" stroke-width="10"/></g>' for k in range(1, 4))
        + '<g id="pulse" opacity="0"><circle r="40" fill="none" stroke="#ff2a2a" stroke-width="8"/><circle r="12" fill="#ff2a2a"/></g>'
        + '<g id="hlab" opacity="0"><rect x="250" y="1060" width="580" height="70" rx="35" fill="#fff" stroke="#1E1E24" stroke-width="6"/>'
        + '<text x="540" y="1108" font-size="38" font-weight="800" fill="#1E1E24" text-anchor="middle" font-family="Kanit">ประชุม 3 ผู้นำ · เซินเจิ้น</text></g>')
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ROBOTS%%": DAMS, "%%MEKONG%%": MEKONG_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
