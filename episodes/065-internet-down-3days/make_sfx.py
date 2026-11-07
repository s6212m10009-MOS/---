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
SC = [0.0] + [L[i]["start"] - 0.2 for i in range(1, 9)]
SCE = SC[1:] + [TOTAL]
at = lambda i, f: SC[i] + f * (SCE[i] - SC[i])
out = np.zeros(int(SR * (TOTAL + 1)))


def put(t, sid, gain=1.0, seed=1):
    x = bank.render(sid, seed=seed)[0].mean(axis=1)
    k = int(t * SR)
    x = x[: len(out) - k]
    out[k:k + len(x)] += x * gain


put(0.05, "cut_hit/sub", 0.9)
_t = np.arange(int(SR * (SC[1] - 0.3))) / SR
_f = 800 + 350 * np.sign(np.sin(2 * np.pi * 1.6 * _t)) * 0 + 350 * np.abs(np.sin(2 * np.pi * 1.6 * _t))
_siren = 0.22 * np.sin(2 * np.pi * np.cumsum(_f) / SR) * np.minimum(1, (SC[1] - 0.3 - _t) / 0.4)
out[:len(_siren)] += _siren
for j in range(8): put(0.3 + j * 0.7, "pro_notify/ding_1930", 0.4, j + 1)
put(SC[1] - 0.2, "pro_whoosh_big/swell", 0.5)
for i in range(1, 8):
    put(SC[i] - 0.1, "pro_whoosh_big/swell", 0.3, i)
    put(SC[i] + 0.9, "knock/plastic", 0.8, i); put(SC[i] + 1.3, "pop/%d" % (i % 4), 0.7, i)
put(SC[8] + 0.3, "pro_notify/ding_1822", 0.7)

out = np.clip(out, -.98, .98)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx.wav", round(len(out) / SR, 1), "s peak", round(float(np.abs(out).max()), 2))
