"""สร้าง video/index.html ของตอน 113 (ภาคต่อ #032: คืนแรกในศูนย์พักพิง) จาก lines.py + video/timing_gm.json
  python build.py   (ตั้ง PYTHONIOENCODING=utf-8 ถ้าคอนโซลเป็น cp874)
ยืมฟังก์ชันวาด (W/txt/stick/bag/radio/...) จาก ../025-whatif-world-war/build.py แล้วเพิ่มฉากของตอนนี้
ซับผูกกับเสียงด้วยพลังงานเสียง ไทย + อังกฤษตัวเล็ก"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL = timing["total"]
LINES = timing["lines"]
N = len(LINES)
WORLDLINE = (V / "world-line.txt").read_text()
SR = 16000

REF = (HERE.parent / "025-whatif-world-war" / "build.py").read_text(encoding="utf-8")
ns = {"INK": "#1E1E24"}
exec(REF[REF.index("def W("):REF.index("BAGX, BAGY")], ns)
W, txt, stick, cash, idcard, card = (ns[k] for k in ("W", "txt", "stick", "cash", "idcard", "card"))
INK = ns["INK"]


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
    w = [len(re.sub(r"[\s\[\]]", "", c[0])) for c in chunks]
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

TAGS = ["ภาคต่อ · <r>คืนแรกที่ศูนย์พักพิง</r>", "น้ำท่วมหาดใหญ่ · <r>ปีที่แล้ว</r>", "ข้อ 1 · <r>บัตร + ทะเบียนบ้าน</r>", "<r>เงินเยียวยา</r> · ต้องใช้เอกสาร", "ข้อ 2 · <r>อาหาร + น้ำ 3 วัน</r>",
        "ศูนย์ใหญ่ · <r>ยังขาดข้าวสาร</r>", "ข้อ 3 · <r>ยา + ซองยาเดิม</r>", "ข้อ 4 · <r>เสื่อ + ยากันยุง</r>", "ข้อ 5 · <r>แบต + ปลั๊กพ่วง</r>", "<r>ของใช้ส่วนตัว</r> · พกเอง",
        "<r>แจ้งชื่อ</r> · ทุกครั้ง", "น้ำยังไม่ลด · <r>อย่าเพิ่งกลับ</r>", "หยิบ<r>อะไรก่อน?</r>"]
assert len(TAGS) == N

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
BKK = (100.5, 13.75)
HY = (100.47, 7.01)


def cam_xy(lon, lat, k, py=None):
    if py is None:
        return [round(540 - mx(lon) * k, 1), round(690 - (my(lat) - 900) * k, 1), k]
    return [round(540 - mx(lon) * k, 1), round(py + 340 - my(lat) * k, 1), k]


A, B, C, Dd, E = cam_xy(100.5, 14.5, 2.2, 260), cam_xy(*BKK, 2.6, 260), cam_xy(*BKK, 3.0, 260), cam_xy(100.5, 16, 2.2, 260), cam_xy(101, 13, 3.0, 260)
H = cam_xy(100.47, 7.6, 3.2, 260)
CAM = [cam_xy(100.5, 15, 1.9, 500), H, A, A, B, H, B, C, C, C, Dd, Dd, E]
assert len(CAM) == N
DRIFT = CAM[11]

CITIES = [(100.5, 13.75), (98.99, 18.79), (98.4, 7.88), (102.83, 16.43), (100.47, 7.0), (101.3, 12.7), (99.9, 15.1), (104.8, 15.2), (100.0, 17.6), (102.1, 14.0), (98.98, 12.9), (100.9, 16.8)]
GREENLL = CITIES
OUTL = json.loads((V / "outlines.json").read_text(encoding="utf-8"))
bx, by = mx(HY[0]), my(HY[1])
dots_html = (
    f'<path id="outTh" class="it" d="{OUTL["Thailand"]}" fill="#2fe07a" fill-opacity=".10" stroke="#2fe07a" stroke-width="3" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>'
    + "".join(f'<g class="rdot it" id="rd{k}" transform="translate({mx(lo)},{my(la)})"><circle r="9" fill="#ffd23f" stroke="#fff" stroke-width="2.5"/></g>' for k, (lo, la) in enumerate(CITIES))
)
gdots_html = "".join(f'<g id="gd{k}" class="gdot" transform="translate({mx(lo)},{my(la)})"><circle r="8" fill="#2fe07a" stroke="#fff" stroke-width="2.5"/></g>' for k, (lo, la) in enumerate(GREENLL))

_stick = stick


def stick(x, y, s=1.0, col=INK, idn="", fill="#fff"):
    return _stick(x, y, s, "#fff", idn, "#0a1830") if col == INK else _stick(x, y, s, col, idn, fill)


def x_mark(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-50,-50 L50,50 M50,-50 L-50,50" stroke="#e0243a" stroke-width="16" stroke-linecap="round"/></g>'


def tick_mark(x, y, r=40, idn=""):
    return W(idn, f'<circle cx="{x}" cy="{y}" r="{r}" fill="#1f9d55" stroke="{INK}" stroke-width="5"/><path d="M{x - r * .45},{y + 2} L{x - r * .1},{y + r * .38} L{x + r * .5},{y - r * .35}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')


def house(x, y, s=1.0, idn=""):
    return W(idn, f'<g transform="translate({x},{y}) scale({s})"><path d="M-90,0 L0,-85 L90,0Z" fill="#c4883a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><rect x="-70" y="0" width="140" height="95" fill="#e8d7b0" stroke="{INK}" stroke-width="7"/><rect x="-18" y="35" width="36" height="60" fill="#6d4a1f" stroke="{INK}" stroke-width="5"/></g>')


def tent(x, y, s=1.0, idn=""):
    return W(idn, f'<g transform="translate({x},{y}) scale({s})"><path d="M-110,95 L0,-70 L110,95Z" fill="#2fa66a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><path d="M0,-70 L-32,95 H32Z" fill="#1c6b44" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M0,-70 V-110 L38,-95 L0,-82" fill="#e0243a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>')


def office(x, y, label, idn=""):
    return W(idn, f'<rect x="{x - 90}" y="{y - 60}" width="180" height="140" fill="#e8eef6" stroke="{INK}" stroke-width="7"/><path d="M{x - 105},{y - 60} L{x},{y - 120} L{x + 105},{y - 60}Z" fill="#c4883a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><rect x="{x - 20}" y="{y + 20}" width="40" height="60" fill="#6d4a1f" stroke="{INK}" stroke-width="5"/>') + txt(x, y + 140, label, 34, "#fff", "")


def tile(x, y, label, col, idn=""):
    return W(idn, f'<rect x="{x - 130}" y="{y - 50}" width="260" height="100" rx="20" fill="{col}" stroke="{INK}" stroke-width="7"/>' + txt(x, y + 20, label, 54, "#111"))


BG = ''
INKP = "#1E1E24"


def idc(x, y, idn):
    return W(idn, f'<rect x="{x-130}" y="{y-80}" width="260" height="160" rx="16" fill="#cfe3f7" stroke="{INKP}" stroke-width="7"/><circle cx="{x-70}" cy="{y-10}" r="34" fill="#fff" stroke="{INKP}" stroke-width="5"/><rect x="{x-20}" y="{y-40}" width="120" height="16" rx="8" fill="{INKP}"/><rect x="{x-20}" y="{y-6}" width="90" height="14" rx="7" fill="#7a8694"/><rect x="{x-20}" y="{y+26}" width="110" height="14" rx="7" fill="#7a8694"/>')


def doc(x, y, idn, col="#fff"):
    return W(idn, f'<path d="M{x-80},{y-105} H{x+50} L{x+80},{y-75} V{y+105} H{x-80}Z" fill="{col}" stroke="{INKP}" stroke-width="7" stroke-linejoin="round"/>' + "".join(f'<rect x="{x-55}" y="{y-60+k*36}" width="{110 if k%2 else 90}" height="12" rx="6" fill="#9aa3b0"/>' for k in range(4)))


def zbag(x, y, w, h, idn):
    return W(idn, f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="22" fill="#8fd8ee" fill-opacity=".25" stroke="#8fd8ee" stroke-width="8"/><rect x="{x-w/2}" y="{y-h/2+16}" width="{w}" height="10" fill="#e0243a"/>')


def bottle(x, y, idn):
    return W(idn, f'<rect x="{x-38}" y="{y-80}" width="76" height="170" rx="18" fill="#7fb6ee" stroke="{INKP}" stroke-width="7"/><rect x="{x-17}" y="{y-112}" width="34" height="34" fill="#cfe8f6" stroke="{INKP}" stroke-width="5"/>')


def can(x, y, idn, lab="ข้าว"):
    return W(idn, f'<rect x="{x-80}" y="{y-70}" width="160" height="150" rx="14" fill="#f0c04a" stroke="{INKP}" stroke-width="7"/><rect x="{x-80}" y="{y-30}" width="160" height="50" fill="#fff" stroke="{INKP}" stroke-width="5"/>' + txt(x, y + 14, lab, 34, "#111"))


def pill(x, y, idn):
    return W(idn, f'<rect x="{x-110}" y="{y-80}" width="220" height="160" rx="20" fill="#fff" stroke="{INKP}" stroke-width="7"/>' + "".join(f'<circle cx="{x-60+(k%3)*60}" cy="{y-25+(k//3)*55}" r="20" fill="#ee8c8c" stroke="{INKP}" stroke-width="4"/>' for k in range(6)))


def mat(x, y, idn):
    return W(idn, f'<rect x="{x-170}" y="{y-34}" width="340" height="68" rx="12" fill="#e9c46a" stroke="{INKP}" stroke-width="7"/>' + "".join(f'<path d="M{x-150+k*40},{y-34} V{y+34}" stroke="#b08a2e" stroke-width="5"/>' for k in range(8)))


def outlet(x, y, idn):
    return W(idn, f'<rect x="{x-90}" y="{y-90}" width="180" height="180" rx="24" fill="#f4f4f4" stroke="{INKP}" stroke-width="7"/><rect x="{x-38}" y="{y-40}" width="14" height="40" rx="5" fill="{INKP}"/><rect x="{x+24}" y="{y-40}" width="14" height="40" rx="5" fill="{INKP}"/><circle cx="{x}" cy="{y+40}" r="12" fill="{INKP}"/>')


def pbank(x, y, idn):
    return W(idn, f'<rect x="{x-70}" y="{y-110}" width="140" height="220" rx="20" fill="#2a2d3a" stroke="{INKP}" stroke-width="7"/><rect x="{x-45}" y="{y-80}" width="90" height="34" rx="6" fill="#2fe07a"/><path d="M{x+8},{y-20} L{x-22},{y+30} H{x+2} L{x-8},{y+80} L{x+26},{y+20} H{x+2}Z" fill="#ffd23f" stroke="{INKP}" stroke-width="4" stroke-linejoin="round"/>')


WAVE = '<path d="M0,340 Q120,305 240,340 T480,340 T720,340 T960,340 V520 H0Z" fill="#3a7bd5" fill-opacity=".75"/>'
VG = {
    1: (W("a1w", WAVE) + tent(260, 230, 1.3, "a1t") + txt(680, 200, "1,000+", 120, "#ffd23f", "a1n") + txt(680, 285, "คนในศูนย์เดียว", 44, "#fff", "a1u") + txt(680, 360, "ยังขาดของจำเป็น", 44, "#ff6b6b", "a1v"), False),
    2: (zbag(420, 230, 680, 300, "b2z") + idc(260, 240, "b2a") + doc(560, 240, "b2b") + txt(480, 470, "ใส่ถุงกันน้ำ", 50, "#ffd23f", "b2t"), False),
    3: (idc(170, 210, "c3a") + txt(330, 235, "+", 90, "#fff", "c3p") + doc(450, 220, "c3b") + W("c3x", '<path d="M590,230 H660" stroke="#ffd23f" stroke-width="12" stroke-linecap="round"/><path d="M640,205 L670,230 L640,255" fill="none" stroke="#ffd23f" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>') + txt(800, 245, "เยียวยา", 58, "#2fe07a", "c3t") + txt(480, 470, "บัตร + หลักฐานที่อยู่", 44, "#fff", "c3u"), False),
    4: (can(190, 250, "d4a", "อาหาร") + bottle(390, 260, "d4b") + bottle(490, 260, "d4c") + bottle(590, 260, "d4d") + txt(800, 280, "3 วัน", 96, "#ffd23f", "d4t"), False),
    5: (can(230, 240, "e5a", "ข้าวสาร") + W("e5x", x_mark(230, 240, 1.4)) + txt(640, 220, "ขอบริจาค", 70, "#ff6b6b", "e5t") + txt(640, 320, "ด่วน!", 90, "#ffd23f", "e5u"), False),
    6: (pill(230, 240, "f6a") + doc(520, 240, "f6b", "#fde2e2") + txt(520, 255, "ซองยา", 40, "#111", "f6c") + tick_mark(780, 230, 70, "f6k") + txt(480, 470, "เก็บซองยาเดิมไว้", 44, "#fff", "f6t"), False),
    7: (mat(260, 310, "g7a") + W("g7b", f'<rect x="120" y="200" width="280" height="80" rx="30" fill="#b9a6e8" stroke="{INKP}" stroke-width="7"/>') + W("g7c", f'<rect x="600" y="130" width="120" height="230" rx="26" fill="#2fa66a" stroke="{INKP}" stroke-width="7"/><rect x="630" y="95" width="60" height="45" rx="8" fill="#fff" stroke="{INKP}" stroke-width="5"/>') + txt(660, 270, "กันยุง", 34, "#fff", "g7t") + txt(480, 470, "ต้องนอนบนพื้น", 50, "#ffd23f", "g7u"), False),
    8: (pbank(170, 240, "h8a") + W("h8b", f'<rect x="300" y="200" width="270" height="80" rx="16" fill="#f4f4f4" stroke="{INKP}" stroke-width="7"/>' + "".join(f'<rect x="{322+k*62}" y="225" width="30" height="30" rx="6" fill="{INKP}"/>' for k in range(4))) + outlet(770, 220, "h8c") + txt(770, 380, "ไม่กี่จุด", 50, "#ff6b6b", "h8t") + txt(435, 470, "คนเป็นร้อย", 44, "#fff", "h8u"), False),
    9: (tile(220, 150, "ทิชชู่", "#cfd5e1", "i9a") + tile(480, 150, "ผ้าอนามัย", "#ee8c8c", "i9b") + tile(740, 150, "ผ้าอ้อม", "#8fd8ee", "i9c") + tile(350, 300, "แปรงฟัน", "#8fd19e", "i9d") + tile(610, 300, "สบู่", "#f0c04a", "i9e") + txt(480, 460, "พกเอง อย่ารอ", 54, "#ffd23f", "i9t"), False),
    10: (stick(190, 330, 1.4, INK, "j10s") + W("j10b", f'<rect x="360" y="130" width="260" height="290" rx="16" fill="#fff" stroke="{INKP}" stroke-width="8"/>' + "".join(f'<rect x="390" y="{180+k*52}" width="{200 - (k%2)*50}" height="16" rx="8" fill="#9aa3b0"/>' for k in range(4))) + tick_mark(590, 400, 50, "j10k") + txt(800, 230, "แจ้งชื่อ", 64, "#ffd23f", "j10t") + txt(800, 310, "ทุกครั้ง", 54, "#fff", "j10u"), False),
    11: (house(250, 230, 1.4, "k11h") + W("k11w", WAVE) + W("k11x", x_mark(250, 250, 1.5)) + txt(700, 210, "อย่าเพิ่ง", 64, "#fff", "k11t") + txt(700, 300, "กลับบ้าน", 80, "#ff6b6b", "k11u"), False),
    12: (stick(480, 310, 1.6, INK, "l12s") + W("l12q", f'<circle cx="480" cy="170" r="70" fill="#ffd23f" stroke="{INK}" stroke-width="7"/>' + txt(480, 205, "?", 100, "#111")) + txt(480, 508, "พิมพ์ตอบในคอมเมนต์", 36, "#fff", "l12t"), False),
}
assert sorted(VG) == list(range(1, N))
ITEMS = {i: re.findall(r'id="([A-Za-z0-9_]+)" class="it"', VG[i][0]) for i in VG}
VGS = "\n".join(card(f"vg{i}", VG[i][0], VG[i][1]) for i in sorted(VG))
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
(V / "items.json").write_text(json.dumps({str(k): len(v) for k, v in ITEMS.items()}))

DATA = dict(SC=SC, SCE=SCE, CAM=CAM, DRIFT=DRIFT, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, GDOTS=GREENLL, ITEMS=ITEMS, NR=len(CITIES))
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%DOTS%%": dots_html, "%%GDOTS%%": gdots_html, "%%BKK%%": f"{bx},{by}", "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "->", SCE[i])
