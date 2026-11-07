"""SFX ตอน 069 ตามตาราง script.md  python make_sfx.py -> video/audio_gm/sfx.wav"""
import json, sys, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, lfilter
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "earshot-main" / "earshot-main"))
import earshot.forge.bank as bank
SR = 48000
T = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L = T["total"], T["lines"]
NL = len(L)
SCL = [0.0] + [L[i]["start"] - 0.2 for i in range(1, NL)]
SCEL = SCL[1:] + [TOTAL]
LI = [0, None] + list(range(1, NL)); N = len(LI)
SC = [SCL[1] if k is None else SCL[k] for k in LI]
SCE = [SCL[1] if k is None else SCEL[k] for k in LI]
out = np.zeros(int(SR * (TOTAL + 1)))
tt = np.arange(len(out)) / SR
def put(t, sid, gain=1.0, seed=1):
    x = bank.render(sid, seed=seed)[0].mean(axis=1); k = int(t * SR); x = x[: len(out) - k]; out[k:k + len(x)] += x * gain
def nz(t, dur, lo, hi, gain, seed, decay=6):
    n = np.random.default_rng(seed).standard_normal(int(dur * SR))
    y = lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"), n)
    env = np.exp(-np.linspace(0, decay, len(y))) * np.minimum(1, np.arange(len(y)) / (0.01 * SR))
    k = int(t * SR); y = (y / np.abs(y).max() * env * gain)[: len(out) - k]; out[k:k + len(y)] += y
def tone(t0, t1, f, gain, f2=None):
    k0, k1 = int(t0 * SR), min(int(t1 * SR), len(out)); x = np.arange(k1 - k0) / SR
    fr = f if f2 is None else np.linspace(f, f2, len(x))
    ph = 2 * np.pi * np.cumsum(np.broadcast_to(fr, x.shape)) / SR
    env = np.minimum(1, np.minimum(x / 0.3, (t1 - t0 - x) / 0.3)); out[k0:k1] += gain * env * (np.sin(ph) + .4 * np.sin(2 * ph))
at = lambda i, f: SC[i] + f * (SCE[i] - SC[i])
# พื้น: ดรอนต่ำตึง ค่อยๆ ดังไปบ่อสารเคมี แล้วเบาลง + น้ำไหลเบา
env = np.interp(tt, [0, SC[5], SC[7], SC[9], TOTAL], [0.05, 0.08, 0.12, 0.05, 0.03])
out += env * (np.sin(2 * np.pi * 55 * tt) + .5 * np.sin(2 * np.pi * 82.5 * tt + .5 * np.sin(2 * np.pi * .2 * tt)))
w = lfilter(*butter(2, [300 / (SR / 2), 2500 / (SR / 2)], "band"), np.random.default_rng(3).standard_normal(len(out)))
wenv = np.where(tt < SC[1], 0.5, 0.0) + np.where(tt > SC[9], 0.5, 0.0) + 0.06
out += 0.12 * w / np.abs(w).max() * wenv * (1 + .3 * np.sin(2 * np.pi * .4 * tt))
# 1 ฮุก: นกร้อง -> เงียบ -> วูมต่ำ
for j in range(4): tone(0.3 + j * .35, .5 + j * .35, 2400 + j * 200, .05, 3200 + j * 150)
put(2.6, "cut_hit/sub", .9); put(2.7, "pro_whoosh_big/swell", .5, 2)
# 2 ไอคอนปิ๊ง

# 3 เคมีเดือด + เตือน
for j in range(14): nz(SC[2] + .4 + j * .3, .15, 400, 1500, .22, j, 4)
tone(SC[2] + 1.2, SC[2] + 1.4, 1000, .12); put(SC[2] + 1.0, "pro_notify/ding_1822", .5)
# 4 ปิดเหมือง ปั๊ม / ลูกศร / หมุด
put(SC[3] + .8, "impact/punch", .8); put(SC[3] + 3.0, "pro_whoosh_big/swell", .5, 4); put(SC[3] + 5.2, "click/snap", .8); put(SC[3] + 5.6, "pro_impact/short", .6)
# 5 กลองไกล + เหมืองผุด
for j in range(int((SCE[4] - SC[4]) / 0.7)): tone(SC[4] + j * .7, SC[4] + j * .7 + .25, 60, .22, 40)
for m in range(8): put(at(4, .3) + m * .45, "pop/%d" % (m % 4), .5, m)
# 6 เจาะ + ฉีด + บ่อฮัม + รถ + หยด
nz(SC[5] + .3, 2.0, 600, 3500, .25, 11, 1.5); nz(SC[5] + 2.2, 2.5, 2000, 6000, .2, 12, 2)
tone(at(5, .3), SCE[5] - .4, 120, .08); put(at(5, .5), "pro_whoosh_big/swell", .4, 6)
for j in range(4): put(SCE[5] - 3.0 + j * .7, "drip/drop", .5, j)
# 7 เส้นแม่น้ำ + Geiger
for k in range(3): put(SC[6] + 1.2 + k * .5, "swipe/glide", .5, k)
put(SC[6] + 3.6, "pro_impact/short", .5)
R = np.random.default_rng(7)
for t in np.sort(R.uniform(SC[6] + 7.0, SCE[6] - .3, 40)): nz(t, .02, 2500, 9000, .35, int(t * 100), 8)
# 8 ก๊อกแห้ง ปลา ตะกร้า ลม
for c in range(4): put(at(7, .1) + c * ((SCE[7] - SC[7]) * .2), "pro_pop_in/airy", .45, c)
nz(SC[7] + .5, SCE[7] - SC[7] - 1, 200, 1200, .12, 21, .3)
# 9 เก้าอี้เลื่อน/มือวาง
for j in range(4): put(at(8, .15) + j * .55, "knock/plastic", .5, j)
put(SCE[8] - 1.0, "pro_notify/ding_2296", .7)
# 10 ปิด
put(SC[9] + 1.8, "pro_pop_in/round", .6); put(SC[9] + 2.0, "pro_notify/ding_2045", .5)
out = np.clip(out, -.98, .98)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as wv:
    wv.setparams((1, 2, SR, 0, "NONE", "not compressed")); wv.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx.wav", round(len(out) / SR, 1), "s peak", round(float(np.abs(out).max()), 2))
