"""สร้าง video/index.html ของตอน 057 (ฝุ่นกัมมันตรังสี ปิดห้องยังไง) ด้วยสไตล์ตอน 028: แผนที่ดาวเทียมมืด + แท็กบน + ซับเหลือง/แดง + ฉากลอย
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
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
txt, card = ns["txt"], ns["card"]
INK = "#1E1E24"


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

TAGS = ["<r>ฝุ่นกัมมันตรังสี</r> · สมมติ", "เข้าไป · <r>อยู่ข้างใน</r> · ฟังข่าว", "เลือก<r>ห้องกลางบ้าน</r>", "ปิดหน้าต่าง · <r>ปิดพัดลมดูด</r>",
        "<r>อุดร่อง</r> หน้าต่าง · ประตู", "<r>ถอดเสื้อนอก</r> ใส่ถุง", "อาบน้ำ · <r>ห้ามครีมนวด</r>", "อยู่ข้างใน <r>24 ชม.+</r>", "บ้านคุณ · <r>ห้องไหนปลอดภัย?</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)


def cam_xy(lon, lat, k, py=260):
    return [round(540 - mx(lon) * k, 1), round(py + 340 - my(lat) * k, 1), k]


CAM = [cam_xy(105.5, 12.5, 2.4, 620), cam_xy(100.6, 14.2, 2.7), cam_xy(100.5, 13.9, 3.1), cam_xy(100.5, 13.9, 3.1), cam_xy(100.8, 14.4, 2.8),
       cam_xy(100.8, 14.4, 2.8), cam_xy(101.2, 14.0, 2.6), cam_xy(101.2, 14.0, 2.6), cam_xy(101, 13.5, 2.4)]

OUTL = json.loads((V / "outlines.json").read_text(encoding="utf-8"))
BLUE = "#4cc3ff"
DUSTC = "#c8ff4a"
dots_html = f'<path id="outTh" class="it" d="{OUTL["Thailand"]}" fill="{BLUE}" fill-opacity=".08" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>'
gdots_html = pins_html = ""
# จุดกำเนิดฝุ่นกลางทะเล (สมมติ ไม่ระบุสถานที่จริง) แผ่เป็นวงรัศมี
SRC = (113.0, 10.0)
sx, sy = mx(SRC[0]), my(SRC[1])
_r = np.random.default_rng(21)
PLUME = [dict(a=round(float(_r.uniform(0, 6.283)), 3), d=round(float(_r.uniform(40, 175)), 1), s=round(float(_r.uniform(1.2, 3.2)), 1)) for _ in range(90)]
dots_html += (
    f'<defs><radialGradient id="plg"><stop offset="0" stop-color="{DUSTC}" stop-opacity=".9"/><stop offset=".6" stop-color="{DUSTC}" stop-opacity=".4"/><stop offset="1" stop-color="{DUSTC}" stop-opacity="0"/></radialGradient></defs>'
    f'<g id="src" transform="translate({sx},{sy})">'
    f'<circle id="plume" r="1" fill="url(#plg)"/>'
    + "".join(f'<circle id="ring{k}" r="1" fill="none" stroke="{DUSTC}" stroke-width="3" vector-effect="non-scaling-stroke" opacity="0"/>' for k in range(4))
    + "".join(f'<circle id="pp{k}" r="{p["s"]}" fill="{DUSTC}" opacity="0"/>' for k, p in enumerate(PLUME))
    + f'<circle id="core" r="5" fill="#fff" stroke="{DUSTC}" stroke-width="3" vector-effect="non-scaling-stroke" opacity="0"/>'
    + '</g>')


# ---------- ตัวช่วยวาด ----------
ST = '#fff'


def g(inner):  # องค์ประกอบระดับบนสุดของฉาก: อนิเมชันเข้าทีละชิ้นตามลำดับ
    return f'<g class="it">{inner}</g>'


def t(x, y, s, size=48, col="#fff"):
    return g(txt(x, y, s, size, col))


def car(x, y, s=1.0, col="#e0243a"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-110,0 L-92,-32 Q-60,-64 -10,-64 L44,-64 Q80,-62 94,-30 L112,-24 Q122,-20 122,0Z" fill="{col}" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-76,-32 Q-52,-54 -10,-54 L20,-54 L20,-32Z M32,-54 L52,-54 Q76,-52 82,-32 L32,-32Z" fill="#cfe8ff" stroke="{ST}" stroke-width="3"/>'
            f'<circle cx="-62" cy="4" r="24" fill="#2a2a30" stroke="{ST}" stroke-width="6"/><circle cx="68" cy="4" r="24" fill="#2a2a30" stroke="{ST}" stroke-width="6"/></g>')


def xmark(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-50,-50 L50,50 M50,-50 L-50,50" stroke="#e0243a" stroke-width="18" stroke-linecap="round"/></g>'


def tick(x, y, r=40):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#1f9d55" stroke="{ST}" stroke-width="5"/>'
            f'<path d="M{x - r * .45},{y + 2} L{x - r * .1},{y + r * .38} L{x + r * .5},{y - r * .35}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')


def house(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-60" width="180" height="140" fill="#f7f0df" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M-112,-56 L0,-150 L112,-56Z" fill="#e0243a" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-26" y="10" width="52" height="70" fill="#8a5a2e" stroke="{ST}" stroke-width="5"/><rect x="-74" y="-36" width="40" height="36" fill="#cfe8ff" stroke="{ST}" stroke-width="4"/>'
            f'<rect x="34" y="-36" width="40" height="36" fill="#cfe8ff" stroke="{ST}" stroke-width="4"/></g>')


def radio(x, y):
    return (f'<rect x="{x - 80}" y="{y - 50}" width="160" height="100" rx="16" fill="#2a2d3a" stroke="{ST}" stroke-width="6"/><circle cx="{x - 30}" cy="{y}" r="28" fill="#555" stroke="{ST}" stroke-width="4"/>'
            f'<rect x="{x + 14}" y="{y - 24}" width="48" height="18" rx="4" fill="{DUSTC}"/><path d="M{x + 40},{y - 50} L{x + 70},{y - 110}" stroke="{ST}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M{x + 90},{y - 80} q16,16 0,32 M{x + 108},{y - 96} q30,32 0,64" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/>')


def dust(x0, y0, w, h, n, seed=1):
    r = np.random.default_rng(seed)
    return "".join(f'<circle cx="{x0 + int(r.integers(0, w))}" cy="{y0 + int(r.integers(0, h))}" r="{int(r.integers(5, 11))}" fill="{DUSTC}" stroke="#0a1830" stroke-width="2"/>' for _ in range(n))


def window(x, y, w=200, h=170, shut=True):
    inner = (f'<path d="M{x + w / 2},{y} V{y + h} M{x},{y + h / 2} H{x + w}" stroke="{ST}" stroke-width="6"/>' if shut else "")
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#cfe8ff" stroke="{ST}" stroke-width="7"/>{inner}'


SCENES = {
    # 1 เข้าไปในอาคาร อยู่ข้างใน ฟังข่าว ห้ามขับรถหนี
    1: [g(dust(20, 20, 920, 120, 22, 3)), g(house(170, 330, 1.05)), t(170, 505, "เข้าไป", 46, "#ffd23f"),
        g(f'<path d="M290,300 h70" stroke="#ffd23f" stroke-width="10" stroke-linecap="round"/><path d="M345,282 l20,18 l-20,18" fill="none" stroke="#ffd23f" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'),
        g(radio(480, 330)), t(480, 505, "ฟังข่าว", 46, BLUE),
        g(car(790, 360, .85, "#2d6ae0")), g(xmark(790, 320, 1.25)), t(790, 505, "ห้ามขับรถหนี", 46, "#e0243a")],
    # 2 ผังบ้านมุมบน ห้องกลางบ้าน
    2: [g(f'<rect x="120" y="70" width="720" height="400" fill="#2a2d3a" stroke="#e0243a" stroke-width="16"/>'),
        g(f'<path d="M120,190 H340 V470 M620,70 V250 H840 M340,190 V70" fill="none" stroke="{ST}" stroke-width="7"/>'),
        g(f'<rect x="360" y="210" width="240" height="160" fill="#1f9d55" fill-opacity=".55" stroke="#7dffb0" stroke-width="7"/>'),
        t(480, 305, "ห้องกลาง", 52, "#fff"), g(tick(560, 230, 30)),
        t(230, 140, "ผนังนอก", 34, "#e0243a"), t(730, 160, "ใต้หลังคา", 34, "#e0243a"),
        t(480, 515, "อิฐ / คอนกรีต ยิ่งหนายิ่งดี", 44, "#ffd23f")],
    # 3 ปิดหน้าต่าง ปิดพัดลมดูดอากาศ
    3: [g(window(100, 120, 240, 220)), g(f'<path d="M100,120 l-70,40 v220 l70,-40Z" fill="#9aa4b4" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'), g(tick(320, 120, 36)),
        t(220, 430, "ปิดสนิท", 56, "#ffd23f"),
        g(f'<rect x="560" y="120" width="230" height="230" rx="20" fill="#e8e8ee" stroke="{ST}" stroke-width="7"/><circle cx="675" cy="235" r="88" fill="#2a2d3a" stroke="{ST}" stroke-width="5"/>'
          + "".join(f'<path d="M675,235 L{675 + 80 * np.cos(a):.0f},{235 + 80 * np.sin(a):.0f}" stroke="#9aa4b4" stroke-width="16" stroke-linecap="round"/>' for a in (0.3, 2.4, 4.5))),
        g(f'<rect x="820" y="170" width="70" height="120" rx="12" fill="#fff" stroke="{ST}" stroke-width="5"/><rect x="835" y="235" width="40" height="40" rx="6" fill="#e0243a"/>'),
        t(855, 340, "OFF", 40, "#e0243a"), t(700, 430, "พัดลมดูดอากาศ", 50, "#fff")],
    # 4 เทปกาว + พลาสติก + แถบปิดร่องใต้ประตู (สินค้าแอฟฟิลิเอต)
    4: [g(window(80, 90, 230, 200, False) + f'<rect x="80" y="90" width="230" height="200" fill="#fff" fill-opacity=".35"/>'),
        g(f'<rect x="72" y="82" width="246" height="216" fill="none" stroke="#ffd23f" stroke-width="16" stroke-dasharray="70 8"/>'),
        t(195, 360, "เทปกาว + พลาสติก", 42, "#ffd23f"),
        g(f'<rect x="560" y="40" width="210" height="380" fill="#8a5a2e" stroke="{ST}" stroke-width="7"/><circle cx="735" cy="240" r="13" fill="#ffd23f" stroke="{ST}" stroke-width="4"/><path d="M430,420 H900" stroke="{ST}" stroke-width="7"/>'),
        g(f'<rect x="556" y="404" width="218" height="26" rx="8" fill="#ffd23f" stroke="#0a1830" stroke-width="4"/>' + "".join(f'<path d="M{566 + 14 * k},430 v12" stroke="#ffd23f" stroke-width="5"/>' for k in range(15))),
        g(dust(820, 360, 110, 60, 7, 5) + '<path d="M860,400 q-30,-40 -10,-80" fill="none" stroke="#c8ff4a" stroke-width="5" stroke-dasharray="10 8"/>'),
        t(665, 480, "แถบปิดร่องใต้ประตู", 44, "#fff"), t(880, 330, "ลิงก์ในโพสต์", 30, "#ffd23f")],
    # 5 ถอดเสื้อนอกใส่ถุง ลดได้ถึง 90%
    5: [g(f'<circle cx="190" cy="120" r="44" fill="#f7f0df" stroke="{ST}" stroke-width="6"/><path d="M190,164 V320 M190,200 L120,270 M190,200 L260,250 M190,320 L140,440 M190,320 L240,440" stroke="{ST}" stroke-width="12" stroke-linecap="round"/>'),
        g(f'<path d="M300,190 l60,-20 l50,40 l-20,90 l-80,0 l-20,-60Z" fill="#f08a1c" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>' + dust(310, 190, 90, 90, 6, 7)),
        g('<path d="M352,260 Q420,330 470,330" fill="none" stroke="#ffd23f" stroke-width="8" stroke-dasharray="14 10"/>'),
        g(f'<path d="M470,250 Q460,440 520,450 H620 Q680,440 670,250Z" fill="#2a2d3a" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/><path d="M500,250 q70,-40 140,0" fill="none" stroke="#ffd23f" stroke-width="8"/>'),
        t(570, 500, "ใส่ถุง มัดปาก", 40, "#fff"),
        t(820, 260, "90%", 150, "#ffd23f"), t(820, 340, "ลดได้ถึง", 46, "#fff")],
    # 6 อาบน้ำ สบู่ แชมพู ✔ ครีมนวด ✖
    6: [g(f'<path d="M150,60 V110 H260" fill="none" stroke="{ST}" stroke-width="10"/><path d="M230,110 h80 l-20,30 h-40Z" fill="#9aa4b4" stroke="{ST}" stroke-width="5"/>'
          + "".join(f'<path d="M{248 + 12 * k},150 l-6,{80 + 20 * (k % 3)}" stroke="#9fd8ff" stroke-width="5" stroke-linecap="round"/>' for k in range(5))),
        t(260, 420, "อาบน้ำทันที", 50, BLUE),
        g(f'<rect x="460" y="230" width="110" height="80" rx="30" fill="#ffd1e0" stroke="{ST}" stroke-width="6"/>' + tick(515, 180, 30)), t(515, 360, "สบู่", 40, "#fff"),
        g(f'<rect x="620" y="170" width="90" height="140" rx="20" fill="#4cc3ff" stroke="{ST}" stroke-width="6"/><rect x="645" y="140" width="40" height="30" fill="#fff" stroke="{ST}" stroke-width="5"/>' + tick(665, 110, 30)), t(665, 360, "แชมพู", 40, "#fff"),
        g(f'<rect x="780" y="170" width="90" height="140" rx="20" fill="#f3d27a" stroke="{ST}" stroke-width="6"/><rect x="805" y="140" width="40" height="30" fill="#fff" stroke="{ST}" stroke-width="5"/>'), g(xmark(825, 240, 1.1)),
        t(825, 360, "ครีมนวด", 40, "#e0243a"), t(670, 450, "ฝุ่นเกาะผมแน่นขึ้น", 40, "#ffd23f")],
    # 7 อาหารปิด น้ำขวด สัตว์เลี้ยง 24 ชม.
    7: [g(f'<rect x="60" y="210" width="170" height="110" rx="14" fill="#f7f0df" stroke="{ST}" stroke-width="6"/><rect x="50" y="190" width="190" height="34" rx="10" fill="#1f9d55" stroke="{ST}" stroke-width="5"/>'),
        g(f'<path d="M290,180 h40 v30 q30,20 30,60 v120 h-100 v-120 q0,-40 30,-60Z" fill="#cfe8ff" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/><rect x="282" y="160" width="56" height="24" fill="#4cc3ff" stroke="{ST}" stroke-width="4"/>'),
        t(200, 450, "อาหาร · น้ำขวด", 34, "#fff"),
        g(f'<ellipse cx="500" cy="330" rx="80" ry="50" fill="#f08a1c" stroke="{ST}" stroke-width="6"/><circle cx="430" cy="270" r="44" fill="#f08a1c" stroke="{ST}" stroke-width="6"/><path d="M400,240 l-6,-40 l30,24 M450,232 l14,-38 l12,40" fill="#f08a1c" stroke="{ST}" stroke-width="5" stroke-linejoin="round"/><circle cx="418" cy="268" r="6" fill="#111"/><circle cx="446" cy="268" r="6" fill="#111"/><path d="M578,320 q40,-30 30,-70" fill="none" stroke="{ST}" stroke-width="8" stroke-linecap="round"/>'),
        t(510, 450, "สัตว์เลี้ยง", 34, "#fff"),
        g(f'<circle cx="800" cy="250" r="110" fill="#fff" stroke="{ST}" stroke-width="8"/><path d="M800,250 V170 M800,250 L860,280" stroke="#1e1e24" stroke-width="10" stroke-linecap="round"/>'),
        t(800, 440, "24 ชม.+", 72, "#ffd23f")],
    # 8 CTA: ห้องไหนปลอดภัยที่สุด
    8: [g(f'<path d="M160,60 h640 q30,0 30,30 v200 q0,30 -30,30 h-480 l-70,60 v-60 h-90 q-30,0 -30,-30 v-200 q0,-30 30,-30Z" fill="#fff" stroke="{ST}" stroke-width="6"/>'),
        t(480, 150, "ห้องน้ำ? ใต้บันได?", 58, "#111"), t(480, 250, "ห้องเก็บของ?", 58, "#111"),
        t(600, 440, "คอมเมนต์บอกกันหน่อย", 50, "#ffd23f"), t(480, 510, "*สถานการณ์สมมติ", 34, "#fff")],
}
SCENES_NS = {i: len(v) for i, v in SCENES.items()}
VGS = "\n".join(card(f"vg{i}", "".join(v), True) for i, v in SCENES.items())
(V / "items.json").write_text(json.dumps(SCENES_NS), encoding="utf-8")

# ฝุ่นเรืองแสงโปรยลงเต็มจอ (ใช้ id rn* แทนฝนเดิมใน template)
rng = np.random.default_rng(5)
RAIN = [dict(x=int(rng.integers(-20, 1100)), dur=round(float(rng.uniform(3.5, 7.0)), 2), delay=round(float(rng.uniform(0, 4)), 2), r=int(rng.integers(4, 12))) for _ in range(70)]
rain_html = "".join(f'<g id="rn{k}"><circle cx="{r["x"]}" cy="-40" r="{r["r"] * 2.4}" fill="{DUSTC}" opacity=".18"/><circle cx="{r["x"]}" cy="-40" r="{r["r"]}" fill="{DUSTC}" opacity="{.55 + (k % 4) * .1:.2f}"/></g>' for k, r in enumerate(RAIN))
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t_}</div>' for i, t_ in enumerate(TAGS))

DATA = dict(PLUME=PLUME, SC=SC, SCE=SCE, CAM=CAM, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, GDOTS=[], RAIN=RAIN, NITEMS=SCENES_NS)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%DOTS%%": dots_html, "%%GDOTS%%": gdots_html, "%%PINS%%": pins_html,
             "%%RAIN%%": rain_html, "%%VGS%%": VGS, "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "->", SCE[i])
