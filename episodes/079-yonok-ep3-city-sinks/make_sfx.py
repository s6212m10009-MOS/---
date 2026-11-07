"""SFX + ดนตรีพื้น ep.079 คลิปเต็ม -> video/audio_gm/sfx.wav (ใช้ key เวลาจาก build.py)"""
import json, sys, wave, re
from pathlib import Path
import numpy as np
from scipy.signal import butter, lfilter
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "earshot-main" / "earshot-main"))
import earshot.forge.bank as bank
SR = 48000
src = (HERE / "build.py").read_text(encoding="utf-8").split("# ---------- ซับ ----------")[0]
g = {"__file__": str(HERE / "build.py")}; exec(src, g)
K, SC, SCE, TOTAL = g["K"], g["SC"], g["SCE"], g["TOTAL"]
out = np.zeros(int(SR * (TOTAL + 1))); tt = np.arange(len(out)) / SR
def put(t, sid, gain=1.0, seed=1):
    x = bank.render(sid, seed=seed)[0]; x = x.mean(axis=1) if x.ndim > 1 else x; k = int(max(0, t) * SR); x = x[: len(out) - k]; out[k:k + len(x)] += x * gain
def nz(t, dur, lo, hi, gain, seed, decay=6, attack=0.01):
    n = np.random.default_rng(seed).standard_normal(int(dur * SR))
    y = lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"), n)
    env = np.exp(-np.linspace(0, decay, len(y))) * np.minimum(1, np.arange(len(y)) / (attack * SR))
    k = int(t * SR); y = (y / np.abs(y).max() * env * gain)[: len(out) - k]; out[k:k + len(y)] += y
def tone(t, f, dur, gain, decay=4):
    n = int(dur * SR); x = np.arange(n) / SR
    y = (np.sin(2*np.pi*f*x) + .4*np.sin(2*np.pi*2*f*x) + .2*np.sin(2*np.pi*3*f*x)) * np.exp(-x*decay) * np.minimum(1, x/.005) * gain
    k = int(t * SR); y = y[: len(out) - k]; out[k:k + len(y)] += y
def growl(t, dur=1.6, gain=.5):
    n = int(dur * SR); x = np.arange(n) / SR
    y = np.sin(2*np.pi*(58 + 6*np.sin(2*np.pi*7*x))*x) * np.minimum(1, x/.15) * np.exp(-x*1.4) * gain
    k = int(t * SR); y = y[: len(out) - k]; out[k:k + len(y)] += y
def thunder(t, g_=.7, seed=11):
    put(t - .03, "impact/blast", .8); nz(t, 2.2, 40, 400, g_, seed, 2.5, .005); nz(t + .02, .25, 1500, 7000, .3, seed + 1, 6)
# ---- ดนตรีพื้น: ดรอนหนักช่วงเมืองจม เงียบตอนเช้า ลึกลับตอนตั้งชื่อ โทนสารคดีตอนปัจจุบัน ----
amp = np.interp(tt, [0, SC[1], SC[2], SC[3], SC[4], SC[5], SC[6], SC[7], TOTAL], [.1, .08, .12, .03, .06, .04, .07, .06, .05])
out += amp * (np.sin(2*np.pi*49*tt) + .5*np.sin(2*np.pi*73.5*tt) + .25*np.sin(2*np.pi*58.3*tt) * (1 + .3*np.sin(2*np.pi*.4*tt)))
PENTA = [293.7, 329.6, 392.0, 440.0, 523.3, 587.3]
R = np.random.default_rng(6)
for a, b, step, g_ in [(SC[4], SC[5], .9, .045), (SC[5], SC[6], .35, .04), (SC[7], TOTAL, .3, .045)]:
    t = a + .2
    while t < b - .3:
        tone(t, PENTA[R.integers(len(PENTA))] / (2 if step > .5 else 1), .8 if step > .5 else .5, g_, 4); t += step * R.choice([1, 1, 2])
nz(0, TOTAL, 300, 1800, .025, 21, .2)
# ---- 0 ฮุก ----
put(0.0, "pro_impact/rumble", 1.0); put(0.0, "downlifter/sub_sink", .8); nz(0.05, 2.2, 120, 2500, .5, 3, 2.5, .1)
put(K["left"] - .1, "riser/dark", .45)
put(K["real0"] - .15, "whoosh_fast/whip", .5); put(K["real0"], "impact/punch", .7); tone(K["real0"] + .1, 1318, .8, .08, 4)
put(K["end"] + .17, "pro_impact/deep", .8); put(K["end"] + .17, "cut_hit/sub", .6)
for i in range(1, len(SC)):
    put(SC[i] - .1, "whoosh_fast/whip", .35, i); nz(SC[i] - .05, .3, 2000, 8000, .08, 30 + i, 4)
# ---- 1 ฟ้าร้อง 3 ที ----
for j, d in enumerate([0, .35, .7]): thunder(K["thunder1"] + d, .4 + j * .15, 41 + j)
# ---- 2 เมืองจม ----
put(K["split"], "pro_impact/rumble", 1.0); nz(K["split"], 2.5, 30, 300, .7, 51, 1.5, .02)
nz(K["gush"], SCE[2] - K["gush"], 120, 2500, .35, 52, .8, .1)                 # น้ำพุ่ง
for t in np.arange(K["gush"], SCE[2] - .3, .4): nz(t, .3, 200, 900, .12, int(t * 30), 5)   # ปุดๆ
tone(K["wat"], 392, 3.0, .12, 1.0); tone(K["wat"] + .02, 587, 3.0, .06, 1.2)   # ระฆังวัดจมน้ำ
put(K["sinkk"], "downlifter/sub_sink", .6)
# ---- 3 รุ่งเช้า: น้ำนิ่ง นกเช้า ----
for t in (SC[3] + .6, SC[3] + 1.8, SC[3] + 3.4, SC[3] + 4.6): tone(t, 2600, .1, .03, 20); tone(t + .12, 3000, .1, .03, 20)
nz(SC[3], SCE[3] - SC[3], 300, 1500, .03, 61, .3, .5)
# ---- 4 ตั้งชื่อ ----
tone(K["nlom"], 98, 2.5, .2, 1.2); put(K["nlom"], "impact/punch", .6); put(K["mmai"], "impact/punch", .6)
# ---- 5 ปัจจุบัน ----
put(SC[5] - .2, "pro_whoosh_big/swell", .5, 7); tone(K["today"], 1760, .15, .05, 15); tone(K["today"] + .15, 2093, .15, .05, 15)
for t in (SC[5] + 1.0, SC[5] + 2.8, SC[5] + 5.0): tone(t, 2400, .12, .03, 20); tone(t + .14, 2800, .12, .03, 20)
nz(K["wet"] + .3, .08, 2000, 6000, .2, 71, 12)                                 # ชัตเตอร์กล้อง
# ---- 6 รอยเลื่อน ----
for t in np.arange(K["fault"], K["fault"] + 2.2, .12): tone(t, 1500, .05, .03, 30)   # เครื่องวัด ติ๊ดๆ
put(K["ancient"], "cut_hit/rumble", .8); nz(K["ancient"] + .1, 1.8, 30, 300, .5, 81, 2, .02)
# ---- 7 ปิดซีรีส์ ----
put(K["eel"], "impact/punch", .6); put(K["quake"], "impact/punch", .6, 2)
put(K["cmt"] - .1, "pro_impact/deep", .8)
for k in range(3): put(K["follow"] + k * .25, "cut_hit/kick", .5, k + 3)
tone(K["follow"] + .8, 1318, .3, .12, 10); tone(K["nexts"], 1568, .5, .1, 6)
out = out / max(1, np.abs(out).max() / .9)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", TOTAL)
