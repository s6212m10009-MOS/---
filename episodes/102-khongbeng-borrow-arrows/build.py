"""ตอน 102 ขงเบ้งยืมลูกธนู — สร้าง video/data.js (เวลาเปลี่ยนฉาก + ซับที่ซิงก์กับเสียง) และเขียนความยาวลง index.html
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
LABELS = ["บทนำ · โจทย์แสนดอก", "ฉาก 01 · โทษคือตาย", "ฉาก 02 · หุ่นฟางยี่สิบลำ", "ฉาก 03 · คืนหมอกลง", "ฉาก 04 · ฝนลูกธนู", "ฉาก 05 · ฟ้าสาง"]
DATA = dict(TOTAL=TOTAL, SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, LABELS=LABELS)
(V / "data.js").write_text("window.D = " + json.dumps(DATA, ensure_ascii=False) + ";\n", encoding="utf-8")
html = (V / "index.html").read_text(encoding="utf-8")
html = re.sub(r'data-duration="[\d.]+"', f'data-duration="{TOTAL}"', html)
(V / "index.html").write_text(html, encoding="utf-8")
print("data.js ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i], len(CAPS[i]), "ซับ")
