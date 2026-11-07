"""SFX ตอน 064 จากธนาคารเสียง earshot (render ในเครื่อง ไม่ใช้ torch)
  python make_sfx.py -> video/audio_gm/sfx.wav (mono 48kHz ยาวเท่า timing_gm.json)
ต้องมี scipy/soundfile; โค้ด earshot อยู่ ../../earshot-main/earshot-main"""
import json, sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "earshot-main" / "earshot-main"))
import earshot.forge.bank as bank

SR = 48000
timing = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L = timing["total"], timing["lines"]
SC = [0.0] + [L[i]["start"] - 0.2 for i in range(1, 8)]
SCE = SC[1:] + [TOTAL]
at = lambda i, f: SC[i] + f * (SCE[i] - SC[i])
out = np.zeros(int(SR * (TOTAL + 1)))


def put(t, sid, gain=1.0, seed=1):
    x = bank.render(sid, seed=seed)[0].mean(axis=1)
    k = int(t * SR)
    x = x[: len(out) - k]
    out[k:k + len(x)] += x * gain


put(0.35, "drip/drop", 0.8, 1); put(1.9, "drip/drop", 0.7, 2); put(3.6, "cut_hit/sub", 0.7)
put(SC[1], "pro_whoosh_big/swell", 0.5)
for j, f in enumerate([0.30, 0.45, 0.60, 0.75]):
    put(at(1, f), "pop/%d" % j, 0.8, j + 1)
put(at(2, 0.25), "knock/plastic", 0.9); put(at(2, 0.6), "pop/1", 0.7)
put(at(3, 0.25), "pop/2", 0.8); put(at(3, 0.6), "pro_click/soft", 0.7)
put(at(4, 0.25), "pro_notify/ding_1930", 0.7)
put(at(5, 0.20), "drip/drop", 0.8, 3); put(at(5, 0.5), "pop/3", 0.8)
for j, f in enumerate([0.25, 0.42, 0.59, 0.76]):
    put(at(6, f), "pro_click/soft", 0.8, j + 1)
put(at(6, 0.9), "pro_notify/ding_2045", 0.6)
put(at(7, 0.12), "pro_notify/ding_1822", 0.7)

out = np.clip(out, -.98, .98)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx.wav", round(len(out) / SR, 1), "s peak", round(float(np.abs(out).max()), 2))
