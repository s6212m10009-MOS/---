"""SFX ตอน 080 ตามตาราง script.md  python make_sfx.py -> video/audio_gm/sfx.wav"""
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
# พื้น: ดรอนลึกลับ + กลองชนเผ่าเบาๆ เงียบสั้นตอนหักมุม (ฉาก 6)
env = np.interp(tt, [0, 1.0, SC[6] - .3, SC[6], SC[6] + 1.2, SC[8], TOTAL], [0.03, 0.08, 0.08, 0.0, 0.08, 0.06, 0.02])
out += env * (np.sin(2 * np.pi * 49 * tt) + .5 * np.sin(2 * np.pi * 73.4 * tt + .6 * np.sin(2 * np.pi * .2 * tt)))
for t in np.arange(1.0, TOTAL - 1, 0.5):
    if SC[6] - .3 < t < SC[6] + 1.2: continue
    g = .16 if int(round(t * 2)) % 4 == 0 else .07
    tone(t, t + .18, 95, g, 55, fade=.01)
# 1 ป่า นกร้อง -> สแกน -> วูม
nz(0, 3.0, 2500, 6000, .03, 3, .3)
for j, t in enumerate([0.2, 0.9, 1.6, 2.4]): tone(t, t + .12, 2600 + 300 * j, .05, 3400 + 300 * j, fade=.02)
tone(0.4, 3.0, 500, .04, 1800)
put(3.0, "cut_hit/sub", .9); put(3.05, "pro_whoosh_big/swell", .4, 2)
# 2 พิมพ์แชท + ตอบกลับ
for t in np.arange(SC[1] + .5, SC[1] + 1.2, .08): nz(t, .03, 2000, 7000, .2, int(t * 1000), 10)
put(SC[1] + 1.2, "pro_pop_in/airy", .5); put(at(1, .78), "pro_notify/ding_1822", .6)
# 3 เครื่องบิน + เลเซอร์ + ลอกภาพ
nz(SC[2] + .2, SCE[2] - SC[2] - .2, 150, 900, .12, 21, .6)
for t in np.arange(SC[2] + .4, SCE[2] - .4, .18): tone(t, t + .06, 3200, .025, 1800, fade=.01)
put(at(2, .6), "swipe/glide", .5)
# 4 ตาราง 48 ช่อง ติ๊กรัว + สแกน
d3 = (SCE[3] - SC[3]) * .7
for k in range(48): tone(SC[3] + .4 + k * d3 / 48, SC[3] + .44 + k * d3 / 48, 1500 + 20 * k, .04, fade=.005)
tone(SC[3] + .3, SC[3] + .4 + d3, 300, .03, 900)
# 5 บี๊บพบเป้า + เนินโผล่ + คอรัสต่ำ
for j in range(3): tone(SC[3] + .5 + d3 + j * .2, SC[3] + .62 + d3 + j * .2, 1760, .08, fade=.01)
tone(SC[4], SCE[4], 220, .03, 220, fade=.8); tone(SC[4], SCE[4], 330, .02, 330, fade=.8)
for k, f in enumerate([.12, .28, .42, .62, .72]): put(at(4, f), "pro_pop_in/round", .45, k)
# 6 ส่งอีเมล วู้ช -> นาฬิกาเดิน -> อีเมลเข้า
put(SC[5] + .6, "pro_whoosh_big/swell", .45, 4)
for t in np.arange(SC[5] + 1.8, at(5, .45), .5): nz(t, .02, 3000, 6000, .12, int(t * 100), 12)
put(at(5, .45), "click/snap", .6); put(at(5, .55), "pro_notify/ding_2296", .6)
# 7 แผ่นเสียงสะดุด + กระดาษตบ
tone(SC[6] - .1, SC[6] + .4, 900, .09, 120, fade=.02); nz(SC[6], .4, 300, 3000, .2, 66, 4)
put(SC[6] + .3, "impact/punch", .8); put(SC[6] + 1.0, "pro_impact/short", .6)
# 8 ขีดฆ่า + ค้นพบซ้ำ + นาฬิกา 72 ชม. ตบ
put(SC[7] + .9, "swipe/glide", .5); put(SC[7] + 1.6, "pro_impact/short", .8); put(at(7, .65), "cut_hit/sub", .7)
# 9 บินจากเม็กซิโกมาไทย + ติ๊งปุ่มคอมเมนต์
put(SC[8] - .3, "pro_whoosh_big/swell", .6, 5)
for k in range(3): put(SC[8] + .8 + k * .35, "pop/%d" % k, .45, k)
put(at(8, .55), "pro_pop_in/round", .6); put(at(8, .55) + .2, "pro_notify/ding_2045", .45)
out = np.clip(out, -.98, .98)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as wv:
    wv.setparams((1, 2, SR, 0, "NONE", "not compressed")); wv.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx.wav", round(len(out) / SR, 1), "s peak", round(float(np.abs(out).max()), 2))
