"""SFX ทั้งคลิป ep.073 ตามตาราง script.md  python make_sfx.py -> video/audio_gm/sfx.wav (เวลาคำจาก video/index.html)"""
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

# ดรอนโบราณ: ตึงช่วงต้น สดใสช่วง What if มืดลงตอนหักมุม
env = np.interp(tt, [0, SC[4], SC[4] + .3, SC[6], SC[6] + .3, SC[7], TOTAL], [.05, .05, .03, .03, .06, .04, .02])
out += env * (np.sin(2 * np.pi * 55 * tt) + .5 * np.sin(2 * np.pi * 82.5 * tt) + .25 * np.sin(2 * np.pi * 110 * tt + np.sin(2 * np.pi * .2 * tt)))
bright = np.interp(tt, [SC[4], SC[4] + .5, SCE[5] - .5, SCE[5]], [0, .03, .03, 0], left=0, right=0)
out += bright * (np.sin(2 * np.pi * 261.6 * tt) + np.sin(2 * np.pi * 329.6 * tt) + np.sin(2 * np.pi * 392 * tt)) * (0.6 + 0.4 * np.sin(2 * np.pi * .5 * tt))
for t in np.arange(SC[1], SC[4], 1.2): put(t, "cut_hit/kick", .16, int(t * 7))
# 0 ฮุก: กระดาษ + กลอง + แผนที่ขยาย + ตรา
nz(0.0, .4, 2000, 8000, .12, 1, 4); put(0.0, "pro_impact/deep", .85)
put(K["big0"], "pro_whoosh_big/swell", .5, 2); tone(K["big0"] + .3, 1.2, 2093, .06, 3)
stamp(K["pct"]); put(K["pct"] + .62, "impact/blast", .8); put(K["pct"] + .62, "cut_hit/sub", .7)
for i in range(1, len(SC)): whoosh(SC[i] - .15, .35, i + 10)
# 1 ปืนใหญ่ + น้ำกระจาย + หวูดเรือ
k0 = int((K["ships"] - .2) * SR); x = np.arange(int(1.2 * SR)) / SR
out[k0:k0 + len(x)] += .12 * np.minimum(1, np.minimum(x / .1, (1.2 - x) / .3)) * (np.sin(2 * np.pi * 220 * x) + .6 * np.sin(2 * np.pi * 277 * x))
for j, t in enumerate([K["fort"], K["fort"] + .7, K["aim"]]):
    put(t, "impact/deep", .7, 20 + j); nz(t + .15, .5, 300, 3000, .15, 25 + j, 5); put(t + .35, "impact/punch", .4, 30 + j)
stamp(K["aim"] + .3, 1)
# 2 คำขาดฟาดโต๊ะ + นาฬิกา
put(K["ult"] + .3, "impact/punch", .8, 40)
for j in range(int((SCE[2] - K["h48"]) / .5)): nz(K["h48"] + j * .5, .03, 3000, 8000, .12 if j % 2 else .08, 41 + j, 15)
# 3 ตราช้า + ลมว่าง
stamp(K["yes"] + .4, 2); nz(K["colony"], 3.0, 200, 1200, .05, 50, .6)
# 4 WHAT IF: พลิก + กระแทก + ชิ้ง + หมุด
nz(K["wif"] - .25, .4, 2000, 8000, .14, 90, 4); put(K["wif"], "impact/classic", .7)
tone(K["wif"] + .1, 1.2, 2093, .08, 3); tone(K["wif"] + .15, 1.2, 2637, .06, 3)
tone(K["lpb"], .3, 1318, .1, 8); tone(K["vte"], .3, 1568, .1, 8); put(K["mekong"], "whoosh_big/swell", .4, 3); tone(K["viet"] + .3, .4, 1760, .1, 6)
# 5 แท่งเทียบ + ไฟฟ้าซ่า + ไฟติด
put(K["fr"] + .2, "pro_whoosh_big/swell", .35, 4); stamp(K["fr"] + .5, 3)
for j in range(3): tone(K["dam"] + .6 + j * .3, .2, 900 + j * 200, .08, 10)
nz(K["ours"], .5, 3000, 9000, .1, 60, 4); tone(K["ours"] + .1, .6, 1568, .12, 5)
# 6 หักมุม: สแครช + ดรอนต่ำ + ระฆังตอนพม่า
nz(K["wait"] - .1, .35, 600, 5000, .22, 110, 3); put(K["wait"], "glitch/hit", .35)
for j in range(3): tone(K["all"] + j * .5, .45, 110, .14, 4)
tone(K["burma"], 2.5, 392, .1, 1.2); stamp(K["burma"], 4)
# 7 กลอง 3 ที + ติ๊ง
for j in range(3): put(K["cmt"] - .5 + j * .16, "cut_hit/kick", .45, 120 + j)
tone(K["cmt"], .6, 1318, .12, 6); whoosh(TOTAL - 1.2, .4, 99)
out = out / max(1, np.abs(out).max() / .9)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", TOTAL)
