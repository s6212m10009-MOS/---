"""สร้าง video/index.html ของตอน 101 — What if ไทยอยู่ข้างอเมริกา: แผนที่โลก + เส้นเรืองแสง + ฉากโมชั่นลอยบนแผนที่ + ลายน้ำช่อง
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

TAGS = ["ไทยเซ็นดีล <r>ทรัมป์</r>", "17 พ.ย. 69 · <r>มะนิลา</r>", "อู่ตะเภา · <r>สงครามเวียดนาม</r>", "ถ้าสงครามเกิดจริง <r>(สมมติ)</r>", "ผลกระทบ <r>(สมมติ)</r>", "ไทยจะ <r>เลือกข้างไหน?</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
INK = "#1E1E24"
# id, lon, lat, ป้าย, ฉากที่เปิด
PINS = [("mnl", 120.98, 14.60, "มะนิลา (ฟิลิปปินส์)", 1), ("utp", 101.01, 12.68, "อู่ตะเภา", 2), ("tw", 121.0, 23.7, "ไต้หวัน", 3), ("cn", 112.0, 30.0, "จีน", 3, 1), ("utp2", 101.01, 12.68, "ฐานทัพในไทย", 3, 1), ("bkk", 100.52, 13.75, "ไทย", 5)]
# กล้อง: lon, lat, k, y ของหมุดบนวิวพอร์ต
CAM = [(70, 20, 0.4, 800), (112.0, 14.0, 2.6, 800), (101.0, 12.9, 7.0, 800), (111.0, 21.0, 1.7, 800), (104.0, 15.0, 2.4, 800), (100.5, 13.5, 2.7, 800)]
# เส้นสมมติ อู่ตะเภา -> ไต้หวัน ผ่านทะเลจีนใต้
BORDER = [(101.01, 12.68), (103.5, 11.5), (107.0, 11.0), (110.5, 13.0), (113.5, 16.5), (116.5, 20.0), (119.0, 22.5), (121.0, 23.7)]
MEKONG_D = "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in BORDER)


def cam_xy(i):
    lon, lat, k, py = CAM[i]
    if i == 0:  # ฮุค: แผนที่เต็มจอ (k>=1.07 ให้ปิดทั้ง 1920px)
        return [round(540 - mx(105) * 1.1, 1), -30, 1.1]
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


VIG = {
    1: W("v1h", txt(480, 70, "แถลงการณ์ร่วม ไทย–อเมริกา", 54))
       + stat(20, "0%", "ภาษีของอเมริกา", "#2f9fe0", "v1a") + stat(335, "8หมื่น", "ล้าน ซื้อเกษตร", "#1f9d55", "v1b", 76) + stat(650, "ปลด", "กำแพง รถ·ยา·ไก่", "#ff7a1a", "v1c")
       + W("v1k", f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, "รายละเอียด ยังไม่จบ!", 50, "#ffd23f")),
    2: W("v2h", txt(480, 70, "สงครามเวียดนาม", 60, "#e8d3a8"))
       + W("v2a", jet(300, 270, 0.42, 30, "", True) + jet(480, 220, 0.42, 30, "", True) + jet(660, 270, 0.42, 30, "", True))
       + W("v2b", f'<rect x="60" y="390" width="840" height="110" rx="18" fill="#3d3326" stroke="#e8d3a8" stroke-width="6"/>' + txt(480, 440, "B-52 บินขึ้นจากอู่ตะเภา", 48) + txt(480, 490, "วันนี้: ซ้อมรบร่วมทุกปี", 40, "#ffd23f")),
    3: W("v3h", txt(480, 70, "สมมติ: สงครามเกิดจริง", 60, "#ffd23f"))
       + target(480, 250, "v3r")
       + W("v3k", txt(480, 470, "ฐานทัพในไทย = เป้า?", 66, "#ff4b3a")),
    4: W("v4h", txt(480, 70, "ผลกระทบ (สมมติ)", 56, "#ffd23f"))
       + stat(20, "↓", "ค้ากับจีน", "#e0243a", "v4a") + stat(335, "↓", "ทุเรียน·ทัวร์จีน", "#2f9fe0", "v4b") + stat(650, "↑", "น้ำมัน·ของแพง", "#ff7a1a", "v4c")
       + W("v4k", txt(480, 470, "คนไทยรับเต็มๆ", 60, "#ffd23f")),
    5: W("v5r", txt(480, 160, "ไทยเคยรอดเพราะ “ไผ่ลู่ลม”", 58, "#fff"))
       + W("v5q", txt(480, 330, "รอบนี้เลือกข้างไหน?", 80, "#ffd23f")),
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
HOOK0 = [round(540 - mx(105) * 1.8, 1), -450, 1.8]
# ระเบิดบนแผนที่: [ฉาก, สัดส่วนเวลาในฉาก, x, y]
BOOMS = [[3, 0.55] + vp(3, 101.01, 12.68), [3, 0.75] + vp(3, 100.9, 13.1)]
DATA = dict(HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4]] for p in PINS], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, BOOMS=BOOMS)

DAMS = "".join(f'<g id="m{k+1}">{jet(0, 0, s)}</g>' for k, s in enumerate((0.9, 0.9, 1.35)))
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ROBOTS%%": DAMS, "%%MEKONG%%": MEKONG_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
