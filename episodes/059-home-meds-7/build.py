"""สร้าง video/index.html ของตอน 059 (ยา 7 อย่างที่ต้องมีติดบ้าน) ด้วยสไตล์ตอน 028: แผนที่ดาวเทียมมืด + แท็กบน + ซับเหลือง/แดง + ฉากลอย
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

TAGS = ["ยา <r>7 อย่าง</r> · ต้องมีติดบ้าน", "1 · <r>ยาประจำตัว</r>", "2 · <r>พาราเซตามอล</r>", "3 · <r>ผงเกลือแร่</r>", "4 · <r>ยาแก้แพ้</r>",
        "5 · <r>ยาลดกรด</r>", "6 · <r>ฆ่าเชื้อแผล</r>", "7 · <r>ยาทาเชื้อรา</r>", "บ้านคุณ · <r>ขาดตัวไหน?</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)


def cam_xy(lon, lat, k, py=260):
    return [round(540 - mx(lon) * k, 1), round(py + 340 - my(lat) * k, 1), k]


CAM = [cam_xy(100.6, 14.2, 2.4, 620), cam_xy(100.6, 14.2, 2.7), cam_xy(101.0, 14.0, 2.9), cam_xy(100.2, 14.4, 2.8), cam_xy(100.8, 13.6, 3.0),
       cam_xy(100.4, 14.0, 2.8), cam_xy(101.2, 14.2, 3.0), cam_xy(100.6, 13.8, 2.9), cam_xy(100.6, 14.0, 2.4)]

OUTL = json.loads((V / "outlines.json").read_text(encoding="utf-8"))
BLUE = "#4cc3ff"
DUSTC = "#c8ff4a"
dots_html = f'<path id="outTh" class="it" d="{OUTL["Thailand"]}" fill="{BLUE}" fill-opacity=".08" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>'
gdots_html = pins_html = ""
PLUME = []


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


def bottle(x, y, col="#f08a1c", cap="#fff", s=1.0, lab="+"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-70" width="80" height="150" rx="16" fill="{col}" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-30" y="-100" width="60" height="34" rx="6" fill="{cap}" stroke="{ST}" stroke-width="5"/><rect x="-28" y="-30" width="56" height="60" rx="6" fill="#fff"/>'
            f'<path d="M-12,0 H12 M0,-12 V12" stroke="#e0243a" stroke-width="8" stroke-linecap="round"/></g>')


def blister(x, y, s=1.0, col="#e8e8ee"):
    pills = "".join(f'<ellipse cx="{-54 + 54 * (k % 3)}" cy="{-26 + 52 * (k // 3)}" rx="20" ry="14" fill="#fff" stroke="#9aa4b4" stroke-width="4"/>' for k in range(6))
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-60" width="180" height="120" rx="14" fill="{col}" stroke="{ST}" stroke-width="6"/>{pills}</g>'


def drop(x, y, s=1.0, col="#4cc3ff"):
    return f'<path transform="translate({x},{y}) scale({s})" d="M0,-40 Q34,6 0,34 Q-34,6 0,-40Z" fill="{col}" stroke="{ST}" stroke-width="5"/>'


ICON = [
    bottle(0,0,"#f08a1c","#fff",.5),
    blister(0,0,.5),
    '<rect x="-30" y="-36" width="60" height="72" rx="6" fill="#fff" stroke="{ST}" stroke-width="5"/><rect x="-30" y="-36" width="60" height="20" fill="#1f9d55"/>',
    blister(0,0,.5,"#e6d6ff"),
    bottle(0,0,"#f7f0df","#2d6ae0",.5),
    bottle(0,0,"#8a4a1a","#fff",.5),
    '<rect x="-34" y="-14" width="68" height="28" rx="12" fill="#fff" stroke="{ST}" stroke-width="5"/><rect x="-34" y="-14" width="22" height="28" rx="10" fill="#1f9d55" stroke="{ST}" stroke-width="4"/>'
]

SCENES = {
    # 1 ยาประจำตัว สำรอง 7-14 วัน ใส่ถุงกันน้ำ
    1: [g(f'<rect x="90" y="110" width="330" height="290" rx="36" fill="#4cc3ff" fill-opacity=".28" stroke="{ST}" stroke-width="8"/><path d="M130,110 V70 H380 V110" fill="none" stroke="{ST}" stroke-width="8"/>'),
        g(bottle(200, 280, "#f08a1c", "#fff", .95) + bottle(320, 300, "#2d6ae0", "#fff", .8)),
        t(255, 450, "ถุงกันน้ำ + ชื่อยา", 42, "#fff"),
        g(f'<rect x="560" y="90" width="300" height="280" rx="22" fill="#fff" stroke="{ST}" stroke-width="8"/><rect x="560" y="90" width="300" height="70" rx="22" fill="#e0243a" stroke="{ST}" stroke-width="8"/>'),
        t(710, 275, "7-14", 110, "#111"), t(710, 345, "วัน", 52, "#111"), t(710, 450, "สำรองยาประจำตัว", 44, "#ffd23f")],
    # 2 พาราเซตามอล ห้ามเกิน 8 เม็ด + ห้ามแอสไพริน/ไอบูโพรเฟน
    2: [g(blister(150, 170, 1.0)), t(150, 290, "พาราเซตามอล", 38, "#fff"),
        g(f'<circle cx="450" cy="180" r="52" fill="#fff" stroke="{ST}" stroke-width="7"/><text x="450" y="205" text-anchor="middle" font-size="76" font-weight="800" fill="#e0243a">8</text>'),
        t(450, 290, "เม็ด/วัน สูงสุด", 34, "#ffd23f"),
        g(blister(730, 160, .8, "#ffd1d1")), g(xmark(730, 160, 1.5)), t(730, 270, "แอสไพริน", 40, "#e0243a"),
        t(730, 320, "ไอบูโพรเฟน", 40, "#e0243a"),
        t(480, 410, "ไข้สูงช่วงน้ำท่วม อาจเป็นไข้เลือดออก", 40, "#fff"), t(480, 480, "ห้ามกินสองตัวนี้", 46, "#e0243a")],
    # 3 ผงเกลือแร่
    3: [g(f'<rect x="90" y="120" width="190" height="250" rx="10" fill="#fff" stroke="{ST}" stroke-width="7"/><rect x="90" y="120" width="190" height="60" fill="#1f9d55" stroke="{ST}" stroke-width="7"/>'),
        t(185, 160, "ORS", 46, "#fff"), t(185, 300, "ผง", 56, "#111"), t(185, 345, "เกลือแร่", 40, "#111"),
        g('<path d="M320,245 h90" stroke="#ffd23f" stroke-width="10" stroke-linecap="round"/><path d="M394,222 l24,23 l-24,23" fill="none" stroke="#ffd23f" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'),
        g(f'<path d="M470,130 H680 L660,370 Q658,390 638,390 H512 Q492,390 490,370Z" fill="#9fd8ff" fill-opacity=".55" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/><path d="M482,215 H668" stroke="{ST}" stroke-width="5"/>'),
        g(drop(575, 285, 1.3)), g(drop(780, 200, .9)), g(drop(810, 300, .7)),
        t(580, 450, "ละลายน้ำสะอาด จิบบ่อยๆ", 42, "#ffd23f")],
    # 4 ยาแก้แพ้ ลอราทาดีน
    4: [g(blister(210, 180, 1.2, "#e6d6ff")), t(210, 310, "ยาแก้แพ้", 56, "#fff"), t(210, 365, "ลอราทาดีน", 40, "#ffd23f"),
        g(f'<ellipse cx="560" cy="200" rx="38" ry="52" fill="#3a2a1a" stroke="{ST}" stroke-width="6"/><circle cx="560" cy="140" r="24" fill="#3a2a1a" stroke="{ST}" stroke-width="6"/>'
          + "".join(f'<path d="M{560 + s_ * 36},{170 + k * 28} l{s_ * 46},{-14 + k * 14}" stroke="{ST}" stroke-width="6" stroke-linecap="round"/>' for s_ in (-1, 1) for k in range(3))),
        t(560, 330, "แมลงกัด ผื่นคัน", 38, "#fff"),
        g(f'<circle cx="790" cy="190" r="86" fill="#cfe8ff" stroke="{ST}" stroke-width="7"/><path d="M752,170 q0,-14 14,-14 M814,170 q0,-14 -14,-14 M760,220 q30,26 60,0" fill="none" stroke="#1e1e24" stroke-width="7" stroke-linecap="round"/>'),
        t(790, 330, "ง่วงน้อย", 56, "#ffd23f"), t(480, 450, "น้ำมูกไหล จามไม่หยุด ก็ใช้ได้", 38, "#fff")],
    # 5 ยาลดกรด
    5: [g(f'<path d="M250,90 Q250,40 300,50 Q350,60 330,130 Q430,170 400,290 Q370,390 260,380 Q160,370 170,280 Q175,220 235,190 Q250,140 250,90Z" fill="#ff9a8a" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'),
        g(f'<path d="M250,240 l20,-20 l20,20 l20,-20 l20,20" fill="none" stroke="#e0243a" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'),
        t(285, 450, "ท้องอืด จุกแน่น", 44, "#fff"),
        g(bottle(660, 250, "#f7f0df", "#2d6ae0", 1.3)), t(660, 440, "ยาลดกรด", 56, "#ffd23f"), t(660, 495, "เครียด · กินไม่เป็นเวลา", 34, "#fff")],
    # 6 น้ำยาฆ่าเชื้อแผล พลาสเตอร์ ก๊อซ
    6: [g(bottle(150, 230, "#8a4a1a", "#fff", 1.2)), t(150, 410, "น้ำยาฆ่าเชื้อ", 38, "#fff"),
        g(f'<g transform="translate(400,240) rotate(-25)"><rect x="-80" y="-26" width="160" height="52" rx="26" fill="#f3c9a0" stroke="{ST}" stroke-width="6"/><rect x="-26" y="-26" width="52" height="52" fill="#fff" stroke="{ST}" stroke-width="4"/></g>'),
        t(400, 340, "พลาสเตอร์", 38, "#fff"),
        g(f'<ellipse cx="650" cy="240" rx="80" ry="70" fill="#f7f0df" stroke="{ST}" stroke-width="7"/><ellipse cx="650" cy="240" rx="30" ry="26" fill="#2a2d3a" stroke="{ST}" stroke-width="5"/><rect x="650" y="205" width="150" height="70" fill="#f7f0df" stroke="{ST}" stroke-width="6"/>'),
        t(720, 340, "ผ้าก๊อซ", 38, "#fff"),
        g(drop(840, 120, 1.0)), t(480, 460, "ล้างแผลด้วยน้ำสะอาดก่อนเสมอ", 44, "#ffd23f")],
    # 7 ยาทาเชื้อรา น้ำกัดเท้า
    7: [g(f'<path d="M110,330 q40,-18 80,0 t80,0 t80,0 t80,0 V420 H110Z" fill="#4cc3ff" fill-opacity=".6" stroke="{ST}" stroke-width="6"/>'),
        g(f'<path d="M180,100 q-12,120 -10,180 q70,26 130,10 q-6,-30 -34,-44 q-20,-60 -22,-146Z" fill="#f3c9a0" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'),
        t(250, 470, "ลุยน้ำนาน เท้าเปื่อย", 40, "#fff"),
        g(f'<rect x="560" y="190" width="240" height="84" rx="22" fill="#fff" stroke="{ST}" stroke-width="7"/><rect x="560" y="190" width="70" height="84" rx="22" fill="#1f9d55" stroke="{ST}" stroke-width="7"/><path d="M800,214 l70,18 l-70,18Z" fill="#fff" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'),
        t(690, 345, "ยาทาแก้เชื้อรา", 46, "#ffd23f"), t(690, 410, "ล้างให้แห้ง แล้วทา", 38, "#fff")],
    # 8 CTA: กระเป๋าปฐมพยาบาล (สินค้าแอฟฟิลิเอต) ยา 7 อย่างหล่นลงกระเป๋า
    8: [g(f'<path d="M135,240 V200 Q135,160 175,160 H255 Q295,160 295,200 V240" fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round"/><path d="M135,240 V200 Q135,160 175,160 H255 Q295,160 295,200 V240" fill="none" stroke="#3a3f4d" stroke-width="16" stroke-linecap="round"/>'
          f'<rect x="60" y="235" width="310" height="260" rx="40" fill="#e0243a" stroke="{ST}" stroke-width="7"/>'
          f'<path d="M62,300 H368" stroke="#a8182a" stroke-width="7"/><rect x="195" y="292" width="40" height="16" rx="6" fill="#ffd23f" stroke="{ST}" stroke-width="4"/>'
          f'<path d="M215,335 v100 M165,385 h100" stroke="#fff" stroke-width="34" stroke-linecap="butt"/>')]
        + [g(f'<g transform="translate(215,95) scale(1.7)">' + ICON[k] + '</g>') for k in range(7)]
        + [
           g(f'<path d="M520,70 h330 q30,0 30,30 v190 q0,30 -30,30 h-210 l-60,60 v-60 h-60 q-30,0 -30,-30 v-190 q0,-30 30,-30Z" fill="#fff" stroke="{ST}" stroke-width="6"/>'),
           t(685, 175, "บ้านคุณ", 52, "#111"), t(685, 245, "ขาดตัวไหน?", 56, "#e0243a"),
           t(690, 430, "คอมเมนต์บอกกัน", 46, "#ffd23f"), t(690, 490, "ข้อมูลทั่วไป ไม่ใช่คำแนะนำแพทย์", 28, "#fff")],
}
SCENES_NS = {i: len(v) for i, v in SCENES.items()}
VGS = "\n".join(card(f"vg{i}", "".join(v), True) for i, v in SCENES.items())
(V / "items.json").write_text(json.dumps(SCENES_NS), encoding="utf-8")

# ฝุ่นเรืองแสงโปรยลงเต็มจอ (ใช้ id rn* แทนฝนเดิมใน template)
RAIN = []
rain_html = ""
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
