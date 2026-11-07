"""ตอน 122 ย่าโม ท้าวสุรนารี — สร้าง video/data.js (เวลาเปลี่ยนฉาก + ซับที่ซิงก์กับเสียง) และเขียนความยาวลง index.html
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
LABELS = ["บทนำ · อาวุธชิ้นแรก?", "ฉาก 01 · พ.ศ. 2369", "ฉาก 02 · ทุ่งสัมฤทธิ์", "ฉาก 03 · คืนนั้น", "ฉาก 04 · ท้าวสุรนารี", "ฉาก 05 · ย่าโม"]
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


KW = dict(drunk=kw(0, "เมาหลับ"), aware=kw(0, "รู้ตัว"), hands=kw(0, "มือเชลย"), know=kw(0, "คุณรู้ไหม"), nosword=kw(0, "ไม่ใช่ดาบ"), watch=kw(0, "ดูให้ถึง"),
          year=kw(1, "ปีสอง"), korat=kw(1, "นครราชสีมา"), sweep=kw(1, "กวาดต้อน"), mo=kw(1, "คุณหญิงโม"),
          field=kw(2, "ทุ่งสัมฤทธิ์"), smile=kw(2, "ยิ้มรับ"), cook=kw(2, "ทำกับข้าว"), wine=kw(2, "เลี้ยงเหล้า"), trust=kw(2, "วางใจ"),
          trust2=kw(3, "ความไว้ใจ"), night=kw(3, "คืนหนึ่ง"), sleep=kw(3, "ทหารเมา"), knife=kw(3, "หยิบมีด"), rise=kw(3, "ลุกขึ้น"),
          rout=kw(4, "แตกพ่าย"), king=kw(4, "รัชกาล"), title=kw(4, "ท้าวสุรนารี"),
          yamo=kw(5, "ย่าโม"), who=kw(5, "ใครเคย"), type=kw(5, "พิมพ์"))
print(KW)
HITS = []
def seg(a, b, step, kind):
    t, k = a, 0
    while t < b:
        HITS.append(dict(t=round(t, 3), kind=kind, side=(1 if k % 2 == 0 else -1), k=k)); t += step; k += 1
seg(KW["aware"] + 0.2, KW["know"] - 0.3, 0.42, "hook")
seg(KW["knife"] + 0.2, KW["rout"] - 0.4, 0.4, "battle")
HITS.sort(key=lambda h: h["t"])
FIGHT = [[KW["aware"], KW["know"] - 0.1], [KW["knife"], KW["rout"] - 0.2]]
print(len(HITS), "hits")
DATA = dict(KW=KW, HITS=HITS, FIGHT=FIGHT, TOTAL=TOTAL, SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, LABELS=LABELS, ENV=ENV)
(V / "data.js").write_text("window.D = " + json.dumps(DATA, ensure_ascii=False) + ";\n", encoding="utf-8")
html = (V / "index.html").read_text(encoding="utf-8")
html = re.sub(r'data-duration="[\d.]+"', f'data-duration="{TOTAL}"', html)
(V / "index.html").write_text(html, encoding="utf-8")
print("data.js ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i], len(CAPS[i]), "ซับ")
