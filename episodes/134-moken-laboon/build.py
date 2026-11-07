"""ตอน 134 นิทานที่ช่วยทั้งหมู่บ้าน (มอแกน ละบูน สึนามิ 2547) — แนวเรื่องเล่า จิบิหัวโต + แผนที่ดาวเทียมจริง
  python build.py   (ต้องมี video/timing_gm.json + video/audio_gm/NN_t.wav จาก make_voice_el.py และ video/maps.json จาก fetch_maps.py)
  -> video/index.html + video/cues.json (เวลาเหตุการณ์ให้ make_sfx.py ใช้ตรงกัน)"""
import json, re, shutil, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
from chars134 import elder, woman, kid, woman20, man20, host

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
MAPS = json.loads((V / "maps.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
N = len(LINES)
SR = 16000
INK = "#3a2a22"
assert N == len(CAPS)


def envelope(wav):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.abs(np.frombuffer(raw, dtype="<f4"))
    win = int(SR * 0.03)
    return np.convolve(x, np.ones(win) / win, mode="same")


# ---------- ซับ (แบ่งตามสัดส่วนตัวอักษร + ดูดเข้าช่วงเงียบ) + ปากมาสคอต (เฉพาะบรรทัด 8-9) ----------
SYNC, LIP = [], []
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
    if i >= 7:
        ref = env.max() * 0.55
        for k in range(int(t0 * 20), int(t1 * 20) + 1):
            LIP.append([round(off + k / 20, 2), round(float(min(1.0, env[min(len(env) - 1, int(k / 20 * SR))] / ref)), 2)])
        LIP.append([round(off + t1 + 0.05, 2), 0])

SC = [0.0] + [round(LINES[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
ck = lambda i, k: SYNC[i][min(k, len(SYNC[i]) - 1)][0]

# เวลาเหตุการณ์ (ใช้ทั้งภาพและเสียง)
EV = dict(
    run0=0.0, run1=4.2, turn=4.4, hookShock=ck(1, 0),
    map0=SC[2], cut=round(ck(2, 2) - 0.1, 2), recede=round(ck(2, 3) - 0.25, 2),
    fish=round(ck(2, 3) + 1.6, 2), boats=round(ck(3, 0), 2), tourists=round(ck(3, 2) - 0.6, 2), photo=round(ck(3, 3), 2),
    elderIn=SC[4], shock=ck(4, 1), point=ck(4, 2), run=ck(4, 3),
    waveScene=SC[5], wave0=round(LINES[5]["start"] + 0.05, 2), waveDur=2.6, dead=ck(5, 4), survive=ck(5, 2),
    legend=SC[6], laboon=ck(6, 1), eats=ck(6, 2), recedeL=ck(6, 4), runL=ck(6, 6),
    lesson=SC[7], c1=ck(7, 2), c2=ck(7, 4), c3=ck(7, 5), cta=SC[8],
)
EV["waveHit"] = round(EV["wave0"] + 0.9, 2)


# ---------- ชิ้นส่วนฉาก ----------
def tx(x, y, s, size, col="#fff", w=800, anchor="middle", sw=None, extra=""):
    sw = size // 7 if sw is None else sw
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{sw}" paint-order="stroke" {extra}>{s}</text>'


def rect(x, y, w, h, fill, r=0, sw=5, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'


def emoji(x, y, e, size=120, rot=0, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" transform="rotate({rot} {x} {y})" {extra}>{e}</text>'


def grad(gid, stops, vertical=True):
    xy = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<defs><linearGradient id="{gid}" {xy}>' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient></defs>'


def house(x, y, w=260, h=150, stilt=110, gid=""):
    """บ้านไม้ใต้ถุนสูงหลังคามุงจาก (x,y = มุมซ้ายของพื้นบ้าน)"""
    poles = "".join(rect(x + px, y, 14, stilt, "#6b4a2e", 3, 3) for px in (10, w // 3, 2 * w // 3, w - 24))
    slats = "".join(f'<path d="M{x + k},{y - h + 6} V{y - 4}" stroke="#a8844c" stroke-width="3"/>' for k in range(18, w, 22))
    roof = (f'<path d="M{x - 34},{y - h + 4} L{x + w // 2},{y - h - 96} L{x + w + 34},{y - h + 4}Z" fill="#9b7a44" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{x - 30 + k},{y - h + 2} l-6,16" stroke="#7a5a2e" stroke-width="4"/>' for k in range(0, w + 60, 18)))
    return (f'<g {gid}>{poles}{rect(x - 20, y - 8, w + 40, 16, "#8a6a3a", 4, 4)}{rect(x, y - h, w, h, "#d2ae72", 6, 5)}{slats}'
            f'{rect(x + w // 2 - 28, y - h + 40, 56, h - 46, "#5a3a24", 6, 4)}{rect(x + 18, y - h + 30, 44, 40, "#3a2a22", 4, 3)}{roof}</g>')


def boat(x, y, s=1.0, rot=0, gid=""):
    """เรือก่าบาง (เรือไม้ชาวเล) หลังคาใบเตย"""
    return (f'<g {gid} transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M-90,-38 Q-60,-122 0,-124 Q60,-122 90,-38Z" fill="#d8b878" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-60,-40 Q-40,-100 0,-102 M60,-40 Q40,-100 0,-102" stroke="#b8945a" stroke-width="4" fill="none"/>'
            f'<path d="M-180,-22 Q-206,-74 -182,-86 Q-156,-46 -120,-40 H120 Q156,-46 182,-86 Q206,-74 180,-22 Q0,42 -180,-22Z" fill="#8a5a32" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-160,-24 Q0,20 160,-24" stroke="#6b4426" stroke-width="5" fill="none"/></g>')


def tree(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-10,0 Q-4,-90 6,-150 L18,-150 Q10,-90 14,0Z" fill="#7a5232" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="-40" cy="-160" r="56" fill="#3f8a3a" stroke="{INK}" stroke-width="4"/><circle cx="40" cy="-170" r="60" fill="#4f9e44" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="0" cy="-220" r="58" fill="#5aae4c" stroke="{INK}" stroke-width="4"/></g>')


def rocks(spots):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .55:.0f}" fill="{c}" stroke="{INK}" stroke-width="4"/>' for x, y, r, c in spots)


def wavy(y, x0=0, x1=1080, amp=10, step=60, col="#ffffff", sw=5, op=.7):
    d = f"M{x0},{y}" + "".join(f" q{step // 2},{-amp} {step},0" for _ in range((x1 - x0) // step + 1))
    return f'<path d="{d}" stroke="{col}" stroke-width="{sw}" fill="none" opacity="{op}" stroke-linecap="round"/>'


def foam_crest(y, x0=-40, x1=1120, step=54, h=34):
    """แนวคลื่นสีขาวที่ขอบฟ้า (ใช้ในฮุค) ฐานอยู่ที่ y"""
    pts = "".join(f" Q{x + step // 4},{y - h} {x + step // 2},{y - h * .6:.0f} Q{x + 3 * step // 4},{y - h * 1.2:.0f} {x + step},{y - h * .4:.0f}" for x in range(x0, x1, step))
    return (f'<path d="M{x0},{y + 60} L{x0},{y - h * .4:.0f}{pts} L{x1 + step},{y + 60}Z" fill="#164a6a" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x0},{y - h * .4:.0f}{pts}" stroke="#f4fbff" stroke-width="16" fill="none" stroke-linecap="round"/>')


SKY_DAY = [(0, "#8fcbea"), (1, "#f6e2b8")]


# ---------- ฉาก A: ฮุค หาดแห้ง ทะเลถอยไกล คลื่นขาวที่ขอบฟ้า ชาวบ้านวิ่งขึ้นเนิน ----------
def hill_y(x):  # แนวเนิน (คอร์ด) ใช้วางเท้าตัวละคร
    return 1560 - (x - 480) * 1.6


def sceneA():
    fish = "".join(emoji(x, y, "🐟", 64, r, f'class="fishA"') for x, y, r in [(180, 1010, -20), (420, 1090, 30), (560, 960, -40), (250, 1180, 15), (640, 1160, -10)])
    return (grad("gA", SKY_DAY) + '<rect width="1080" height="700" fill="url(#gA)"/>'
            + '<circle cx="230" cy="330" r="72" fill="#fff3c4" stroke="#3a2a22" stroke-width="5"/>'
            + '<path d="M40,690 Q120,610 210,690Z M820,690 Q880,630 960,690Z" fill="#6f8fa0" stroke="#3a2a22" stroke-width="4"/>'
            + grad("sandA", [(0, "#7d6e52"), (0.35, "#a8946a"), (1, "#d6c194")]) + '<rect y="700" width="1080" height="1220" fill="url(#sandA)"/>'
            + '<g id="crestA">' + foam_crest(700) + '</g>'
            + "".join(f'<path d="M{x},{y} q120,-14 240,0" stroke="#e8dcc0" stroke-width="5" fill="none" opacity=".5"/>' for x, y in [(60, 820), (420, 860), (120, 940), (380, 1030), (40, 1110)])
            + '<ellipse cx="330" cy="1060" rx="120" ry="26" fill="#8fc6d6" opacity=".55"/><ellipse cx="120" cy="880" rx="80" ry="18" fill="#8fc6d6" opacity=".55"/>'
            + rocks([(90, 980, 34, "#6b5a48"), (520, 880, 28, "#c46a6a"), (470, 1040, 40, "#6b5a48"), (700, 940, 26, "#d98a7a")])
            + boat(330, 950, 0.85, -14) + boat(640, 810, 0.5, 9) + fish
            + house(40, 1260, 220, 130, 120) + house(250, 1330, 200, 120, 110)
            + '<path d="M480,1560 Q700,1180 1080,600 V1920 H480Z" fill="#5a9a4a" stroke="#3a2a22" stroke-width="6"/>'
            + '<path d="M560,1480 Q760,1150 1080,700" stroke="#c8b07a" stroke-width="18" fill="none" stroke-linecap="round" stroke-dasharray="2 26" opacity=".8"/>'
            + tree(1000, 760, .8) + tree(900, 1000, .7) + tree(1020, 1240, .9)
            + f'<g id="who-eA">{elder("eA", 570, hill_y(570), 0.5)}</g><g id="who-wA">{woman("wA", 630, hill_y(630), 0.5)}</g><g id="who-kA">{kid("kA", 690, hill_y(690), 0.42)}</g>')


# ---------- ฉาก C: หมู่บ้านริมหาดระดับสายตา ทะเลถอย ----------
def sceneC():
    fish = "".join(emoji(x, y, "🐟", 70, r) for x, y, r in [(200, 1040, -20), (460, 1100, 25), (640, 990, -35), (860, 1080, 10), (330, 960, 40), (760, 1130, -10)])
    sea = (grad("seaC", [(0, "#2a7aa8"), (1, "#5fb8d2")]) + '<rect y="610" width="1080" height="560" fill="url(#seaC)"/>'
           + "".join(wavy(y, amp=8, step=70, op=.55) for y in (680, 760, 860, 980, 1100)))
    return (grad("gC", SKY_DAY) + '<rect width="1080" height="620" fill="url(#gC)"/>'
            + '<circle cx="840" cy="300" r="66" fill="#fff3c4" stroke="#3a2a22" stroke-width="5"/>'
            + '<path d="M-20,620 Q90,520 200,620Z M330,620 Q400,560 470,620Z" fill="#6f8fa0" stroke="#3a2a22" stroke-width="4"/>'
            + grad("wetC", [(0, "#6e604a"), (1, "#a8946a")]) + '<rect y="610" width="1080" height="560" fill="url(#wetC)"/>'
            + rocks([(140, 760, 30, "#6b5a48"), (380, 820, 44, "#c46a6a"), (700, 760, 34, "#6b5a48"), (920, 880, 40, "#d98a7a"), (560, 940, 30, "#6b5a48")])
            + f'<g id="fishC" opacity="0">{fish}</g>'
            + f'<g id="seaC">{sea}</g>'
            + '<path d="M620,1170 Q820,700 1100,470 V1170Z" fill="#5a9a4a" stroke="#3a2a22" stroke-width="6"/>' + tree(980, 700, .75) + tree(860, 900, .7)
            + '<g id="boatC1">' + boat(620, 960, 0.8, 0) + '</g><g id="boatC2">' + boat(200, 830, 0.55, 0) + '</g>'
            + grad("sandC", [(0, "#e2cc98"), (1, "#f1e2b8")]) + '<rect y="1160" width="1080" height="760" fill="url(#sandC)" stroke="#3a2a22" stroke-width="5"/>'
            + house(-60, 1290, 250, 150, 130) + house(860, 1260, 240, 140, 120)
            + f'<g id="who-u1" opacity="0">{man20("u1", 1300, 1330, 0.5, True, hood=("#ff7a59", "#d95a3a"))}</g>'
            + f'<g id="who-u2" opacity="0">{woman20("u2", 1300, 1310, 0.48, True)}</g>'
            + f'<g id="who-eC" opacity="0">{elder("eC", -300, 1440, 0.95)}</g>'
            + f'<g id="who-wC">{woman("wC", -300, 1420, 0.7)}</g><g id="who-kC">{kid("kC", -300, 1430, 0.56)}</g>')


# ---------- ฉาก E: มองจากบนเนิน คลื่นซัดหมู่บ้าน ----------
def sceneE():
    houses = "".join(f'<g id="hE{k}">{house(x, 880, 150, 90, 60)}</g>' for k, x in enumerate([60, 300, 540, 780]))
    wave = (f'<g id="waveE"><path d="M-1500,1010 L-1500,520 Q-1000,420 -560,430 Q-240,310 -50,410 Q40,470 10,560 Q-60,500 -130,520 Q-200,570 -120,640 L80,1010Z" fill="#1f4f6a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-1500,520 Q-1000,420 -560,430 Q-240,310 -50,410 Q40,470 10,560" stroke="#f4fbff" stroke-width="26" fill="none" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f4fbff" stroke="{INK}" stroke-width="3"/>' for x, y, r in [(-30, 380, 18), (20, 420, 12), (-90, 350, 14), (40, 500, 10), (-160, 330, 10)])
            + "".join(f'<path d="M{x},{y} q60,-20 120,0" stroke="#9fd0e6" stroke-width="7" fill="none"/>' for x, y in [(-1300, 620), (-1000, 700), (-700, 560), (-900, 820), (-500, 760), (-400, 600)]) + '</g>')
    return (grad("gE", [(0, "#6d8597"), (1, "#c8d2d4")]) + '<rect width="1080" height="400" fill="url(#gE)"/>'
            + '<rect y="390" width="1080" height="420" fill="#2f6f8f"/>' + wavy(470, amp=6, step=80, op=.4) + wavy(560, amp=6, step=80, op=.4)
            + '<rect y="790" width="1080" height="330" fill="#d6c194" stroke="#3a2a22" stroke-width="4"/>' + houses
            + boat(860, 820, .4, -8)
            + '<g id="floodE" opacity="0"><rect y="700" width="1080" height="400" fill="#4e6b6a"/>' + wavy(760, amp=10, step=90, col="#9fb8b0", op=.8) + wavy(860, amp=10, step=90, col="#9fb8b0", op=.8) + wavy(960, amp=10, step=90, col="#9fb8b0", op=.8) + '</g>'
            + '<g id="debrisE" opacity="0">' + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="12" rx="4" fill="#8a6a3a" stroke="{INK}" stroke-width="3" transform="rotate({r} {x} {y})"/>' for x, y, w, r in [(120, 830, 90, 12), (380, 860, 70, -18), (620, 820, 110, 8), (860, 870, 60, -6)]) + '</g>'
            + wave
            + '<path d="M-20,1060 Q300,980 600,1020 Q900,1060 1100,990 V1920 H-20Z" fill="#5a9a4a" stroke="#3a2a22" stroke-width="6"/>'
            + tree(70, 1110, .8) + tree(1010, 1060, .85)
            + f'<g id="who-eE">{elder("eE", 250, 1440, 0.85)}</g><g id="who-wE">{woman("wE", 580, 1430, 0.82)}</g><g id="who-kE">{kid("kE", 840, 1440, 0.66)}</g>')


# ---------- ฉาก F: ตำนานละบูน (ภาพเล่านิทานบนกระดาษเก่า) ----------
def sceneF():
    mon = ('<g id="laboon" transform="translate(520,1110) scale(.85)"><g id="laboonIn">'
           '<path d="M0,0 L0,-260 Q20,-470 230,-540 Q420,-590 520,-470 Q560,-410 500,-360 Q450,-420 380,-400 Q300,-380 300,-300 Q300,-220 380,-200 L470,0Z" fill="#23456b" stroke="#1a1410" stroke-width="8" stroke-linejoin="round"/>'
           '<path d="M30,-300 Q60,-480 230,-530 Q400,-570 500,-470" stroke="#f4ead2" stroke-width="22" fill="none" stroke-linecap="round"/>'
           '<path d="M318,-292 l14,30 l14,-28 l14,30 l14,-28 l14,30 l14,-28 l14,26" stroke="#1a1410" stroke-width="4" fill="#f4ead2" stroke-linejoin="round"/>'
           '<g id="laboonEyes"><ellipse cx="170" cy="-400" rx="34" ry="28" fill="#f4ead2" stroke="#1a1410" stroke-width="5"/><ellipse cx="270" cy="-430" rx="34" ry="28" fill="#f4ead2" stroke="#1a1410" stroke-width="5"/>'
           '<circle cx="182" cy="-396" r="13" fill="#1a1410"/><circle cx="282" cy="-426" r="13" fill="#1a1410"/></g>'
           '<path d="M130,-448 L206,-424 M236,-470 L306,-462" stroke="#1a1410" stroke-width="9" stroke-linecap="round"/>'
           + "".join(f'<path d="M{x},{y} q40,-18 80,0" stroke="#7fa6c4" stroke-width="7" fill="none"/>' for x, y in [(40, -150), (120, -90), (60, -40), (200, -200), (260, -120)]) + '</g></g>')
    panel_sea = ('<defs><clipPath id="panelClip"><rect x="98" y="438" width="884" height="684"/></clipPath></defs><g clip-path="url(#panelClip)"><rect x="110" y="860" width="860" height="262" fill="#d8c08a"/><g id="legSea"><rect x="110" y="860" width="860" height="260" fill="#7fa6c4"/>' + wavy(900, 110, 960, 7, 60, "#23456b", 5, .8) + wavy(980, 110, 960, 7, 60, "#23456b", 5, .8) + '</g></g>')
    village = (house(150, 950, 120, 70, 50) + house(300, 970, 100, 60, 46)
               + '<path d="M110,980 Q200,800 330,760 Q420,740 470,860 L470,1120 H110Z" fill="#8aa86a" stroke="#1a1410" stroke-width="5" opacity="0"/>')
    return ('<defs><radialGradient id="parch" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#f1e3bd"/><stop offset=".75" stop-color="#e2cc98"/><stop offset="1" stop-color="#b8945a"/></radialGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#parch)"/>'
            '<rect x="80" y="420" width="920" height="720" rx="18" fill="#efe1bb" stroke="#5a3a24" stroke-width="8"/>'
            '<rect x="98" y="438" width="884" height="684" rx="10" fill="none" stroke="#5a3a24" stroke-width="3"/>'
            '<path d="M110,860 H970" stroke="#5a3a24" stroke-width="4"/>'
            + panel_sea + village + boat(330, 900, .45, 0) + mon
            + '<g id="stampF" transform="translate(220,500) rotate(-9)"><rect x="-120" y="-50" width="240" height="96" rx="14" fill="none" stroke="#c0282d" stroke-width="9"/>'
            + tx(0, 30, "ตำนาน", 66, "#c0282d", 800, "middle", 0) + '</g>'
            + f'<g id="titleF" opacity="0">{tx(540, 1320, "ละบูน", 150, "#23456b", 800, "middle", 0)}</g>'
            + f'<g id="subF" opacity="0">{tx(540, 1420, "= คลื่นกินคน", 66, "#c0282d", 800, "middle", 0)}</g>')


# ---------- ฉาก G: บทเรียน ป้ายเส้นทางหนีภัย + มาสคอต ----------
def sceneG():
    sign = ('<g id="signG" transform="translate(640,430)"><rect x="0" y="0" width="380" height="440" rx="26" fill="#1f5fbf" stroke="#3a2a22" stroke-width="8"/>'
            '<rect x="22" y="22" width="336" height="300" rx="16" fill="#fff"/>'
            '<path d="M44,280 Q90,150 190,140 Q260,136 270,200 Q230,170 200,200 Q180,240 230,270 L240,300 H44Z" fill="#1f5fbf"/>'
            '<g transform="translate(280,120)"><circle cx="0" cy="-60" r="20" fill="#1f5fbf"/><path d="M-6,-36 L-20,30 M-14,-10 L24,-26 M-14,-10 L-44,10 M-20,30 L10,70 M-20,30 L-50,60" stroke="#1f5fbf" stroke-width="16" stroke-linecap="round"/></g>'
            '<path d="M300,250 L340,190 L360,250Z" fill="#1f5fbf"/>'
            + tx(190, 380, "เส้นทางหนีคลื่นยักษ์", 40, "#fff", 800, "middle", 0) + '<rect x="176" y="440" width="28" height="760" fill="#8a8a8a" stroke="#3a2a22" stroke-width="5"/></g>')
    return (grad("gG", [(0, "#8fd0f2"), (1, "#e6f6ff")]) + '<rect width="1080" height="1920" fill="url(#gG)"/>'
            + '<path d="M-20,1300 Q300,900 700,1000 Q900,1050 1100,900 V1920 H-20Z" fill="#6fb05a" stroke="#3a2a22" stroke-width="6"/>'
            + '<path d="M-20,1500 Q400,1380 1100,1460 V1920 H-20Z" fill="#e8d3a0" stroke="#3a2a22" stroke-width="5"/>'
            + sign + f'<g id="who-hG">{host("hG", 540, 1450, 0.66)}</g>')


# ---------- ฉาก H: CTA ชายหาดสดใส ----------
def sceneH():
    return (grad("gH", [(0, "#7cc8f2"), (1, "#dff4ff")]) + '<rect width="1080" height="760" fill="url(#gH)"/>'
            + '<circle cx="880" cy="330" r="80" fill="#fff3a8" stroke="#3a2a22" stroke-width="5"/>'
            + grad("seaH", [(0, "#2a8ac0"), (1, "#68cde0")]) + '<rect y="740" width="1080" height="380" fill="url(#seaH)"/>' + wavy(820, amp=8, step=70) + wavy(940, amp=8, step=70)
            + '<rect y="1100" width="1080" height="820" fill="#f1e2b8" stroke="#3a2a22" stroke-width="5"/>'
            + '<path d="M170,1150 L176,1400" stroke="#6b4a2e" stroke-width="12"/><path d="M20,1170 Q170,1010 330,1170Z" fill="#e0243a" stroke="#3a2a22" stroke-width="6"/>'
            + f'<g id="who-wH">{woman("wH", 190, 1440, 0.62)}</g><g id="who-kH">{kid("kH", 360, 1450, 0.5)}</g>'
            + f'<g id="who-hH">{host("hH", 720, 1450, 0.78)}</g>')


SCENES = [("sA", sceneA), ("sC", sceneC), ("sE", sceneE), ("sF", sceneF), ("sG", sceneG), ("sH", sceneH)]
STAGE = ('<svg id="stage" viewBox="0 0 1080 1920" width="1080" height="1920">'
         + "".join(f'<g id="{sid}" opacity="{1 if sid == "sA" else 0}"><g id="cam-{sid}">{f()}</g></g>' for sid, f in SCENES) + '</svg>')

TAGS = ["นิทานเรื่องเดียว <r>ช่วยทั้งหมู่บ้าน</r>", "นิทานเรื่องเดียว <r>ช่วยทั้งหมู่บ้าน</r>", "26 ธ.ค. 2547 · <r>เกาะสุรินทร์</r>",
        "ทะเล<r>หายไป</r>ต่อหน้า", "ผู้นำหมู่บ้าน · <r>รู้ทันที</r>", "คลื่น<r>มาจริง</r>", "<r>ตำนาน</r> · ละบูน", "จำไว้ <r>3 ข้อ</r>", "<r>ส่งต่อ</r> ให้คนที่จะไปทะเล"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(TAGS))

CH = {  # บรรทัด: [(ข้อความ, ท่อนซับที่ปรากฏ, สไตล์, หน่วงวินาที)]
    3: [("🚤 เรือเกยทราย", 0, "", 0), ("🐟 ปลาดิ้นเต็มหาด", 0, "", 0.6), ("📍 หลายหาดในอันดามัน", 1, "", 0)],
    4: [("⚠️ ไม่ใช่น้ำลงธรรมดา", 1, "red", 0.2), ("⛰️ ขึ้นเนินหลังหมู่บ้าน", 3, "", 0)],
    5: [("🏠 บ้านริมทะเลพังเกือบหมด", 1, "", 0), ("✅ คนบนเนินแทบทุกคนรอด", 2, "", 0), ("ทั่วไทยเสียชีวิต กว่า 5,000 คน", 4, "red big", 0)],
    6: [("🌊 ทะเลถอย", 4, "", 0), ("⛰️ หนีขึ้นที่สูง", 6, "red", 0)],
    8: [("📤 ส่งให้คนที่จะไปทะเล", 0, "", 0), ("💬 นิทานปู่ย่าบ้านคุณ?", 2, "red", 0)],
}
chips, chip_data = [], []
for i, lst in CH.items():
    inner = ""
    for j, (t, k, cls, d) in enumerate(lst):
        inner += f'<div class="chip {cls}" id="c{i}_{j}" style="opacity:0">{t}</div>'
        chip_data.append(dict(i=i, j=j, k=k, d=d))
    chips.append(f'<div class="cg" id="cg{i}">{inner}</div>')

CARDS = [("1", "แผ่นดินไหวแรง<br>หรือ<b>ทะเลถอยผิดปกติ</b>"), ("2", "<b>ไม่รอไซเรน</b><br>ไม่ลงไปดู"), ("3", "<b>ขึ้นที่สูง</b> หรือ<br>ออกห่างฝั่งทันที")]
cards_html = "".join(f'<div class="card" id="cd{k}"><span>{n}</span><div>{t}</div></div>' for k, (n, t) in enumerate(CARDS))

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, LIP=LIP, CHIPS=chip_data, EV=EV, MAPS=MAPS,
            SURIN=dict(lon=97.872, lat=9.405), HILL=[480, 1560, 1.6])
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%STAGE%%": STAGE, "%%TAGS%%": tags_html, "%%CHIPS%%": "".join(chips), "%%CARDS%%": cards_html,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
CHIPT = sorted(round(ck(c["i"], c["k"]) + c["d"], 2) for c in chip_data)
(V / "cues.json").write_text(json.dumps(dict(EV=EV, SYNC=SYNC, SC=SC, TOTAL=TOTAL, CHIPT=CHIPT), ensure_ascii=False, indent=1), encoding="utf-8")
shutil.copy(HERE / "motion134.js", V / "motion134.js")
shutil.copy(HERE.parent / "132-month-end-money-gone" / "video" / "hyperframes.json", V / "hyperframes.json")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
print(json.dumps(EV, ensure_ascii=False))
