"""SFX ตอน 070 ตามตาราง script.md  python make_sfx.py -> video/audio_gm/sfx.wav"""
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
N = len(L)
SC = [0.0] + [L[i]["start"] - 0.2 for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
out = np.zeros(int(SR * (TOTAL + 1)))
tt = np.arange(len(out)) / SR
def put(t, sid, gain=1.0, seed=1):
    x = bank.render(sid, seed=seed)[0].mean(axis=1); k = int(t * SR); x = x[: len(out) - k]; out[k:k + len(x)] += x * gain
def nz(t, dur, lo, hi, gain, seed, decay=6):
    n = np.random.default_rng(seed).standard_normal(int(dur * SR))
    y = lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"), n)
    env = np.exp(-np.linspace(0, decay, len(y))) * np.minimum(1, np.arange(len(y)) / (0.01 * SR))
    k = int(t * SR); y = (y / np.abs(y).max() * env * gain)[: len(out) - k]; out[k:k + len(y)] += y
def tone(t0, t1, f, gain, f2=None, fade=0.3):
    k0, k1 = int(t0 * SR), min(int(t1 * SR), len(out)); x = np.arange(k1 - k0) / SR
    fr = f if f2 is None else np.linspace(f, f2, len(x))
    ph = 2 * np.pi * np.cumsum(np.broadcast_to(fr, x.shape)) / SR
    env = np.minimum(1, np.minimum(x / fade, (t1 - t0 - x) / fade)); out[k0:k1] += gain * env * (np.sin(ph) + .4 * np.sin(2 * ph))
at = lambda i, f: SC[i] + f * (SCE[i] - SC[i])
# พื้น: ดรอนไซเบอร์ต่ำ + พัลส์ เบาลงตอนข่าวดี (ฉาก 4) กลับมาตอนมิจฉาชีพ
env = np.interp(tt, [0, SC[4], SC[4] + .5, SCE[4], SC[6], SC[8], TOTAL], [0.07, 0.09, 0.03, 0.03, 0.11, 0.05, 0.02])
pulse = 0.6 + 0.4 * (np.sin(2 * np.pi * 2.0 * tt) > 0)
out += env * pulse * (np.sin(2 * np.pi * 55 * tt) + .5 * np.sin(2 * np.pi * 110.5 * tt + .5 * np.sin(2 * np.pi * .3 * tt)))
# 1 ฮุก: ติ๊ง-ตองประกาศสนามบิน -> เงียบ -> วูม + เตือน
tone(0.05, 0.55, 784, .10, fade=.05); tone(0.55, 1.2, 622, .10, fade=.05)
nz(0.2, 3.0, 300, 1500, .06, 5, 1.5)  # เครื่องยนต์เครื่องบิน
put(SCE[0] - 1.5, "cut_hit/sub", .9); put(SCE[0] - 1.4, "pro_whoosh_big/swell", .45, 2)
for j in range(3): tone(SCE[0] - 1.0 + j * .22, SCE[0] - .88 + j * .22, 1400, .08, fade=.02)
# 2 คีย์บอร์ด + กุญแจแตก + ไฟแดง
R = np.random.default_rng(9)
for t in np.sort(R.uniform(SC[1] + .2, SC[1] + 1.4, 14)): nz(t, .03, 2000, 7000, .25, int(t * 1000), 10)
put(SC[1] + 1.4, "impact/punch", .7); put(SC[1] + 1.9, "click/snap", .7)
for j in range(5): tone(SC[1] + 2.0 + j * .12, SC[1] + 2.08 + j * .12, 900, .06, fade=.01)
put(at(1, .45), "swipe/glide", .5)
# 3 ตัวเลขนับ + ตบ + การ์ดเด้ง
for j in range(14): nz(SC[2] + .4 + j * .1, .03, 1500, 5000, .18, 40 + j, 10)
put(SC[2] + 1.8, "pro_impact/short", .8)
for c in range(5): put(at(2, .42) + c * .55, "pro_pop_in/airy", .45, c)
# 4 376: สแกน + บี๊บถี่
put(SC[3] + .3, "cut_hit/sub", .6)
tone(at(3, .3), at(3, .3) + 1.2, 600, .05, 2400)
for c in range(3): put(at(3, .35) + c * .7, "pro_pop_in/airy", .45, c + 5)
for j in range(6): tone(at(3, .35) + 2.2 + j * .16, at(3, .35) + 2.28 + j * .16, 1800, .07, fade=.01)
# 5 ข่าวดี: ติ๊ง + ล็อก
put(SC[4] + .4, "pro_notify/ding_1822", .6); put(at(4, .4), "click/snap", .6); put(SC[4] + .3, "pro_whoosh_big/swell", .25, 3)
# 6 ซูมออก + หมุดปัก + เส้นซวบ
put(SC[5] - .1, "pro_whoosh_big/swell", .55, 4)
for k in range(6): put(SC[5] + 1.6 + k * .7, "swipe/glide", .35, k); put(SC[5] + 2.3 + k * .7, "pop/%d" % (k % 4), .5, k)
# 7 มือถือสั่น + ริงโทน + อีเมลเด้ง
for j in range(6): nz(SC[6] + .3 + j * .35, .25, 80, 220, .35, 60 + j, 1)
for j in range(4): tone(SC[6] + .4 + j * .5, SC[6] + .6 + j * .5, 1320, .06, fade=.02); tone(SC[6] + .6 + j * .5, SC[6] + .8 + j * .5, 990, .06, fade=.02)
put(at(6, .35), "pro_notify/ding_2296", .55); put(at(6, .7), "pro_impact/short", .5)
# 8 ประทับ 3 + ติ๊ง
for k, f in enumerate([.04, .2, .36]): put(at(7, f), "impact/punch", .7, k)
put(at(7, .6), "pro_notify/ding_2045", .6)
# 9 เครื่องบินผ่านไกล + ติ๊งปุ่มแชร์
nz(SC[8], SCE[8] - SC[8], 150, 900, .08, 77, .8)
put(SC[8] + .5, "pro_pop_in/round", .6); put(SC[8] + .7, "pro_notify/ding_2045", .45)
out = np.clip(out, -.98, .98)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as wv:
    wv.setparams((1, 2, SR, 0, "NONE", "not compressed")); wv.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx.wav", round(len(out) / SR, 1), "s peak", round(float(np.abs(out).max()), 2))
