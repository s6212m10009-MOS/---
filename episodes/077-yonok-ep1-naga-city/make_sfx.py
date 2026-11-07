"""SFX + ดนตรีพื้น ep.077 คลิปเต็ม -> video/audio_gm/sfx.wav (ใช้ key เวลาจาก build.py)"""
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
# ---- ดนตรีพื้น: ดรอน + ซึงเพนทาโทนิก (ช่วงกลางวันสดใส ช่วงกลางคืนลึกลับ) ----
amp = np.interp(tt, [0, SC[1], SC[2], SC[3], SC[4], SC[5], SC[6], SC[7], TOTAL], [.07, .045, .045, .08, .1, .05, .09, .07, .05])
out += amp * (np.sin(2*np.pi*49*tt) + .5*np.sin(2*np.pi*73.5*tt) + .25*np.sin(2*np.pi*58.3*tt) * (1 + .3*np.sin(2*np.pi*.4*tt)))
PENTA = [293.7, 329.6, 392.0, 440.0, 523.3, 587.3]
R = np.random.default_rng(4)
for a, b in [(SC[1], SC[3]), (SC[5], SC[6])]:   # ซึงช่วงกลางวัน
    t = a + .2
    while t < b - .3:
        tone(t, PENTA[R.integers(len(PENTA))], .6, .05, 5); t += .3 * R.choice([1, 1, 2])
for a, b in [(SC[3], SC[5]), (SC[6], TOTAL)]:   # ซึงลึกลับช้าๆ
    t = a + .3
    while t < b - .3:
        tone(t, PENTA[R.integers(3)] / 2, 1.2, .045, 3); t += .9
nz(0, TOTAL, 300, 1800, .025, 21, .2)
# ---- 0 ฮุก ----
put(0.0, "pro_impact/deep", .9); put(0.0, "cut_hit/sub", .5); nz(0.02, .9, 200, 1500, .25, 3, 5, .03)
put(K["sink"] - .05, "pro_impact/rumble", .9); put(K["sink"], "downlifter/sub_sink", .8)
nz(K["sink"], 1.8, 120, 2500, .45, 7, 3, .15); nz(K["sink"] + .3, 1.2, 600, 4000, .15, 8, 4, .2)
put(K["notman"] - .1, "riser/dark", .55); put(K["notman"] + .1, "pro_whoosh_big/windy", .45, 4)
thunder(K["naga"]); growl(K["naga"] + .35); nz(K["naga"] + .1, 1.0, 2500, 9000, .08, 13, 3, .2)
put(K["end"] + .22, "pro_impact/deep", .8); put(K["end"] + .22, "cut_hit/sub", .6)
# ---- เปลี่ยนฉาก: กระดาษพลิก ----
for i in range(1, len(SC)):
    put(SC[i] - .1, "whoosh_fast/whip", .35, i); nz(SC[i] - .05, .3, 2000, 8000, .08, 30 + i, 4)
# ---- 1 ขบวนอพยพ: ฝีเท้า ม้า ----
for t in np.arange(SC[1], SCE[1] - .3, .32): nz(t, .06, 150, 900, .12, int(t * 50), 9)
for t in np.arange(SC[1] + .1, SC[1] + 3.5, .5): nz(t, .05, 400, 2500, .14, int(t * 70), 10); nz(t + .12, .05, 400, 2500, .1, int(t * 71), 10)
put(K["newc"], "fit/bell/small_bell", .3)
# ---- 2 ริมโขง: น้ำไหล นกป่า ----
nz(SC[2], SCE[2] - SC[2], 300, 2500, .08, 41, .2, .3)
for t in (SC[2] + .8, SC[2] + 2.4, SC[2] + 4.6): tone(t, 2400, .12, .03, 20); tone(t + .14, 2800, .12, .03, 20)
put(K["year"], "cut_hit/kick", .4)
# ---- 3 คืนนั้น: ลมหมุน ฟ้าแลบ ----
put(K["man"] - .2, "pro_whoosh_big/windy", .4, 6)
thunder(K["naga3"], .6, 51); growl(K["naga3"] + .3, 1.4, .4)
# ---- 4 นาคไถดิน ----
put(K["snake"], "riser/tension", .5)
nz(K["coil"], 2.5, 2500, 9000, .07, 61, 1, .3)                     # เกล็ดเสียดสี
put(K["plow"] + .2, "pro_impact/rumble", .9); nz(K["plow"] + .2, 1.5, 40, 300, .5, 62, 2, .02)   # ดินแยก ครืน
nz(K["moat"], 2.0, 150, 3000, .4, 63, 2.5, .1)                     # น้ำทะลัก
put(K["onenight"], "impact/punch", .7); put(K["onenight"], "cut_hit/sub", .5)
# ---- 5 เมืองรุ่งเรือง: ฆ้อง ----
for t in (K["name5"] + .3, K["long"]): tone(t, 98, 3.0, .25, 1.2); tone(t, 147, 3.0, .12, 1.4)
put(K["name5"] + .4, "impact/punch", .6)
# ---- 6 คำเตือน: ดนตรีหยุด ลมหวีด ----
put(K["warn"], "riser/dark", .4, 7); nz(K["warn"], 3.0, 800, 3500, .1, 71, .8, .5)
growl(K["warn"] + .5, 1.8, .35); put(K["fall"], "downlifter/sub_sink", .6)
# ---- 7 ปลาไหล + CTA ----
nz(K["eel"] - .1, 1.0, 300, 5000, .35, 81, 3, .02); put(K["eel"], "whoosh_big/thump", .6)
put(K["ep2"] - .1, "pro_impact/deep", .8)
for k in range(3): put(K["follow"] + k * .25, "cut_hit/kick", .5, k + 3)
tone(K["follow"] + .8, 1318, .3, .12, 10); tone(K["cmt"], 1568, .3, .12, 10)
out = out / max(1, np.abs(out).max() / .9)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", TOTAL)
