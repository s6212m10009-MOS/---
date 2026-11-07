"""SFX ทั้งคลิป ep.072 ตามตาราง script.md  python make_sfx.py -> video/audio_gm/sfx.wav (เวลาคำจาก video/index.html)"""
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

# ดรอนโบราณ: ตึงช่วงต้น สดใสช่วง What if (เพิ่มคอร์ดเมเจอร์) มืดลงตอนน้ำท่วม
env = np.interp(tt, [0, SC[4], SC[4] + .3, SC[6], SC[6] + .3, SC[7], TOTAL], [.05, .045, .03, .03, .06, .04, .02])
out += env * (np.sin(2 * np.pi * 55 * tt) + .5 * np.sin(2 * np.pi * 82.5 * tt) + .25 * np.sin(2 * np.pi * 110 * tt + np.sin(2 * np.pi * .2 * tt)))
bright = np.interp(tt, [SC[4], SC[4] + .5, SCE[5] - .5, SCE[5]], [0, .03, .03, 0], left=0, right=0)
out += bright * (np.sin(2 * np.pi * 261.6 * tt) + np.sin(2 * np.pi * 329.6 * tt) + np.sin(2 * np.pi * 392 * tt)) * (0.6 + 0.4 * np.sin(2 * np.pi * .5 * tt))
for t in np.arange(SC[1], SC[4], 1.2): put(t, "cut_hit/kick", .16, int(t * 7))
# 0 ฮุก
put(0.0, "pro_impact/deep", .9); put(0.02, "pro_whoosh_big/gritty", .3, 2); fire(0, 1.5, .05, 3)
put(K["notfall"] + .3, "pro_logo_sting/sweep_hit", .45)          # โล่ทอง
nz(K["bkk0"] + .5, .3, 1500, 6000, .15, 7, 5); stamp(K["bkk0"] + .8)  # ขีดฆ่า + ?
put(K["end"] + .02, "impact/blast", .8); put(K["end"] + .02, "cut_hit/sub", .7)
for i in range(1, len(SC)): whoosh(SC[i] - .15, .35, i + 10)
# 1 ล้อมกรุง: ทัพเดิน + ปืนใหญ่ + กำแพงถล่ม + ไฟ + ลมว่าง
march(K["siege"], K["siege"] + 1.2, .3)
for j in range(10): nz(K["siege"] + .8 + j * .14, .06, 2500, 8000, .07, 30 + j, 8)
for j, t in enumerate([K["siege"] + 1.6, K["siege"] + 2.3]): put(t, "impact/deep", .6, 40 + j)
put(K["wall"] + .3, "impact/blast", .8); put(K["wall"] + .3, "cut_hit/rumble", .5); stamp(K["wall"], 1)
put(K["burn"], "pro_whoosh_big/swell", .6, 5); fire(K["burn"], SCE[1], .1, 6)
nz(K["docs"] + .5, 2.0, 200, 1200, .05, 50, .6)
# 2 กู้เอกราช: ม้าวิ่ง + กลองชัยชนะ + ลูกศร + หมุด
for j in range(14): put(K["taksin"] - .2 + j * .16, "fit/hit/bamboo_tok", .25 if j % 2 else .35, 60 + j)
for j in range(3): put(K["thon"] + j * .2, "pro_impact/short", .5, 70 + j)
tone(K["thon"] + .3, .6, 1318, .1, 6); tone(K["bkk"] + .5, .6, 1568, .1, 6)
# 3 สแครช + ฆ้องจีน + ทัพม้าไกล + ถอย
nz(SC[3] + .05, .35, 600, 5000, .2, 80, 3); put(SC[3] + .05, "glitch/hit", .35)
tone(K["china"], 2.5, 140, .25, 1.2); tone(K["china"], 2.5, 210, .12, 1.5)
march(K["china"] + .3, K["china"] + 1.6, .2); whoosh(K["retreat"] + .3, .6, 4)
# 4 WHAT IF: พลิกแผนที่ + กระแทก + ชิ้ง + ตึกผุด + รถไฟฟ้า
nz(K["wif"] - .25, .4, 2000, 8000, .14, 90, 4); put(K["wif"], "impact/classic", .7)
tone(K["wif"] + .1, 1.2, 2093, .08, 3); tone(K["wif"] + .15, 1.2, 2637, .06, 3)
for j in range(8): tone(K["capital"] + .3 + j * .12, .15, 600 + j * 60, .07, 20)
nz(K["capital"], 4.5, 300, 2500, .04, 91, .2)
# 5 ระฆังวัด + หน้ากระดาษพลิก
tone(K["wat"], 2.5, 392, .12, 1.2); tone(K["wat"] + .9, 2.5, 523, .09, 1.2)
for j in range(4): nz(K["read"] - .2 + j * .12, .08, 2500, 8000, .1, 100 + j, 8)
tone(K["kyoto"], 1.5, 784, .07, 2)
# 6 สแครช + ฝน + น้ำไหล + เตือนต่ำ
nz(K["wait"] - .1, .35, 600, 5000, .22, 110, 3); put(K["wait"], "glitch/hit", .35)
nz(SC[6], SCE[6] - SC[6], 1500, 9000, .05, 111, .2); nz(K["lowland"], SCE[6] - K["lowland"], 100, 900, .08, 112, .2)
for j in range(3): tone(K["worse"] + j * .5, .45, 110, .14, 4)
# 7 กลอง 3 ที + ติ๊ง
stamp(K["ayu8"], 0); stamp(K["bkk8"], 1)
for j in range(3): put(K["cmt"] - .5 + j * .16, "cut_hit/kick", .45, 120 + j)
tone(K["cmt"], .6, 1318, .12, 6); whoosh(TOTAL - 1.2, .4, 99)
out = out / max(1, np.abs(out).max() / .9)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", TOTAL)
