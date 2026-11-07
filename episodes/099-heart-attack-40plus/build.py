"""ตอน 099 7 ข้อหัวใจวาย (คนวัย 40+) — ฉากห้องนั่งเล่น ep.097 + มือถือ "เช็กอาการหัวใจ" + ฮุกอันตราย
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
import scenes as sc
import screens099 as s98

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


HK = {k: word_t(0, w) for k, w in [("dad", "แม่เป็นอะไร"), ("cop", "เจ็บแน่นหน้าอก"), ("launder", "เหงื่อแตก"), ("transfer", "นี่อาจเป็น"), ("minute", "ทุกนาที"), ("age", "คนวัย"), ("seven", "เจ็ดข้อ"), ("save", "กดบันทึก")]}
# v2: วัดจากช่วงเสียงจริงของ 00_t.wav (สัดส่วนตัวอักษรเร็วไป ~0.4 วิ เพราะ "พ่อ!" มีหยุดยาว)
HK.update({k: round(LINES[0]["start"] + v, 2) for k, v in dict(dad=0.62, cop=1.72, launder=2.5, breath=3.0, transfer=4.07, heart=4.7, minute=5.8, seven=8.0, age=9.05, save=10.96).items()})
st = lambda i, k: SYNC[i][min(k, len(SYNC[i]) - 1)][0]

# ---------- จังหวะแต่ละซีน: (คนในฉาก, ขั้น b ที่ท่อนซับ, ขั้น c ที่ท่อนซับ, ท่อนที่ตราแดงลง/None=อัตโนมัติ, รู้ทัน) ----------
SPEC = {
    1: ("w", 0, 1, None, "เกิน 5 นาทีไม่หาย โทร 1669"),
    2: ("m", 1, 2, None, "ปวดกรามก็ใช่ อย่ามองข้าม"),
    3: ("w", 0, "b+", None, "อย่าคิดว่าแค่ร้อนหรือเหนื่อย"),
    4: ("m", 1, 2, None, "อย่าซื้อยากระเพาะกินเอง"),
    5: ("w", 1, 2, None, "นั่งพิง คลายเสื้อผ้าให้หลวม"),
    6: ("m", 1, 2, None, "เปิดประตูบ้าน รอรถพยาบาล"),
    7: ("w", 1, 2, None, "กดกลางอก ลึก 5 ซม."),
}
STAMPS = {1: "อันตราย!", 2: "อันตราย!", 3: "อันตราย!", 4: "อันตราย!", 5: "หยุด!", 6: "ห้ามขับ!", 7: "กดเลย!"}
STEPS = {0: {"who": "w", "b": HK["cop"], "c": HK["heart"]}}
for i, (who, kb, kc, ks, tip) in SPEC.items():
    b = st(i, 0) + 1.1 if kb == 0 else st(i, kb)
    c = b + 1.0 if kc == "b+" else st(i, kc)
    stamp = st(i, ks) if ks is not None else c + 1.0
    stamp = min(stamp, SCE[i] - 1.9)
    STEPS[i] = {"who": who, "b": b, "c": c, "stamp": round(stamp, 2), "tip": round(stamp + 0.45, 2), "sy": -150 if i in (5, 7) else (-60 if i == 6 else 0)}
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

TAGS = ["<r>⚠ อันตราย!</r> หัวใจวาย", "ข้อ 1 · <r>เจ็บแน่นหน้าอก</r>", "ข้อ 2 · <r>ร้าวแขนซ้าย</r>", "ข้อ 3 · <r>เหงื่อแตก</r>",
        "ข้อ 4 · <r>หายใจไม่อิ่ม</r>", "ข้อ 5 · <r>หยุด นั่งพัก</r>", "ข้อ 6 · <r>ห้ามขับเอง</r>", "ข้อ 7 · <r>กดหน้าอก</r>", "จำไว้ · <r>อย่ารอดูอาการ</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
tips_html = "\n".join(f'<div class="tip" id="tip{i}"><b>✓ ทำทันที</b> {SPEC[i][4]}</div>' for i in SPEC)
TR = ["แน่นอก", "ร้าวแขน", "เหงื่อแตก", "หอบ", "นั่งพัก", "ห้ามขับ", "ปั๊มหัวใจ"]
tr_html = "".join(f'<div class="tr" id="tr{k + 1}"><div class="c">{k + 1}<i>!</i></div><div class="l">{t}</div></div>' for k, t in enumerate(TR))

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%STAGE%%": STAGE, "%%TAGS%%": tags_html, "%%TIPS%%": tips_html, "%%TRACK%%": tr_html,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
(V / "steps.json").write_text(json.dumps(DATA["STEPS"] | {"HK": HK, "SC": SC, "SCE": SCE}, ensure_ascii=False, indent=1), encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
print("HK", HK)
for i in range(N):
    print(i, SC[i], "->", SCE[i], STEPS.get(i))
