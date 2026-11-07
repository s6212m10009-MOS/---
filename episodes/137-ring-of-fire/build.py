"""สร้าง video/index.html ของตอน 137 วงแหวนแห่งไฟ — โลกหมุนกลางอวกาศทั้งคลิป (canvas orthographic globe จาก earth.jpg ไม่มีเมฆ)
  python build.py   (ต้องมี video/timing_gm.json + video/audio_gm/NN_t.wav, NN.json จาก make_voice_el.py)"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES, TEMPO = timing["total"], timing["lines"], timing["tempo"]
N = len(LINES)
assert N == 10, N

# ซับ: ข้อความเดียวกับเสียง ใช้ตัวเลขให้อ่านง่าย [คำ] = สีเหลือง
CAPTXT = [
    "บ่ายวันหนึ่ง [โลกทั้งใบ] หมุนเร็วขึ้น ทั้งที่ไม่มีอะไร จากอวกาศ มาชนเลย",
    "ตัวการอยู่บน[วงไฟ] ที่ล้อม[เพื่อนบ้านคุณ] อยู่ตอนนี้ ดูให้ถึงท้ายคลิป",
    "นี่คือ[วงแหวนแห่งไฟ] รอยต่อเปลือกโลก ยาวราว [40,000 กม.] ล้อมแปซิฟิก เป็นรูปเกือกม้า",
    "ภูเขาไฟที่ยังมีพลัง ราว[สามในสี่]ของโลก กับแผ่นดินไหว ราว[เก้าในสิบ] อยู่บนวงนี้วงเดียว",
    "ปี [1815] ตัมโบรา ในอินโดนีเซีย ระเบิดใหญ่สุด เท่าที่มีบันทึก ปีต่อมา ยุโรปกับอเมริกา [แทบไม่มีฤดูร้อน]",
    "ปี [1883] กรากะตัวระเบิด จนเกาะหายไป[ครึ่งเกาะ] เสียงดังไปไกล ราว [4,800 กม.]",
    "แต่ที่สั่นโลกแรงที่สุด [ไม่ใช่ภูเขาไฟ] ปี 1960 ชิลีไหว [9.5] แรงที่สุด เท่าที่เคยวัดได้",
    "แล้ว[บ่ายวันนั้น]ก็มาถึง 11 มีนาคม 2011 ญี่ปุ่นไหว [9.0] เปลือกโลกมุดลง มวลเข้าใกล้แกน เหมือน[นักสเก็ตหุบแขน] โลกเลย[หมุนเร็วขึ้น] นาซาคำนวณว่า วันสั้นลงราว [1.4 ไมโครวินาที]",
    "ไทยไม่ได้อยู่บนวงนี้ แต่[ที่เที่ยวยอดฮิต] อยู่บนวงทั้งนั้น ก่อนไป ลง[แอปเตือนภัย] ของประเทศนั้น และดู[ทางขึ้นที่สูง] ใกล้โรงแรมไว้",
    "ทริปหน้า[คุณจะไปประเทศไหน] บนวงแหวนไฟ เมนต์บอกหน่อย",
]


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


CAPS = [chunk(r) for r in CAPTXT]
SR = 16000


def envelope(wav):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.abs(np.frombuffer(raw, dtype="<f4")).astype(np.float64)
    win = int(SR * 0.03)
    c = np.cumsum(np.concatenate([[0], x]))
    m = (c[win:] - c[:-win]) / win
    return np.concatenate([m, np.zeros(len(x) - len(m))])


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

ALIGN = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]


def kw(i, word, nth=0):
    """เวลาที่คำเริ่มออกเสียงในคลิปจริง (เวลาตัวอักษร ElevenLabs ÷ tempo − ส่วนที่ตัดหัว)"""
    s = "".join(c["w"] for c in ALIGN[i])
    p = -1
    for _ in range(nth + 1):
        p = s.index(word, p + 1)
    return round(LINES[i]["start"] + max(0, ALIGN[i][p]["t"] / TEMPO - LINES[i]["trim"]), 2)


CUE = {
    "though": kw(0, "ทั้งที่"), "home": kw(1, "เพื่อนบ้าน"),
    "ring": kw(2, "วงแหวน"), "k40": kw(2, "สี่หมื่น"), "horse": kw(2, "เกือกม้า"),
    "volc": kw(3, "ภูเขาไฟ"), "q34": kw(3, "สามในสี่"), "quake": kw(3, "แผ่นดินไหว"), "q910": kw(3, "เก้าในสิบ"),
    "tamb": kw(4, "ตัมโบรา"), "tboom": kw(4, "ระเบิด"), "nosum": kw(4, "ยุโรป"),
    "krak": kw(5, "กรากะตัว"), "kboom": kw(5, "ระเบิด"), "sound": kw(5, "เสียง"), "k4800": kw(5, "สี่พัน"),
    "notv": kw(6, "ไม่ใช่"), "chile": kw(6, "ชิลี"), "c95": kw(6, "เก้าจุดห้า"),
    "day": kw(7, "บ่ายวันนั้น"), "date": kw(7, "สิบเอ็ด"), "jp": kw(7, "ญี่ปุ่น"), "sink": kw(7, "มุดลง"), "mass": kw(7, "มวล"),
    "skater": kw(7, "นักสเก็ต"), "faster": kw(7, "หมุนเร็วขึ้น"), "nasa": kw(7, "นาซา"), "us": kw(7, "หนึ่งจุดสี่"),
    "thai": kw(8, "ไทย"), "hot": kw(8, "ที่เที่ยว"), "app": kw(8, "แอป"), "high": kw(8, "ที่สูง"),
    "trip": kw(9, "ทริป"), "cmt": kw(9, "เมนต์"),
}
SC = [0.0] + [round(LINES[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
C = CUE

# กล้องลูกโลก: [เวลา, ลองจิจูดกลางจอ, ละติจูดกลางจอ, รัศมี px, ตำแหน่ง y กลางลูกโลก]
# ลองจิจูดลดลง = โลกหมุนไปทางตะวันออกตามจริง (ทวีปเลื่อนไปขวา)
K = [
    [0.0, 215, 12, 470, 1000], [1.6, 195, 12, 470, 1000], [5.0, 112, 10, 470, 1000],   # ฮุค: แปซิฟิก → หมุนเร่ง → เอเชีย
    [5.6, 110, 10, 560, 1000], [SC[2], 104, 12, 600, 1000],                            # เพื่อนบ้านคุณ
    [SC[2] + 1.3, 200, 2, 470, 1000], [SC[4] - 0.3, 186, 2, 480, 1000],                  # วงแหวนทั้งวง (แปซิฟิก)
    [C["tamb"] + 0.6, 118, -8, 980, 960], [C["nosum"] - 0.6, 118, -8, 1000, 960],       # ตัมโบรา
    [C["nosum"] + 1.0, 60, 25, 520, 1000], [SC[5] - 0.1, 50, 28, 520, 1000],             # เถ้าแผ่ไปครึ่งโลก
    [C["krak"] + 0.5, 90, -12, 720, 980], [SCE[5] - 0.2, 86, -12, 720, 980],             # กรากะตัว → โรดรีเกซ
    [C["chile"] + 0.4, -95, -22, 540, 1000], [C["c95"] + 0.6, -100, -20, 540, 1000],     # ชิลี
    [SCE[6] - 0.3, -175, 5, 470, 1000],                                                  # คลื่นข้ามแปซิฟิก
    [C["date"] + 0.4, 142, 37, 1100, 940], [C["mass"] - 0.3, 142, 37, 1120, 940],        # ญี่ปุ่น 2011
    [C["skater"] - 0.1, 135, 20, 440, 1000], [C["us"] + 2.5, 135 - 260, 20, 440, 1000],  # ถอยออกอวกาศ โลกหมุนเร็วขึ้น
    [SC[8] + 1.0, 112, 12, 640, 1000], [SCE[8] - 0.1, 108, 10, 640, 1000],               # ไทย + ที่เที่ยว
    [TOTAL, 70, 10, 520, 1000],
]
for a, b in zip(K, K[1:]):
    assert b[0] > a[0], (a, b)
# ความเร็วหมุนเพิ่ม (ลูกศรวงโคจร): [เวลาเริ่ม, เวลาจบ]
SPIN = [[0.0, 4.9], [C["faster"] - 0.3, C["us"] + 1.5]]

TAGS = ["", "ตัวการอยู่บน<r>วงไฟ</r>", "<r>วงแหวนแห่งไฟ</r> ≈ 40,000 กม.", "ภูเขาไฟ <r>~75%</r> · แผ่นดินไหว <r>~90%</r>",
        "<r>1815</r> ตัมโบรา อินโดนีเซีย", "<r>1883</r> กรากะตัว", "<r>1960</r> ชิลี · แรงสุดที่เคยวัด", "<r>11 มี.ค. 2011</r> ญี่ปุ่น",
        "แล้ว<r>ไทย</r>ล่ะ?", "ทริปหน้า<r>คุณ</r>ไปไหน?"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS) if t)

DATA = dict(SC=SC, SCE=SCE, CUE=CUE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, K=K, SPIN=SPIN)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
(V / "cues.json").write_text(json.dumps({"SC": SC, "SCE": SCE, "CUE": CUE, "TOTAL": TOTAL}, ensure_ascii=False, indent=1), encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์ ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i])
print(CUE)
