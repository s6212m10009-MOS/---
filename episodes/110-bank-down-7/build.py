"""ตอน 110 ถ้าระบบธนาคารล่ม โอนไม่ได้ 7 อย่าง (คนวัย 40+) — ฉากห้องนั่งเล่น ep.097 + มือถือ "เช็กอาการหัวใจ" + ฮุกอันตราย
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
import scenes as sc
import screens110 as s98

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
N = len(LINES)
SR = 16000


def envelope(wav):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.abs(np.frombuffer(raw, dtype="<f4"))
    win = int(SR * 0.03)
    return np.convolve(x, np.ones(win) / win, mode="same")


# ---------- ซับ: แบ่งเวลาตามสัดส่วนตัวอักษรบนช่วงที่มีเสียง แล้วขยับไปจุดเงียบใกล้สุด ----------
SYNC, VOICED = [], []
for i, chunks in enumerate(CAPS):
    env = envelope(V / "audio_gm" / f"{i:02}_t.wav")
    voiced = np.where(env > env.max() * 0.08)[0]
    t0, t1 = voiced[0] / SR, voiced[-1] / SR
    VOICED.append((t0, t1))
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


# ---------- เวลาคำในฮุก (สัดส่วนตัวอักษรบนช่วงที่มีเสียง) ----------
def word_t(i, word):
    text = LINES[i]["text"].replace(" ", "")
    k = text.index(word.replace(" ", ""))
    t0, t1 = VOICED[i]
    return round(LINES[i]["start"] + t0 + (t1 - t0) * k / len(text), 2)


HK = {}
# v2: วัดจากช่วงเสียงจริงของ 00_t.wav (สัดส่วนตัวอักษรเร็วไป ~0.4 วิ เพราะ "พ่อ!" มีหยุดยาว)
HK.update({k: round(LINES[0]["start"] + v, 2) for k, v in dict(dad=0.03, cop=0.39, launder=1.56, breath=2.36, transfer=3.55, heart=5.09, minute=7.75, seven=9.15, age=9.15, save=10.53).items()})
st = lambda i, k: SYNC[i][min(k, len(SYNC[i]) - 1)][0]

# ---------- จังหวะแต่ละซีน: (คนในฉาก, ขั้น b ที่ท่อนซับ, ขั้น c ที่ท่อนซับ, ท่อนที่ตราแดงลง/None=อัตโนมัติ, รู้ทัน) ----------
SPEC = {
    1: ("w", 1, 2, None, "แยกซอง เก็บที่ปลอดภัย"),
    2: ("m", 1, 2, None, "เปิดไว้คนละธนาคาร"),
    3: ("w", 1, 2, None, "แคปหน้าจอเก็บไว้"),
    4: ("m", 1, 2, None, "ไม่กดลิงก์ ไม่บอก OTP"),
    5: ("w", 1, 2, None, "จำรหัสบัตรให้ได้"),
    6: ("m", 1, 2, None, "ตั้งเตือนในปฏิทิน"),
    7: ("w", 1, "b+", None, "เงินหาย รีบแจ้งธนาคาร"),
}
STAMPS = {1: "ต้องมี!", 2: "สำรอง!", 3: "ห้ามกดซ้ำ!", 4: "มิจฉาชีพ!", 5: "พกไว้!", 6: "จ่ายก่อน!", 7: "จดไว้!"}
STEPS = {0: {"who": "w", "b": HK["cop"], "c": HK["transfer"]}}
for i, (who, kb, kc, ks, tip) in SPEC.items():
    b = st(i, 0) + 1.1 if kb == 0 else st(i, kb)
    c = b + 1.0 if kc == "b+" else st(i, kc)
    stamp = st(i, ks) if ks is not None else c + 1.0
    stamp = min(stamp, SCE[i] - 1.9)
    STEPS[i] = {"who": who, "b": b, "c": c, "stamp": round(stamp, 2), "tip": round(stamp + 0.45, 2), "sy": 0}
STEPS[8] = {"who": "both", "rules": [st(8, 0), st(8, 1), st(8, 2)], "dial": st(8, 2), "share": st(8, 3)}

# ---------- เวที ----------
SCR = s98.screens()
screens_svg = ""
for (i, step), svg in SCR.items():
    screens_svg += f'<g id="s{i}{step}" class="scr" opacity="0">{svg.replace("%%ID%%", f"s{i}{step}")}</g>'
import street as stt
stamp_svg = "".join(f'<g transform="translate({sc.PX + sc.PW / 2},{sc.PY + 360})"><g id="stamp{i}" opacity="0"><g transform="rotate(-12)">'
             f'<rect x="-160" y="-62" width="320" height="124" rx="16" fill="#fff" fill-opacity=".92" stroke="#e0243a" stroke-width="12"/>'
             f'<rect x="-146" y="-48" width="292" height="96" rx="10" fill="none" stroke="#e0243a" stroke-width="4"/>'
             + sc.tx(0, 22, t, 64, "#e0243a") + '</g></g></g>' for i, t in STAMPS.items())
# v2 (ผู้ใช้ 2026-11-20): ภาพเต็มจอ 1080x1920 · ฉากข้างนอกหน้าร้าน · ตัวละครวัย 30 ยืนจ่ายเงินหลังเคาน์เตอร์
STAGE = (f'<svg id="stage" viewBox="0 0 1080 1920" width="1080" height="1920"><g clip-path="url(#stclip)">'
         f'<rect width="1080" height="1920" fill="#7cc4f2"/><g transform="translate(0,300)">{stt.street()}</g>'
         f'<rect y="1060" width="1080" height="860" fill="#b9b2a6"/>'
         f'<g id="who-w">{stt.woman30("w", 340, 1180, 1.6)}</g><g id="who-m" opacity="0">{stt.man30("m", 340, 1180, 1.6)}</g>'
         f'<g transform="translate(0,650)">{stt.counter()}</g>'
         f'<rect id="alarm" width="1080" height="1920" fill="#e0243a" opacity="0"/>'
         f'<rect width="1080" height="1920" fill="url(#vig)"/>'
         f'<g transform="translate(0,470)">{sc.phone_frame().replace("%%SCREENS%%", screens_svg)}{stamp_svg}</g></g></svg>')

TAGS = ["<r>⚠ ธนาคารล่ม!</r> โอนไม่ได้", "ข้อ 1 · <r>เงินสดติดบ้าน</r>", "ข้อ 2 · <r>บัญชี 2 ธนาคาร</r>", "ข้อ 3 · <r>ห้ามกดโอนซ้ำ</r>",
        "ข้อ 4 · <r>ระวังมิจฉาชีพ</r>", "ข้อ 5 · <r>พกบัตรไว้</r>", "ข้อ 6 · <r>จ่ายบิลก่อน</r>", "ข้อ 7 · <r>จดเบอร์ธนาคาร</r>", "จำไว้ · <r>เก็บเงินสด</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
tips_html = "\n".join(f'<div class="tip" id="tip{i}"><b>✓ ทำทันที</b> {SPEC[i][4]}</div>' for i in SPEC)
TR = ["เงินสด", "2 บัญชี", "ห้ามซ้ำ", "มิจฉาชีพ", "บัตร", "จ่ายก่อน", "จดเบอร์"]
tr_html = "".join(f'<div class="tr" id="tr{k + 1}"><div class="c">{k + 1}<i>!</i></div><div class="l">{t}</div></div>' for k, t in enumerate(TR))

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS)
# ฮุกเต็มจอ: แอปธนาคาร โอน ฿5,000 แถบโหลดค้าง -> glitch -> กล่องแดง "โอนไม่สำเร็จ" ซ้อนรัว -> จอแตก
ERRS = "".join(f'<g class="er" transform="translate({x},{y}) rotate({r})"><rect x="-330" y="-90" width="660" height="180" rx="30" fill="#fff" stroke="#e0243a" stroke-width="10"/>'
               f'<circle cx="-240" cy="0" r="52" fill="#e0243a"/><text x="-240" y="24" font-size="70" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit">✕</text>'
               f'<text x="40" y="-6" font-size="64" font-weight="800" fill="#e0243a" text-anchor="middle" font-family="Kanit">โอนไม่สำเร็จ</text>'
               f'<text x="40" y="52" font-size="34" font-weight="600" fill="#555" text-anchor="middle" font-family="Kanit">{m}</text></g>'
               for x, y, r, m in [(540, 1000, -4, "ระบบขัดข้อง"), (560, 760, 5, "Error 503"), (510, 1240, -7, "กรุณาลองใหม่ภายหลัง"), (570, 520, 3, "ไม่สามารถเชื่อมต่อได้"), (530, 1480, 6, "ระบบขัดข้อง")])
GL = "".join(f'<rect class="gl" x="0" y="{y}" width="1080" height="{h}" fill="{c}" opacity="0"/>' for y, h, c in [(300, 40, "#00e5ff"), (880, 24, "#ff2a6d"), (1320, 56, "#00e5ff"), (1600, 30, "#ff2a6d")])
CRK = "".join(f'<path class="ick" pathLength="1" d="{d}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>' for d in
              ["M540,960 L420,820 L380,600 L250,480", "M540,960 L700,860 L760,640 L900,520", "M540,960 L420,1120 L300,1300 L200,1500", "M540,960 L680,1140 L720,1380 L880,1560", "M540,960 L540,700 L600,420"])
MZ = (f'<svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs><linearGradient id="mzbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2a6b"/><stop offset="1" stop-color="#0b1235"/></linearGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#mzbg)"/>'
      f'<text x="540" y="200" font-size="96" font-weight="800" fill="#ffd23f" text-anchor="middle" font-family="Kanit" stroke="#1e1e24" stroke-width="22" paint-order="stroke">ธนาคารล่ม!</text>'
      f'<g id="mzapp"><rect x="90" y="330" width="900" height="560" rx="50" fill="#2a3b8f" stroke="#6b82ff" stroke-width="5"/>'
      f'<text x="160" y="450" font-size="52" font-weight="600" fill="#cdd6ff" font-family="Kanit">สแกนจ่าย: ร้านค้า</text>'
      f'<text x="160" y="610" font-size="140" font-weight="800" fill="#fff" font-family="Kanit">฿350.00</text>'
      f'<text x="160" y="720" font-size="46" font-weight="600" fill="#cdd6ff" font-family="Kanit">กำลังทำรายการ...</text>'
      f'<rect x="160" y="770" width="760" height="50" rx="25" fill="#0b1235" stroke="#6b82ff" stroke-width="4"/>'
      f'<rect id="mzbar" x="170" y="780" width="0" height="30" rx="15" fill="#ffd23f"/></g>'
      f'{GL}{ERRS}{CRK}<rect id="mzred" width="1080" height="1920" fill="#ff1f3a" opacity="0"/></svg>')
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%STAGE%%": STAGE, "%%TAGS%%": tags_html, "%%TIPS%%": tips_html, "%%TRACK%%": tr_html, "%%MZ%%": MZ,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
(V / "steps.json").write_text(json.dumps(DATA["STEPS"] | {"HK": HK, "SC": SC, "SCE": SCE}, ensure_ascii=False, indent=1), encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
print("HK", HK)
for i in range(N):
    print(i, SC[i], "->", SCE[i], STEPS.get(i))
