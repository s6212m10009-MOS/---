"""สร้าง video/index.html ของตอน 052 (ถ้าจีนปิดน้ำโขง) — แผนที่โลก + เส้นแม่น้ำโขง + ฉากโมชั่นลอยบนแผนที่ + ลายน้ำช่อง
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

TAGS = ["จีนปิดน้ำโขง <r>ไทยเจออะไร?</r>", "ต้นน้ำ: <r>เขื่อนจีน 11 แห่ง</r>", "น้ำโขงมาจาก<r>จีน</r>แค่ไหน?", "คนริมโขง<r>เจอก่อน</r>", "เคยเกิดแล้ว: <r>ปี 2562</r>", "ปิดได้จริงไหม? <r>ความจริงคือ...</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
INK = "#1E1E24"
# id, lon, lat, ป้าย, ฉากที่เปิด
PINS = [("yn", 100.4, 23.6, "ยูนนาน จีน", 1), ("cs", 100.08, 20.27, "เชียงแสน", 2), ("nk", 102.74, 17.88, "หนองคาย", 2), ("np", 104.78, 17.4, "ริมโขง อีสาน", 3)]
# กล้อง: lon, lat, k, y ของหมุดบนวิวพอร์ต
CAM = [(70, 20, 0.4, 800), (100.6, 24.3, 5.0, 800), (101.4, 19.4, 8.0, 760), (104.2, 17.3, 9.0, 800), (102.5, 19.5, 4.2, 800), (102.5, 20.0, 3.0, 800)]
# เส้นทางแม่น้ำโขง (โดยประมาณ) ทิเบต -> ทะเลจีนใต้
MEKONG = [(94.6, 33.6), (96.5, 32.2), (97.6, 31.1), (98.6, 29.4), (98.9, 28.2), (99.2, 26.8), (99.4, 25.9), (100.1, 24.7), (100.6, 23.4), (100.4, 22.6), (100.8, 21.9), (101.0, 21.2), (100.08, 20.27),
          (100.6, 20.1), (101.4, 19.9), (102.13, 19.89), (101.8, 19.25), (101.5, 18.4), (101.65, 17.9), (102.6, 17.97), (102.74, 17.88), (103.6, 18.4), (104.2, 17.9), (104.78, 17.4),
          (104.74, 16.54), (105.3, 15.6), (105.8, 15.12), (105.8, 14.1), (105.97, 13.52), (106.02, 12.49), (105.5, 11.9), (104.92, 11.56), (105.4, 10.8), (106.3, 10.2), (106.7, 9.7)]
MEKONG_D = "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in MEKONG)


def cam_xy(i):
    lon, lat, k, py = CAM[i]
    if i == 0:  # ฮุค: แผนที่เต็มจอ (k>=1.07 ให้ปิดทั้ง 1920px)
        return [round(540 - mx(25) * 1.1, 1), -30, 1.1]
    return [round(540 - mx(lon) * k, 1), round(py + 340 - my(lat) * k, 1), k]


def txt(x, y, s, size=44, col="#fff", idn="", anchor="middle"):
    t = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{size*0.28:.1f}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
    return f'<g id="{idn}">{t}</g>' if idn else t


def W(idn, inner):
    return f'<g id="{idn}">{inner}</g>' if idn else inner


def dam(x, y, s=1.0, idn="", gate="#2a2d36"):
    """กำแพงเขื่อน ฐานอยู่ที่ y"""
    gates = "".join(f'<rect x="{-96 + k * 52}" y="-300" width="36" height="120" rx="6" fill="{gate}" stroke="#fff" stroke-width="5"/>' for k in range(4))
    return W(idn, f'<g transform="translate({x},{y}) scale({s})">'
             f'<path d="M-170,0 L-130,-360 L130,-360 L170,0Z" fill="#9aa3ad" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>'
             f'<rect x="-150" y="-385" width="300" height="34" rx="8" fill="#6d7480" stroke="#fff" stroke-width="7"/>'
             f'{gates}<path d="M-140,-140 H140 M-150,-70 H150" stroke="#7b838f" stroke-width="7"/></g>')


def mini_dam(x, y, idn):
    return W(idn, f'<g transform="translate({x},{y})"><path d="M-36,60 V10 Q-36,0 -26,0 H-14 V60Z" fill="#2f9fe0" stroke="#fff" stroke-width="4"/>'
             f'<path d="M-14,60 L-6,-10 H22 L32,60Z" fill="#aeb6c4" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></g>')


def job(x, label, idn):
    return W(idn, f'<rect x="{x}" y="250" width="280" height="130" rx="16" fill="#fff" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M{x+36},276 L{x+244},356 M{x+244},276 L{x+36},356" stroke="#e0243a" stroke-width="13" stroke-linecap="round" opacity=".75"/>'
             f'<text x="{x+140}" y="330" font-size="44" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit" stroke="#fff" stroke-width="12" paint-order="stroke" stroke-linejoin="round">{label}</text>')


def bar(y, label, pct, idn):
    w = 520
    return W(idn, txt(150, y + 58, label, 48) + f'<rect x="300" y="{y}" width="{w}" height="80" rx="16" fill="#31343d" stroke="#fff" stroke-width="6"/>'
             f'<rect class="bf" x="300" y="{y}" width="{w * pct / 100:.0f}" height="80" rx="16" fill="#2f9fe0" stroke="#fff" stroke-width="6"/>'
             + txt(300 + w * pct / 100 + 20, y + 58, f"~{pct}%", 52, "#ffd23f", anchor="start"))


def box(x, top, sub, col, idn):
    return W(idn, f'<rect x="{x}" y="290" width="420" height="170" rx="20" fill="#fff" stroke="{col}" stroke-width="9"/>'
             f'<text x="{x+210}" y="370" font-size="48" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{top}</text>'
             f'<text x="{x+210}" y="430" font-size="34" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{sub}</text>')


VIG = {
    1: W("v1h", txt(480, 70, "เขื่อนจีนบนโขงสายหลัก", 52) + txt(480, 225, "11 แห่ง", 150, "#ffd23f"))
       + "".join(mini_dam(80 + k * 80, 270, f"v1d{k}") for k in range(11))
       + W("v1b", f'<rect x="40" y="380" width="880" height="120" rx="18" fill="#e0243a" stroke="#fff" stroke-width="6"/>' + txt(480, 432, "แค่ 2 เขื่อนใหญ่สุด กักน้ำได้", 42) + txt(480, 485, "กว่า 2 หมื่นล้าน ลบ.ม.", 48, "#ffd23f")),
    2: W("v2h", txt(480, 70, "น้ำโขงที่ไหลมาจากจีน (ตามธรรมชาติ)", 46))
       + bar(120, "เชียงแสน", 64, "v2a") + bar(250, "หนองคาย", 40, "v2b")
       + W("v2s", txt(480, 470, "ถ้าปิด → เหลือแค่ลำน้ำตื้นๆ", 60, "#ffd23f")),
    3: W("v3h", txt(480, 70, "โปรตีนจากปลา (บางพื้นที่)", 50) + txt(480, 225, "ถึง 82%", 150, "#ffd23f"))
       + job(20, "ปลาหาย", "v3a") + job(340, "เรือเกยตื้น", "v3b") + job(660, "นาขาดน้ำ", "v3c")
       + W("v3k", txt(480, 470, "คนพึ่งแม่น้ำโขงราว 60–70 ล้านคน", 46, "#9fd8ff")),
    4: W("v4h", txt(480, 150, "ปี 2562", 150, "#ffd23f") + txt(480, 240, "โขงแห้งต่ำสุดในรอบราว 100 ปี", 52))
       + box(20, "เขื่อนกักน้ำ", "งานวิจัย Stimson", "#e0243a", "v4a")
       + W("v4v", txt(480, 395, "VS", 60, "#fff"))
       + box(520, "ฝนน้อย/เอลนีโญ", "กรรมาธิการแม่น้ำโขง", "#2f9fe0", "v4b"),
    5: W("v5r", dam(480, 420, 0.95, "", "#1f9d55") + '<circle cx="700" cy="120" r="46" fill="#e0243a" stroke="#fff" stroke-width="8"/>'
         + txt(700, 50, "ปุ่มอยู่ต้นน้ำ", 40, "#fff"))
       + W("v5q", txt(480, 505, "ไทยควรต่อรองยังไง?", 80, "#ffd23f")),
}
VGS = "\n".join(f'<div id="vg{i}" class="vg"><svg viewBox="0 0 960 520" width="960" height="520">{VIG[i]}</svg></div>' for i in VIG)

pin_html = ""
for pid, lon, lat, label, sc in PINS:
    wlab = len(label) * 24 + 40
    pin_html += (f'<g id="pin_{pid}" transform="translate({mx(lon)},{my(lat)})"><g class="pi" style="opacity:0">'
                 f'<circle class="pdot" r="16" fill="#e0243a" stroke="#fff" stroke-width="5"/>'
                 f'<g class="plab" opacity="0"><rect x="{-wlab/2}" y="-100" width="{wlab}" height="50" rx="25" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<text y="-64" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{label}</text></g></g></g>')

tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
HOOK0 = [round(540 - mx(25) * 1.8, 1), -450, 1.8]
DATA = dict(HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4]] for p in PINS], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL)

DAMS = "".join(f'<g id="m{k+1}">{dam(0, 0, s)}</g>' for k, s in enumerate((0.9, 0.9, 1.35)))
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ROBOTS%%": DAMS, "%%MEKONG%%": MEKONG_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
