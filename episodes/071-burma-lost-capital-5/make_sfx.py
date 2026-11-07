"""SFX ทั้งคลิป ep.071 ตามตาราง script.md  python make_sfx.py -> video/audio_gm/sfx.wav (เวลาคำจาก build.py K)"""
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
    x = bank.render(sid, seed=seed)[0]; x = x.mean(axis=1) if x.ndim > 1 else x; k = int(t * SR); x = x[: len(out) - k]; out[k:k + len(x)] += x * gain
def nz(t, dur, lo, hi, gain, seed, decay=6):
    n = np.random.default_rng(seed).standard_normal(int(dur * SR))
    y = lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"), n)
    env = np.exp(-np.linspace(0, decay, len(y))) * np.minimum(1, np.arange(len(y)) / (0.01 * SR))
    k = int(t * SR); y = (y / np.abs(y).max() * env * gain)[: len(out) - k]; out[k:k + len(y)] += y
def fire(t0, t1, g, seed):
    R = np.random.default_rng(seed)
    for t in np.sort(R.uniform(t0, t1, int((t1 - t0) * 9))): nz(t, .03, 1500, 6000, g, int(t * 1000) + seed, 12)
    nz(t0, t1 - t0, 80, 600, g * .5, seed, .3)
def stamp(t, k=0): put(t, "impact/punch" if k % 2 == 0 else "cut_hit/punch", .7, k + 1)
def march(t0, t1, g=.25):
    t = t0
    while t < t1: put(t, "cut_hit/kick", g, int(t * 10)); t += .3
def whoosh(t, g=.5, s=1): put(t, "whoosh_fast/whip", g, s)

# ดรอนโบราณ + กลองศึกต่ำทุก 1.2 วิ (เบาลงช่วงท้าย)
env = np.interp(tt, [0, SC[1], SC[6], SC[7], TOTAL], [.05, .045, .04, .05, .02])
out += env * (np.sin(2 * np.pi * 55 * tt) + .5 * np.sin(2 * np.pi * 82.5 * tt) + .25 * np.sin(2 * np.pi * 110 * tt + np.sin(2 * np.pi * .2 * tt)))
for t in np.arange(SC[1], SC[7], 1.2): put(t, "cut_hit/kick", .16, int(t * 7))
# 0 ฮุก
fire(0, K["more"], .05, 3); fire(K["more"], SCE[0], .11, 4)
put(0.0, "pro_impact/deep", .9); put(0.02, "pro_whoosh_big/gritty", .35, 2)
for t in [1.2, 2.0]: put(t, "cut_hit/kick", .35, int(t * 10))
put(K["two"] - .05, "impact/punch", .7)
whoosh(K["but"] - .3, .6); nz(K["but"] - .25, .35, 2000, 8000, .12, 5, 4)
put(K["more"] - .15, "pro_whoosh_big/swell", .55, 3)
for k in range(5): stamp(K["five"] - .04 + k * .13, k)
put(K["end"] + .02, "impact/blast", .9); put(K["end"] + .02, "cut_hit/sub", .8)
# ทุกฉากเปลี่ยน: กระดาษ/วูช
for i in range(1, len(SC)): whoosh(SC[i] - .15, .35, i + 10)
# 1 มองโกล ม้า/ทัพวิ่ง + เจดีย์ร้าว + ตรา
march(K["mongol"] - .2, K["mongol"] + 2.2, .3); nz(K["mongol"] + .9, .5, 200, 2500, .25, 21, 5)
march(K["bro"], K["bro"] + 1.4, .18); stamp(K["grab"])
# 2 ทัพเดิน + ประตูพัง + ปฏิทินพลิก + บุเรงนอง
march(K["army"] - .1, K["ava"] + .5, .28); put(K["smash"] + .3, "impact/blast", .8); put(K["smash"] + .3, "cut_hit/rumble", .5)
stamp(K["smash"], 1)
for j in range(10): nz(K["years"] + .2 + j * .16, .06, 2500, 8000, .08, 30 + j, 8)
put(K["bnn"], "pro_logo_sting/sweep_hit", .4); whoosh(K["bnn"] + .7, .5, 3)
# 3 กลองรุม + ไฟ + เงียบ ลมเถ้า + ทัพอยุธยา
for j in range(8): put(K["siege"] + j * .18, "cut_hit/kick", .35, 40 + j)
put(K["burn"], "pro_whoosh_big/swell", .6, 5); fire(K["burn"], K["nare"] - .2, .1, 6); stamp(K["burn"] + .4, 2)
nz(K["nare"] - .3, 3.5, 200, 1200, .06, 50, .5); march(K["nare"], K["nare"] + 1.2, .2)
# 4 ทัพมอญ + ปฏิทิน + ไฟ + กลองชัยชนะ
march(K["mon"] - .1, K["mon"] + 1.3, .28)
for j in range(8): nz(K["y12"] + .2 + j * .12, .06, 2500, 8000, .08, 60 + j, 8)
put(K["avab"] + .2, "pro_whoosh_big/swell", .5, 7); fire(K["avab"] + .2, SCE[4], .08, 7); stamp(K["avab"] + .3, 3)
for j in range(3): put(K["alp"] + j * .2, "pro_impact/short", .5, 70 + j)
# 5 หวูดเรือ + ปืนใหญ่ + ระฆัง + ตราใหญ่
k0 = int(K["brit"] * SR); x = np.arange(int(1.2 * SR)) / SR
out[k0:k0 + len(x)] += .12 * np.minimum(1, np.minimum(x / .1, (1.2 - x) / .3)) * (np.sin(2 * np.pi * 220 * x) + .6 * np.sin(2 * np.pi * 277 * x))
put(K["mdy"], "impact/deep", .8); put(K["mdy"] + .15, "cut_hit/rumble", .5); stamp(K["mdy"] + .4, 4); put(K["mdy"] + .45, "pro_impact/deep", .5)
for j, t in enumerate([K["close"], K["close"] + 1.1]):
    k0 = int(t * SR); x = np.arange(int(2.0 * SR)) / SR
    out[k0:k0 + len(x)] += .09 * np.exp(-x * 2) * (np.sin(2 * np.pi * 523 * x) + .5 * np.sin(2 * np.pi * 1310 * x))
# 6 สแครช + ติ๊ง 6?
nz(K["wait"] - .1, .35, 600, 5000, .25, 80, 3); put(K["wait"], "glitch/hit", .4)
k0 = int(K["six"] * SR); x = np.arange(int(.6 * SR)) / SR; out[k0:k0 + len(x)] += .12 * np.exp(-x * 6) * np.sin(2 * np.pi * 1568 * x)
stamp(K["six"] + .05, 5)
# 7 ตรารวม + กลองรัว + ติ๊งปุ่มคอมเมนต์
for k in range(5): stamp(SC[7] + .3 + k * .15, k)
for j, t in enumerate([K["n1"], K["n2"], K["n3"], K["n4"]]): put(t, "fit/hit/bamboo_tok", .5, j + 1)
for j in range(3): put(K["who"] + j * .16, "cut_hit/kick", .45, 90 + j)
k0 = int(K["cmt"] * SR); x = np.arange(int(.6 * SR)) / SR; out[k0:k0 + len(x)] += .12 * np.exp(-x * 6) * np.sin(2 * np.pi * 1318 * x)
whoosh(TOTAL - 1.2, .4, 99)
out = out / max(1, np.abs(out).max() / .9)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", TOTAL)
