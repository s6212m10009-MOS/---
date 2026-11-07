"""ตอน 133 แดงเดือด ล้อแมนยู — สนามฟุตบอลจริง + นักเตะจิบิเตะลูก
  python build.py  (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav) -> video/index.html"""
import json, re, shutil, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
from chars133 import footballer, referee, coach, host

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
N = len(LINES)
SR = 16000
INK = "#1e1e24"
assert N == len(CAPS)


def envelope(wav):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.abs(np.frombuffer(raw, dtype="<f4"))
    win = int(SR * 0.03)
    return np.convolve(x, np.ones(win) / win, mode="same")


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
    ref = env.max() * 0.55
    for k in range(int(t0 * 20), int(t1 * 20) + 1):
        LIP.append([round(off + k / 20, 2), round(float(min(1.0, env[min(len(env) - 1, int(k / 20 * SR))] / ref)), 2)])
    LIP.append([round(off + t1 + 0.05, 2), 0])

SC = [0.0] + [round(LINES[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]


def tx(x, y, s, size, col="#fff", w=800, anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{size // 8}" paint-order="stroke">{s}</text>'


def pitch():
    FAR, NEAR, VPX, VPY = 1000, 1620, 850, 300
    k = (NEAR - VPY) / (FAR - VPY)
    nx = lambda fx: VPX + (fx - VPX) * k
    out = []
    for j, fx in enumerate(range(-1400, 3200, 150)):
        col = "#2f9a45" if j % 2 == 0 else "#3aae52"
        out.append(f'<path d="M{fx},{FAR} L{fx + 150},{FAR} L{nx(fx + 150):.0f},{NEAR} L{nx(fx):.0f},{NEAR}Z" fill="{col}"/>')
    W = 'stroke="#fff" stroke-width="7" fill="none" opacity=".9" stroke-linejoin="round"'
    out.append(f'<path d="M-300,{FAR} H2300" {W}/><path d="M-300,{NEAR} H2300" {W}/>')
    cx = (330 + nx(330)) / 2
    out.append(f'<path d="M330,{FAR} L{nx(330):.0f},{NEAR}" {W}/><ellipse cx="{cx:.0f}" cy="1300" rx="210" ry="86" {W}/><circle cx="{cx:.0f}" cy="1300" r="8" fill="#fff"/>')
    out.append(f'<path d="M1900,1070 H1160 L1100,1500 H1900" {W}/><path d="M1900,1130 H1530 L1500,1400 H1900" {W}/><circle cx="1200" cy="1290" r="8" fill="#fff"/>')
    out.append('<rect x="-300" y="1000" width="2600" height="620" fill="url(#shade)"/>')
    return "".join(out)


def goal():
    P = 'stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    net = ''.join(f'<path d="M{1390 + i * 20},{880 - i * 3} V{1200 - i * 3}" stroke="#fff" stroke-width="2" opacity=".5"/>' for i in range(0, 13))
    net += ''.join(f'<path d="M1390,{880 + j * 40} H1640" stroke="#fff" stroke-width="2" opacity=".5"/>' for j in range(0, 9))
    return (f'<path d="M1390,880 L1470,830 H1730 L1640,880Z" fill="#fff" opacity=".25"/><path d="M1640,880 L1730,830 V1150 L1640,1200Z" fill="#fff" opacity=".18"/>'
            f'<path d="M1470,830 V1150 L1390,1200" {P} opacity=".6"/><path d="M1470,830 H1730 V1150" {P} opacity=".6"/>'
            f'<g opacity=".7">{net}</g>'
            f'<path d="M1390,1200 V880 H1640 V1200" {P} stroke-width="16"/>')


def stands():
    colors = ["#e03a3a", "#ffffff", "#232a4d", "#f4c542", "#b8c7ee"]
    rng = np.random.default_rng(7)
    dots = []
    for r in range(11):
        y = 600 + r * 34
        for x in range(-300, 2300, 38):
            dx = rng.uniform(-6, 6)
            c = colors[int(rng.integers(0, len(colors)))] if rng.random() < .78 else "#2b2f55"
            dots.append(f'<circle cx="{x + dx + (r % 2) * 19:.0f}" cy="{y}" r="11" fill="{c}"/>')
    return (f'<rect x="-300" y="520" width="2600" height="470" fill="#141a3a"/><path d="M-300,520 H2300 V580 H-300Z" fill="#2a3166"/>'
            f'<g id="crowd">{"".join(dots)}</g>'
            f'<rect x="-300" y="965" width="2600" height="38" fill="#0d1230"/>'
            + "".join(tx(x, 996, "เล่าไม่รู้บ้าง...รู้บ้าง", 30, "#ffd23f", 800) for x in range(-100, 2300, 420)))


def tower(x):
    lamps = "".join(f'<circle cx="{x - 60 + c * 30}" cy="{250 + r * 30}" r="11" fill="#fff8d6"/>' for c in range(5) for r in range(3))
    return (f'<rect x="{x - 8}" y="360" width="16" height="360" fill="#3a4170"/><rect x="{x - 84}" y="230" width="168" height="110" rx="10" fill="#2a3166" stroke="#0d1230" stroke-width="4"/>{lamps}'
            f'<circle cx="{x}" cy="290" r="260" fill="url(#glow)"/>')


def bench():
    return ('<path d="M0,1010 H340 V985 H0Z" fill="#9fb4e8" opacity=".5" stroke="#0d1230" stroke-width="4"/>'
            '<rect x="30" y="1040" width="280" height="60" rx="8" fill="#d6d9e8" stroke="#0d1230" stroke-width="4"/>')


def ball():
    return ('<g id="ball" opacity="0"><ellipse id="ballsh" cx="0" cy="22" rx="20" ry="6" fill="#000" opacity=".35"/><g id="ballb"><g id="ballr">'
            f'<circle r="22" fill="#fff" stroke="{INK}" stroke-width="4"/><path d="M0,-9 L9,-3 L6,8 L-6,8 L-9,-3Z" fill="{INK}"/>'
            f'<path d="M0,-9 V-22 M9,-3 L21,-7 M6,8 L13,18 M-6,8 L-13,18 M-9,-3 L-21,-7" stroke="{INK}" stroke-width="3"/></g></g></g>')


def card(cid, col):
    return f'<g id="{cid}" opacity="0"><rect x="-26" y="-70" width="52" height="76" rx="6" fill="{col}" stroke="{INK}" stroke-width="5"/></g>'


DEFS = ('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b24"/><stop offset="1" stop-color="#22306b"/></linearGradient>'
        '<radialGradient id="glow"><stop offset="0" stop-color="#fff8d6" stop-opacity=".55"/><stop offset="1" stop-color="#fff8d6" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".30"/><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient></defs>')

stars = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff" opacity=".7"/>' for x, y in [(60, 120), (260, 300), (480, 90), (760, 220), (1040, 140), (1300, 280), (1580, 110), (1840, 250), (-120, 200)])
WORLD = (f'<rect x="-400" y="-200" width="2900" height="2400" fill="url(#sky)"/>{stars}{tower(120)}{tower(1000)}{tower(1760)}{stands()}'
         f'<rect x="-300" y="1000" width="2600" height="1000" fill="#2f9a45"/>' + pitch() + bench() + goal())

CHARS = {}


def add(p, fn, **kw):
    CHARS[p] = fn(p, 0, 0, 1.0, **kw)


add("ref", referee); add("poch", coach)
add("yoro", footballer, kit="MUN", hair="#2a1d16", skin="d", style="short", num="15")
add("isak", footballer, kit="LIV", hair="#2a1d16", skin="m", style="short", num="9")
add("szob", footballer, kit="LIV", hair="#6b4a2a", skin="l", style="short", num="8")
add("wirtz", footballer, kit="LIV", hair="#8a6a3a", skin="l", style="long", num="7")
add("ngum", footballer, kit="LIV", hair="#1a1210", skin="d", style="curly", num="73")
add("munoz", footballer, kit="LIV", hair="#2a1d16", skin="m", style="short", num="18")
add("gkm", footballer, kit="GKM", hair="#2a1d16", skin="l", style="bald", num="1", gk=True)
add("d1", footballer, kit="MUN", hair="#6b3d1e", skin="m", style="curly", num="5")
add("d2", footballer, kit="MUN", hair="#2a1d16", skin="l", style="short", num="23")
add("d3", footballer, kit="MUN", hair="#1a1210", skin="d", style="short", num="2")
CHARS["host"] = host("host", 0, 0, 1.0, True)
STAGE = ('<svg id="stage" viewBox="0 0 1080 1920" width="1080" height="1920">' + DEFS
         + f'<g id="cam"><g id="world">{WORLD}</g>'
         + "".join(f'<g id="w-{k}" class="wc" opacity="0">{v}</g>' for k, v in CHARS.items())
         + f'{ball()}{card("rcard", "#e0243a")}</g></svg>')

TAGS = ["<r>นาทีที่ 8</r> · ใบแดง", "เกมแรก · <r>โปเชตติโน</r>", "<r>2-0</r> ใน 13 นาที", "จบเกม · <r>4-0</r>", "ตาราง · <r>อันดับ 18</r>", "โปเชตติโน · <r>ใจหาย</r>", "ฝั่งไหน · <r>คอมเมนต์</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))

CH = {
    1: [("🟥 นาที 8 · โยโรใบแดง", 2, "red", 0), ("เหลือ 10 คน", 3, "", 0)],
    2: [("⚽ 10' ซโซบอสไล", 2, "", 0), ("⚽ 13' วิทซ์", 3, "", 0), ("2 ประตูใน 5 นาที", 4, "red", 0)],
    3: [("⚽ 66' โงมูฮา", 0, "", 0), ("⚽ 82' มูญอซ", 1, "", 0), ("4 - 0", 2, "red big", 0)],
    4: [("แมนยู · 8 แต้ม / 10 นัด", 0, "", 0), ("อันดับ 18", 1, "red", 0), ("ห่างบ๊วย 1 แต้ม", 2, "", 0), ("ลิเวอร์พูล · 18 แต้ม", 3, "", 0)],
    6: [("😭 แฟนแมนยู", 0, "", 0), ("4-0 แฟนลิเวอร์พูล", 1, "red", 0), ("👍 ไลก์ + แชร์", 2, "", 0)],
}
chips, chip_data = [], []
for i, lst in CH.items():
    inner = ""
    for j, (t, k, cls, d) in enumerate(lst):
        inner += f'<div class="chip {cls}" id="c{i}_{j}" style="opacity:0">{t}</div>'
        chip_data.append(dict(i=i, j=j, k=k, d=d))
    chips.append(f'<div class="cg" id="cg{i}">{inner}</div>')

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, LIP=LIP, CHIPS=chip_data)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%STAGE%%": STAGE, "%%TAGS%%": tags_html, "%%CHIPS%%": "".join(chips),
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
shutil.copy(HERE / "motion133.js", V / "motion133.js")
shutil.copy(HERE.parent / "110-bank-down-7" / "video" / "hyperframes.json", V / "hyperframes.json")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
for i in range(N):
    print(i, SC[i], "->", SCE[i], SYNC[i])
