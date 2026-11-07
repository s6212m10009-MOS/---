"""สร้าง video/index.html ของตอน 083 — แผนที่ดาวเทียมเหนือ+อีสาน + หมุด 7 ที่ + การ์ดภาพวาดวิว + ลายน้ำช่อง
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav, NN.json จาก make_voice_el.py)
  เขียน video/cues.json ให้ make_sfx.py ใช้ด้วย"""
import json, random, re, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
N = 9

rows = []
for l in (HERE / "script.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"\| (\d+) \| [\d–]+ \| (.*?) \| (.*?) \| .*\|$", l)
    if m:
        rows.append(m.group(3))
assert len(rows) == N, len(rows)


def chunk(text, limit=17):
    parts, cur = [], ""
    for w in re.findall(r"\S*\[[^\]]*\]\S*|\S+", text):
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
at = lambda i, f: SC[i] + f * (SCE[i] - SC[i])
CHARS = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]
TRIM = [l.get("trim", 0) for l in LINES]


def kw(i, word):
    s = "".join(c["w"] for c in CHARS[i])
    idx = s.find(word)
    assert idx >= 0, (i, word)
    return round(LINES[i]["start"] + max(0, CHARS[i][idx]["t"] / timing["tempo"] - TRIM[i]), 3)


mx = lambda lon: round((lon + 180) * 10, 2)
my = lambda lat: round((90 - lat) * 10, 2)
INK = "#1E1E24"
EMO = "Kanit, 'Segoe UI Emoji'"

# ที่เที่ยว: เลข, ชื่อ, จังหวัด, lon, lat, label dx, dy ตอนภาพรวม
P = [(1, "ปางอุ๋ง", "แม่ฮ่องสอน", 97.92, 19.50, 0, -58),
     (2, "ดอยอินทนนท์", "เชียงใหม่", 98.49, 18.59, 0, 60),
     (3, "ภูชี้ฟ้า", "เชียงราย", 100.45, 19.85, 0, -58),
     (4, "ดอยเสมอดาว", "น่าน", 100.75, 18.40, 100, 0),
     (5, "ภูทับเบิก", "เพชรบูรณ์", 101.08, 16.91, -125, -40),
     (6, "ภูกระดึง", "เลย", 101.85, 16.86, 0, 60),
     (7, "ทะเลบัวแดง", "อุดรธานี", 103.03, 17.18, -10, -58)]
OV = (100.45, 18.35, 14, 1220)
ZK = 85
CAM = [OV] + [(p[3], p[4], ZK, 1235) for p in P] + [OV]
HOOKCAM = (100.45, 18.35, 19, 1200)


def cam_xy(c):
    lon, lat, k, py = c
    return [round(540 - mx(lon) * k, 1), round(py - my(lat) * k, 1), k]


hook_pop = lambda k: round(0.15 + 0.3 * k, 2)
TAGS = ["หน้าหนาวนี้ <r>ต้องไป!</r>"] + [f"ที่ {p[0]} · <r>{p[2]}</r>" for p in P] + ["ไปมาแล้ว <r>กี่ที่?</r>"]


# ---------- ภาพวาดวิวในการ์ด 960x520 ----------
def W(idn, inner, extra=""):
    return f'<g id="{idn}"{extra}>{inner}</g>'


def A(inner, dx0, dy0, dx1, dy1, rot=0, ease="none"):
    """ชิ้นที่ขยับตลอดฉาก: จาก (dx0,dy0) ไป (dx1,dy1)"""
    return f'<g class="amb" data-a="{dx0},{dy0},{dx1},{dy1},{rot},{ease}">{inner}</g>'


def chip(x, y, s, col, idn, size=38):
    w = len(re.sub(r"[ัิ-ฺ็-๎]", "", s)) * size * 0.56 + 40
    return W(idn, f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{size*1.6:.0f}" rx="{size*0.8:.0f}" fill="#fff" stroke="{col}" stroke-width="6"/>'
             f'<text x="{x + w/2:.0f}" y="{y + size*1.12:.0f}" font-size="{size}" font-weight="800" fill="{INK}" text-anchor="middle" font-family="{EMO}">{s}</text>')


def title(n, name, prov):
    return (f'<g><rect x="18" y="430" width="{len(re.sub(r"[ัิ-ฺ็-๎]", "", name+prov))*29+150:.0f}" height="74" rx="37" fill="{INK}" opacity=".88"/>'
            f'<circle cx="58" cy="467" r="30" fill="#ffd23f"/><text x="58" y="481" font-size="40" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{n}</text>'
            f'<text x="102" y="482" font-size="44" font-weight="800" fill="#fff" font-family="Kanit">{name} <tspan fill="#ffd23f" font-size="34">{prov}</tspan></text></g>')


def pine(x, y, h, col="#1f4a35"):
    w = h * 0.42
    return "".join(f'<path d="M{x},{y - h + k*h*0.28} L{x - w*(0.55+k*0.22)},{y - h*0.42 + k*h*0.24} L{x + w*(0.55+k*0.22)},{y - h*0.42 + k*h*0.24}Z" fill="{col}"/>' for k in range(3)) + \
        f'<rect x="{x-3}" y="{y-h*0.1}" width="6" height="{h*0.12}" fill="#3b2a1e"/>'


def mistband(y, w=700, h=60, op=0.75):
    return f'<ellipse cx="0" cy="{y}" rx="{w/2}" ry="{h/2}" fill="#fff" opacity="{op}" filter="url(#blur)"/>'


def sky(i, c0, c1):
    return (f'<linearGradient id="sk{i}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>')


def lotus(x, y, s=1.0):
    pet = "".join(f'<ellipse cx="0" cy="-14" rx="8" ry="16" fill="{c}" transform="rotate({a})"/>' for a, c in [(-50, "#f06292"), (50, "#f06292"), (-25, "#ec407a"), (25, "#ec407a"), (0, "#f48fb1")])
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="6" rx="26" ry="8" fill="#3f8f4a"/>{pet}<circle cx="0" cy="-6" r="4" fill="#ffd23f"/></g>'


rnd = random.Random(83)
STARS = "".join(f'<circle class="tw" cx="{rnd.uniform(20,940):.0f}" cy="{rnd.uniform(15,300):.0f}" r="{rnd.choice([1.6,2.2,3,4])}" fill="#fff" data-d="{rnd.uniform(0.4,1.2):.2f}"/>' for _ in range(70))
FROST = "".join(f'<path d="M{x},520 L{x + rnd.uniform(-10,10):.0f},{rnd.uniform(400,450):.0f}" stroke="{rnd.choice(["#e8f6ff","#bfe3f5","#ffffff"])}" stroke-width="5" stroke-linecap="round"/>' for x in range(10, 960, 14))
SPARK = "".join(f'<path class="sp" d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="#fff" transform="translate({rnd.uniform(30,930):.0f},{rnd.uniform(395,500):.0f})"/>' for _ in range(16))
LOTUS = "".join(lotus(rnd.uniform(20, 940), rnd.uniform(300, 510), rnd.uniform(0.7, 1.4)) for _ in range(46))
LEAVES = "".join(A(f'<text x="{x}" y="-30" font-size="{s}" font-family="\'Segoe UI Emoji\'">🍁</text>', 0, 0, rnd.uniform(-60, 60), 620, rnd.choice([-1, 1]) * 260)
                 for x, s in [(80, 50), (230, 40), (420, 56), (610, 44), (790, 52), (880, 40), (330, 46)])

SWAP = {1: kw(1, "ป่าสน"), 2: kw(2, "ติดลบ"), 3: kw(3, "พระอาทิตย์"), 4: kw(4, "ตื่นมา"), 5: kw(5, "ทะเลหมอก"), 6: kw(6, "เดินขึ้น")}
THERMO = ('<rect x="850" y="150" width="44" height="230" rx="22" fill="#fff" stroke="#1E1E24" stroke-width="6"/>'
          '<circle cx="872" cy="390" r="40" fill="#2f9fe0" stroke="#1E1E24" stroke-width="6"/><rect id="merc" x="862" y="270" width="20" height="120" fill="#2f9fe0"/>'
          '<text x="820" y="300" font-size="72" font-weight="800" fill="#7fd6ff" text-anchor="end" font-family="Kanit" stroke="#1E1E24" stroke-width="16" paint-order="stroke">−3.5°C</text>')
OVER = {
    1: chip(26, 26, "⛰️ สวิตเซอร์แลนด์เมืองไทย", "#2f9fe0", "c1a", 34),
    2: chip(26, 26, "🏔️ หลังคาเมืองไทย", "#2f9fe0", "c2a", 34) + chip(26, 100, "⛰️ สูง 2,565 ม.", "#1E1E24", "c2p", 34)
       + W("c2f", SPARK) + W("c2t", THERMO),
    3: chip(26, 26, "☁️ ทะเลหมอก", "#f6a96b", "c3a", 34) + chip(26, 100, "🌅 ขึ้นก่อนพระอาทิตย์ขึ้น", "#e0243a", "c3b", 34),
    4: chip(26, 26, "⛺ นอนใต้ดาวเต็มฟ้า", "#7f8cff", "c4a", 34) + chip(26, 100, "☁️ ตื่นมาเจอทะเลหมอก", "#f6a96b", "c4t", 34),
    5: chip(26, 26, "🚗 ขับรถขึ้นถึงยอด", "#1f9d55", "c5a", 34),
    6: LEAVES + chip(26, 26, "📅 เปิด 1 ต.ค. – 31 พ.ค.", "#e0243a", "c6a", 32) + chip(26, 100, "🥾 เดินขึ้น ~5.5 กม.", "#7b6a4e", "c6b", 32)
       + chip(26, 174, "🍁 เมเปิลแดง", "#e0243a", "c6c", 32),
    7: W("c7l", "") + chip(26, 26, "📅 ธ.ค. – ก.พ.", "#ec407a", "c7a", 34) + chip(26, 100, "⏰ เช้า ก่อน 11 โมง", "#ec407a", "c7b", 34),
}
VIG = {}
for i, p in enumerate(P, 1):
    ph = f'<g class="kb"><image href="assets/photos/p{i}a.jpg" width="960" height="520" preserveAspectRatio="xMidYMid slice"/></g>'
    if i in SWAP:
        ph += f'<g class="kb" id="ph{i}b" opacity="0"><image href="assets/photos/p{i}b.jpg" width="960" height="520" preserveAspectRatio="xMidYMid slice"/></g>'
    VIG[i] = (f'<defs><clipPath id="cp{i}"><rect width="960" height="520" rx="30"/></clipPath>'
              '<linearGradient id="shade" x1="0" x2="0" y1="0" y2="1"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></linearGradient></defs>'
              f'<g clip-path="url(#cp{i})">{ph}<rect width="960" height="520" fill="url(#shade)"/>{OVER[i]}{title(*p[:3])}</g>'
              '<rect width="960" height="520" rx="30" fill="none" stroke="#fff" stroke-width="10"/>')
VIG[8] = ('<text x="480" y="90" font-size="70" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit" stroke="#1E1E24" stroke-width="20" paint-order="stroke">7 ที่นี้ คุณไปมาแล้ว</text>'
          + W("c8q", '<text x="480" y="300" font-size="180" font-weight="800" fill="#ffd23f" text-anchor="middle" font-family="Kanit" stroke="#1E1E24" stroke-width="30" paint-order="stroke">กี่ที่?</text>')
          + chip(40, 370, "💬 คอมเมนต์บอกหน่อย", "#2f9fe0", "c8a", 38) + chip(560, 370, "📤 แชร์ให้เพื่อน", "#e0243a", "c8b", 38))
VGS = "\n".join(f'<div id="vg{i}" class="vg{" bare" if i == 8 else ""}"><svg viewBox="0 0 960 520" width="960" height="520">{VIG[i]}</svg></div>' for i in sorted(VIG))

REV = [("#c1a", kw(1, "สวิตเซอร์"), "pop"),
       ("#c2p", kw(2, "สองพัน"), "pop"), ("#c2t", kw(2, "ติดลบ"), "pop"), ("#c2f", kw(2, "แม่คะนิ้ง"), "fade"), ("#c2a", kw(2, "หลังคา"), "pop"),
       ("#c3a", kw(3, "ทะเลหมอก"), "pop"), ("#c3b", kw(3, "พระอาทิตย์"), "pop"),
       ("#c4a", kw(4, "ใต้ดาว"), "pop"), ("#c4t", kw(4, "ทะเลหมอก"), "pop"),
       ("#c5a", kw(5, "ขับรถ"), "pop"),
       ("#c6a", kw(6, "สามสิบเอ็ด"), "pop"), ("#c6b", kw(6, "ห้ากิโล"), "pop"), ("#c6c", kw(6, "เมเปิล"), "pop"),
       ("#c7l", kw(7, "บัวบาน") - 0.2, "fade"), ("#c7a", kw(7, "ธันวา"), "pop"), ("#c7b", kw(7, "สิบเอ็ดโมง"), "pop"),
       ("#c8q", kw(8, "กี่ที่"), "pop"), ("#c8a", kw(8, "คอมเมนต์"), "pop"), ("#c8b", kw(8, "แชร์"), "pop")]
SPARKS = [kw(2, "แม่คะนิ้ง"), kw(7, "บัวบาน")]

pin_html = ""
for n, name, prov, lon, lat, dx, dy in P:
    wlab = len(re.sub(r"[ัิ-ฺ็-๎]", "", prov)) * 25 + 44
    pin_html += (f'<g id="pin{n}" transform="translate({mx(lon)},{my(lat)})"><g class="pi" style="opacity:0">'
                 f'<circle class="pring" r="30" fill="none" stroke="#ffd23f" stroke-width="6" opacity="0"/>'
                 f'<g class="pdot"><circle r="27" fill="#ffd23f" stroke="#fff" stroke-width="5"/><text y="12" font-size="34" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{n}</text></g>'
                 f'<g class="plab" opacity="0"><rect x="{dx - wlab/2}" y="{dy - 25}" width="{wlab}" height="50" rx="25" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="{dx}" y="{dy + 11}" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{prov}</text></g></g></g>')
# เส้นเขตประเทศ + จังหวัด (make_borders.py) + จังหวัดที่ไฮไลต์ทีละฉาก
BD = json.loads((V / "borders.json").read_text(encoding="utf-8"))
EN = {1: "Mae Hong Son", 2: "Chiang Mai", 3: "Chiang Rai", 4: "Nan", 5: "Phetchabun", 6: "Loei", 7: "Udon Thani"}
byname = {p["name"]: p["d"] for p in BD["prov"]}
NS = 'fill="none" vector-effect="non-scaling-stroke" stroke-linejoin="round"'
allprov = " ".join(p["d"] for p in BD["prov"])
border_html = (f'<path d="{allprov}" {NS} stroke="#fff" stroke-opacity=".7" stroke-width="2" stroke-dasharray="7 5"/>'
               + "".join(f'<path id="pv{n}" d="{byname[e]}" vector-effect="non-scaling-stroke" stroke-linejoin="round" fill="#ffd23f" fill-opacity="0" '
                         f'stroke="#ffd23f" stroke-width="4" stroke-opacity="0"/>' for n, e in EN.items())
               + f'<path d="{BD["country"]}" {NS} stroke="#000" stroke-opacity=".55" stroke-width="7"/>'
               + f'<path d="{BD["country"]}" {NS} stroke="#ff8a3d" stroke-width="3.2"/>')
CL = [("เมียนมา", 98.1, 16.6), ("ลาว", 102.0, 19.6)]
for name, lon, lat in CL:
    pin_html += (f'<g transform="translate({mx(lon)},{my(lat)})"><g class="pi cl">'
                 f'<text font-size="40" font-weight="800" fill="#ffd9b8" text-anchor="middle" font-family="Kanit" stroke="#1E1E24" stroke-width="10" paint-order="stroke" letter-spacing="4">{name}</text></g></g>')
ROUTE = "M" + " L".join(f"{mx(p[3])},{my(p[4])}" for p in P)
SEGS = [f"M{mx(a[3])},{my(a[4])} L{mx(b[3])},{my(b[4])}" for a, b in zip(P, P[1:])]
route_html = "".join(f'<path class="seg" id="seg{k}" d="{d}" fill="none" stroke="#ffd23f" stroke-width="5" stroke-linecap="round" opacity="0" '
                     f'stroke-dasharray="12 9" vector-effect="non-scaling-stroke"/>' for k, d in enumerate(SEGS))

tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
DATA = dict(HOOK0=cam_xy(HOOKCAM), SC=SC, SCE=SCE, CAM=[cam_xy(c) for c in CAM], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL,
            POPS=[hook_pop(k) for k in range(7)], REV=REV, VGN=sorted(VIG), MIST=[1, 3, 4, 5], SPARKS=SPARKS, SWAP=SWAP,
            T_PINK=kw(0, "ทะเลสีชมพู"), T_SAVE=kw(0, "กดบันทึก"))
cues = dict(SC=SC, SCE=SCE, TOTAL=TOTAL, hook_pops=DATA["POPS"], rev=[[r[0], r[1]] for r in REV], sparks=SPARKS,
            t_pink=DATA["T_PINK"], t_save=DATA["T_SAVE"], t_q=kw(8, "กี่ที่"))
(V / "cues.json").write_text(json.dumps(cues, ensure_ascii=False), encoding="utf-8")

SM = (97.3, 103.8, 16.2, 20.6)
mw, mh = (SM[1] - SM[0]) * 10, (SM[3] - SM[2]) * 10
fx, fy = 0.35 / (SM[1] - SM[0]), 0.35 / (SM[3] - SM[2])
north = (f'<defs><linearGradient id="sgx" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="{fx:.3f}" stop-color="#fff"/>'
         f'<stop offset="{1-fx:.3f}" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="sgy" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="{fy:.3f}" stop-color="#fff"/>'
         f'<stop offset="{1-fy:.3f}" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
         f'<mask id="smask" maskUnits="userSpaceOnUse" x="{mx(SM[0])}" y="{my(SM[3])}" width="{mw:.2f}" height="{mh:.2f}">'
         f'<rect x="{mx(SM[0])}" y="{my(SM[3])}" width="{mw:.2f}" height="{mh:.2f}" fill="url(#sgx)"/>'
         f'<rect x="{mx(SM[0])}" y="{my(SM[3])}" width="{mw:.2f}" height="{mh:.2f}" fill="url(#sgy)" style="mix-blend-mode:multiply"/></mask></defs>'
         f'<image id="smap" href="assets/north-map.jpg" x="{mx(SM[0])}" y="{my(SM[3])}" width="{mw:.2f}" height="{mh:.2f}" '
         f'preserveAspectRatio="none" mask="url(#smask)" style="filter: brightness(1.2) saturate(1.25)" />')
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%NORTH%%": north, "%%ROUTE%%": border_html + route_html, "%%TOTAL%%": f"{TOTAL}", "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i, SC[i], "→", SCE[i])
