"""สร้าง video/index.html ของตอน 081 (ของ 7 อย่างในรถ EV) ด้วยสไตล์ตอน 028: แผนที่ดาวเทียมมืด + แท็กบน + ซับเหลือง/แดง + ฉากลอย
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

TAGS = ["เกิดเหตุ · <r>รถ EV ไฟไหม้</r>", "1 · <r>ค้อนทุบกระจก</r>", "2 · <r>คันโยกประตู</r>", "3 · <r>ถังดับเพลิง</r>", "4 · <r>หน้ากาก</r>",
        "5 · <r>ไฟฉาย</r>", "6 · <r>สามเหลี่ยมเตือน</r>", "7 · <r>มือถือ</r>", "หนี 1 · <r>จอด ดับ ปลด</r>", "หนี 2 · <r>ออกจากรถ</r>",
        "หนี 3 · <r>ถอยห่าง โทร 199</r>", "เซฟ · <r>ส่งให้คนขับ EV</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)


def cam_xy(lon, lat, k, py=260):
    return [round(540 - mx(lon) * k, 1), round(py + 340 - my(lat) * k, 1), k]


CAM = [cam_xy(100.6, 14.2, 2.4, 620), cam_xy(100.6, 14.2, 2.7), cam_xy(101.0, 14.0, 2.9), cam_xy(100.2, 14.4, 2.8), cam_xy(100.8, 13.6, 3.0),
       cam_xy(100.4, 14.0, 2.8), cam_xy(101.2, 14.2, 3.0), cam_xy(100.6, 13.8, 2.9), cam_xy(100.5, 13.9, 3.1), cam_xy(100.7, 14.1, 3.0),
       cam_xy(100.4, 13.7, 2.8), cam_xy(100.6, 14.0, 2.4)]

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


def flame(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-50,50 Q-70,-10 -30,-40 Q-30,-10 -10,-14 Q-20,-60 10,-90 Q16,-40 36,-34 Q40,-60 52,-66 Q74,0 50,50Z" fill="#ff5a1c" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-26,50 Q-34,14 -10,0 Q-4,18 10,12 Q14,-10 26,-16 Q44,24 28,50Z" fill="#ffd23f"/></g>')


def hammer(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-10" y="-40" width="20" height="150" rx="8" fill="#2a2d3a" stroke="{ST}" stroke-width="5"/>'
            f'<path d="M-70,-62 L-50,-80 H50 L70,-62 L50,-44 H-50Z" fill="#e0243a" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-10,110 h20 v22 q-10,14 -20,0Z" fill="#ffd23f" stroke="{ST}" stroke-width="4"/><path d="M-4,118 l8,8" stroke="#2a2d3a" stroke-width="3"/></g>')


def sidewin(x, y, s=1.0, target=True):
    tg = (f'<circle cx="-62" cy="34" r="16" fill="none" stroke="#e0243a" stroke-width="6"/><circle cx="-62" cy="34" r="5" fill="#e0243a"/>' if target else "")
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-90,50 L-60,-40 H80 V50Z" fill="#cfe8ff" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>{tg}</g>'


def windshield(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-100,50 L-70,-40 H70 L100,50Z" fill="#cfe8ff" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/></g>'


def cracked(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-90,50 L-60,-40 H80 V50Z" fill="#cfe8ff" fill-opacity=".5" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-60,34 L-20,0 L10,10 L40,-30 M-60,34 L-30,48 M-60,34 L-10,30 L30,44 M-20,0 L-30,-36" fill="none" stroke="#fff" stroke-width="5"/></g>')


def door(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-90,-90 H80 Q100,-90 100,-70 V100 H-90Z" fill="#2d6ae0" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-76,-78 H86 V-6 H-76Z" fill="#cfe8ff"/><rect x="40" y="18" width="44" height="16" rx="6" fill="#ffd23f" stroke="{ST}" stroke-width="4"/>'
            f'<circle cx="-50" cy="30" r="16" fill="#9aa4b4" stroke="{ST}" stroke-width="4"/></g>')


def button(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-40" width="120" height="80" rx="18" fill="#2a2d3a" stroke="{ST}" stroke-width="6"/>'
            f'<circle cx="0" cy="0" r="24" fill="#6b7385" stroke="{ST}" stroke-width="4"/><path d="M-8,-8 L8,0 L-8,8Z" fill="#2a2d3a"/></g>')


def manual(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-76" width="120" height="152" rx="10" fill="#f7f0df" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-60" y="-76" width="22" height="152" fill="#2d6ae0" stroke="{ST}" stroke-width="6"/><path d="M-20,-40 H40 M-20,-16 H40 M-20,8 H30" stroke="#9aa4b4" stroke-width="7" stroke-linecap="round"/>'
            f'<text x="10" y="56" text-anchor="middle" font-size="30" font-weight="800" fill="#2d6ae0" style="stroke:none">EV</text></g>')


def extinguisher(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-60" width="80" height="160" rx="30" fill="#e0243a" stroke="{ST}" stroke-width="7"/>'
            f'<rect x="-16" y="-84" width="32" height="26" rx="4" fill="#2a2d3a" stroke="{ST}" stroke-width="5"/><path d="M14,-80 Q60,-90 66,-40" fill="none" stroke="#2a2d3a" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="-30" y="-20" width="60" height="50" rx="6" fill="#fff"/><text x="0" y="16" text-anchor="middle" font-size="26" font-weight="800" fill="#e0243a" style="stroke:none">ABC</text></g>')


def evbatt(x, y, s=1.0):
    cells = "".join(f'<rect x="{-84 + k * 42}" y="-30" width="34" height="60" rx="6" fill="#1f9d55" stroke="{ST}" stroke-width="3"/>' for k in range(4))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-96" y="-44" width="192" height="88" rx="12" fill="#2a2d3a" stroke="{ST}" stroke-width="7"/>{cells}'
            f'<path d="M-50,-44 Q-70,-80 -40,-110 Q-36,-80 -16,-84 Q-24,-120 6,-140 Q16,-90 36,-86 Q46,-110 60,-112 Q84,-70 56,-44Z" fill="#ff5a1c" stroke="{ST}" stroke-width="5" stroke-linejoin="round"/></g>')


def mask(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-110,-30 Q-140,-10 -110,20 M110,-30 Q140,-10 110,20" fill="none" stroke="{ST}" stroke-width="6"/>'
            f'<path d="M-90,-50 Q0,-80 90,-50 Q100,30 0,60 Q-100,30 -90,-50Z" fill="#eef4fb" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-66,-22 Q0,-40 66,-22 M-66,4 Q0,-12 66,4 M-56,28 Q0,14 56,28" fill="none" stroke="#9aa4b4" stroke-width="5"/></g>')


def skullcloud(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,60 Q-120,54 -110,14 Q-120,-30 -76,-34 Q-60,-80 -10,-72 Q30,-96 64,-54 Q114,-50 108,0 Q130,50 84,62Z" fill="#5b5f6a" stroke="{ST}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="-6" r="38" fill="#fff"/><circle cx="-14" cy="-10" r="10" fill="#1e1e24"/><circle cx="14" cy="-10" r="10" fill="#1e1e24"/>'
            f'<path d="M-16,26 v14 M0,28 v14 M16,26 v14" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>')


def smoke(x, y, s=1.0, col="#3a3d45"):
    return "".join(f'<circle cx="{x + dx * s}" cy="{y + dy * s}" r="{r * s}" fill="{col}" fill-opacity=".9"/>' for dx, dy, r in
                   ((-80, 10, 50), (-20, -20, 64), (50, 0, 56), (100, 24, 44), (10, 34, 50), (-60, 44, 40)))


def exitsign(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-46" width="180" height="92" rx="10" fill="#1f9d55" stroke="{ST}" stroke-width="6"/>'
            f'<text x="0" y="16" text-anchor="middle" font-size="42" font-weight="800" fill="#fff" style="stroke:none">ทางออก</text></g>')


def triangle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,70 L-80,90 M60,70 L80,90" stroke="#2a2d3a" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M0,-80 L80,70 H-80Z" fill="#e0243a" stroke="{ST}" stroke-width="7" stroke-linejoin="round"/><path d="M0,-30 L42,46 H-42Z" fill="#050c1c" fill-opacity=".6"/></g>')


def phone199(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-56" y="-100" width="112" height="200" rx="18" fill="#2a2d3a" stroke="{ST}" stroke-width="7"/>'
            f'<rect x="-44" y="-80" width="88" height="150" rx="8" fill="#0d1a3a"/><text x="0" y="-8" text-anchor="middle" font-size="48" font-weight="800" fill="#ffd23f" style="stroke:none">199</text>'
            f'<rect x="-32" y="-64" width="40" height="14" rx="3" fill="#4cff9a"/><circle cx="0" cy="40" r="18" fill="#1f9d55"/>'
            f'<path d="M-8,34 q2,12 16,14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def runner(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx},{s})"><circle cx="10" cy="-80" r="22" fill="#ffd2a8" stroke="{ST}" stroke-width="5"/>'
            f'<path d="M4,-56 L-6,0 M0,-40 L36,-20 M0,-40 L-30,-50 M-6,0 L30,40 M-6,0 L-34,30 L-46,60" fill="none" stroke="{ST}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M4,-56 L-6,0" stroke="#e0243a" stroke-width="20" stroke-linecap="round"/></g>')


def cartop(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-50" width="220" height="100" rx="34" fill="#2d6ae0" stroke="{ST}" stroke-width="6"/>'
            f'<rect x="-40" y="-38" width="90" height="76" rx="14" fill="#cfe8ff" stroke="{ST}" stroke-width="4"/></g>')


def bagx(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-60 Q0,-96 30,-60" fill="none" stroke="{ST}" stroke-width="8"/>'
            f'<rect x="-70" y="-62" width="140" height="120" rx="20" fill="#8a5a2e" stroke="{ST}" stroke-width="6"/><rect x="-70" y="-30" width="140" height="10" fill="#5a3a1e"/></g>')


def step(x, y, n, s, col="#fff"):
    return (f'<circle cx="{x}" cy="{y - 16}" r="34" fill="#e0243a" stroke="{ST}" stroke-width="5"/><text x="{x}" y="{y}" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">{n}</text>'
            f'<text x="{x + 60}" y="{y}" font-size="56" font-weight="800" fill="{col}" text-anchor="start">{s}</text>')


def arrow(x1, y, x2, col="#ffd23f"):
    d = 1 if x2 > x1 else -1
    return f'<path d="M{x1},{y} H{x2} M{x2 - 26 * d},{y - 22} L{x2},{y} L{x2 - 26 * d},{y + 22}" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'


ICON = [
    hammer(0, 0, .42, -25),
    manual(0, 0, .5),
    extinguisher(0, 0, .45),
    mask(0, 0, .36),
    flashlight(-10, 0, .32),
    triangle(0, 0, .45),
    phone199(0, 0, .42),
]

SCENES = {
    # 1 ค้อนทุบกระจก + มีดตัดเข็มขัด / มุมกระจกข้าง ไม่ใช่กระจกหน้า
    1: [g(hammer(170, 230, 1.35, -25)), t(190, 470, "ค้อน + มีดตัดเข็มขัด", 36, "#fff"),
        g(sidewin(560, 170, 1.0) + tick(640, 110, 32)), t(560, 290, "มุมกระจกข้าง", 40, "#ffd23f"),
        g(windshield(830, 170, .9) + xmark(830, 170, 1.0)), t(830, 290, "กระจกหน้า", 40, "#e0243a"),
        t(700, 420, "วางไว้ใกล้มือ", 58, "#4cc3ff")],
    # 2 คันโยกประตูฉุกเฉิน
    2: [g(door(210, 230, 1.35)), g(f'<circle cx="{210 + 62 * 1.35}" cy="{230 + 26 * 1.35}" r="56" fill="none" stroke="#ffd23f" stroke-width="8"/>'),
        t(210, 480, "คันโยกเปิดฉุกเฉิน", 40, "#ffd23f"),
        g(button(580, 170, 1.1) + xmark(580, 170, .9)), t(580, 280, "ไฟดับ ปุ่มกดไม่ได้", 34, "#fff"),
        g(manual(830, 190, 1.0)), t(830, 320, "เปิดคู่มือ", 40, "#fff"),
        t(700, 440, "ดูวันนี้เลย!", 60, "#ffd23f")],
    # 3 ถังดับเพลิง: ไฟเล็กได้ / แบตไหม้ อย่าดับเอง
    3: [g(extinguisher(150, 250, 1.4)), t(150, 470, "ถังดับเพลิงเล็ก", 38, "#fff"),
        g(flame(400, 240, .9) + tick(460, 150, 32)), t(400, 380, "ไฟเล็กในรถ", 36, "#fff"),
        g(evbatt(720, 260, 1.15) + xmark(720, 230, 1.7)), t(720, 400, "แบตไหม้", 44, "#fff"),
        t(720, 480, "อย่าดับเอง!", 60, "#e0243a")],
    # 4 หน้ากาก / ควันพิษ
    4: [g(mask(230, 230, 1.4)), t(230, 420, "หน้ากาก / ผ้าปิดจมูก", 38, "#fff"),
        g(skullcloud(700, 220, 1.5)), t(700, 420, "ควันแบต พิษมาก!", 50, "#e0243a")],
    # 5 ไฟฉาย ฝ่าควันดำ หาทางออก
    5: [g(smoke(560, 200, 1.6)), g(flashlight(150, 260, 1.3, -8)), t(170, 460, "ไฟฉาย", 52, "#ffd23f"),
        g(exitsign(780, 380, 1.0)), t(560, 80, "ควันดำ ไฟดับหมด", 40, "#fff")],
    # 6 สามเหลี่ยมเตือนภัย วางห่างรถ
    6: [g(car(230, 290, 1.1, "#2d6ae0") + flame(240, 210, .7)), g(triangle(560, 300, 1.1)),
        g(arrow(370, 400, 480, "#fff")), g(runner(820, 300, 1.0) + xmark(820, 260, 1.3)),
        t(560, 470, "วางห่างจากรถ · ห้ามเข้าใกล้", 42, "#ffd23f")],
    # 7 มือถือชาร์จเต็ม โทร 199
    7: [g(phone199(250, 250, 1.5)), t(250, 480, "ชาร์จเต็มไว้เสมอ", 38, "#fff"),
        t(680, 250, "โทร 199", 110, "#ffd23f"), t(680, 360, "แจ้งเหตุไฟไหม้", 44, "#fff")],
    # 8 หนี: จอด ดับเครื่อง ปลดเข็มขัด
    8: [g(smoke(800, 150, .9, "#5b5f6a") + car(800, 320, .9, "#2d6ae0")), t(800, 470, "ได้กลิ่นไหม้ / เห็นควัน", 32, "#fff"),
        g(step(70, 150, "1", "จอดชิดซ้าย")), g(step(70, 290, "2", "ดับเครื่อง")), g(step(70, 430, "3", "ปลดเข็มขัด"))],
    # 9 หนี: คันโยก -> ทุบกระจก -> ทิ้งของ
    9: [g(door(140, 220, .95) + xmark(140, 220, 1.1)), t(140, 420, "ประตูไม่เปิด", 36, "#fff"),
        g(arrow(250, 220, 320)),
        g(cracked(470, 230, 1.1) + hammer(530, 170, .7, 35)), t(470, 420, "ทุบกระจกข้าง", 40, "#ffd23f"),
        g(arrow(610, 220, 680)),
        g(bagx(820, 230, 1.0) + xmark(820, 220, 1.5)), t(820, 420, "ห้ามย้อนไปเอา", 38, "#e0243a"),
        t(480, 500, "ทิ้งของทุกอย่าง!", 44, "#fff")],
    # 10 หนี: เหนือลม ≥ 15 ม. โทร 199 รถ EV / ลุกซ้ำ
    10: [g(f'<circle cx="430" cy="260" r="190" fill="none" stroke="#ffd23f" stroke-width="6" stroke-dasharray="18 14"/>'),
         g(cartop(430, 260, .8) + flame(430, 240, .7) + smoke(590, 220, .6, "#5b5f6a")),
         g(arrow(130, 60, 330, "#4cc3ff") + txt(80, 72, "ลม", 40, "#4cc3ff")),
         g(runner(140, 290, 1.0, True) + arrow(190, 400, 70)), t(140, 470, "วิ่งเหนือลม", 40, "#ffd23f"),
         t(430, 490, "ห่าง ≥ 15 ม.", 46, "#fff"),
         g(phone199(840, 240, .8)), t(840, 410, "บอกว่า รถ EV", 36, "#fff"), t(840, 70, "แบตลุกซ้ำได้!", 38, "#e0243a")],
    # 11 CTA: กล่องท้ายรถ + เซฟ + ส่งให้คนขับ EV
    11: [g(f'<rect x="60" y="235" width="310" height="260" rx="30" fill="#2d6ae0" stroke="{ST}" stroke-width="7"/><rect x="48" y="205" width="334" height="56" rx="16" fill="#1d4aa8" stroke="{ST}" stroke-width="7"/>'
           f'<text x="215" y="400" text-anchor="middle" font-size="54" font-weight="800" fill="#fff">ท้ายรถ</text>')]
        + [g(f'<g transform="translate(215,95) scale(1.7)">' + ICON[k] + '</g>') for k in range(7)]
        + [g(pin_save(530, 170, 1.0)), t(530, 300, "เซฟไว้", 44, "#ffd23f"),
           g(phone_send(700, 170, .9) + '<path d="M760,170 h40" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-dasharray="4 14"/>'),
           g(family(870, 200, .8)), t(785, 300, "ส่งให้คนขับ EV", 40, "#fff"),
           t(690, 420, "รู้ไว้ก่อน", 62, "#ffd23f"), t(690, 490, "ดีกว่ารอให้ไฟลุก", 46, "#e0243a")],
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
