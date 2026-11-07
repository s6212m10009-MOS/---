"""ตอน 105 7 ข้อไข้เลือดออก (คนวัย 40+) — ฉากห้องนั่งเล่น ep.097 + มือถือ "เช็กอาการหัวใจ" + ฮุกอันตราย
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
import scenes as sc
import screens105 as s98
from screens105 import mosquito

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
HK.update({k: round(LINES[0]["start"] + v, 2) for k, v in dict(dad=0.69, cop=1.94, launder=3.55, breath=4.4, transfer=5.6, heart=6.1, minute=7.11, seven=9.51, age=10.43, save=11.8).items()})
st = lambda i, k: SYNC[i][min(k, len(SYNC[i]) - 1)][0]

# ---------- จังหวะแต่ละซีน: (คนในฉาก, ขั้น b ที่ท่อนซับ, ขั้น c ที่ท่อนซับ, ท่อนที่ตราแดงลง/None=อัตโนมัติ, รู้ทัน) ----------
SPEC = {
    1: ("w", 0, 2, None, "ไข้เกิน 2 วัน ไปหาหมอ"),
    2: ("m", 1, 2, None, "ปวดกระบอกตา สัญญาณเด่น"),
    3: ("w", 0, 1, None, "เลือดออกผิดปกติ ไป รพ."),
    4: ("m", 1, 2, None, "ลดไข้ใช้พาราฯ ตามฉลาก"),
    5: ("w", 1, "b+", None, "ไม่ใช่น้ำเย็นจัด"),
    6: ("m", 2, 3, None, "ไข้ลดแต่ซึม = อันตราย"),
    7: ("w", 1, 2, None, "หลังน้ำลด เก็บน้ำขังทันที"),
}
STAMPS = {1: "อันตราย!", 2: "สังเกต!", 3: "อันตราย!", 4: "ห้ามกิน!", 5: "ทำเลย!", 6: "ช็อกได้!", 7: "ทำเลย!"}
STEPS = {0: {"who": "w", "b": HK["cop"], "c": HK["heart"]}}
for i, (who, kb, kc, ks, tip) in SPEC.items():
    b = st(i, 0) + 1.1 if kb == 0 else st(i, kb)
    c = b + 1.0 if kc == "b+" else st(i, kc)
    stamp = st(i, ks) if ks is not None else c + 1.0
    stamp = min(stamp, SCE[i] - 1.9)
    STEPS[i] = {"who": who, "b": b, "c": c, "stamp": round(stamp, 2), "tip": round(stamp + 0.45, 2), "sy": -150 if i in (5,) else 0}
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

TAGS = ["<r>⚠ อันตราย!</r> ไข้เลือดออก", "ข้อ 1 · <r>ไข้สูงลอย</r>", "ข้อ 2 · <r>ปวดกระบอกตา</r>", "ข้อ 3 · <r>จุดเลือดออก</r>",
        "ข้อ 4 · <r>ห้ามแอสไพริน</r>", "ข้อ 5 · <r>เช็ดตัว จิบ ORS</r>", "ข้อ 6 · <r>ไข้ลด อันตราย</r>", "ข้อ 7 · <r>กำจัดน้ำขัง</r>", "จำไว้ · <r>อย่ารอ</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
tips_html = "\n".join(f'<div class="tip" id="tip{i}"><b>✓ ทำทันที</b> {SPEC[i][4]}</div>' for i in SPEC)
TR = ["ไข้สูง", "ปวดตา", "จุดเลือด", "ห้ามยา", "เช็ดตัว", "ไข้ลด!", "น้ำขัง"]
tr_html = "".join(f'<div class="tr" id="tr{k + 1}"><div class="c">{k + 1}<i>!</i></div><div class="l">{t}</div></div>' for k, t in enumerate(TR))

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS)
RIP = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .28:.0f}" fill="none" stroke="#7fd3e6" stroke-opacity=".35" stroke-width="4"/>' for x, y, r in [(200, 1500, 120), (820, 1380, 160), (520, 1700, 220), (300, 1180, 80), (900, 1760, 100)])
SKIN_ARM = ('<path d="M-80,2000 Q120,1640 1160,1560 L1160,2000Z" fill="#f2c9a8" stroke="#1e1e24" stroke-width="10"/>'
            '<path d="M120,1880 Q380,1700 900,1650" stroke="#e3a988" stroke-width="8" fill="none" opacity=".6"/>')
MZ = (f'<svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs><linearGradient id="mzbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16303a"/><stop offset="1" stop-color="#04121a"/></linearGradient>'
      f'<radialGradient id="mzeye"><stop offset="0" stop-color="#ff5a5a"/><stop offset="1" stop-color="#ff0000" stop-opacity="0"/></radialGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#mzbg)"/><rect y="1050" width="1080" height="870" fill="#0d3b47" opacity=".7"/>{RIP}'
      f'<g id="mzarm">{SKIN_ARM}</g>'
      f'<g id="mzq"><g id="mzs"><circle cx="150" cy="-10" r="60" fill="url(#mzeye)"/>{mosquito(4.2)}</g></g>'
      f'<g id="mzbite" opacity="0"><circle cx="560" cy="1700" r="70" fill="#d0142c"/><circle cx="600" cy="1680" r="26" fill="#d0142c"/><circle cx="520" cy="1730" r="20" fill="#d0142c"/></g>'
      f'<text x="540" y="300" font-size="92" font-weight="800" fill="#ffd23f" text-anchor="middle" font-family="Kanit" stroke="#1e1e24" stroke-width="22" paint-order="stroke">ยุงลายเต็มบ้าน!</text>'
      f'<text x="540" y="400" font-size="58" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit" stroke="#1e1e24" stroke-width="16" paint-order="stroke">หลังน้ำท่วม · ไข้เลือดออกพุ่ง</text>'
      f'<rect id="mzred" width="1080" height="1920" fill="#c1121f" opacity="0"/></svg>')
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
