"""ตอน 097 7 มุกแก๊งคอลเซ็นเตอร์ (คนวัย 40+) — ฉากการ์ตูนห้องนั่งเล่น + มือถือจอใหญ่ + ฝั่งมิจฉาชีพ
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
import scenes as sc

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


HK = {k: word_t(0, w) for k, w in [("cop", "ตำรวจ"), ("launder", "ฟอกเงิน"), ("transfer", "ต้องโอนเงิน"), ("age", "คนวัย"), ("seven", "เจ็ดมุก"), ("save", "กดบันทึก")]}
st = lambda i, k: SYNC[i][min(k, len(SYNC[i]) - 1)][0]

# ---------- จังหวะแต่ละซีน: (คนในฉาก, ขั้น b ที่ท่อนซับ, ขั้น c ที่ท่อนซับ, ท่อนที่ตราแดงลง/None=อัตโนมัติ, รู้ทัน) ----------
SPEC = {
    1: ("w", 1, 3, None, "ไม่ได้ส่งของ = วางสายเลย"),
    2: ("m", 1, 2, 3, "ตำรวจจริง ไม่ให้โอนเงินทางโทรศัพท์"),
    3: ("w", 1, 2, 3, "วางสาย แล้วโทรหาลูกเบอร์เดิมเอง"),
    4: ("m", 1, 2, None, "ห้ามลงแอปจากลิงก์ในแชต"),
    5: ("w", 1, 2, None, "คืนเงินจริง ไม่ต้องจ่ายอะไรก่อน"),
    6: ("m", 1, 2, 3, "ห้ามกด 9 วางสายทันที"),
    7: ("w", 1, 2, None, "หน่วยงานรัฐ ไม่ส่งลิงก์ให้กรอกรหัส"),
}
STEPS = {0: {"who": "w", "b": HK["launder"], "c": HK["transfer"]}}
for i, (who, kb, kc, ks, tip) in SPEC.items():
    b, c = st(i, kb), st(i, kc)
    stamp = st(i, ks) if ks is not None else max(c + 1.3, SCE[i] - 2.3)
    stamp = min(stamp, SCE[i] - 1.3)
    STEPS[i] = {"who": who, "b": b, "c": c, "crook": c, "stamp": round(stamp, 2), "tip": round(stamp + 0.45, 2), "sy": 210 if i == 6 else 0}
STEPS[8] = {"who": "both", "rules": [st(8, 0), st(8, 1), st(8, 2)], "dial": st(8, 3), "share": st(8, 4)}

# ---------- เวที ----------
SCR = sc.screens()
screens_svg = ""
for (i, step), svg in SCR.items():
    screens_svg += f'<g id="s{i}{step}" class="scr" opacity="0">{svg.replace("%%ID%%", f"s{i}{step}")}</g>'
stamp_svg = (f'<g transform="translate({sc.PX + sc.PW / 2},{sc.PY + 360})"><g id="stamp" opacity="0"><g transform="rotate(-12)">'
             f'<rect x="-160" y="-62" width="320" height="124" rx="16" fill="#fff" fill-opacity=".9" stroke="#e0243a" stroke-width="12"/>'
             f'<rect x="-146" y="-48" width="292" height="96" rx="10" fill="none" stroke="#e0243a" stroke-width="4"/>'
             + sc.tx(0, 22, "มิจฉาชีพ!", 64, "#e0243a") + '</g></g></g>')
STAGE = (f'<svg id="stage" viewBox="0 0 1080 760" width="1080" height="760"><g clip-path="url(#stclip)">{sc.room()}{sc.sofa_back()}{sc.sofa_front()}'
         f'<g id="who-w">{sc.woman("w", 330, 470)}</g><g id="who-m" opacity="0">{sc.man("m", 330, 470)}</g>'
         f'<rect id="alarm" width="1080" height="760" fill="#e0243a" opacity="0"/>'
         f'<rect width="1080" height="760" fill="url(#vig)"/>'
         f'{sc.phone_frame().replace("%%SCREENS%%", screens_svg)}{stamp_svg}{sc.crook()}</g></svg>')

TAGS = ["แก๊งคอลเซ็นเตอร์ · <r>7 มุก</r>", "มุก 1 · <r>พัสดุผิดกฎหมาย</r>", "มุก 2 · <r>ตำรวจวิดีโอคอล</r>", "มุก 3 · <r>ลูกโดนจับ</r>",
        "มุก 4 · <r>การไฟฟ้าคืนเงิน</r>", "มุก 5 · <r>ร้านค้าคืนเงิน</r>", "มุก 6 · <r>เบอร์จะถูกระงับ</r>", "มุก 7 · <r>เงินคืนภาษี</r>", "รู้ทัน · <r>3 ข้อจำง่าย</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
tips_html = "\n".join(f'<div class="tip" id="tip{i}"><b>✓ รู้ทัน</b> {SPEC[i][4]}</div>' for i in SPEC)
TR = ["พัสดุ", "วิดีโอคอล", "ลูกโดนจับ", "การไฟฟ้า", "คืนเงิน", "ระงับเบอร์", "คืนภาษี"]
tr_html = "".join(f'<div class="tr" id="tr{k + 1}"><div class="c">{k + 1}<i>✕</i></div><div class="l">{t}</div></div>' for k, t in enumerate(TR))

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
