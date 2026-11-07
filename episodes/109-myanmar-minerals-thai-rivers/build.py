"""สร้าง video/index.html ของตอน 109 — แร่เมียนมาผ่านไทยไปจีน พิษลงแม่น้ำไทย
แผนที่ดาวเทียมจริง (p0 ไทย z8 + p1–p3 ซูม z12) กล้อง keyframe (lon, lat, k) + เส้นทางรถแร่ + แม่น้ำ 6 สาย
  python build.py   (ต้องมี video/timing_gm.json + audio_gm/NN.json, NN_t.wav จาก make_voice_el.py)
  เขียน video/cues.json ให้ make_sfx.py ใช้ด้วย"""
import json, re, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES, TEMPO = timing["total"], timing["lines"], timing["tempo"]
WORLDLINE = (V / "world-line.txt").read_text()
N = 6
INK = "#1E1E24"

rows = []
for l in (HERE / "script.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"\| (\d+) \| [\d–]+ \| (.*?) \| (.*?) \| .*\|$", l)
    if m:
        rows.append(m.group(3))
assert len(rows) == N, len(rows)

# ---------- เวลาคำพูด (จากเวลาตัวอักษรของ ElevenLabs) ----------
CH = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]


def kw(i, word, after=None):
    s = "".join(c["w"] for c in CH[i])
    p0 = s.index(after) + len(after) if after else 0
    p = s.index(word, p0)
    return round(LINES[i]["start"] + CH[i][p]["t"] / TEMPO, 2)


# ---------- คำบรรยาย ----------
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
at = lambda i, f: round(SC[i] + f * (SCE[i] - SC[i]), 2)

TAGS = ["สื่อนอกแฉ <r>แร่ผ่านไทย ไปจีน</r>", "ม.ค.–ก.ย. 68 · <r>นำเข้าพุ่ง 2 เท่า</r>", "เส้นทาง <r>แร่จากเมียนมา</r>",
        "แม่น้ำไทย <r>6 สาย เจอโลหะหนัก</r>", "ใครตรวจสอบ <r>ต้นทางแร่?</r>", "คุณคิดยังไง <r>คอมเมนต์เลย</r>"]

mx = lambda lon: round((lon + 180) * 10, 2)
my = lambda lat: round((90 - lat) * 10, 2)
D = lambda pts: "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in pts)

# ---------- เส้นทาง (แนวโดยประมาณ) ----------
PK, GT, LC, MS = (98.584, 15.796), (100.084, 20.356), (100.885, 13.08), (98.57, 16.71)
R1 = [(97.75, 15.85), (98.2, 15.78), PK, (98.86, 16.02), (98.75, 16.45), MS, (99.12, 16.88), (99.9, 16.2), (100.1, 15.7), (100.5, 14.35), (100.6, 13.75), LC]
R2 = [(100.75, 21.25), (100.45, 21.0), (100.2, 20.7), GT, (99.83, 19.91), (99.5, 18.3), (100.0, 17.2), (100.1, 15.7)]
R3 = [LC, (101.4, 12.4), (103.0, 10.6), (105.6, 8.6), (108.0, 10.5), (109.4, 13.0), (109.6, 16.5), (111.0, 19.4), (113.3, 22.4)]
RIVERS = [  # id, ชื่อ, จุด, ตำแหน่งป้าย (lon, lat, ป้ายล่าง?)
    ("kok", "แม่น้ำกก", [(99.18, 20.06), (99.33, 19.98), (99.5, 19.93), (99.7, 19.92), (99.83, 19.92), (99.95, 19.99), (100.06, 20.1), (100.12, 20.2)], (99.5, 19.93, 1)),
    ("sai", "แม่น้ำสาย", [(99.55, 20.42), (99.62, 20.40), (99.70, 20.392), (99.777, 20.408), (99.815, 20.419), (99.854, 20.435), (99.881, 20.44)], (99.66, 20.394, 1)),
    ("ruak", "แม่น้ำรวก", [(99.881, 20.44), (99.915, 20.431), (99.969, 20.419), (100.027, 20.408), (100.069, 20.385), (100.085, 20.362)], (100.05, 20.395, 0)),
    ("mek", "แม่น้ำโขง", [(100.3, 20.85), (100.15, 20.6), GT, (100.12, 20.22), (100.25, 20.2), (100.41, 20.26), (100.52, 20.12), (100.7, 19.95)], (100.45, 20.2, 1)),
    ("sal", "สาละวิน", [(97.95, 19.0), (97.80, 18.55), (97.75, 18.35), (97.65, 18.15), (97.62, 17.95), (97.70, 17.7)], (97.75, 18.3, 0)),
    ("kra", "กระบุรี", [(98.8, 10.65), (98.75, 10.5), (98.68, 10.35), (98.60, 10.15), (98.55, 10.0), (98.45, 9.85)], (98.65, 10.25, 0)),
]

# ---------- คิวเวลา ----------
H_TON, H_PASS, H_CN, H_RIV = kw(0, "กว่าแสน"), kw(0, "ขนผ่าน"), kw(0, "ส่งไปจีน"), kw(0, "คือแม่น้ำ")
DROPS = [0.35, 0.55, 0.75]
S2_PK, S2_MK, S2_50, S2_LC = kw(2, "เปิ่งเคลิ่ง"), kw(2, "ล่องแม่น้ำโขง"), kw(2, "ผ่านกว่า"), kw(2, "แหลมฉบัง")
S3 = {r: kw(3, w, a) for r, w, a in (("kok", "กก", "หกสาย"), ("sai", "สาย", "กก"), ("ruak", "รวก", None), ("mek", "โขง", None), ("sal", "สาละวิน", None), ("kra", "กระบุรี", None))}
S3_AS = kw(3, "สารหนู")
S4 = [kw(4, "บอกเองว่า"), kw(4, "ปฏิเสธ"), kw(4, "มาตรา")]
S5 = [kw(5, "เงินหมื่น"), kw(5, "แต่พิษ"), kw(5, "คุณว่า"), kw(5, "แชร์")]
S1 = [kw(1, "หนึ่งแสน"), kw(1, "มูลค่า"), kw(1, "มากกว่า")]

# กล้อง: [เวลาเริ่ม, lon, lat, k, cy, ระยะเวลา, ease]  (k = พิกเซลต่อหน่วยแผนที่ 0.1°)
WIDE = (100.6, 14.3, 8.6, 1010)
CAM = [[0, *WIDE, 0, "none"],
       [H_PASS - 0.2, 101.4, 14.6, 6.8, 1060, 1.4, "power2.inOut"],      # ถอยให้เห็นเส้นไปจีน
       [H_RIV - 0.25, 99.92, 20.25, 42, 1260, 1.1, "expo.in"],          # ดิ่งลงแม่น้ำภาคเหนือ
       [H_RIV + 0.95, 99.88, 20.2, 52, 1260, SC[1] - H_RIV - 1.0, "none"],
       [SC[1] - 0.05, 98.9, 17.3, 13, 1260, 1.3, "power2.inOut"],       # ฉาก 1: แนวชายแดนตาก
       [SC[1] + 1.3, 99.1, 17.0, 14.5, 1260, SCE[1] - SC[1] - 1.4, "none"],
       [SC[2] - 0.15, 98.62, 15.8, 22, 1180, 0.6, "power2.in"],         # ฉาก 2: ดิ่งลงด่านเปิ่งเคลิ่ง
       [SC[2] + 0.45, PK[0], PK[1], 190, 1180, 0.8, "power2.out"],
       [SC[2] + 1.3, PK[0] + 0.02, PK[1] + 0.01, 215, 1180, S2_MK - SC[2] - 2.1, "none"],
       [S2_MK - 0.75, 99.4, 18.2, 11, 1180, 0.7, "power2.in"],          # ออกแล้วเข้า สามเหลี่ยมทองคำ
       [S2_MK - 0.05, GT[0], GT[1], 230, 1180, 0.8, "power2.out"],
       [S2_MK + 0.8, GT[0] - 0.02, GT[1] - 0.01, 270, 1180, max(S2_50 - S2_MK - 1.2, 0.3), "none"],
       [S2_50 - 0.3, 100.3, 15.4, 9.5, 1250, 1.0, "power2.inOut"],      # ถอยกว้าง + การ์ด 50+
       [S2_LC - 1.1, LC[0], LC[1], 240, 1180, 1.1, "power2.inOut"],     # ซูมแหลมฉบัง
       [S2_LC + 0.05, LC[0] + 0.02, LC[1], 280, 1180, SCE[2] - S2_LC - 0.4, "none"],
       [SC[3] - 0.15, 99.88, 20.2, 46, 1150, 1.0, "power2.inOut"],      # ฉาก 3: แม่น้ำเหนือ
       [S3["sal"] - 0.2, 99.6, 15.0, 8.2, 1000, 0.75, "power2.inOut"],  # ถอยกว้าง เห็นสาละวิน กระบุรี
       [SC[4] - 0.15, 98.7, 16.2, 38, 1250, 1.2, "power2.inOut"],       # ฉาก 4: ชายแดนตาก
       [SC[4] + 1.2, 98.65, 16.25, 44, 1250, SCE[4] - SC[4] - 1.4, "none"],
       [SC[5] - 0.15, 103.6, 15.2, 4.6, 1260, 1.2, "power2.inOut"],     # ฉาก 5: ไทย→จีน
       [SC[5] + 1.2, 103.6, 15.4, 4.9, 1260, SCE[5] - SC[5] - 1.3, "none"]]
for a, b in zip(CAM, CAM[1:]):
    if a[6] == "none" and a[0] + a[5] > b[0] - 0.02:  # ดริฟต์ช้า: ตัดให้จบก่อนคีย์ถัดไป
        a[5] = round(b[0] - a[0] - 0.02, 3)
    assert b[0] >= a[0] + a[5] - 0.01, (a, b)

# หมุด: id, lon, lat, ป้าย, แสดง, ซ่อน, สี, ป้ายล่าง
PINS = [("pk", *PK, "ด่านบ้านเปิ่งเคลิ่ง จ.ตาก", S2_PK - 0.3, S2_MK - 0.6, "#ff9a2e", 1),
        ("ms", *MS, "แม่สอด", SC[1] + 1.0, SCE[1] - 0.2, "#ff9a2e", 0),
        ("kr", 97.9, 16.6, "รัฐกะเหรี่ยง (เมียนมา)", SC[1] + 1.3, SCE[1] - 0.2, "#e0243a", 1),
        ("gt", *GT, "สามเหลี่ยมทองคำ จ.เชียงราย", S2_MK + 0.3, S2_50 - 0.4, "#ff9a2e", 1),
        ("lc", *LC, "ท่าเรือแหลมฉบัง จ.ชลบุรี", S2_LC - 0.2, SCE[2] - 0.1, "#ff9a2e", 1),
        ("ms4", *MS, "แม่สอด (เขตปลอดอากร)", SC[4] + 1.0, SCE[4] - 0.2, "#ff9a2e", 0),
        ("pk4", *PK, "เปิ่งเคลิ่ง", SC[4] + 1.2, SCE[4] - 0.2, "#ff9a2e", 0),
        ("cn", 113.3, 23.1, "จีน", SC[5] + 1.0, TOTAL + 1, "#e0243a", 0),
        ("th5", 100.5, 13.75, "ไทย", SC[5] + 1.0, TOTAL + 1, "#1f9d55", 1)]
for rid, name, pts, (lx, ly, below) in RIVERS:
    off = S3["sal"] - 0.2 if rid in ("kok", "sai", "ruak", "mek") else SCE[3] - 0.15  # ป้ายภาคเหนือหายก่อนถอยกล้อง
    PINS.append((f"l_{rid}", lx, ly, name, S3[rid] - 0.1, off, "#3cff7a", below))

# เส้นที่วาด: [selector, เวลา, ระยะ]
DRAW = [["#r1,#r1g", H_PASS - 0.1, 1.5], ["#r2,#r2g", H_PASS + 0.1, 1.3], ["#r3,#r3g", H_CN - 0.1, 1.4]]
DRAW += [[f"#v_{r},#vg_{r}", H_RIV - 0.1 + k * 0.08, 0.7] for k, r in enumerate(("kok", "sai", "ruak", "mek"))]
DRAW += [["#v_sal,#vg_sal", S3["sal"] - 0.1, 0.6], ["#v_kra,#vg_kra", S3["kra"] - 0.1, 0.6]]
PULSE = [[f"#vg_{r}", S3[r]] for r in S3]


# ---------- ยานพาหนะวิ่งตามเส้น (v3) ----------
def cum(pts):
    xy = [(mx(a), my(b)) for a, b in pts]
    c = [0.0]
    for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
        c.append(c[-1] + ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5)
    return [v / c[-1] for v in c], c[-1]


F1, L1 = cum(R1); F2, L2 = cum(R2); F3, L3 = cum(R3)
fPK, fMS, fLC, fGT = F1[R1.index(PK)], F1[R1.index(MS)], 1.0, F2[R2.index(GT)]
span = lambda px, k, L: px / k / L  # ระยะบนจอ (px) -> สัดส่วนเส้น ที่ซูม k
TR1 = [[H_PASS, H_PASS + 2.8, 0, 1], [SC[1] + 0.2, SCE[1], fPK - 0.04, F1[6] + 0.03],
       [SC[2] + 0.4, S2_MK - 0.75, fPK - span(260, 215, L1), fPK + span(260, 215, L1)],
       [S2_LC - 0.4, SCE[2], fLC - span(420, 260, L1), fLC],
       [SC[3], SCE[3], 0, 1], [SC[4] + 0.3, SCE[4], fPK - span(200, 44, L1), fMS + span(250, 44, L1)], [SC[5], TOTAL, 0, 1]]
TR2 = [[H_PASS + 0.1, H_PASS + 2.8, 0, 1], [SC[1] + 0.2, SCE[1], 0.3, 1],
       [S2_MK - 0.1, S2_50 - 0.3, fGT - span(300, 250, L2), fGT + span(250, 250, L2)],
       [SC[3], S3["sal"] - 0.2, fGT - span(320, 46, L2), fGT + span(260, 46, L2)], [S3["sal"] - 0.2, SCE[3], 0, 1], [SC[5], TOTAL, 0, 1]]
TR3 = [[H_CN, H_CN + 2.6, 0, 1], [S2_LC - 0.2, SCE[2], 0, span(380, 260, L3)], [SC[5] + 0.3, TOTAL, 0, 1]]
VEH = [["r1", "vt1", TR1, -1], ["r2", "vt2", TR2, fGT], ["r3", "vs3", TR3, -1]]
ARROWS = [["r1", DRAW[0][1], DRAW[0][2]], ["r2", DRAW[1][1], DRAW[1][2]], ["r3", DRAW[2][1], DRAW[2][2]]]


def truck():
    return (f'<g transform="translate(-48,-58)"><rect x="0" y="10" width="66" height="40" rx="5" fill="#f2f2ee" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M8,10 q12,-16 24,0 M34,10 q12,-16 24,0" fill="#e8e6dc" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M66,20 h20 l12,14 v16 h-32z" fill="#e0243a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><rect x="72" y="24" width="12" height="10" fill="#9fd8ff"/>'
            f'<circle cx="18" cy="54" r="9" fill="#2a2a30" stroke="#fff" stroke-width="3"/><circle cx="80" cy="54" r="9" fill="#2a2a30" stroke="#fff" stroke-width="3"/></g>')


def boat():
    return (f'<g transform="translate(-52,-40)"><path d="M0,22 h104 l-14,22 h-76z" fill="#8a5a2b" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M14,22 q10,-18 22,0 M40,22 q10,-18 22,0" fill="#f2f2ee" stroke="{INK}" stroke-width="4"/><rect x="72" y="4" width="20" height="18" fill="#fff" stroke="{INK}" stroke-width="4"/></g>')


def ship():
    cont = "".join(f'<rect x="{12 + j * 18}" y="8" width="16" height="14" fill="{c}" stroke="{INK}" stroke-width="3"/>' for j, c in enumerate(("#e0243a", "#2f9fe0", "#ffd23f", "#1f9d55", "#ff7a1a")))
    return (f'<g transform="translate(-66,-44)"><path d="M0,22 h132 l-18,24 h-100z" fill="#3a4250" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>{cont}'
            f'<rect x="108" y="0" width="16" height="22" fill="#fff" stroke="{INK}" stroke-width="4"/><path d="M0,30 h126" stroke="#e0243a" stroke-width="4"/></g>')


VEH_HTML = (f'<g id="vt1" opacity="0"><g class="vi"><g class="vf">{truck()}</g></g></g>'
            f'<g id="vt2" opacity="0"><g class="vi"><g class="vf"><g class="vb">{boat()}</g><g class="vk" opacity="0">{truck()}</g></g></g></g>'
            f'<g id="vs3" opacity="0"><g class="vi"><g class="vf">{ship()}</g></g></g>')

# ---------- การ์ด ----------
def txt(x, y, s, size=44, col="#fff", idn="", anchor="middle"):
    t = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{size*0.28:.1f}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
    return f'<g id="{idn}">{t}</g>' if idn else t


def W(idn, inner):
    return f'<g id="{idn}">{inner}</g>' if idn else inner


def stat(x, big, small, col, idn, bs=None):
    return W(idn, f'<rect x="{x}" y="120" width="290" height="260" rx="22" fill="#fff" stroke="{col}" stroke-width="10"/>'
             f'<text x="{x+145}" y="265" font-size="{bs or (96 if len(big) < 5 else 72)}" font-weight="800" fill="{col}" text-anchor="middle" font-family="Kanit">{big}</text>'
             f'<text x="{x+145}" y="340" font-size="40" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{small}</text>')


def bar(idn, s, col="#ffd23f", size=46):
    return W(idn, f'<rect x="40" y="410" width="880" height="90" rx="18" fill="#31343d" stroke="#fff" stroke-width="6"/>' + txt(480, 472, s, size, col))


VIG = {
    1: W("v1h", txt(480, 70, "นำเข้าแร่จากเมียนมา 9 เดือน", 56))
       + stat(20, "105,752", "ตัน", "#ff7a1a", "v1a", 68) + stat(335, "13,900", "ล้านบาท", "#e0243a", "v1b", 68) + stat(650, "×2", "ของทั้งปี 67", "#2f9fe0", "v1c", 110)
       + bar("v1k", "พลวง · ทังสเตน · ทองแดง · ตะกั่ว · แมงกานีส", "#ffd23f", 40),
    2: W("v2h", txt(480, 70, "ผู้นำเข้าในข้อมูลศุลกากร", 56))
       + stat(20, "50+", "บริษัทในไทย", "#ff7a1a", "v2a", 100) + stat(335, "ตาก", "เชียงราย·ชม.", "#e0243a", "v2b", 90) + stat(650, "จีน", "ปลายทาง", "#2f9fe0", "v2c", 100)
       + bar("v2k", "3 จังหวัดเหนือ = เกือบครึ่งของบริษัททั้งหมด", "#ffd23f", 40),
    4: W("v4h", txt(480, 70, "ใครตรวจสอบต้นทาง?", 60, "#ffd23f"))
       + stat(20, "?", "ไม่รู้ว่าเหมืองไหน", "#e0243a", "v4a", 130) + stat(335, "ปฏิเสธ", "ไม่ใช่ต้นเหตุ", "#ff7a1a", "v4b", 74) + stat(650, "ม.104", "พ.ร.บ.แร่ 2560", "#1f9d55", "v4c", 80)
       + bar("v4k", "ศุลกากร · กรมควบคุมมลพิษ ไม่ตอบคำถามสื่อ", "#ff4b3a", 40),
    5: W("v5a", txt(480, 120, "เงินหมื่นล้าน → ไปจีน", 74, "#ffd23f"))
       + W("v5b", txt(480, 290, "พิษ → แม่น้ำไทย", 92, "#3cff7a")),
}
VGS = "\n".join(f'<div id="vg{i}" class="vg"><svg viewBox="0 0 960 520" width="960" height="520">{VIG[i]}</svg></div>' for i in VIG)

pin_html = ""
for pid, lon, lat, label, t_on, t_off, col, below in PINS:
    wlab = len(re.sub(r"[ัิ-ฺ็-๎]", "", label)) * 26 + 44
    dy = 150 if below else 0
    pin_html += (f'<g id="pin_{pid}" transform="translate({mx(lon)},{my(lat)})"><g class="pi" style="opacity:0">'
                 f'<circle r="16" fill="{col}" stroke="#fff" stroke-width="5"/>'
                 f'<g class="plab"><rect x="{-wlab/2}" y="{-104 + dy}" width="{wlab}" height="56" rx="28" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<text y="{-64 + dy}" font-size="34" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{label}</text></g></g></g>')

routes = ""
for rid, pts, col, w in (("r1", R1, "#ff9a2e", 10), ("r2", R2, "#ff9a2e", 10), ("r3", R3, "#ffd23f", 8)):
    d = D(pts)
    routes += (f'<path id="{rid}g" d="{d}" pathLength="1" fill="none" stroke="{col}" stroke-opacity=".35" data-w="{w*3}" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>'
               f'<path id="{rid}" d="{d}" pathLength="1" fill="none" stroke="{col}" data-w="{w}" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>'
               )
rivers = ""
for rid, name, pts, _ in RIVERS:
    d = D(pts)
    rivers += (f'<path id="vg_{rid}" class="rglow" d="{d}" pathLength="1" fill="none" stroke="#3cff7a" stroke-opacity=".4" data-w="34" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>'
               f'<path id="v_{rid}" d="{d}" pathLength="1" fill="none" stroke="#b8ff3a" data-w="11" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>')

PM = json.loads((V / "patches.json").read_text(encoding="utf-8"))
PATCH = "".join(f'<image href="assets/p{k}.webp" x="{mx(p["lon0"])}" y="{my(p["lat1"])}" width="{round((p["lon1"] - p["lon0"]) * 10, 3)}" height="{round((p["lat1"] - p["lat0"]) * 10, 3)}" preserveAspectRatio="none"/>' for k, p in enumerate(PM))


# ถุงแร่ (บิ๊กแบ็กสีขาว รหัสแดง แบบในภาพข่าว) — พิกัดจอตอนกล้อง WIDE
def scr(lon, lat, cam=WIDE):
    clon, clat, k, cy = cam
    return round(540 + (mx(lon) - mx(clon)) * k, 1), round(cy + (my(lat) - my(clat)) * k, 1)


def sack(code):
    return (f'<g transform="scale(0.85)"><path d="M-40,-120 Q-40,-160 -10,-150 M40,-120 Q40,-160 10,-150" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-95,-115 Q0,-140 95,-115 L110,70 Q0,100 -110,70Z" fill="#f2f2ee" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-70,-60 Q0,-75 70,-60 M-80,20 Q0,5 80,20" fill="none" stroke="#c9c9c2" stroke-width="6"/>'
            f'<text x="0" y="-5" font-size="58" font-weight="800" fill="#e0243a" text-anchor="middle" font-family="Kanit">{code}</text></g>')


SACKS = [(scr(98.6, 15.3), "GA39"), (scr(99.9, 19.9), "Sb"), (scr(97.4, 17.8), "G472")]
SACK_HTML = "".join(f'<g id="sk{k+1}" opacity="0">{sack(c)}</g>' for k, (_, c) in enumerate(SACKS))
CHIPS = "".join(f'<g id="ch{k}" opacity="0" transform="translate(880,{1000 + k * 150})"><circle r="66" fill="{c}" stroke="#fff" stroke-width="9"/>'
                f'<text y="20" font-size="58" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Kanit">{s}</text>'
                f'{txt(0, 105, n, 34)}</g>'
                for k, (s, n, c) in enumerate((("As", "สารหนู", "#7CFF4F"), ("Cd", "แคดเมียม", "#ffd23f"), ("Pb", "ตะกั่ว", "#9fb3c8"))))

tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
DATA = dict(SC=SC, SCE=SCE, CAM=CAM, PINS=[[p[0], p[4], p[5]] for p in PINS], DRAW=DRAW, PULSE=PULSE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL,
            SACKS=[[x, y, DROPS[k]] for k, ((x, y), _) in enumerate(SACKS)], H=[H_TON, H_PASS, H_RIV], HRIV=H_RIV, HCN=H_CN,
            S1=S1, S2=[S2_PK, S2_MK, S2_50, S2_LC], S3AS=S3_AS, S4=S4, S5=S5, VEH=VEH, ARROWS=ARROWS)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%SACKS%%": SACK_HTML + CHIPS, "%%PATCH%%": PATCH, "%%ROUTES%%": routes + '<g id="arrows"></g>' + VEH_HTML, "%%RIVERS%%": rivers, "%%TOTAL%%": f"{TOTAL}", "%%WORLDLINE%%": WORLDLINE,
             "%%PINS%%": pin_html, "%%VGS%%": VGS, "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
(V / "cues.json").write_text(json.dumps(dict(SC=SC, SCE=SCE, TOTAL=TOTAL, DROPS=DROPS, H=[H_TON, H_PASS, H_CN, H_RIV], S1=S1, S2=[S2_PK, S2_MK, S2_50, S2_LC],
                                             S3=[S3[r] for r in ("kok", "sai", "ruak", "mek", "sal", "kra")], S3AS=S3_AS, S4=S4, S5=S5,
                                             CAM=[[c[0], c[3], c[5]] for c in CAM]), ensure_ascii=False), encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
print("hook", H_TON, H_PASS, H_CN, H_RIV, "| s2", S2_PK, S2_MK, S2_50, S2_LC, "| s3", S3, "| s4", S4, "| s5", S5)
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
