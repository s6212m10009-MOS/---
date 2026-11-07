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
# ลมพายุฝุ่น: noise กรองต่ำ ดังช่วงฮุก แล้วเบาเป็นพื้นตลอดคลิป
_rng = np.random.default_rng(68)
_n = _rng.standard_normal(len(out))
from scipy.signal import butter, lfilter
_w = lfilter(*butter(2, [120 / (SR / 2), 900 / (SR / 2)], "band"), _n)
_tt = np.arange(len(out)) / SR
_env = np.where(_tt < SC[1], 0.15 + 0.85 * np.clip((_tt - 0.2) / 2.5, 0, 1), 0.18) * (1 + 0.35 * np.sin(2 * np.pi * 0.23 * _tt))
out += 0.5 * _w / np.abs(_w).max() * _env
put(0.4, "pro_whoosh_big/swell", 0.8, 9); put(1.5, "cut_hit/sub", 0.8, 2); put(2.5, "pro_notify/ding_1930", 0.5, 3)
put(SC[1] - 0.2, "pro_whoosh_big/swell", 0.5)
for i in range(1, 8):
    put(SC[i] - 0.1, "pro_whoosh_big/swell", 0.3, i)
    put(SC[i] + 0.3, "pop/%d" % (i % 4), 0.5, i)
put(SC[8] + 0.3, "pro_notify/ding_1822", 0.7)


# ---------- เสียงประกอบฉากตัวละคร (เวลาตรงกับ scenes.py) ----------
E = lambda i: SCE[i]
def noise_burst(t, dur, lo, hi, gain, seed):
    n = np.random.default_rng(seed).standard_normal(int(dur * SR))
    y = lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"), n)
    env = np.exp(-np.linspace(0, 6, len(y))) * np.minimum(1, np.arange(len(y)) / (0.01 * SR))
    k = int(t * SR); y = (y / np.abs(y).max() * env * gain)[: len(out) - k]; out[k:k + len(y)] += y
def hum(t0, t1, f, gain):
    k0, k1 = int(t0 * SR), int(t1 * SR); tt = np.arange(k1 - k0) / SR
    env = np.minimum(1, np.minimum(tt / 0.3, (t1 - t0 - tt) / 0.3))
    out[k0:k1] += gain * env * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * 2 * f * tt))
for c in range(4): noise_burst(0.5 + c * 0.9, 0.28, 300, 2200, 0.35, 40 + c)          # ไอ
a1, d1 = SC[1], E(1) - SC[1]; m1 = a1 + d1 * 0.45
put(a1 + 0.6, "swish/soft", 0.5, 1); put(a1 + 1.6, "pro_impact/short", 0.6, 1)
put(m1 + 0.1, "click/snap", 0.8, 1); put(m1 + 1.0, "swish/flick", 0.4, 2); put(m1 + 1.3, "pro_notify/ding_2045", 0.6, 1)
a2, d2 = SC[2], E(2) - SC[2]
put(a2 + 0.5, "pro_click/soft", 0.7, 1); put(a2 + 0.8, "pro_riser" if False else "pro_whoosh_big/swell", 0.25, 3)
for j in range(int(d2 * 0.45 / 0.12)): put(a2 + 0.8 + j * 0.12, "click/tink", 0.18, j)
put(a2 + 0.9 + d2 * 0.45, "pro_notify/ding_2296", 0.7, 1)
a3 = SC[3]; hum(a3 + 0.2, E(3) - 0.2, 110, 0.05); noise_burst(a3 + 0.2, E(3) - a3 - 0.4, 400, 3000, 0.0, 9)
put(a3 + 1.2, "pro_shimmer/m2", 0.45, 1); put(a3 + 3.5, "pro_shimmer/m3", 0.35, 2)
a4, d4 = SC[4], E(4) - SC[4]
put(a4 + 1.35, "impact/punch", 0.6, 1)
for j in range(int(d4 * 0.5 / 0.5)): put(a4 + 1.6 + j * 0.5, "click/tink", 0.3, j)
for j in range(int((E(4) - 0.3 - a4 - d4 * 0.55) / 0.9)): put(a4 + d4 * 0.55 + j * 0.9, "swipe/cloth", 0.5, j)
for j in range(3): put(a4 + d4 * 0.6 + j * 0.4, "drip/drop", 0.5, j)
a5, d5 = SC[5], E(5) - SC[5]; hum(a5 + 0.1, E(5) - 0.1, 62, 0.07)
put(a5 + 0.5, "toggle/on", 0.7, 1); put(a5 + d5 * 0.12, "swipe/glide", 0.5, 1)
a6, d6 = SC[6], E(6) - SC[6]; x6 = a6 + d6 * 0.55
for j in range(int((x6 - a6) / 0.22)): put(a6 + j * 0.22, "knock/plastic", 0.35, j)
put(x6, "pro_impact/deep", 0.8, 1)
a7, d7 = SC[7], E(7) - SC[7]
for c in range(2): noise_burst(a7 + 1.3 + c * 1.2, 0.35, 1500, 7000, 0.3, 70 + c)    # พ่นยา
for c in range(3): put(a7 + 2.6 + c * 0.7, "drip/drop", 0.45, c)
put(a7 + d7 * 0.62, "pro_notify/ding_2296", 0.6, 7); put(a7 + d7 * 0.62, "pro_pop_in/round", 0.6, 7)
for k in range(7): put(SC[8] + 1.1 + k * 0.28, "pro_pop_in/airy", 0.5, k)
out = np.clip(out, -.98, .98)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx.wav", round(len(out) / SR, 1), "s peak", round(float(np.abs(out).max()), 2))
