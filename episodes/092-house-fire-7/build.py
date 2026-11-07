"""สร้าง video/index.html ของตอน 092 (ไฟไหม้บ้าน ของ 7 อย่าง) ด้วยสไตล์ตอน 028: แผนที่ดาวเทียมมืด + แท็กบน + ซับเหลือง/แดง + ฉากลอย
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

TAGS = ["ไฟไหม้ · <r>ของ 7 อย่าง</r>", "1 · <r>เครื่องตรวจจับควัน</r>", "2 · <r>ถังดับเพลิง</r>", "3 · <r>ผ้าห่มกันไฟ</r>", "4 · <r>ไฟฉาย</r>",
        "5 · <r>ผ้าชุบน้ำ</r>", "6 · <r>กุญแจที่เดิม</r>", "7 · <r>ปลั๊กพ่วง</r>", "ตอนหนี · <r>ทำ 3 ขั้น</r>"]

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
pins_html = ""
CITIES = [(100.5, 13.75, 30), (98.99, 18.79, 16), (102.84, 16.44, 14), (100.47, 7.0, 13), (98.39, 7.88, 12), (102.1, 14.97, 12), (100.88, 12.93, 12),
          (104.86, 15.24, 11), (100.0, 16.8, 10), (99.9, 12.57, 9), (101.2, 6.55, 9), (104.9, 11.56, 14), (106.7, 10.8, 18), (101.7, 3.14, 16),
          (96.2, 16.8, 16), (102.6, 17.97, 11), (105.8, 21.0, 16), (103.8, 1.35, 12), (99.0, 8.5, 9), (101.0, 15.7, 9)]
gdots_html = ('<defs><radialGradient id="cg"><stop offset="0" stop-color="#fff3b0" stop-opacity="1"/><stop offset=".35" stop-color="#ffb84a" stop-opacity=".7"/><stop offset="1" stop-color="#ff8a1c" stop-opacity="0"/></radialGradient></defs><g id="cities">'
              + "".join(f'<circle cx="{mx(a)}" cy="{my(b_)}" r="{r}" fill="url(#cg)"/>' for a, b_, r in CITIES) + '</g>')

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


def flashlight(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M100,-44 L330,-150 L330,150 L100,44Z" fill="#fff6a8" fill-opacity=".35"/>'
            f'<rect x="-90" y="-22" width="140" height="44" rx="10" fill="#2a2d3a" stroke="{ST}" stroke-width="6"/><path d="M50,-22 L100,-44 V44 L50,22Z" fill="#ffd23f" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-40" y="-30" width="30" height="12" rx="4" fill="#e0243a" stroke="{ST}" stroke-width="3"/></g>')


def battery(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-22" y="-52" width="44" height="106" rx="9" fill="#f08a1c" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-10" y="-66" width="20" height="14" rx="4" fill="#fff" stroke="{ST}" stroke-width="4"/><path d="M-8,-10 H8 M0,-18 V-2" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>')


def candle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-26" y="-20" width="52" height="110" rx="6" fill="#f7f0df" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M0,-34 Q-22,-60 0,-92 Q22,-60 0,-34Z" fill="#ffb02e" stroke="{ST}" stroke-width="5"/></g>')


def powerbank(x, y, s=1.0):
    bars = "".join(f'<rect x="{-30 + k * 18}" y="-6" width="12" height="44" rx="3" fill="#1f9d55"/>' for k in range(4))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-56" y="-100" width="112" height="200" rx="20" fill="#2d6ae0" stroke="{ST}" stroke-width="7"/>'
            f'<rect x="-40" y="-82" width="80" height="62" rx="8" fill="#0d1a3a"/><text x="0" y="-36" text-anchor="middle" font-size="42" font-weight="800" fill="#4cff9a">100%</text>{bars}'
            f'<rect x="-14" y="62" width="28" height="12" rx="4" fill="#cfd5df"/></g>')


def wifi_off(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,-10 Q0,-60 60,-10 M-38,16 Q0,-14 38,16 M-16,42 Q0,28 16,42" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="0" cy="60" r="8" fill="#fff"/><path d="M-70,-50 L70,70" stroke="#e0243a" stroke-width="14" stroke-linecap="round"/></g>')


def wbottle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-34" y="-60" width="68" height="140" rx="20" fill="#9fd8ff" fill-opacity=".7" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-18" y="-86" width="36" height="28" rx="6" fill="#2d6ae0" stroke="{ST}" stroke-width="5"/><path d="M-34,0 H34" stroke="{ST}" stroke-width="4"/></g>')


def can(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-46" y="-50" width="92" height="110" rx="10" fill="#cfd5df" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-46" y="-24" width="92" height="52" fill="#e0243a" stroke="{ST}" stroke-width="4"/><path d="M-20,2 q20,-18 40,0 q-20,18 -40,0Z" fill="#fff"/></g>')


def bread(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70,30 Q-84,-30 -40,-44 Q0,-60 40,-44 Q84,-30 70,30Z" fill="#e0a45a" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-70" y="22" width="140" height="34" rx="8" fill="#c9843a" stroke="{ST}" stroke-width="6"/><path d="M-30,-22 l16,24 M2,-26 l16,24 M32,-20 l14,20" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>')


def cereal(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-50" y="-80" width="100" height="150" rx="8" fill="#ffd23f" stroke="{ST}" stroke-width="6"/>'
            f'<circle cx="0" cy="-10" r="30" fill="#fff" stroke="{ST}" stroke-width="4"/><circle cx="0" cy="-10" r="12" fill="#f08a1c"/></g>')


def idcard(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-70" y="-44" width="140" height="88" rx="10" fill="#fff" stroke="{ST}" stroke-width="5"/><circle cx="-34" cy="-6" r="16" fill="#9aa4b4"/>'
            f'<path d="M-12,-14 H52 M-12,4 H40 M-12,20 H52" stroke="#9aa4b4" stroke-width="6" stroke-linecap="round"/></g>')


def cash(x, y, s=1.0):
    return "".join(f'<g transform="translate({x + k * 14},{y - k * 16}) scale({s})"><rect x="-70" y="-34" width="140" height="68" rx="8" fill="#5bbf6a" stroke="{ST}" stroke-width="5"/>'
                   f'<circle cx="0" cy="0" r="22" fill="#2f8a43"/><text x="0" y="12" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">฿</text></g>' for k in range(3))


def boot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-110 H26 V20 Q96,30 108,76 V108 H-40Z" fill="#1f9d55" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="-40" y="82" width="148" height="26" fill="#14683a" stroke="{ST}" stroke-width="5"/></g>')


def glove(x, y, s=1.0):
    fingers = "".join(f'<rect x="{-52 + k * 26}" y="{-96 + abs(k - 1.5) * 12}" width="22" height="{70 - abs(k - 1.5) * 12}" rx="11" fill="#ffd23f" stroke="{ST}" stroke-width="5"/>' for k in range(4))
    return (f'<g transform="translate({x},{y}) scale({s})">{fingers}<rect x="-58" y="-36" width="114" height="92" rx="22" fill="#ffd23f" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-48" y="52" width="94" height="30" rx="8" fill="#f08a1c" stroke="{ST}" stroke-width="5"/></g>')


def breaker(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-70" y="-100" width="140" height="200" rx="12" fill="#cfd5df" stroke="{ST}" stroke-width="7"/>'
            f'<rect x="-22" y="-62" width="44" height="124" rx="10" fill="#2a2d3a" stroke="{ST}" stroke-width="5"/><rect x="-18" y="14" width="36" height="44" rx="8" fill="#e0243a"/>'
            f'<text x="0" y="88" text-anchor="middle" font-size="30" font-weight="800" fill="#e0243a">OFF</text></g>')


def kit(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-60 V-84 Q-40,-100 -24,-100 H24 Q40,-100 40,-84 V-60" fill="none" stroke="{ST}" stroke-width="12" stroke-linecap="round"/>'
            f'<rect x="-100" y="-62" width="200" height="140" rx="22" fill="#e0243a" stroke="{ST}" stroke-width="7"/><path d="M0,-30 v76 M-38,8 h76" stroke="#fff" stroke-width="22"/></g>')


def stack(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-30" width="120" height="66" rx="10" fill="#fff" stroke="{ST}" stroke-width="5"/>'
            f'<path d="M-30,-6 H30 M-30,14 H14" stroke="#9aa4b4" stroke-width="7" stroke-linecap="round"/></g>')


def rice_bucket(x, y, s=1.0):
    grains = "".join(f'<ellipse cx="{-50 + (k % 6) * 20}" cy="{-62 + (k // 6) * 9}" rx="7" ry="4" fill="#fff" stroke="#d8d0bc" stroke-width="1.5"/>' for k in range(12))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,-60 L-66,100 Q-64,112 -52,112 H52 Q64,112 66,100 L80,-60Z" fill="#9fd8ff" fill-opacity=".55" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-74,-20 L-66,100 Q-64,108 -52,108 H52 Q64,108 66,100 L74,-20Z" fill="#f7f0df"/>{grains.replace("-62", "-6").replace("-53", "3")}'
            f'<rect x="-92" y="-88" width="184" height="34" rx="10" fill="#2d6ae0" stroke="{ST}" stroke-width="7"/><text x="0" y="62" text-anchor="middle" font-size="40" font-weight="800" fill="#8a5a2e">ข้าว</text></g>')


def bug(x, y, s=1.0):
    legs = "".join(f'<path d="M{-10 + k * 10},0 l{-8 + k * 8},{18}" stroke="#5a3a1e" stroke-width="4" stroke-linecap="round"/>' for k in range(3))
    return f'<g transform="translate({x},{y}) scale({s})">{legs}<ellipse cx="0" cy="0" rx="26" ry="14" fill="#8a5a2e" stroke="{ST}" stroke-width="3"/><circle cx="26" cy="-2" r="8" fill="#5a3a1e"/></g>'


def bulged(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46,-50 Q-70,5 -46,60 H46 Q70,5 46,-50Z" fill="#b9bfc9" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M-46,-50 Q0,-80 46,-50 M-46,60 Q0,88 46,60" fill="none" stroke="{ST}" stroke-width="6"/><circle cx="20" cy="20" r="10" fill="#b5651d" fill-opacity=".8"/>'
            f'<path d="M-30,-10 l14,8 l-6,14" fill="none" stroke="#6b7385" stroke-width="5"/></g>')


def pouch(x, y, s=1.0, col="#e0a020"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70,-90 H70 L76,90 Q76,100 66,100 H-66 Q-76,100 -76,90Z" fill="{col}" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-70,-90 H70 V-70 H-70Z" fill="#c9d2de" stroke="{ST}" stroke-width="5"/><path d="M40,-90 l12,14" stroke="#e0243a" stroke-width="5"/>'
            f'<ellipse cx="0" cy="20" rx="44" ry="30" fill="#fff" fill-opacity=".9"/><path d="M-26,24 q26,-26 52,0" fill="#e0243a" fill-opacity=".8"/><circle cx="-10" cy="16" r="7" fill="#1f9d55"/></g>')


def fridge(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-56" y="-100" width="112" height="200" rx="14" fill="#eef4fb" stroke="{ST}" stroke-width="7"/>'
            f'<path d="M-56,-30 H56" stroke="#9aa4b4" stroke-width="5"/><rect x="-42" y="-80" width="8" height="34" rx="4" fill="#9aa4b4"/><rect x="-42" y="-10" width="8" height="44" rx="4" fill="#9aa4b4"/></g>')


def noodle(x, y, s=1.0):
    waves = "".join(f'<path d="M-50,{-24 + k * 16} q12,-10 25,0 t25,0 t25,0 t25,0" fill="none" stroke="#f5d27a" stroke-width="7" stroke-linecap="round"/>' for k in range(4))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-90,-70 H90 V70 H-90Z" fill="#e0243a" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-90,-70 l-8,10 l8,10 l-8,10 l8,10 M90,-70 l8,10 l-8,10 l8,10 l-8,10" fill="none" stroke="{ST}" stroke-width="4"/>'
            f'<rect x="-64" y="-46" width="128" height="80" rx="12" fill="#c98a2e" stroke="{ST}" stroke-width="4"/>{waves}</g>')


def kettle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,60 Q-70,-40 0,-50 Q70,-40 60,60Z" fill="#cfd5df" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M58,0 Q96,-10 104,-40" fill="none" stroke="{ST}" stroke-width="12" stroke-linecap="round"/><rect x="-14" y="-66" width="28" height="18" rx="6" fill="#2a2d3a"/>'
            f'<path d="M-40,-50 Q0,-100 40,-50" fill="none" stroke="#2a2d3a" stroke-width="10"/></g>')


def carton(x, y, s=1.0, col="#4cc3ff"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46,-60 L-46,100 H46 V-60 L30,-90 H-30Z" fill="#fff" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-46,-60 H46" stroke="#cfd5df" stroke-width="5"/><rect x="-46" y="10" width="92" height="56" fill="{col}"/><text x="0" y="50" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">UHT</text>'
            f'<rect x="16" y="-110" width="8" height="40" rx="3" fill="#e0243a"/></g>')


def kid(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-60" r="40" fill="#ffd2a8" stroke="{ST}" stroke-width="6"/><path d="M-40,-70 Q-30,-112 0,-104 Q36,-112 40,-70 Q20,-90 -6,-86Z" fill="#2a2d3a"/>'
            f'<circle cx="-14" cy="-58" r="5" fill="#111"/><circle cx="14" cy="-58" r="5" fill="#111"/><path d="M-14,-40 q14,12 28,0" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M-44,90 V10 Q-44,-18 0,-18 Q44,-18 44,10 V90Z" fill="#ffd23f" stroke="{ST}" stroke-width="6"/></g>')


def cracker(x, y, s=1.0):
    holes = "".join(f'<circle cx="{-36 + (k % 3) * 36}" cy="{-36 + (k // 3) * 36}" r="5" fill="#a8651e"/>' for k in range(9))
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-60" width="120" height="120" rx="10" fill="#e8b45a" stroke="{ST}" stroke-width="6"/>{holes}</g>'


def honey(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-60" width="120" height="150" rx="26" fill="#f5a623" stroke="{ST}" stroke-width="7"/>'
            f'<rect x="-50" y="-92" width="100" height="36" rx="8" fill="#8a5a2e" stroke="{ST}" stroke-width="6"/><path d="M-60,-40 Q-30,-20 -40,10 Q-50,30 -30,30" fill="#ffd23f" opacity=".7"/>'
            f'<path d="M0,0 l24,14 v28 l-24,14 l-24,-14 v-28Z" fill="#ffd23f" stroke="#8a5a2e" stroke-width="5"/></g>')


def baby(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-20" r="46" fill="#ffd2a8" stroke="{ST}" stroke-width="6"/><path d="M-6,-66 q10,-14 18,0" fill="none" stroke="#2a2d3a" stroke-width="5"/>'
            f'<circle cx="-16" cy="-22" r="5" fill="#111"/><circle cx="16" cy="-22" r="5" fill="#111"/><circle cx="0" cy="4" r="11" fill="#4cc3ff" stroke="{ST}" stroke-width="4"/>'
            f'<path d="M-50,70 Q-50,30 0,30 Q50,30 50,70Z" fill="#f7a8c8" stroke="{ST}" stroke-width="6"/></g>')


def warn(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-56 L58,46 H-58Z" fill="#ffd23f" stroke="#1E1E24" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M0,-18 V14" stroke="#1E1E24" stroke-width="12" stroke-linecap="round"/><circle cx="0" cy="32" r="7" fill="#1E1E24"/></g>')


def pin_save(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-50,-70 H50 V80 L0,44 L-50,80Z" fill="#ffd23f" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-20,-8 l14,16 l28,-34" fill="none" stroke="#1E1E24" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>')


def phone_send(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-50" y="-90" width="100" height="180" rx="16" fill="#2a2d3a" stroke="{ST}" stroke-width="7"/><rect x="-38" y="-70" width="76" height="130" rx="6" fill="#4cc3ff"/>'
            f'<path d="M-24,-6 L26,-30 L14,30 L2,8Z" fill="#fff" stroke="#1E1E24" stroke-width="4" stroke-linejoin="round"/></g>')


def person(dx, sc, col):
    return (f'<g transform="translate({dx},0) scale({sc})"><circle cx="0" cy="-70" r="30" fill="#ffd2a8" stroke="{ST}" stroke-width="5"/>'
            f'<path d="M-40,40 V-18 Q-40,-36 0,-36 Q40,-36 40,-18 V40Z" fill="{col}" stroke="{ST}" stroke-width="5"/></g>')


def family(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">{person(-70, 1.0, "#e0243a")}{person(70, 1.0, "#2d6ae0")}{person(0, .75, "#1f9d55")}</g>'


NS = 'style="stroke:none;-webkit-text-stroke:0"'


def stx(x, y, s, size, col, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="800" {NS} fill="{col}">{s}</text>'


def flame(x, y, s=1.0):
    return f'<path transform="translate({x},{y}) scale({s})" d="M0,30 Q-26,10 -14,-18 Q-8,0 0,-6 Q-4,-30 14,-44 Q10,-16 24,-4 Q30,20 0,30Z" fill="#ff6a1a" stroke="#ffd23f" stroke-width="4"/>'


def smoke(x, y, s=1.0, col="#6b7385"):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{col}" fill-opacity=".85" stroke="{ST}" stroke-width="4"><circle cx="-40" cy="0" r="34"/><circle cx="0" cy="-20" r="42"/>'
            f'<circle cx="40" cy="4" r="32"/><circle cx="6" cy="24" r="30"/></g>')


def detector(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-140" y="-80" width="280" height="14" fill="#cfd5df"/><ellipse cx="0" cy="-50" rx="70" ry="22" fill="#fff" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M-70,-50 V-30 Q0,0 70,-30 V-50" fill="#eef4fb" stroke="{ST}" stroke-width="6"/><circle cx="30" cy="-30" r="7" fill="#e0243a"/>'
            f'<path d="M-90,10 q-16,20 0,40 M-110,0 q-26,30 0,60 M90,10 q16,20 0,40 M110,0 q26,30 0,60" fill="none" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/></g>')


def extinguisher(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-60" width="80" height="170" rx="30" fill="#e0243a" stroke="{ST}" stroke-width="7"/>'
            f'<rect x="-16" y="-90" width="32" height="34" fill="#2a2d3a" stroke="{ST}" stroke-width="5"/><path d="M16,-80 H60 L80,-60" fill="none" stroke="#2a2d3a" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-16,-90 L-50,-104" stroke="#2a2d3a" stroke-width="10" stroke-linecap="round"/><circle cx="-6" cy="-100" r="8" fill="#ffd23f" stroke="{ST}" stroke-width="3"/>'
            f'<rect x="-28" y="0" width="56" height="60" rx="6" fill="#fff"/>{stx(0, 38, "FIRE", 18, "#e0243a")}</g>')


def chip(x, y, label, col="#ff6a1a", size=34):
    w = int(len(label) * size * 0.5 + 50)
    return g(f'<rect x="{x - w / 2}" y="{y - size * 0.85}" width="{w}" height="{size * 1.6}" rx="{size * 0.8}" fill="{col}" stroke="{ST}" stroke-width="5"/>' + txt(x, y + size * 0.36, label, size, "#fff"))


def pan(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,0 H80 Q80,40 40,40 H-40 Q-80,40 -80,0Z" fill="#2a2d3a" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M80,6 H160" stroke="#2a2d3a" stroke-width="14" stroke-linecap="round"/>{flame(-30, -30, 1.1)}{flame(20, -36, 1.4)}</g>')


def blanket(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-70" y="-90" width="140" height="180" rx="10" fill="#e0243a" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-50" y="-60" width="100" height="70" rx="6" fill="#fff"/>{flame(0, -26, .8)}{stx(0, 60, "FIRE BLANKET", 16, "#fff")}'
            f'<path d="M-30,90 V110 M30,90 V110" stroke="#fff" stroke-width="8" stroke-linecap="round"/></g>')


def bucket(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-50,-40 H50 L40,50 H-40Z" fill="#4cc3ff" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M-50,-40 Q0,-90 50,-40" fill="none" stroke="{ST}" stroke-width="5"/><path d="M50,-30 q30,10 40,40" fill="none" stroke="#4cc3ff" stroke-width="10" stroke-linecap="round"/></g>')


def bed(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-10" width="220" height="50" rx="10" fill="#7a8fb8" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-120" y="-60" width="24" height="120" rx="6" fill="#8a5a2e" stroke="{ST}" stroke-width="5"/><rect x="-92" y="-34" width="60" height="26" rx="10" fill="#fff" stroke="{ST}" stroke-width="4"/>'
            f'<path d="M-110,40 V64 M110,40 V64" stroke="{ST}" stroke-width="8" stroke-linecap="round"/></g>')


def wetcloth(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70,-50 Q0,-70 70,-50 L60,60 Q0,76 -60,60Z" fill="#9fd8ff" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M-40,-20 q10,14 0,26 M0,-26 q10,14 0,26 M40,-20 q10,14 0,26" fill="none" stroke="#2d6ae0" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M-20,76 q4,16 0,24 M24,74 q4,16 0,24" stroke="#4cc3ff" stroke-width="6" stroke-linecap="round"/></g>')


def keys(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-40" r="26" fill="none" stroke="#cfd5df" stroke-width="8"/>'
            f'<g transform="rotate(-20)"><circle cx="-30" cy="10" r="20" fill="#ffd23f" stroke="{ST}" stroke-width="5"/><path d="M-30,30 V100 M-30,70 h16 M-30,88 h12" stroke="#ffd23f" stroke-width="10" stroke-linecap="round"/></g>'
            f'<g transform="rotate(20)"><circle cx="30" cy="10" r="20" fill="#cfd5df" stroke="{ST}" stroke-width="5"/><path d="M30,30 V100 M30,70 h-16 M30,88 h-12" stroke="#cfd5df" stroke-width="10" stroke-linecap="round"/></g></g>')


def gate(x, y, s=1.0):
    bars = "".join(f'<path d="M{-80 + k * 32},-110 V110" stroke="#2a2d3a" stroke-width="10"/>' for k in range(6))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-96" y="-120" width="192" height="240" fill="#8a5a2e" fill-opacity=".35" stroke="{ST}" stroke-width="6"/>{bars}'
            f'<path d="M-96,-40 H96 M-96,40 H96" stroke="#2a2d3a" stroke-width="8"/><rect x="60" y="-6" width="40" height="44" rx="6" fill="#e0243a" stroke="{ST}" stroke-width="5"/>'
            f'<path d="M68,-6 v-14 q12,-18 24,0 v14" fill="none" stroke="{ST}" stroke-width="6"/></g>')


def strip(x, y, s=1.0, n=4):
    holes = "".join(f'<g transform="translate({-90 + k * 50},0)"><rect x="-18" y="-18" width="36" height="36" rx="8" fill="#eef4fb"/><path d="M-6,-8 v10 M6,-8 v10" stroke="#2a2d3a" stroke-width="5"/></g>' for k in range(n))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-30" width="{50 * n + 40}" height="60" rx="14" fill="#fff" stroke="{ST}" stroke-width="6"/>{holes}'
            f'<rect x="{-120 + 50 * n}" y="-12" width="20" height="24" rx="4" fill="#e0243a"/></g>')


def plugs(x, y, s=1.0):
    return "".join(f'<g transform="translate({x + dx},{y + dy}) rotate({r}) scale({s})"><rect x="-20" y="-24" width="40" height="48" rx="8" fill="#2a2d3a" stroke="{ST}" stroke-width="4"/><path d="M0,24 q10,40 -10,70" fill="none" stroke="#2a2d3a" stroke-width="8"/></g>'
                   for dx, dy, r in [(-80, -40, -20), (-30, -50, 10), (20, -44, -8), (70, -40, 20), (0, -90, 0)])


def step(x, y, n, label):
    return g(f'<circle cx="{x}" cy="{y}" r="34" fill="#ffd23f" stroke="{ST}" stroke-width="5"/>{txt(x, y + 14, str(n), 40, "#1E1E24")}' + txt(x, y + 82, label, 34, "#fff"))


SCENES = {
    1: [g(detector(260, 220, 1.1)), t(260, 330, "เครื่องตรวจจับควัน", 42, "#fff"),
        g(bed(700, 260, 1.0) + smoke(720, 150, .7)), t(700, 360, "หน้าห้องนอน", 44, "#ffd23f"),
        t(480, 480, "ควันมาตอนหลับ มันปลุกเราทัน", 42, "#4cc3ff")],
    2: [g(extinguisher(170, 260, 1.2)), t(170, 470, "ถังดับเพลิง", 42, "#fff"),
        chip(470, 150, "1 ดึงสลัก"), chip(750, 150, "2 เล็งฐานไฟ"), chip(470, 260, "3 กด"), chip(750, 260, "4 ส่าย"),
        t(610, 400, "ใช้เป็นก่อนเกิดเหตุ", 46, "#ffd23f")],
    3: [g(blanket(190, 250, 1.1)), g(tick(290, 140, 34)), t(190, 460, "ผ้าห่มกันไฟ", 42, "#fff"),
        g(pan(500, 260, .9)), t(530, 380, "กระทะน้ำมันไฟลุก", 34, "#fff"),
        g(bucket(850, 250, .9) + xmark(850, 250, 1.3)), t(850, 380, "ห้ามราดน้ำ", 38, "#e0243a"),
        t(600, 470, "คลุม + ปิดแก๊ส", 46, "#ffd23f")],
    4: [g(flashlight(220, 240, 1.0)), t(240, 400, "ไฟฉายข้างเตียง", 44, "#fff"),
        g(bed(720, 270, 1.0) + smoke(720, 150, .8, "#4a4f5c")), t(720, 400, "ควันเต็มทาง", 44, "#e0243a"),
        t(480, 490, "ต้องเห็นทางออก", 50, "#ffd23f")],
    5: [g(wetcloth(250, 250, 1.3)), t(250, 440, "ผ้าชุบน้ำ ปิดจมูกปาก", 40, "#fff"),
        g(smoke(700, 230, 1.4, "#4a4f5c")), t(700, 420, "ควันฆ่าคน", 50, "#e0243a"), t(700, 490, "มากกว่าไฟ", 50, "#e0243a")],
    6: [g(keys(230, 220, 1.3)), t(230, 410, "วางที่เดิมทุกคืน", 42, "#ffd23f"),
        g(gate(700, 250, 1.0)), t(700, 430, "ประตูเหล็กดัดล็อก", 40, "#fff"), t(700, 500, "ออกไม่ได้!", 48, "#e0243a")],
    7: [g(strip(260, 230, 1.0, 4)), g(tick(400, 150, 34)), t(260, 340, "ปลั๊กพ่วงมาตรฐาน", 42, "#fff"),
        g(strip(700, 300, .9, 3) + plugs(670, 300, .8) + flame(800, 230, 1.2)), t(720, 420, "เสียบรวมหลายเครื่อง", 40, "#e0243a"),
        t(480, 500, "ต้นเหตุไฟไหม้อันดับต้นๆ", 42, "#ffd23f")],
    8: [t(480, 90, "ตอนหนีไฟ", 58, "#ffd23f"),
        step(170, 200, 1, "ก้มต่ำ คลานใต้ควัน"), step(480, 200, 2, "แตะประตูก่อนเปิด"), step(790, 200, 3, "ห้ามกลับเข้าไป"),
        t(480, 370, "ประตูร้อน = ห้ามเปิด", 44, "#e0243a"),
        t(480, 445, "โทร 199", 64, "#ffd23f"),
        g(phone_send(330, 500, .3) + family(410, 513, .3)), t(620, 513, "แชร์ให้คนที่บ้าน", 38, "#fff")],
}
CTAGAP = 1.0

SCENES_NS = {i: len(v) for i, v in SCENES.items()}
VGS = "\n".join(card(f"vg{i}", "".join(v), True) for i, v in SCENES.items())
(V / "items.json").write_text(json.dumps(SCENES_NS), encoding="utf-8")

# ฝุ่นเรืองแสงโปรยลงเต็มจอ (ใช้ id rn* แทนฝนเดิมใน template)
RAIN = []
rain_html = ""
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t_}</div>' for i, t_ in enumerate(TAGS))

DATA = dict(PLUME=PLUME, SC=SC, SCE=SCE, CAM=CAM, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, GDOTS=[], RAIN=RAIN, NITEMS=SCENES_NS, CTAGAP=CTAGAP)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%DOTS%%": dots_html, "%%GDOTS%%": gdots_html, "%%PINS%%": pins_html,
             "%%RAIN%%": rain_html, "%%VGS%%": VGS, "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "->", SCE[i])
