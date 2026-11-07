"""สร้าง video/index.html ของ EP.058 ฝนเหล็กโอกินาว่า — แผนที่โลก 2.5D (พื้นแผนที่เอียง ทวีปนูน ป้ายตั้ง + ไดโอรามาไอโซเมตริก)
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice.py)
เขียน video/sync.json ไว้ให้ make_sfx.py ใช้จับจังหวะด้วย"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL = timing["total"]
LINES = timing["lines"]
N = len(LINES)
WORLD = (V / "world-path.txt").read_text()
SR = 16000

# ---------- จับเวลาซับจากพลังงานเสียง (วิธีเดียวกับตอน 047) ----------
def envelope(wav):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.abs(np.frombuffer(raw, dtype="<f4"))
    win = int(SR * 0.03)
    return np.convolve(x, np.ones(win) / win, mode="same")


SPOKEN = {"13,000": "หนึ่งหมื่นสามพัน", "180,000": "หนึ่งแสนแปดหมื่น", "1,300": "หนึ่งพันสามร้อย", "81": "แปดสิบเอ็ด", "58": "ห้าสิบแปด", "24": "ยี่สิบสี่", "77": "เจ็ดสิบเจ็ด", "TF": "ทีเอฟ", "1": "หนึ่ง"}
SYNC = []
for i, chunks in enumerate(CAPS):
    env = envelope(V / "audio_gm" / f"{i:02}_t.wav")
    voiced = np.where(env > env.max() * 0.08)[0]
    t0, t1 = voiced[0] / SR, voiced[-1] / SR
    def plen(s):
        for a, b in SPOKEN.items():
            s = s.replace(a, b)
        return len(re.sub(r"[\s\[\]]", "", s))
    w = [plen(c[0]) for c in chunks]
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
ck = lambda li, ci: SYNC[li][min(ci, len(SYNC[li]) - 1)][0]

