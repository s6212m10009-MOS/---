"""ตอน 132 เงินของคุณหายไปไหน สิ้นเดือน — แนวเล่าเรื่อง จิบิหัวโต: นุ่น (นางเอก) เอ็ม (เพื่อน) น้องรู้บ้าง (มาสคอตเล่าเรื่อง ปากขยับตามเสียง)
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py) -> video/index.html"""
import json, re, shutil, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
from chars132 import woman20, man20, host

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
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


# ---------- ซับ + ซองเสียงสำหรับปากมาสคอต ----------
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


# ---------- ฉากหลัง ----------
def tx(x, y, s, size, col="#fff", w=800, anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{size // 7}" paint-order="stroke">{s}</text>'


def rect(x, y, w, h, fill, r=0, sw=5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'


def emoji(x, y, e, size=150):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle">{e}</text>'


def windows(x0, y0, cols, rows, dx=110, dy=130, w=70, h=90, col="#bfe3ff"):
    return "".join(rect(x0 + c * dx, y0 + r * dy, w, h, col, 8, 4) for c in range(cols) for r in range(rows))


def ground(col, stripe=None):
    g = f'<rect y="1130" width="1080" height="790" fill="{col}"/><path d="M0,1130 H1080" stroke="{INK}" stroke-width="6"/>'
    if stripe:
        g += "".join(f'<rect x="{x}" y="1560" width="120" height="16" fill="{stripe}"/>' for x in range(20, 1080, 220))
    return g


def sky(c1, c2, gid):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<rect width="1080" height="1130" fill="url(#{gid})"/>')


def bg0():   # ห้องนอนกลางคืน ม่วง
    return (sky("#2f2a5c", "#5a4a8a", "g0") + '<circle cx="180" cy="520" r="90" fill="#fff3b0" stroke="#3a2a22" stroke-width="5"/>'
            + rect(60, 640, 360, 420, "#26204a", 18) + rect(80, 660, 150, 380, "#35508a", 10, 4) + rect(240, 660, 150, 380, "#35508a", 10, 4)
            + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x, y in [(520, 420), (700, 520), (880, 380), (600, 600), (960, 640)])
            + ground("#4a3d78"))


def bg1():   # หน้าตึกที่ทำงาน
    return (sky("#7cc4f2", "#d8f0ff", "g1") + '<circle cx="940" cy="460" r="70" fill="#fff3b0" stroke="#3a2a22" stroke-width="5"/>'
            + rect(-20, 470, 700, 660, "#e8b07a", 0) + windows(30, 540, 5, 3) + rect(250, 940, 160, 190, "#6b4a33", 10)
            + rect(110, 400, 440, 72, "#ffd23f", 14) + tx(330, 456, "ที่ทำงาน", 56, "#1e1e24")
            + rect(700, 600, 400, 530, "#a9b8e0", 0) + windows(730, 650, 3, 3, 120, 140) + ground("#b9b2a6", "#fff"))


def bg2():   # ร้านอาหาร / เดลิเวอรี่
    awning = "".join(f'<path d="M{x},600 h90 l-8,90 q-37,26 -74,0Z" fill="{"#e0243a" if k % 2 == 0 else "#fff6e8"}" stroke="#3a2a22" stroke-width="4"/>' for k, x in enumerate(range(10, 700, 90)))
    return (sky("#ffb36b", "#ffe9c2", "g2") + rect(-10, 560, 780, 570, "#6b4a33", 0) + rect(20, 700, 720, 380, "#f6ead2", 0, 4) + awning
            + rect(190, 470, 380, 90, "#ffd23f", 16) + tx(380, 540, "ร้านข้าวแกง", 56, "#1e1e24")
            + emoji(140, 900, "🍛", 130) + emoji(330, 900, "🍜", 130) + emoji(520, 900, "🍢", 130) + emoji(690, 900, "🥗", 120)
            + emoji(960, 1090, "🛵", 230) + ground("#b9b2a6", "#fff"))


def bg3():   # ห้างลดราคา
    stars = "".join(f'<text x="{x}" y="{y}" font-size="60" text-anchor="middle">⭐</text>' for x, y in [(130, 560), (950, 560), (80, 700), (1000, 700)])
    return (sky("#ff8fb8", "#ffd9ec", "g3") + rect(-20, 430, 1120, 700, "#fff0f6", 0) + rect(110, 450, 860, 170, "#e0243a", 24)
            + tx(540, 575, "SALE 70%", 120, "#ffd23f") + stars + rect(110, 680, 330, 430, "#cfe8ff", 10) + rect(640, 680, 330, 430, "#cfe8ff", 10)
            + emoji(270, 1000, "🛍️", 200) + emoji(810, 1000, "🛍️", 200) + rect(430, 700, 220, 90, "#6ec8ff", 14) + tx(540, 770, "AC", 56, "#fff")
            + ground("#c9c3d8"))


def bg4():   # ห้องนอนกลางคืน สีหม่น + บัตรเครดิต
    card = (f'<g id="card4" opacity="0"><g transform="translate(700,640) rotate(-10)">{rect(-190, -120, 380, 240, "#2a3b8f", 26, 7)}'
            f'{rect(-190, -70, 380, 50, "#111", 0, 0)}<rect x="-150" y="30" width="80" height="56" rx="10" fill="#ffd23f" stroke="#3a2a22" stroke-width="4"/>'
            f'{tx(60, 80, "•••• 1234", 40, "#fff")}</g></g>')
    return (sky("#171a3c", "#2a3470", "g4") + '<circle cx="860" cy="470" r="80" fill="#e8e0b0" stroke="#3a2a22" stroke-width="5"/>'
            + rect(40, 720, 420, 410, "#3a2f6b", 18) + rect(40, 700, 420, 110, "#e8e0f8", 26) + card + ground("#2a2548"))


def bg5():   # เช้าวันใหม่
    return (sky("#ffd98a", "#fff3d0", "g5") + '<circle cx="540" cy="760" r="170" fill="#ffb23f" stroke="#3a2a22" stroke-width="6"/>'
            + "".join(f'<path d="M540,760 l{round(260 * np.cos(a))},{round(260 * np.sin(a))}" stroke="#ffb23f" stroke-width="12" stroke-linecap="round"/>' for a in np.linspace(3.5, 5.9, 8))
            + '<path d="M-20,1130 Q200,900 420,1060 Q640,880 840,1040 Q980,960 1100,1060 V1130Z" fill="#8fd5a6" stroke="#3a2a22" stroke-width="5"/>'
            + ground("#b9d99a"))


STAGE = ('<svg id="stage" viewBox="0 0 1080 1920" width="1080" height="1920">'
         + "".join(f'<g id="bg{i}" opacity="{1 if i == 0 else 0}">{f()}</g>' for i, f in enumerate([bg0, bg1, bg2, bg3, bg4, bg5]))
         + f'<g id="who-m" opacity="0">{man20("m", 1350, 1190, 1.0, True)}</g>'
         + f'<g id="who-w">{woman20("w", 300, 1190, 1.45, True)}</g>'
         + f'<g id="who-k">{host("k", 930, 1190, 0.78, True)}</g>'
         + '<rect width="1080" height="1920" fill="none"/></svg>')

TAGS = ["<r>เงินหายไปไหน?</r>", "วันที่ 1 · <r>ตัดเงียบๆ</r>", "สัปดาห์แรก · <r>ค่าส่ง</r>", "กลางเดือน · <r>ของลด</r>", "วันที่ 25 · <r>รูใหญ่สุด</r>", "นุ่น · <r>เริ่มอุดรู</r>", "ลองดู · <r>แอปคุณ</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))

CH = {  # ซีน: [(ข้อความ, ท่อนซับที่ปรากฏ, สไตล์, หน่วงวินาที)]
    1: [("📺 แอปดูหนัง", 2, "", 0), ("🎵 แอปเพลง", 2, "", 0.4), ("☁️ ที่เก็บรูป", 2, "", 0.8), ("−฿350 / เดือน", 3, "red", 0)],
    2: [("🛵 ค่าส่ง+บริการ", 1, "", 0), ("🧾 เกือบ ฿900 / เดือน", 2, "red", 0), ("🏦 ค่าโอนข้ามธนาคาร", 3, "", 0)],
    3: [("🛍️ ซื้อ 2 แถม 1", 1, "", 0), ("📱 ผ่อน 0% ที่ไม่ฟรี", 2, "", 0), ("❄️ แอร์เปิดทิ้ง", 3, "red", 0)],
    4: [("รูใหญ่สุด!", 0, "red big", 0.3), ("💳 จ่ายแค่ขั้นต่ำ", 1, "", 0), ("📈 ดอกเบี้ย 16%/ปี", 2, "red", 0)],
    5: [("รวมรั่ว ≈ ฿5,000", 0, "red big", 0.2), ("✂️ ยกเลิก 3 รายการ", 2, "", 0), ("📲 ใช้พร้อมเพย์", 2, "", 0.5), ("📝 จดก่อนเข้าร้าน", 3, "", 0)],
    6: [("💬 คอมเมนต์ เจอกี่ข้อ", 1, "", 0), ("📌 กดเซฟไว้", 2, "red", 0)],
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
shutil.copy(HERE / "motion132.js", V / "motion132.js")
shutil.copy(HERE.parent / "110-bank-down-7" / "video" / "hyperframes.json", V / "hyperframes.json")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
for i in range(N):
    print(i, SC[i], "->", SCE[i], SYNC[i])
