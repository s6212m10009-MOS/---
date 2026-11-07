"""ตอน 111 หนีออกจากบ้านใน 10 นาที 7 อย่าง (คนวัย 40+) — ฉากห้องนั่งเล่น ep.097 + มือถือ "เช็กอาการหัวใจ" + ฮุกอันตราย
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
import scenes as sc
import screens111 as s98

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
HK.update({k: round(LINES[0]["start"] + v, 2) for k, v in dict(dad=0.0, cop=0.52, breath=1.44, launder=2.35, heart=3.69, transfer=5.42, minute=5.42, seven=7.59, age=7.59, save=8.97).items()})
st = lambda i, k: SYNC[i][min(k, len(SYNC[i]) - 1)][0]

# ---------- จังหวะแต่ละซีน: (คนในฉาก, ขั้น b ที่ท่อนซับ, ขั้น c ที่ท่อนซับ, ท่อนที่ตราแดงลง/None=อัตโนมัติ, รู้ทัน) ----------
SPEC = {
    1: ("w", 1, 2, None, "วางกระเป๋าไว้ใกล้ประตู"),
    2: ("m", 1, 2, None, "ซิปล็อก 2 ชั้น กันน้ำ"),
    3: ("w", 1, "b+", None, "ชาร์จเต็มไว้ตลอด"),
    4: ("m", 1, 2, None, "น้ำเข้าบ้านแล้ว ห้ามแตะ"),
    5: ("w", 1, 2, None, "ใส่เสื้อแขนยาว"),
    6: ("m", 1, 2, None, "สายด่วน ปภ. 1784"),
    7: ("w", 1, 2, None, "ปล่อยของ เอาคนรอด"),
}
STAMPS = {1: "หยิบก่อน!", 2: "กันน้ำ!", 3: "ชาร์จไว้!", 4: "ปิดก่อน!", 5: "ห้ามเท้าเปล่า!", 6: "นัดไว้!", 7: "ห้ามกลับ!"}
STEPS = {0: {"who": "w", "b": HK["breath"], "c": HK["transfer"]}}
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
stamp_svg = "".join(f'<g transform="translate({sc.PX + sc.PW / 2},{sc.PY + 360})"><g id="stamp{i}" opacity="0"><g transform="rotate(-12)">'
             f'<rect x="-160" y="-62" width="320" height="124" rx="16" fill="#fff" fill-opacity=".92" stroke="#e0243a" stroke-width="12"/>'
             f'<rect x="-146" y="-48" width="292" height="96" rx="10" fill="none" stroke="#e0243a" stroke-width="4"/>'
             + sc.tx(0, 22, t, 64, "#e0243a") + '</g></g></g>' for i, t in STAMPS.items())
STAGE = (f'<svg id="stage" viewBox="0 0 1080 760" width="1080" height="760"><g clip-path="url(#stclip)">{sc.room()}{sc.sofa_back()}{sc.sofa_front()}'
         f'<g id="who-w">{sc.woman("w", 330, 470)}</g><g id="who-m" opacity="0">{sc.man("m", 330, 470)}</g>'
         f'<rect id="alarm" width="1080" height="760" fill="#e0243a" opacity="0"/>'
         f'<rect width="1080" height="760" fill="url(#vig)"/>'
         f'{sc.phone_frame().replace("%%SCREENS%%", screens_svg)}{stamp_svg}</g></svg>')

TAGS = ["<r>⚠ ประกาศอพยพ!</r> 10 นาที", "ข้อ 1 · <r>กระเป๋า + ยา</r>", "ข้อ 2 · <r>เอกสารสำคัญ</r>", "ข้อ 3 · <r>มือถือ + แบต</r>",
        "ข้อ 4 · <r>ปิดแก๊ส ตัดไฟ</r>", "ข้อ 5 · <r>รองเท้าหุ้มส้น</r>", "ข้อ 6 · <r>นัดจุดเจอ</r>", "ข้อ 7 · <r>ห้ามกลับเข้าไป</r>", "จำไว้ · <r>เตรียมวันนี้</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
tips_html = "\n".join(f'<div class="tip" id="tip{i}"><b>✓ ทำทันที</b> {SPEC[i][4]}</div>' for i in SPEC)
TR = ["กระเป๋า", "เอกสาร", "แบต", "แก๊ส/ไฟ", "รองเท้า", "จุดนัด", "ห้ามกลับ"]
tr_html = "".join(f'<div class="tr" id="tr{k + 1}"><div class="c">{k + 1}<i>!</i></div><div class="l">{t}</div></div>' for k, t in enumerate(TR))

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS)
# ฮุกเต็มจอ: แจ้งเตือน "ประกาศอพยพ" + นาฬิกา 10:00 นับถอยหลัง + น้ำขึ้นจากล่าง + แดงกระพริบ
STRIPE = "".join(f'<path d="M{x},0 l60,0 l-60,80 l-60,0Z" fill="#111"/>' for x in range(0, 1200, 120))
WAVES = "".join(f'<path d="M{x},0 q45,-30 90,0 t90,0" stroke="#bfe6ff" stroke-width="10" fill="none"/>' for x in range(-90, 1170, 180))
MZ = (f'<svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs><linearGradient id="mzbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a0b14"/><stop offset="1" stop-color="#1a0306"/></linearGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#mzbg)"/><rect id="mzflash" width="1080" height="1920" fill="#ff1f3a" opacity="0"/>'
      f'<g><rect width="1080" height="80" fill="#ffd23f"/>{STRIPE}</g><g transform="translate(0,1840)"><rect width="1080" height="80" fill="#ffd23f"/>{STRIPE}</g>'
      f'<g id="mzban"><rect x="70" y="200" width="940" height="200" rx="40" fill="#e0243a" stroke="#fff" stroke-width="10"/>'
      f'<text x="540" y="340" font-size="120" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit">⚠ ประกาศอพยพ</text></g>'
      f'<text x="540" y="560" font-size="64" font-weight="800" fill="#ffb3b3" text-anchor="middle" font-family="Kanit">ออกจากบ้านภายใน</text>'
      f'<text id="mzt" x="540" y="900" font-size="330" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit" stroke="#1e1e24" stroke-width="30" paint-order="stroke">10:00</text>'
      f'<g id="mzwater" transform="translate(0,1920)"><rect y="0" width="1080" height="1100" fill="#2f7fd0" opacity=".85"/><g>{WAVES}</g></g>'
      f'</svg>')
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
