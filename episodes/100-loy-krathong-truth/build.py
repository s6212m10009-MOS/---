"""ตอน 100 ลอยกระทงปีนี้ ระวังสารหนู (คนวัย 40+) — ฉากห้องนั่งเล่น ep.097 + มือถือ + ฮุกคืนลอยกระทง
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
import scenes as sc
import screens100 as s98
from screens100 import krathong, DEFS as KDEFS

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


HK = {k: word_t(0, w) for k, w in [("tue", "วันอังคาร"), ("sai", "แม่น้ำสาย"), ("kok", "หรือแม่น้ำกก"), ("stop", "อย่าเพิ่ง"), ("ars", "มีสารหนู")]}
st = lambda i, k: SYNC[i][min(k, len(SYNC[i]) - 1)][0]

# ---------- จังหวะแต่ละซีน: (คนในฉาก, ขั้น b ที่ท่อนซับ, ขั้น c ที่ท่อนซับ, ท่อนที่ตราแดงลง/None=อัตโนมัติ, แถบเขียว, หัวแถบ) ----------
SPEC = {
    1: ("w", 2, 3, 3, "ติดตามประกาศจังหวัด", "รู้ไว้"),
    2: ("m", 2, 3, None, "กินอาหารหลากหลายแหล่ง", "รู้ไว้"),
    3: ("w", 0, 2, None, "ลอยจากบนท่า ไม่ต้องลงน้ำ", "ทำทันที"),
    4: ("m", 2, 4, None, "เห็นคนตกน้ำ โยนของลอย โทร 1669", "ทำทันที"),
    5: ("w", 1, 3, None, "ขอตรวจน้ำประปาหมู่บ้าน", "ทำทันที"),
    6: ("m", 1, 2, None, "บอกหมอว่าสัมผัสน้ำกก/สาย", "ทำทันที"),
}
STAMPS = {1: "เกินมาตรฐาน!", 2: "อันตราย!", 3: "ห้ามสัมผัส!", 4: "ห้ามลงน้ำ!", 5: "เข้าใจผิด!", 6: "ไปหาหมอ!"}
STEPS = {0: {"who": "w", "b": HK["stop"], "c": HK["ars"]}}
for i, (who, kb, kc, ks, tip, lab) in SPEC.items():
    b = st(i, 0) + 1.1 if kb == 0 else st(i, kb)
    c = b + 1.0 if kc == "b+" else st(i, kc)
    stamp = st(i, ks) + 0.6 if ks is not None else c + 1.0
    stamp = min(stamp, SCE[i] - 1.9)
    STEPS[i] = {"who": who, "b": b, "c": c, "stamp": round(stamp, 2), "tip": round(stamp + 0.45, 2), "sy": 0}
STEPS[7] = {"who": "both", "rules": [st(7, 1), st(7, 1) + 0.6, st(7, 2)], "dial": st(7, 2), "share": st(7, 4)}

# ---------- เวที ----------
SCR = s98.screens()
screens_svg = ""
for (i, step), svg in SCR.items():
    screens_svg += f'<g id="s{i}{step}" class="scr" opacity="0">{svg.replace("%%ID%%", f"s{i}{step}")}</g>'
stamp_svg = "".join(f'<g transform="translate({sc.PX + sc.PW / 2},{sc.PY + 360})"><g id="stamp{i}" opacity="0"><g transform="rotate(-12)">'
             f'<rect x="-160" y="-62" width="320" height="124" rx="16" fill="#fff" fill-opacity=".92" stroke="#e0243a" stroke-width="12"/>'
             f'<rect x="-146" y="-48" width="292" height="96" rx="10" fill="none" stroke="#e0243a" stroke-width="4"/>'
             + sc.tx(0, 20, t, 64 if len(t) <= 9 else 50, "#e0243a") + '</g></g></g>' for i, t in STAMPS.items())
STAGE = (f'<svg id="stage" viewBox="0 0 1080 760" width="1080" height="760"><g clip-path="url(#stclip)">{sc.room()}{sc.sofa_back()}{sc.sofa_front()}'
         f'<g id="who-w">{sc.woman("w", 330, 470)}</g><g id="who-m" opacity="0">{sc.man("m", 330, 470)}</g>'
         f'<rect id="alarm" width="1080" height="760" fill="#e0243a" opacity="0"/>'
         f'<rect width="1080" height="760" fill="url(#vig)"/>'
         f'{sc.phone_frame().replace("%%SCREENS%%", screens_svg)}{stamp_svg}</g></svg>')

TAGS = ["<r>⚠ ระวัง!</r> สารหนูในน้ำ", "ข่าว · <r>แม่น้ำสาย</r>", "ข่าว · <r>แม่น้ำกก-รวก</r>", "ข้อ 1 · <r>อย่าสัมผัสน้ำ</r>",
        "ข้อ 2 · <r>ห้ามลงเก็บกระทง</r>", "ข้อ 3 · <r>ต้มน้ำไม่ช่วย!</r>", "ข้อ 4 · <r>มีอาการ ไปหาหมอ</r>", "ลอยแบบ<r>ปลอดภัย</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))
tips_html = "\n".join(f'<div class="tip" id="tip{i}"><b>✓ {SPEC[i][5]}</b> {SPEC[i][4]}</div>' for i in SPEC)
TR = ["ไม่สัมผัส", "ไม่ลงน้ำ", "ต้มไม่ช่วย", "หาหมอ"]
tr_html = "".join(f'<div class="tr" id="tr{k + 3}"><div class="c">{k + 1}<i>✓</i></div><div class="l">{t}</div></div>' for k, t in enumerate(TR))

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS)
WAV = "".join(f'<path d="M{(k * 137) % 1100 - 60},{1080 + k * 70} q50,-24 100,0 t100,0 t100,0" stroke="#9fd8ff" stroke-opacity=".4" stroke-width="6" fill="none"/>' for k, _ in enumerate(range(12)))
BUB = "".join(f'<circle class="bub" cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#e0ff9a" stroke-width="5"/>' for x, y, r in [(180, 1500, 26), (420, 1380, 18), (700, 1600, 30), (880, 1300, 20), (300, 1750, 22), (620, 1250, 16)])
MZ = (f'<svg viewBox="0 0 1080 1920" width="1080" height="1920">{KDEFS}<defs><linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060b22"/><stop offset="1" stop-color="#1c2a5a"/></linearGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#nsky)"/>' + "".join(f'<circle cx="{(k * 211) % 1080}" cy="{80 + (k * 97) % 800}" r="3" fill="#fff8d8"/>' for k in range(30))
      + '<circle cx="760" cy="420" r="330" fill="url(#moonG)"/><circle cx="760" cy="420" r="130" fill="#fff6d0"/>'
      + '<rect y="1000" width="1080" height="920" fill="url(#riv)"/><rect id="mztox" y="1000" width="1080" height="920" fill="#6fd23a" opacity="0"/>' + WAV
      + "".join(f'<g transform="translate({x},{y}) scale({s})">{krathong(1)}</g>' for x, y, s in [(170, 1180, 1.1), (900, 1260, 1.3), (380, 1700, 1.6)])
      + f'<g id="mzbub" opacity="0">{BUB}</g>'
      + f'<g id="mzhand"><path d="M700,900 Q690,400 720,-40 L840,-40 Q820,400 810,900 Q760,960 700,900Z" fill="#f2c9a2" stroke="#1e1e24" stroke-width="10"/>'
      + f'<g transform="translate(640,1000) scale(2.4)">{krathong(1)}</g>'
      + "".join(f'<rect x="{x}" y="905" width="30" height="70" rx="15" fill="#f2c9a2" stroke="#1e1e24" stroke-width="7"/>' for x in (690, 724, 758, 792)) + '</g>'
      + '<g id="mzas" opacity="0"><circle cx="540" cy="760" r="150" fill="#e0243a" stroke="#fff" stroke-width="12"/><text x="540" y="810" font-size="150" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit">As</text></g>'
      + '<rect width="1080" height="150" y="120" fill="#e0243a"/><text x="540" y="225" font-size="76" font-weight="800" fill="#fff" text-anchor="middle" font-family="Kanit">⚠ ด่วน · ลอยกระทงปีนี้</text>'
      + '<rect id="mzred" width="1080" height="1920" fill="#c1121f" opacity="0"/></svg>')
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
