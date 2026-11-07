"""สร้าง video/index.html ของตอน 104 — สารหนูแม่น้ำสาย: แผนที่โลก + เส้นเรืองแสง + ฉากโมชั่นลอยบนแผนที่ + ลายน้ำช่อง
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_gemini.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
WORLDLINE = (V / "world-line.txt").read_text()
N = 6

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

TAGS = ["ข้าวริมน้ำสาย <r>เจอสารหนู</r>", "5 พ.ย. 69 · <r>ประปาแม่สายหยุด</r>", "ต้นน้ำ <r>อยู่ในเมียนมา</r>", "ค่าสารหนู <r>ยังเกินมาตรฐาน</r>", "ไทย–เมียนมา <r>ถก 25–26 พ.ย.</r>", "แม่น้ำ <r>ไม่มีพรมแดน</r>"]

mx = lambda lon: round((lon + 180) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
INK = "#1E1E24"
# id, lon, lat, ป้าย, ฉากที่เปิด
PINS = [("ms", 99.876, 20.43, "แม่สาย (ไทย)", 1, 1), ("tk", 99.89, 20.455, "ท่าขี้เหล็ก (เมียนมา)", 1), ("up", 99.60, 20.42, "ต้นน้ำ ฝั่งเมียนมา", 2), ("bkk", 100.52, 13.75, "กรุงเทพฯ (ที่ประชุม)", 4, 1), ("ms4", 99.876, 20.43, "แม่สาย", 4), ("sr", 100.085, 20.355, "ลงแม่น้ำโขง", 5)]
# กล้อง: lon, lat, k, y ของหมุดบนวิวพอร์ต
CAM = [(99.88, 20.47, 280, 620), (99.885, 20.44, 420, 800), (99.70, 20.44, 300, 800), (99.83, 20.43, 340, 800), (100.3, 17.0, 5.5, 800), (99.98, 20.42, 260, 800)]
# เส้นสมมติ อู่ตะเภา -> ไต้หวัน ผ่านทะเลจีนใต้
BORDER = [(99.55, 20.42), (99.62, 20.40), (99.70, 20.392), (99.777, 20.408), (99.815, 20.419), (99.854, 20.435), (99.881, 20.440), (99.915, 20.431), (99.969, 20.419), (100.027, 20.408), (100.069, 20.385), (100.085, 20.362), (100.092, 20.331), (100.096, 20.30)]
MEKONG_D = "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in BORDER)


def cam_xy(i):
    lon, lat, k, py = CAM[i]
    return [round(540 - mx(lon) * k, 1), round(py + 340 - my(lat) * k, 1), k]


def vp(i, lon, lat):
    """ตำแหน่งบนจอของพิกัดเมื่อกล้องอยู่ฉาก i"""
    x, y, k = cam_xy(i)
    return [round(x + mx(lon) * k, 1), round(y + my(lat) * k, 1)]


def txt(x, y, s, size=44, col="#fff", idn="", anchor="middle"):
    t = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{size*0.28:.1f}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
    return f'<g id="{idn}">{t}</g>' if idn else t


def W(idn, inner):
    return f'<g id="{idn}">{inner}</g>' if idn else inner


def jet(x, y, s=1.0, rot=180, idn="", flame=True):
    """F-16 มุมบน หัวชี้ขึ้นก่อนหมุน (rot=180 = ดิ่งลง)"""
    fl = '<path d="M-10,150 Q0,250 10,150Z" fill="#ffb02e" stroke="#fff6" stroke-width="3"/><path d="M-6,150 Q0,205 6,150Z" fill="#fff"/>' if flame else ""
    body = ('<path d="M0,-175 L16,-120 L22,40 L16,150 L-16,150 L-22,40 L-16,-120Z" fill="#8d99a6" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-20,-20 L-150,62 L-150,92 L-22,72Z M20,-20 L150,62 L150,92 L22,72Z" fill="#7a8694" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-14,105 L-72,150 L-72,168 L-14,150Z M14,105 L72,150 L72,168 L14,150Z" fill="#7a8694" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="0" cy="-105" rx="9" ry="30" fill="#ffd23f" stroke="#fff" stroke-width="4"/>'
            '<path d="M-150,62 V100 M150,62 V100" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    return W(idn, f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{fl}{body}</g>')


def mine(x, y, date, idn):
    prongs = "".join(f'<rect x="-7" y="-78" width="14" height="22" rx="4" fill="#4a4f5a" stroke="#fff" stroke-width="4" transform="rotate({a})"/>' for a in (-50, -20, 20, 50))
    return W(idn, f'<g transform="translate({x},{y})">{prongs}<ellipse cx="0" cy="0" rx="92" ry="62" fill="#3a3f4a" stroke="#fff" stroke-width="8"/>'
             f'<ellipse cx="0" cy="-14" rx="56" ry="26" fill="#565c69"/><circle cx="0" cy="-16" r="14" fill="#e0243a" stroke="#fff" stroke-width="4"/></g>'
             + txt(x, y + 120, date, 46, "#ffd23f"))


def store(x, y, idn):
    return W(idn, f'<g transform="translate({x},{y})">'
             f'<rect x="-150" y="-110" width="300" height="190" rx="10" fill="#fff" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="-150" y="-110" width="300" height="44" fill="#1f9d55"/><rect x="-150" y="-66" width="300" height="14" fill="#ff7a1a"/><rect x="-150" y="-52" width="300" height="10" fill="#e0243a"/>'
             f'<rect x="-120" y="-20" width="110" height="100" fill="#9fd8ff" stroke="{INK}" stroke-width="6"/><rect x="20" y="-20" width="100" height="70" fill="#9fd8ff" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M-60,-110 L-30,-40 L-70,10 L-40,80 M70,-110 L40,-30 L80,40" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M-150,-110 L150,-110" stroke="{INK}" stroke-width="8"/></g>')


def target(x, y, idn):
    return W(idn, f'<g transform="translate({x},{y})"><circle r="78" fill="none" stroke="#e0243a" stroke-width="10"/><circle r="40" fill="none" stroke="#e0243a" stroke-width="8"/>'
             f'<path d="M-110,0 H-50 M50,0 H110 M0,-110 V-50 M0,50 V110" stroke="#e0243a" stroke-width="10" stroke-linecap="round"/><circle r="10" fill="#e0243a"/></g>')


def stat(x, big, small, col, idn, bs=None):
    return W(idn, f'<rect x="{x}" y="120" width="290" height="260" rx="22" fill="#fff" stroke="{col}" stroke-width="10"/>'
             f'<text x="{x+145}" y="265" font-size="{bs or (96 if len(big) < 5 else 72)}" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{big}</text>'
             f'<text x="{x+145}" y="340" font-size="42" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{small}</text>')


def gate(x, y):
    stripes = "".join(f'<rect x="{-300 + k * 80}" y="-26" width="40" height="52" fill="#e0243a"/>' for k in range(8))
    return (f'<g transform="translate({x},{y})"><rect x="-340" y="-120" width="70" height="240" rx="10" fill="#6d7480" stroke="#fff" stroke-width="7"/>'
            f'<rect x="-300" y="-26" width="640" height="52" rx="12" fill="#fff" stroke="{INK}" stroke-width="7"/>{stripes}'
            f'<rect x="-300" y="-26" width="640" height="52" rx="12" fill="none" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="-305" cy="-70" r="24" fill="#e0243a" stroke="#fff" stroke-width="6"/></g>')


VIG = {
    1: W("v1h", txt(480, 70, "ประปาแม่สาย หยุดผลิต", 58))
       + stat(20, "14,000", "NTU ขุ่นจัด", "#ff7a1a", "v1a", 66) + stat(335, "As", "เจอสารหนู", "#e0243a", "v1b") + stat(650, "14", "หมู่บ้านไม่มีน้ำ", "#2f9fe0", "v1c")
       + W("v1k", f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, "5 พ.ย. 69 · ต.แม่สาย ต.เวียงพางคำ", 46, "#ffd23f")),
    2: W("v2h", txt(480, 70, "ต้นน้ำ: รัฐฉาน เมียนมา", 58, "#fff"))
       + W("v2a", stat(20, "ทอง", "เหมืองต้นน้ำ", "#d4a017", "") + stat(335, "?", "ต้นตอจริง", "#e0243a", "") + stat(650, "รอ", "ผลสรุป", "#2f9fe0", ""))
       + W("v2b", f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, "ยังเป็นแค่ข้อสังเกต", 50, "#ffd23f")),
    3: W("v3h", txt(480, 70, "สารหนูในน้ำ (มก./ลิตร)", 56, "#ffd23f"))
       + W("v3r", stat(20, "0.284", "เคยตรวจได้", "#e0243a", "", 76) + stat(335, "0.017", "ล่าสุด 19 พ.ย.", "#ff7a1a", "", 76) + stat(650, "0.01", "มาตรฐาน WHO", "#1f9d55", "", 76))
       + W("v3k", f'<rect x="60" y="410" width="840" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, "ข้าวเกิน 16/20 · ดินเกิน 11/20", 48, "#ff4b3a")),
    4: W("v4h", txt(480, 70, "ไทย–เมียนมา ถกด่วน", 58, "#ffd23f"))
       + stat(20, "25–26", "พ.ย. ประชุม", "#2f9fe0", "v4a", 76) + stat(335, "กทม.", "ที่ประชุม", "#1f9d55", "v4b", 80) + stat(650, "+จุด", "ตรวจน้ำเมียนมา", "#ff7a1a", "v4c", 80)
       + W("v4k", txt(480, 470, "นายกฯ สั่งเร่งแก้", 60, "#fff")),
    5: W("v5r", txt(480, 160, "แม่น้ำไม่มีพรมแดน", 72, "#fff"))
       + W("v5q", txt(480, 330, "ต้นน้ำไม่หยุด ปลายน้ำรับพิษ", 62, "#7CFF4F")),
}
VGS = "\n".join(f'<div id="vg{i}" class="vg"><svg viewBox="0 0 960 520" width="960" height="520">{VIG[i]}</svg></div>' for i in VIG)

pin_html = ""
for pid, lon, lat, label, sc, *below in PINS:
    wlab = len(label) * 24 + 40
    dy = 150 if below else 0
    pin_html += (f'<g id="pin_{pid}" transform="translate({mx(lon)},{my(lat)})"><g class="pi" style="opacity:0">'
                 f'<circle class="pdot" r="16" fill="#e0243a" stroke="#fff" stroke-width="5"/>'
                 f'<g class="plab" opacity="0"><rect x="{-wlab/2}" y="{-100 + dy}" width="{wlab}" height="50" rx="25" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<text y="{-64 + dy}" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{label}</text></g></g></g>')

tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
HOOK0 = [round(540 - mx(99.88) * 6, 1), round(960 - my(20.44) * 6, 1), 6]
HOOKD = [round(540 - mx(99.88) * 300, 1), round(960 - my(20.44) * 300, 1), 300]
PULSE = [540, 960]
# ระเบิดบนแผนที่: [ฉาก, สัดส่วนเวลาในฉาก, x, y]
BOOMS = []
DATA = dict(HOOKD=HOOKD, PULSE=PULSE, HOOK0=HOOK0, SC=SC, SCE=SCE, CAM=[cam_xy(i) for i in range(N)], PINS=[[p[0], p[4]] for p in PINS], CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, BOOMS=BOOMS)

def drop(sc):
    return (f'<g transform="scale({sc})"><path d="M0,-150 C40,-90 95,-30 95,25 C95,85 50,125 0,125 C-50,125 -95,85 -95,25 C-95,-30 -40,-90 0,-150Z" fill="#7CFF4F" stroke="#fff" stroke-width="10"/>'
            f'<ellipse cx="-38" cy="10" rx="16" ry="34" fill="#fff" opacity=".55"/><text x="8" y="70" font-size="96" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">As</text></g>')
FAUCET = ('<g transform="translate(330,1290)"><path d="M-60,-40 H40 Q70,-40 70,-10 V10 H40 V-10 H-60Z" fill="#c9ced6" stroke="#1E1E24" stroke-width="6"/>'
          '<rect x="-30" y="-64" width="24" height="26" fill="#c9ced6" stroke="#1E1E24" stroke-width="5"/><rect x="-48" y="-74" width="60" height="14" rx="6" fill="#e0243a" stroke="#1E1E24" stroke-width="5"/>'
          '<path d="M55,14 q8,18 0,28 q-8,-10 0,-28Z" fill="#8a6a2a" stroke="#5a4418" stroke-width="3"/></g>')
DAMS = ("".join(f'<g id="m{k+1}">{drop(s)}</g>' for k, s in enumerate((0.6, 0.6, 0.9)))
        + '<g id="pulse" opacity="0"><circle r="60" fill="none" stroke="#7CFF4F" stroke-width="10"/><circle r="16" fill="#e0243a" stroke="#fff" stroke-width="5"/></g>'
        + '<g id="hlab" opacity="0"><rect x="250" y="1230" width="600" height="120" rx="30" fill="#fff" stroke="#e0243a" stroke-width="8"/>' + FAUCET
        + '<text x="610" y="1280" font-size="40" font-weight="800" fill="#e0243a" text-anchor="middle" font-family="Kanit">ประปาแม่สาย</text>'
        + '<text x="610" y="1328" font-size="40" font-weight="800" fill="#1E1E24" text-anchor="middle" font-family="Kanit">หยุดจ่ายน้ำ!</text></g>')
PM = json.loads((V / "maesai.json").read_text(encoding="utf-8"))[0]
PATCH = f'<image href="assets/maesai.webp" x="{mx(PM["lon0"])}" y="{my(PM["lat1"])}" width="{round((PM["lon1"] - PM["lon0"]) * 10, 3)}" height="{round((PM["lat1"] - PM["lat0"]) * 10, 3)}" preserveAspectRatio="none"/>'
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%ROBOTS%%": DAMS, "%%PATCH%%": PATCH, "%%MEKONG%%": MEKONG_D, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE, "%%PINS%%": pin_html, "%%VGS%%": VGS,
             "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
