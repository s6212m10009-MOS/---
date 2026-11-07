"""SFX ทั้งคลิป ep.085 ตามตาราง script.md  python make_sfx.py -> video/audio_gm/sfx.wav (เวลาคำจาก video/index.html)"""
import json, re, sys, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, lfilter
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "earshot-main" / "earshot-main"))
import earshot.forge.bank as bank
SR = 48000
html = (HERE / "video" / "index.html").read_text(encoding="utf-8")
D = json.loads(re.search(r"var D = (\{.*?\}), K = D\.K;", html, re.S).group(1))
K, SC, SCE, TOTAL = D["K"], D["SC"], D["SCE"], D["TOTAL"]
out = np.zeros(int(SR * (TOTAL + 1))); tt = np.arange(len(out)) / SR
def put(t, sid, gain=1.0, seed=1):
    x = bank.render(sid, seed=seed)[0]; x = x.mean(axis=1) if x.ndim > 1 else x
    k = int(t * SR); x = x[: len(out) - k]; out[k:k + len(x)] += x * gain
def nz(t, dur, lo, hi, gain, seed, decay=6):
    n = np.random.default_rng(seed).standard_normal(int(dur * SR))
    y = lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"), n)
    env = np.exp(-np.linspace(0, decay, len(y))) * np.minimum(1, np.arange(len(y)) / (0.01 * SR))
    k = int(t * SR); y = (y / np.abs(y).max() * env * gain)[: len(out) - k]; out[k:k + len(y)] += y
def tone(t, dur, f, g, decay=3):
    k0 = int(t * SR); x = np.arange(int(dur * SR)) / SR; x = x[: len(out) - k0]
    out[k0:k0 + len(x)] += g * np.exp(-x * decay) * (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * 2.7 * f * x))
def fire(t0, t1, g, seed):
    R = np.random.default_rng(seed)
    for t in np.sort(R.uniform(t0, t1, int((t1 - t0) * 9))): nz(t, .03, 1500, 6000, g, int(t * 1000) + seed, 12)
    nz(t0, t1 - t0, 80, 600, g * .5, seed, .3)
def stamp(t, k=0): put(t, "impact/punch" if k % 2 == 0 else "cut_hit/punch", .7, k + 1)
def march(t0, t1, g=.25):
    t = t0
    while t < t1: put(t, "cut_hit/kick", g, int(t * 10)); t += .3
def whoosh(t, g=.5, s=1): put(t, "whoosh_fast/whip", g, s)

def roar(t, dur=1.6, g=.5, f0=150, f1=70, seed=1):
    k0 = int(t * SR); n = int(dur * SR); x = np.arange(n) / SR
    f = np.linspace(f0, f1, n) * (1 + .06 * np.sin(2 * np.pi * 9 * x)); ph = 2 * np.pi * np.cumsum(f) / SR
    saw = sum(np.sin(k * ph) / k for k in range(1, 9))
    r = np.random.default_rng(seed).standard_normal(n); r = lfilter(*butter(2, [150 / (SR / 2), 1800 / (SR / 2)], "band"), r)
    env = np.minimum(1, x / .15) * np.exp(-np.maximum(0, x - dur * .5) * 4)
    y = (saw / 3 + r / np.abs(r).max() * .8) * env * g; y = y[: len(out) - k0]; out[k0:k0 + len(y)] += y
def step(t, g=.7, s=1): put(t, "pro_impact/deep", g, s); put(t, "cut_hit/sub", g * .6, s)
def buzz(t0, t1, g=.08):
    k0, k1 = int(t0 * SR), min(len(out), int(t1 * SR)); x = np.arange(k1 - k0) / SR
    f = 620 + 40 * np.sin(2 * np.pi * 3 * x); ph = 2 * np.pi * np.cumsum(f) / SR
    out[k0:k1] += g * np.minimum(1, x / .3) * np.minimum(1, (x[-1] - x) / .3) * (np.sign(np.sin(ph)) * .4 + np.sin(2 * ph) * .3) * (.7 + .3 * np.sin(2 * np.pi * .7 * x))
def tick(t, g=.12): tone(t, .05, 2400, g, 60)
def crow(t, g=.12):
    for j, (fa, fb, d) in enumerate([(700, 900, .12), (900, 1300, .18), (1300, 800, .45)]):
        k0 = int((t + sum(z[2] for z in [(0, 0, .12), (0, 0, .18)][:j])) * SR); n = int(d * SR); x = np.arange(n) / SR
        ph = 2 * np.pi * np.cumsum(np.linspace(fa, fb, n)) / SR; y = g * np.sin(ph + .8 * np.sin(3 * ph)) * np.minimum(1, x / .02) * np.exp(-x * 2)
        y = y[: len(out) - k0]; out[k0:k0 + len(y)] += y

# ดรอนป่าลึก + กลองชนเผ่า
env = np.interp(tt, [0, SC[1], SC[2], SC[4], SC[6], SC[7], TOTAL], [.05, .03, .045, .05, .025, .03, .02])
out += env * (np.sin(2 * np.pi * 55 * tt) + .5 * np.sin(2 * np.pi * 82.5 * tt) + .25 * np.sin(2 * np.pi * 110 * tt + np.sin(2 * np.pi * .2 * tt)))
for t in np.arange(SC[2], SC[6], 0.6): put(t, "cut_hit/kick", .14 if int(t / .6) % 2 else .2, int(t * 7))
for t in np.arange(SC[6], TOTAL - 1.5, 0.6): put(t, "fit/hit/bamboo_tok", .12, int(t * 9))
# 0 ฮุก: คำรามเฟรมแรก + ฝีเท้ายักษ์ + ตกใจ + "?"
roar(0.0, 1.8, .55, 160, 70, 1); put(0.0, "pro_impact/deep", .8)
for j, t in enumerate([0.25, 0.87, 1.49, 2.11, 2.73, 3.35, 3.97]): step(t, .45, j + 2)
for t in (0.4, 1.7, 3.0): put(t, "impact/blast", .45, int(t * 10))
put(K["back"] + .1, "pro_logo_sting/sweep_hit", .3); put(K["days"] - .05, "impact/classic", .7); roar(K["days"] + .2, 1.2, .35, 130, 60, 3)
for i in range(1, len(SC)): whoosh(SC[i] - .15, .3, i + 10)
# 1 ภูเวียง: นาฬิกาถอยหลังเร็ว + หมุด + ขุด/แปรง
for j in range(14): tick(SC[1] + .1 + j * .09, .1)
tone(K["phu"], .6, 1318, .12, 6); put(K["fossil"], "impact/punch", .5)
for j in range(10): nz(K["fossil"] + .3 + j * .2, .08, 1500, 6000, .06, 30 + j, 10)
tone(K["named"] + .2, 1.0, 1046, .08, 3); tone(K["named"] + .3, 1.0, 1568, .06, 3)
# 2 WHAT IF: พลิก + กระแทก + คลื่น + ป๊อกไอคอนหาย
nz(K["wif"] - .25, .4, 2000, 8000, .14, 90, 4); put(K["wif"], "impact/classic", .7); roar(K["wif"] + .2, 1.4, .25, 120, 70, 5)
nz(K["sea"], 2.5, 150, 1200, .12, 91, 1.2)
for t in (K["rice"], K["cow"], K["pig"], K["shop"]): tone(t, .12, 900, .1, 25); nz(t + .45, .12, 300, 2000, .15, int(t * 10), 10)
# 3 อาหาร: ท้องร้อง + ลมป่า + น้ำไหล
tone(K["food"], .7, 90, .25, 2); tone(K["food"] + .15, .5, 70, .2, 3)
nz(SC[3], SCE[3] - SC[3], 200, 2500, .04, 92, .1)
for t in (K["fish"], K["mush"]): tone(t, .2, 1200, .08, 15)
# 4 ผู้ล่า: ฝีเท้ายักษ์ + ไฟลุก + กิ่งไม้หัก
t = K["big"]
while t < SCE[4] - .3: step(t, .5, int(t * 3)); t += .6
roar(K["big"] + 1.6, 1.4, .3, 140, 65, 7)
fire(K["fire"], K["fire"] + 1.5, .07, 8); nz(K["tree"], .15, 800, 5000, .25, 93, 8)
# 5 สแครช + ยุงใกล้หู + หัวใจเต้น
nz(K["wait"] - .1, .35, 600, 5000, .22, 110, 3); put(K["wait"], "glitch/hit", .35)
for j in range(6): put(K["kill"] + j * .6, "cut_hit/kick", .35, 140 + j); put(K["kill"] + j * .6 + .18, "cut_hit/kick", .25, 150 + j)
buzz(K["bug"] - .3, SCE[5] - .2, .07); put(K["bug"] + .75, "impact/punch", .5)
# 6 ชิ้ง + ไก่ขัน + ไฟย่าง
tone(K["smart"], 1.2, 2093, .08, 3); fire(SC[6], SCE[6], .04, 9); crow(K["chick"] + .2, .12)
# 7 กลอง 3 ที + ติ๊ง
for j in range(4): tone(K["one"] - .4 + j * .2, .15, 700 + j * 120, .08, 20)
for j in range(3): put(K["cmt"] - .5 + j * .16, "cut_hit/kick", .45, 120 + j)
tone(K["cmt"], .6, 1318, .12, 6); whoosh(TOTAL - 1.2, .4, 99)
out = out / max(1, np.abs(out).max() / .9)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", TOTAL)
