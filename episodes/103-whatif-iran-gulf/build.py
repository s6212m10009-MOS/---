"""สร้าง video/index.html ของตอน 103 — What if สงครามอ่าวลุกลาม: แผนที่โลก + เส้นเรืองแสง + ฉากโมชั่นลอยบนแผนที่ + ลายน้ำช่อง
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

TAGS = ["อิหร่านยิง <r>ฐานอเมริกา</r>", "17–18 พ.ย. 69 · <r>อ่าวเปอร์เซีย</r>", "ฐานทัพในคูเวต · <r>โดนยิงซ้ำ</r>", "ปิดช่องแคบฮอร์มุซ <r>(สมมติ)</r>", "ผลกระทบคนไทย <r>(สมมติ)</r>", "ศึกนี้ <r>จบแบบไหน?</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
INK = "#1E1E24"
# id, lon, lat, ป้าย, ฉากที่เปิด
PINS = [("qs", 55.9, 26.8, "เกาะเกชม์ (อิหร่าน)", 1), ("kw", 47.52, 29.35, "คูเวต", 1, 1), ("bh", 50.55, 26.07, "บาห์เรน", 1, 1), ("kw2", 47.52, 29.35, "ฐานอาลี อัล ซาเลม", 2), ("hz", 56.4, 26.4, "ช่องแคบฮอร์มุซ", 3), ("th", 100.9, 13.0, "ไทย", 3, 1), ("bkk", 100.52, 13.75, "ไทย", 5)]
# กล้อง: lon, lat, k, y ของหมุดบนวิวพอร์ต
CAM = [(52.0, 26.0, 2.4, 620), (51.5, 27.8, 3.4, 800), (47.6, 29.3, 6.0, 800), (78.0, 17.0, 1.55, 800), (100.6, 13.6, 2.6, 800), (100.5, 13.5, 2.7, 800)]
# เส้นสมมติ อู่ตะเภา -> ไต้หวัน ผ่านทะเลจีนใต้
BORDER = [(56.4, 26.4), (58.6, 23.6), (62.0, 21.0), (70.0, 15.0), (77.0, 8.0), (80.8, 5.4), (88.0, 5.8), (95.5, 5.9), (98.5, 4.5), (101.0, 2.6), (103.8, 1.25), (104.6, 2.6), (103.0, 7.0), (101.0, 12.6)]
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
    1: W("v1h", txt(480, 70, "อ่าวเปอร์เซีย 2 วันระอุ", 56))
       + stat(20, "17 พ.ย.", "US ถล่มเกชม์", "#2f9fe0", "v1a", 70) + stat(335, "18 พ.ย.", "โดรนยิงคูเวต", "#e0243a", "v1b", 70) + stat(650, "สกัด", "ยังไม่มีคนตาย", "#1f9d55", "v1c")
       + W("v1k", f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, "ยิงตอบโต้กัน ยังไม่จบ!", 50, "#ffd23f")),
    2: W("v2h", txt(480, 70, "ฐานทัพอาลี อัล ซาเลม", 58, "#fff"))
       + W("v2a", stat(20, "30+", "ครั้งที่โดนยิง", "#e0243a", "") + stat(335, "ก.พ.69", "สงครามเริ่ม", "#ff7a1a", "", 80) + stat(650, "ลำที่ 3", "เรือบรรทุก บ.", "#2f9fe0", "", 76))
       + W("v2b", f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, "อเมริกาเสริมทัพเพิ่ม", 50, "#ffd23f")),
    3: W("v3h", txt(480, 70, "สมมติ: ปิดช่องแคบฮอร์มุซ", 58, "#ffd23f"))
       + target(480, 250, "v3r")
       + W("v3k", txt(480, 470, "น้ำมันมาไม่ถึงไทย?", 66, "#ff4b3a")),
    4: W("v4h", txt(480, 70, "ผลกระทบคนไทย (สมมติ)", 56, "#ffd23f"))
       + stat(20, "↑", "ดีเซล 39.99", "#e0243a", "v4a") + stat(335, "↑", "ของในตลาด", "#ff7a1a", "v4b") + stat(650, "8หมื่น", "แรงงานไทย", "#2f9fe0", "v4c", 76)
       + W("v4k", txt(480, 470, "คนไทยรับเต็มๆ", 60, "#ffd23f")),
    5: W("v5r", txt(480, 160, "ศึกอ่าวรอบนี้", 64, "#fff"))
       + W("v5q", txt(480, 330, "จะจบแบบไหน?", 90, "#ffd23f")),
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
HOOK0 = [round(540 - mx(50) * 2.0, 1), round(960 - my(28) * 2.0, 1), 2.0]
HOOKD = [round(540 - mx(47.52) * 6, 1), round(960 - my(29.35) * 6, 1), 6]
PULSE = [round(HOOK0[0] + mx(47.52) * 2.0, 1), round(HOOK0[1] + my(29.35) * 2.0, 1)]
# ระเบิดบนแผนที่: [ฉาก, สัดส่วนเวลาในฉาก, x, y]
BOOMS = [[1, 0.22] + vp(1, 55.9, 26.8), [1, 0.5] + vp(1, 47.52, 29.35), [1, 0.58] + vp(1, 50.55, 26.07), [3, 0.55] + vp(3, 56.4, 26.4)]
DATA = dict(HOOKD=HOOKD, PULSE=PULSE, HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4]] for p in PINS], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, BOOMS=BOOMS)

def drone():
    return ('<rect x="-300" y="-7" width="270" height="14" rx="7" fill="url(#trail2)"/>'
            '<circle cx="-26" cy="0" r="16" fill="#ffb02e" opacity=".9"/>'
            '<path d="M46,0 L-34,-40 L-20,0 L-34,40Z" fill="#3a3f4a" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M46,0 L-8,0" stroke="#fff" stroke-width="4"/>')
DAMS = ('<defs><linearGradient id="trail2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff7a1a" stop-opacity="0"/><stop offset="1" stop-color="#ffd23f"/></linearGradient></defs>'
        + "".join(f'<g id="d{k}" opacity="0">{drone()}</g>' for k in range(1, 6))
        + "".join(f'<g id="mb{k}" opacity="0"><circle r="120" fill="url(#fire)"/><circle r="70" fill="none" stroke="#fff" stroke-width="10"/></g>' for k in range(1, 6))
        + '<g id="pulse" opacity="0"><circle r="40" fill="none" stroke="#ff2a2a" stroke-width="8"/><circle r="12" fill="#ff2a2a"/></g>'
        + '<g id="hlab" opacity="0"><rect x="290" y="1060" width="500" height="70" rx="35" fill="#fff" stroke="#1E1E24" stroke-width="6"/>'
        + '<text x="540" y="1108" font-size="38" font-weight="800" fill="#1E1E24" text-anchor="middle" font-family="Kanit">ฐานทัพสหรัฐฯ · คูเวต</text></g>')
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ROBOTS%%": DAMS, "%%MEKONG%%": MEKONG_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
