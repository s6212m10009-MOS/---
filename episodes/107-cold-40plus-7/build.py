"""ตอน 107 หนาวมาแล้ว 7 ข้อ (คนวัย 40+) — ฉากห้องนั่งเล่น ep.097 + มือถือ "เช็กอาการหัวใจ" + ฮุกอันตราย
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
import scenes as sc
import screens107 as s98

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
HK.update({k: round(LINES[0]["start"] + v, 2) for k, v in dict(dad=0.69, cop=2.9, launder=5.29, breath=6.2, transfer=7.63, heart=6.2, minute=7.63, seven=10.98, age=9.0, save=12.39).items()})
st = lambda i, k: SYNC[i][min(k, len(SYNC[i]) - 1)][0]

# ---------- จังหวะแต่ละซีน: (คนในฉาก, ขั้น b ที่ท่อนซับ, ขั้น c ที่ท่อนซับ, ท่อนที่ตราแดงลง/None=อัตโนมัติ, รู้ทัน) ----------
SPEC = {
    1: ("w", 1, 2, None, "มีความดัน วัดทุกวัน"),
    2: ("m", 1, 2, None, "ลุกช้าๆ นั่งก่อน 1 นาที"),
    3: ("w", 1, 2, None, "ห้องน้ำมีราวจับ"),
    4: ("m", 1, 2, None, "ดื่มน้ำอุ่นแทน"),
    5: ("w", 1, 2, None, "เปิดหน้าต่างระบายอากาศ"),
    6: ("m", 1, 2, None, "ถามสิทธิ์ที่ รพ. ใกล้บ้าน"),
    7: ("w", 2, 3, None, "อย่าถูแรงๆ ให้อุ่นค่อยเป็นค่อยไป"),
}
STAMPS = {1: "อันตราย!", 2: "ระวัง!", 3: "ระวัง!", 4: "ห้ามดื่ม!", 5: "ห้ามจุด!", 6: "ทำเลย!", 7: "ด่วน!"}
STEPS = {0: {"who": "w", "b": HK["cop"], "c": HK["heart"]}}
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

TAGS = ["<r>⚠ หนาวมาแล้ว!</r> คนวัย 40+", "ข้อ 1 · <r>ความดันขึ้น</r>", "ข้อ 2 · <r>อย่าลุกพรวด</r>", "ข้อ 3 · <r>อาบน้ำอุ่น</r>",
        "ข้อ 4 · <r>ห้ามเหล้าแก้หนาว</r>", "ข้อ 5 · <r>ห้ามเตาถ่าน</r>", "ข้อ 6 · <r>วัคซีนไข้หวัด</r>", "ข้อ 7 · <r>ตัวเย็นเกิน</r>", "จำไว้ · <r>ห่วงพ่อแม่</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
tips_html = "\n".join(f'<div class="tip" id="tip{i}"><b>✓ ทำทันที</b> {SPEC[i][4]}</div>' for i in SPEC)
TR = ["ความดัน", "ตื่นเช้า", "อาบน้ำ", "เหล้า", "เตาถ่าน", "วัคซีน", "ตัวเย็น"]
tr_html = "".join(f'<div class="tr" id="tr{k + 1}"><div class="c">{k + 1}<i>!</i></div><div class="l">{t}</div></div>' for k, t in enumerate(TR))

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS)
FROST = "".join(f'<path class="fr" d="{d}" fill="#e8f6ff" fill-opacity=".85" stroke="#bfe6ff" stroke-width="4"/>' for d in [
    "M0,0 L320,0 L250,60 L300,120 L180,140 L220,230 L90,210 L110,330 L0,300Z", "M1080,0 L760,0 L830,70 L770,140 L900,150 L860,250 L990,220 L980,340 L1080,320Z",
    "M0,1920 L340,1920 L260,1840 L320,1760 L190,1750 L230,1640 L90,1680 L100,1540 L0,1580Z", "M1080,1920 L740,1920 L820,1840 L760,1760 L890,1750 L850,1640 L990,1680 L980,1540 L1080,1580Z"])
CRK = "".join(f'<path class="ick" pathLength="1" d="{d}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>' for d in
              ["M540,960 L420,820 L380,600 L250,480", "M540,960 L700,860 L760,640 L900,520", "M540,960 L420,1120 L300,1300 L200,1500", "M540,960 L680,1140 L720,1380 L880,1560", "M540,960 L540,700 L600,420"])
SNOW = "".join(f'<circle class="sn" cx="{(k * 173) % 1080}" cy="{(k * 311) % 1920}" r="{4 + k % 5}" fill="#fff" opacity=".85"/>' for k in range(40))
MZ = (f'<svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs><linearGradient id="mzbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b2a44"/><stop offset="1" stop-color="#3a7fb8"/></linearGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#mzbg)"/>{SNOW}'
      f'<g transform="translate(540,1040)"><rect x="-70" y="-560" width="140" height="900" rx="70" fill="#fff" stroke="#1e1e24" stroke-width="12"/>'
      f'<circle cy="420" r="140" fill="#d0142c" stroke="#1e1e24" stroke-width="12"/><rect id="merc" x="-34" y="-500" width="68" height="900" rx="34" fill="#d0142c"/>'
      + "".join(f'<path d="M70,{y} H120" stroke="#fff" stroke-width="8"/>' for y in range(-480, 300, 80)) + '</g>'
      f'<text id="mzt" x="540" y="380" font-size="210" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit" stroke="#1e1e24" stroke-width="28" paint-order="stroke">32°C</text>'
      f'<text x="540" y="200" font-size="96" font-weight="800" fill="#ffd23f" text-anchor="middle" font-family="Kanit" stroke="#1e1e24" stroke-width="22" paint-order="stroke">หนาวมาแล้ว!</text>'
      f'<text id="mzs2" x="540" y="1700" font-size="54" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit" stroke="#1e1e24" stroke-width="14" paint-order="stroke" opacity="0">ดอยอินทนนท์ 9°C (14 พ.ย.)</text>'
      f'{FROST}{CRK}<rect id="mzred" width="1080" height="1920" fill="#e8f6ff" opacity="0"/></svg>')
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
