"""สร้าง video/index.html ของตอน 076 — แผนที่ดาวเทียมยะลา + หมุด 8 จุด + การ์ดลอยบนแผนที่ + ลายน้ำช่อง
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav, NN.json จาก make_voice_el.py)
  เขียน video/cues.json ให้ make_sfx.py ใช้ด้วย"""
import json, re, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
WORLDLINE = (V / "world-line.txt").read_text()
N = 7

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
at = lambda i, f: SC[i] + f * (SCE[i] - SC[i])

# เวลาจริงของคำในเสียงพากย์ (จากเวลาตัวอักษรของ ElevenLabs)
CHARS = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]


def kw(i, word, k=0):
    s = "".join(c["w"] for c in CHARS[i])
    idx = s.find(word)
    assert idx >= 0, (i, word)
    return round(LINES[i]["start"] + CHARS[i][idx]["t"] * (1 / timing["tempo"]), 3)


TAGS = ["10 พ.ย. 69 · <r>ยะลา 8 จุด</r>", "จุดหนักสุด: <r>อบต.ยะลา</r>", "<r>ทั้ง 5 คน</r> ปลอดภัย", "อีก <r>7 จุด</r> ทั่ว 5 อำเภอ",
        "เป้าหมาย: <r>ของส่วนรวม</r>", "11 พ.ย. <r>ลามสงขลา-สตูล</r>", "ไฟใต้ <r>จะจบไหม?</r>"]

mx = lambda lon: round((lon + 180) * 10, 2)
my = lambda lat: round((90 - lat) * 10, 2)
INK = "#1E1E24"
EMO = "Kanit, 'Segoe UI Emoji'"
# กล้อง: lon, lat, k, y บนจอของจุดกลาง
OV = (101.19, 6.43, 130, 1200)
CAM = [OV, (101.29, 6.50, 300, 1200), (101.29, 6.50, 300, 1200), OV, OV, (100.6, 6.75, 48, 1200), (101.0, 5.0, 14, 1150)]
HOOKCAM = (101.22, 6.45, 175, 1200)


def cam_xy(c):
    lon, lat, k, py = c
    return [round(540 - mx(lon) * k, 1), round(py - my(lat) * k, 1), k]


# หมุด: id, lon, lat, ป้าย, label dx, dy (หน่วยจอ/1.1), เวลาโผล่, เวลาหาย, เวลาป้ายขึ้น, เวลาป้ายลง
hook_pop = lambda k: round(0.12 + 0.07 * k, 2)
Y8 = [("tasap1", 101.27, 6.58, "🔥 ท่าสาป", 150, -20, kw(3, "เผายาง")),
      ("tasap2", 101.25, 6.60, "📶 ท่าสาป", -150, -10, kw(3, "เสาสัญญาณ")),
      ("obt", 101.29, 6.50, "💥 อบต.ยะลา", 165, 0, SC[1] + 0.9),
      ("tanoh", 101.20, 6.33, "🔥 บันนังสตา", -170, -10, kw(3, "เผายาง") + 0.35),
      ("bns", 101.26, 6.26, "🎥 บันนังสตา", 170, 0, kw(3, "กล้อง") + 0.3),
      ("krong", 101.33, 6.43, "📶 กรงปินัง", 155, 0, kw(3, "เสาสัญญาณ") + 0.35),
      ("yaha", 101.13, 6.49, "🎥 ยะหา", -115, 0, kw(3, "กล้อง")),
      ("kabang", 101.03, 6.30, "🔥 กาบัง", 0, 50, kw(3, "เผายาง") + 0.7)]
PINS = []
for k, (pid, lon, lat, lab, dx, dy, lon_t) in enumerate(Y8):
    PINS.append(dict(id=pid, lon=lon, lat=lat, label=lab, dx=dx, dy=dy, show=hook_pop(k), hide=SC[6] + 0.3, lon_t=lon_t, loff=SC[5]))
SPREAD = [("chana", 100.73, 6.92), ("sadao", 100.42, 6.64), ("namom", 100.55, 6.97), ("khuan", 100.0, 6.9), ("thungwa", 99.8, 7.08)]
t_sk, t_st = kw(5, "สงขลา"), kw(5, "สตูล")
for k, (pid, lon, lat) in enumerate(SPREAD):
    PINS.append(dict(id=pid, lon=lon, lat=lat, label="", dx=0, dy=0, show=round((t_sk if k < 3 else t_st) + 0.15 * (k % 3), 2), hide=SC[6] + 0.3, lon_t=None, loff=None))
PINS += [dict(id="lsk", lon=100.55, lat=6.97, label="สงขลา", dx=0, dy=-62, show=t_sk, hide=SC[6] + 0.3, lon_t=t_sk, loff=SC[6] + 0.3, dot=False),
         dict(id="lst", lon=99.9, lat=6.99, label="สตูล", dx=0, dy=-62, show=t_st, hide=SC[6] + 0.3, lon_t=t_st, loff=SC[6] + 0.3, dot=False),
         dict(id="yala", lon=101.28, lat=6.54, label="ยะลา", dx=0, dy=58, show=SC[6] + 0.9, hide=TOTAL + 1, lon_t=SC[6] + 0.9, loff=TOTAL + 1),
         dict(id="my", lon=101.69, lat=3.14, label="มาเลเซีย", dx=0, dy=-62, show=SC[6] + 1.2, hide=TOTAL + 1, lon_t=SC[6] + 1.2, loff=TOTAL + 1)]

# เส้นประแดงลามจากยะลา -> สงขลา, สตูล
YC = (101.28, 6.52)
SPREAD_D = f"M{mx(YC[0])},{my(YC[1])} L{mx(100.6)},{my(6.92)} M{mx(YC[0])},{my(YC[1])} L{mx(99.92)},{my(7.0)}"


def txt(x, y, s, size=44, col="#fff", idn="", anchor="middle"):
    t = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{col}" text-anchor="{anchor}" font-family="{EMO}" stroke="{INK}" stroke-width="{size*0.28:.1f}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
    return f'<g id="{idn}">{t}</g>' if idn else t


def W(idn, inner):
    return f'<g id="{idn}">{inner}</g>' if idn else inner


def emo(x, y, s, size=90, idn=""):
    return W(idn, f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" font-family="\'Segoe UI Emoji\'">{s}</text>')


def box(x, y, w, h, big, small, col, idn, bigsize=88):
    return W(idn, f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#fff" stroke="{col}" stroke-width="10"/>'
             f'<text x="{x+w/2}" y="{y+h*0.55}" font-size="{bigsize}" font-weight="800" fill="{col}" text-anchor="middle" font-family="{EMO}">{big}</text>'
             f'<text x="{x+w/2}" y="{y+h-28}" font-size="40" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{small}</text>')


def hooded(x, y, s=1.0):
    """คนร้ายชุดดำคลุมหน้า (เงาดำ ขอบขาว ไม่มีรายละเอียดรุนแรง)"""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-62,150 Q-60,40 0,34 Q60,40 62,150Z" fill="#15161b" stroke="#fff" stroke-width="6"/>'
            f'<circle cx="0" cy="-10" r="44" fill="#15161b" stroke="#fff" stroke-width="6"/><rect x="-28" y="-22" width="56" height="16" rx="8" fill="#e8e2d0"/>'
            f'<circle cx="-12" cy="-14" r="5" fill="#15161b"/><circle cx="12" cy="-14" r="5" fill="#15161b"/></g>')


def person(x, y, s=1.0):
    """เจ้าหน้าที่ถูกมัดมือ: ตัวสีฟ้า มีเชือกเหลืองคาดมือ"""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46,120 Q-44,30 0,26 Q44,30 46,120Z" fill="#2f7fd0" stroke="#fff" stroke-width="6"/>'
            f'<circle cx="0" cy="-8" r="32" fill="#f2c79b" stroke="#fff" stroke-width="6"/>'
            f'<rect x="-40" y="74" width="80" height="18" rx="8" fill="#ffd23f" stroke="{INK}" stroke-width="4"/></g>')


VIG = {
    1: txt(480, 64, "อบต.ยะลา · 21:03 น.", 54, "#fff", "v1h")
       + W("v1a", f'<rect x="20" y="105" width="440" height="250" rx="22" fill="#31343d" stroke="#fff" stroke-width="6"/>'
           + hooded(120, 190, 0.9) + hooded(240, 180, 1.0) + hooded(360, 190, 0.9) + txt(240, 340, "ชุดดำ ~20 คน มีปืน", 40, "#ffd23f"))
       + W("v1b", f'<rect x="500" y="105" width="440" height="250" rx="22" fill="#31343d" stroke="#fff" stroke-width="6"/>'
           + "".join(person(560 + k * 80, 195, 0.85) for k in range(5)) + txt(720, 340, "จับมัดมือ 5 คน", 40, "#ffd23f"))
       + W("v1c", f'<rect x="20" y="385" width="920" height="130" rx="22" fill="#31343d" stroke="#ff4b3a" stroke-width="6"/>'
           + emo(95, 480, "💣", 80) + txt(190, 470, "→", 60, "#ff4b3a"))
       + "".join(emo(320 + k * 170, 482, e, 82, f"v1v{k}") for k, e in enumerate(["🏢", "🚒", "🚛", "🚑"]))
       + "".join(emo(355 + k * 170, 505, "🔥", 52, f"v1f{k}") for k in range(4)),
    3: txt(480, 64, "อีก 7 จุด · 5 อำเภอ", 56, "#fff", "v3h")
       + box(20, 110, 290, 300, "🔥3", "เผายางบนถนน", "#ff7a1a", "v3a", 110)
       + box(335, 110, 290, 300, "📶2", "เผาเสาสัญญาณ", "#2f9fe0", "v3b", 110)
       + box(650, 110, 290, 300, "🎥2", "ทำลายกล้อง", "#e0243a", "v3c", 110),
    4: txt(480, 64, "เจ้าหน้าที่ชี้: หลายจุดเล็ง…", 54, "#fff", "v4h")
       + box(40, 110, 420, 320, "📶⚡", "สาธารณูปโภค", "#2f9fe0", "v4a", 120)
       + box(500, 110, 420, 320, "🏛️🚒", "ทรัพย์สินของรัฐ", "#e0243a", "v4b", 120)
       + txt(480, 495, "ไม่ใช่แค่ยิงปะทะ แต่ทำให้ระบบล่ม", 42, "#ffd23f", "v4k"),
    5: txt(480, 64, "11 พ.ย. ลามสงขลา–สตูล", 56, "#fff", "v5h")
       + box(20, 110, 290, 300, "⚡5", "เสาไฟสงขลา", "#ff7a1a", "v5a", 110)
       + box(335, 110, 290, 300, "🚐", "รถตู้นักเรียนสตูล", "#2f9fe0", "v5b", 120)
       + box(650, 110, 290, 300, "3", "เด็กบาดเจ็บ", "#e0243a", "v5c", 130),
    6: txt(480, 64, "🤝 มาเลเซียตั้งคนกลางเจรจาคนใหม่", 46, "#fff", "v6h")
       + W("v6a", f'<rect x="40" y="110" width="880" height="120" rx="22" fill="#fff" stroke="{INK}" stroke-width="8"/>'
           f'<text x="480" y="190" font-size="50" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">นายกฯ: <tspan fill="#2f9fe0">คุย</tspan> + <tspan fill="#e0243a">ปราบ</tspan> ไปพร้อมกัน</text>')
       + txt(480, 360, "ไฟใต้ จะจบได้จริงไหม?", 84, "#ffd23f", "v6q")
       + W("v6k", f'<rect x="330" y="420" width="300" height="80" rx="40" fill="#e0243a" stroke="#fff" stroke-width="6"/>'
           f'<text x="480" y="475" font-size="42" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit">แจ้งเหตุ 1341</text>'),
}
VGS = "\n".join(f'<div id="vg{i}" class="vg"><svg viewBox="0 0 960 520" width="960" height="520">{VIG[i]}</svg></div>' for i in VIG)

# คิวเผยชิ้นย่อยในการ์ด: selector, เวลา, แบบ
REV = [("#v1h", at(1, 0.05), "pop"), ("#v1a", kw(1, "ชุดดำ") - 0.1, "pop"), ("#v1b", kw(1, "มัดมือ") - 0.1, "pop"),
       ("#v1c", kw(1, "วางระเบิด") - 0.1, "fade"),
       ("#v1v0,#v1f0", kw(1, "อาคาร"), "pop"), ("#v1v1,#v1f1", kw(1, "รถดับเพลิง"), "pop"), ("#v1v2,#v1f2", kw(1, "รถขยะ"), "pop"), ("#v1v3,#v1f3", kw(1, "รถกู้ชีพ"), "pop"),
       ("#v3h", at(3, 0.05), "pop"), ("#v3a", kw(3, "เผายาง"), "pop"), ("#v3b", kw(3, "เสาสัญญาณ"), "pop"), ("#v3c", kw(3, "กล้อง"), "pop"),
       ("#v4h", at(4, 0.05), "pop"), ("#v4a", kw(4, "สาธารณูปโภค"), "pop"), ("#v4b", kw(4, "ทรัพย์สิน"), "pop"), ("#v4k", kw(4, "ทรัพย์สิน") + 1.0, "fade"),
       ("#v5h", at(5, 0.05), "pop"), ("#v5a", kw(5, "สงขลา"), "pop"), ("#v5b", kw(5, "รถตู้"), "pop"), ("#v5c", kw(5, "สามคน"), "pop"),
       ("#v6h", at(6, 0.05), "pop"), ("#v6a", kw(6, "นายก"), "pop"), ("#v6q", kw(6, "คุณคิดว่า"), "pop"), ("#v6k", kw(6, "คอมเมนต์"), "pop")]
# ระเบิดบนแผนที่: เวลา, lon, lat, scale
BOOMS = [[kw(1, "วางระเบิด"), 101.29, 6.50, 1.0], [kw(5, "สงขลา") + 0.1, 100.73, 6.92, 0.8], [kw(5, "สงขลา") + 0.4, 100.42, 6.64, 0.8],
         [kw(5, "สตูล") + 0.1, 100.0, 6.9, 0.8], [kw(5, "รถตู้"), 99.8, 7.08, 1.0]]
STAMPS = [["st1", "ok", "ทั้ง 5 คน ปลอดภัย", kw(2, "ปลอดภัย") - 0.15], ["st2", "ok", "ไม่มีรายงานคนเจ็บ/ตาย", kw(2, "ไม่มีรายงาน")]]

pin_html = ""
for p in PINS:
    lab = p["label"]
    wlab = len(re.sub(r"[ัิ-ฺ็-๎]", "", lab)) * 25 + 44
    dot = p.get("dot", True)
    dotsvg = '<circle class="pdot" r="16" fill="#e0243a" stroke="#fff" stroke-width="5"/>' if dot else ""
    labsvg = ""
    if lab:
        cx, cy = p["dx"], p["dy"]
        labsvg = (f'<g class="plab" opacity="0"><rect x="{cx - wlab/2}" y="{cy - 27}" width="{wlab}" height="54" rx="27" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                  f'<text x="{cx}" y="{cy + 12}" font-size="32" font-weight="800" fill="{INK}" text-anchor="middle" font-family="{EMO}">{lab}</text></g>')
    pin_html += f'<g id="pin_{p["id"]}" transform="translate({mx(p["lon"])},{my(p["lat"])})"><g class="pi" style="opacity:0">{dotsvg}{labsvg}</g></g>'

tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
DATA = dict(HOOK0=cam_xy(HOOKCAM), SC=SC, SCE=SCE, CAM=[cam_xy(c) for c in CAM], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL,
            PINS=[[p["id"], p["show"], p["hide"], p["lon_t"] if p["label"] else None, p["loff"]] for p in PINS],
            BOOMS=[[t, mx(lon), my(lat), s] for t, lon, lat, s in BOOMS], REV=REV, STAMPS=STAMPS, VGN=sorted(VIG), T_SPREAD=t_sk - 0.3)
cues = dict(SC=SC, SCE=SCE, TOTAL=TOTAL, hook_pops=[hook_pop(k) for k in range(8)], booms=[b[0] for b in BOOMS], rev=[[r[0], r[1]] for r in REV],
            stamps=[s[3] for s in STAMPS], labels=sorted({round(p["lon_t"], 2) for p in PINS[:8] if p["id"] != "obt"}))
(V / "cues.json").write_text(json.dumps(cues, ensure_ascii=False), encoding="utf-8")

SM = (98.9, 102.4, 5.0, 8.0)
south = (f'<image id="smap" href="assets/south-map.jpg" x="{mx(SM[0])}" y="{my(SM[3])}" width="{(SM[1]-SM[0])*10:.2f}" height="{(SM[3]-SM[2])*10:.2f}" '
         f'preserveAspectRatio="none" mask="url(#smask)" style="filter: brightness(1.15) saturate(1.15)" />')
fx, fy = 0.3 / (SM[1] - SM[0]), 0.3 / (SM[3] - SM[2])  # ขอบจาง 0.3 องศา
south = (f'<defs><linearGradient id="sgx" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="{fx:.3f}" stop-color="#fff"/>'
         f'<stop offset="{1-fx:.3f}" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="sgy" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="{fy:.3f}" stop-color="#fff"/>'
         f'<stop offset="{1-fy:.3f}" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
         f'<mask id="smask" maskUnits="userSpaceOnUse" x="{mx(SM[0])}" y="{my(SM[3])}" width="{(SM[1]-SM[0])*10:.2f}" height="{(SM[3]-SM[2])*10:.2f}">'
         f'<rect x="{mx(SM[0])}" y="{my(SM[3])}" width="{(SM[1]-SM[0])*10:.2f}" height="{(SM[3]-SM[2])*10:.2f}" fill="url(#sgx)"/>'
         f'<rect x="{mx(SM[0])}" y="{my(SM[3])}" width="{(SM[1]-SM[0])*10:.2f}" height="{(SM[3]-SM[2])*10:.2f}" fill="url(#sgy)" style="mix-blend-mode:multiply"/></mask></defs>') + south
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%SOUTH%%": south, "%%SPREAD%%": SPREAD_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False), "%%BOOMXY%%": "%s,%s" % (round(DATA["CAM"][0][0] + mx(101.29) * OV[2]), round(DATA["CAM"][0][1] + my(6.50) * OV[2]))}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
