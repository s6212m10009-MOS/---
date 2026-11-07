"""สร้าง video/index.html ของตอน 108 — What if คลื่นความร้อน 50°C: แผนที่โลก + เส้นเรืองแสง + ฉากโมชั่นลอยบนแผนที่ + ลายน้ำช่อง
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

TAGS = ["ถ้าบ้านคุณ <r>ร้อน 50°C</r>", "สถิติ <r>ร้อนสุดของไทย</r>", "ปี 67 · <r>ฮีทสโตรก</r>", "โดมความร้อน <r>(สมมติ)</r>", "ผลกระทบ <r>(สมมติ)</r>", "คุณจะ <r>รอดแบบไหน?</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
INK = "#1E1E24"
# id, lon, lat, ป้าย, ฉากที่เปิด
PINS = [("mhs", 97.97, 19.30, "แม่ฮ่องสอน 44.6°C", 1), ("tak", 99.13, 16.88, "ตาก 44.6°C", 1), ("bkk1", 100.52, 13.75, "กทม. ดัชนีร้อน 52°C", 1, 1), ("isan", 102.8, 16.0, "อีสาน เสียชีวิตมากสุด", 2), ("bkk", 100.52, 13.75, "บ้านคุณ", 5)]
# กล้อง: lon, lat, k, y ของหมุดบนวิวพอร์ต
CAM = [(100.52, 13.75, 7, 620), (99.3, 16.6, 6.5, 800), (102.6, 15.8, 7.5, 800), (101.0, 14.5, 4.6, 800), (101.0, 14.5, 5.2, 800), (100.8, 14.5, 5.0, 800)]
# เส้นสมมติ อู่ตะเภา -> ไต้หวัน ผ่านทะเลจีนใต้
BORDER = [(100.553, 13.80), (100.5531, 13.8001)]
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


VIG = {
    1: W("v1h", txt(480, 70, "ไทยร้อนสุดเท่าที่เคยวัด", 56))
       + stat(20, "44.6°", "แม่ฮ่องสอน 59", "#e0243a", "v1a", 80) + stat(335, "44.6°", "ตาก 66", "#ff7a1a", "v1b", 80) + stat(650, "52°+", "ดัชนีร้อน กทม.", "#c1121f", "v1c", 80)
       + W("v1k", f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, "ระดับ อันตรายมาก!", 52, "#ffd23f")),
    2: W("v2h", txt(480, 70, "ฮีทสโตรก ปี 2567", 60, "#fff"))
       + W("v2a", stat(20, "61", "เสียชีวิต", "#e0243a", "", 110) + stat(335, "5 เดือน", "แรกของปี", "#ff7a1a", "", 76) + stat(650, "37", "ทั้งปี 2566", "#2f9fe0", "", 110))
       + W("v2b", f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, "อีสาน หนักที่สุด", 52, "#ffd23f")),
    3: W("v3h", txt(480, 70, "สมมติ: โดมความร้อนครอบไทย", 54, "#ffd23f"))
       + W("v3r", stat(20, "50°C", "ติดกันหลายวัน", "#e0243a", "", 86) + stat(335, "แอร์", "เปิดทั้งประเทศ", "#ff7a1a", "", 90) + stat(650, "ไฟดับ", "เป็นวงกว้าง?", "#31343d", "", 80))
       + W("v3k", f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, "ระบบไฟรับไม่ไหว?", 52, "#ff4b3a")),
    4: W("v4h", txt(480, 70, "ผลกระทบ (สมมติ)", 56, "#ffd23f"))
       + stat(20, "ฮีท", "คนแก่·เด็ก", "#e0243a", "v4a", 96) + stat(335, "↓", "น้ำในเขื่อน", "#2f9fe0", "v4b") + stat(650, "↑", "ของแพงทั้งตลาด", "#ff7a1a", "v4c")
       + W("v4k", txt(480, 470, "คนไทยรับเต็มๆ", 60, "#ffd23f")),
    5: W("v5r", txt(480, 160, "ถ้าวันนั้นมาถึง", 70, "#fff"))
       + W("v5q", txt(480, 330, "คุณจะรอดแบบไหน?", 80, "#ffd23f")),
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
HOOK0 = [round(540 - mx(100.52) * 6, 1), round(960 - my(13.75) * 6, 1), 6]
HOOKD = HOOK0
PULSE = [540, 960]
# ระเบิดบนแผนที่: [ฉาก, สัดส่วนเวลาในฉาก, x, y]
BOOMS = []
DATA = dict(HOOKD=HOOKD, PULSE=PULSE, HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4]] for p in PINS], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, BOOMS=BOOMS)

DAMS = ('<defs><radialGradient id="heatg" cx="50%" cy="50%" r="60%"><stop offset="0" stop-color="#ffdd55" stop-opacity=".85"/><stop offset=".45" stop-color="#ff5a00" stop-opacity=".6"/><stop offset="1" stop-color="#8a0000" stop-opacity=".75"/></radialGradient></defs>'
        '<rect id="heat" width="1080" height="1920" fill="url(#heatg)" opacity="0"/>'
        '<g id="home" transform="translate(540,960)"><circle id="homering" r="70" fill="none" stroke="#ff2a2a" stroke-width="10"/>'
        '<path d="M-40,10 L0,-30 L40,10 V50 H-40Z" fill="#fff" stroke="#1E1E24" stroke-width="7" stroke-linejoin="round"/><rect x="-10" y="22" width="20" height="28" fill="#e0243a"/>'
        '<rect x="-120" y="70" width="240" height="64" rx="32" fill="#fff" stroke="#1E1E24" stroke-width="6"/>'
        '<text x="0" y="114" font-size="40" font-weight="800" fill="#1E1E24" text-anchor="middle" font-family="Kanit">บ้านคุณ</text></g>'
        '<g id="dome" opacity="0"><ellipse cx="540" cy="1000" rx="520" ry="620" fill="#ff3b00" fill-opacity=".22" stroke="#ff7a1a" stroke-width="10" stroke-dasharray="30 18"/></g>'
        + "".join(f'<g class="bo" transform="translate({x},{y})" opacity="0"><circle r="34" fill="#111" stroke="#ffd23f" stroke-width="5"/><path d="M-6,-20 L8,-2 H-4 L6,20" stroke="#ffd23f" stroke-width="6" fill="none"/></g>' for x, y in [(380, 760), (640, 880), (470, 1120), (700, 1250), (560, 640)]))
BZ = ""
PM = json.loads((V / "bkk.json").read_text(encoding="utf-8"))[0]
PATCH = f'<image href="assets/bkk.webp" x="{mx(PM["lon0"])}" y="{my(PM["lat1"])}" width="{round((PM["lon1"] - PM["lon0"]) * 10, 3)}" height="{round((PM["lat1"] - PM["lat0"]) * 10, 3)}" preserveAspectRatio="none"/>'
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ROBOTS%%": DAMS, "%%PATCH%%": PATCH, "%%MEKONG%%": MEKONG_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
