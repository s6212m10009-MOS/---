"""ตอน 123 ขุนรองปลัดชู — สร้าง video/data.js (เวลาเปลี่ยนฉาก + ซับที่ซิงก์กับเสียง) และเขียนความยาวลง index.html
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
N = len(LINES)

body = (HERE / "script.md").read_text(encoding="utf-8").split("## ซับ", 1)[1]
rows = [re.sub(r"^\d+\.\s*", "", l).strip() for l in body.splitlines() if re.match(r"^\d+\.", l)]
assert len(rows) == N, len(rows)


def chunk(text, limit=22):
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
        starts[k] = max(starts[k], starts[k - 1] + .6)
    off = LINES[i]["start"]
    SYNC.append([[round(off + s, 2), round(off + (starts[k + 1] if k + 1 < len(starts) else t1 + .35), 2)] for k, s in enumerate(starts)])

SC = [0.0] + [round(LINES[i]["start"] - 0.25, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
LABELS = ["บทนำ · 400 ต่อหลายพัน", "ฉาก 01 · กองอาทมาต", "ฉาก 02 · อ่าวหว้าขาว", "ฉาก 03 · ทัพหนุนไม่มา", "ฉาก 04 · ไม่ได้กลับบ้าน", "ฉาก 05 · คนที่แพ้"]
# ความดังเสียงพากย์ 30 fps สำหรับขยับปาก (0..1)
ev = envelope(V / "audio_gm" / "vo.wav")
hop = SR // 30
fr = ev[: len(ev) // hop * hop].reshape(-1, hop).mean(1)
fr = np.clip(fr / (np.percentile(fr[fr > fr.max() * 0.05], 90) + 1e-9), 0, 1.2)
ENV = [round(float(x), 2) for x in fr]
def kw(li, word, nth=0):
    ch = json.loads((V / "audio_gm" / f"{li:02}.json").read_text(encoding="utf-8"))
    txt = "".join(c["w"] for c in ch); k = -1
    for _ in range(nth + 1):
        k = txt.index(word, k + 1)
    return round(LINES[li]["start"] + ch[k]["t"] / timing["tempo"], 2)


KW = dict(four=kw(0, "สี่ร้อย"), many=kw(0, "หลายพัน"), nohelp=kw(0, "ไม่มา"), alone=kw(0, "ใครเคย"), watch=kw(0, "ดูให้จบ"), why=kw(0, "ทำไม"), year=kw(1, "ปีสองพัน"), chu=kw(1, "ขุนรอง"),
          atm=kw(1, "กองอาทมาต"), wa=kw(2, "อ่าวหว้าขาว"), two=kw(2, "ดาบสองมือ"), charge=kw(2, "บุกเข้า"), noretreat=kw(2, "ไม่มีใครถอย"), main=kw(3, "ทัพใหญ่"), notcome=kw(3, "กลับไม่มา"),
          surround=kw(3, "ถูกล้อม"), nodrop=kw(3, "ไม่มีใครวาง"), rout=kw(4, "แตกพ่าย"), caught=kw(4, "ถูกจับ"), home=kw(4, "ไม่ได้กลับบ้าน"), win=kw(5, "ผู้ชนะ"), lose=kw(5, "คนที่แพ้"), q=kw(5, "ถ้าทีม"), cmt=kw(5, "พิมพ์คำตอบ"))
print(KW)
# จังหวะฟัน/ต่อย (ใช้ร่วมกันทั้งภาพและเสียง)
HITS = []
def seg(a, b, step, kind):
    t = a
    k = 0
    while t < b:
        HITS.append(dict(t=round(t, 3), kind=kind, side=(1 if k % 2 == 0 else -1), k=k)); t += step; k += 1
seg(0.6, KW["watch"] - 0.3, 0.5, "hook")
seg(KW["charge"] - 0.1, KW["main"] - 0.2, 0.38, "battle")
seg(KW["surround"], KW["rout"] - 0.3, 0.45, "battle2")
FIGHT = [[0, KW["watch"] - 0.1], [KW["wa"], KW["main"]], [KW["surround"] - 0.2, KW["rout"] + 0.5]]
print(len(HITS), "hits")
DATA = dict(KW=KW, HITS=HITS, FIGHT=FIGHT, TOTAL=TOTAL, SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, LABELS=LABELS, ENV=ENV)
(V / "data.js").write_text("window.D = " + json.dumps(DATA, ensure_ascii=False) + ";\n", encoding="utf-8")
html = (V / "index.html").read_text(encoding="utf-8")
html = re.sub(r'data-duration="[\d.]+"', f'data-duration="{TOTAL}"', html)
(V / "index.html").write_text(html, encoding="utf-8")
print("data.js ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i], len(CAPS[i]), "ซับ")
