"""SFX + ดนตรีพื้น ep.078 คลิปเต็ม -> video/audio_gm/sfx.wav (ใช้ key เวลาจาก build.py)"""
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
# ---- ดนตรีพื้น: ดรอน + ซึง (ครึกครื้นผิดปกติช่วงแจก เงียบช่วงแม่ม่าย ตึงช่วงฟ้าร้อง) ----
amp = np.interp(tt, [0, SC[1], SC[2], SC[3], SC[4], SC[5], SC[6], SC[7], TOTAL], [.08, .05, .06, .08, .05, .04, .03, .1, .06])
out += amp * (np.sin(2*np.pi*49*tt) + .5*np.sin(2*np.pi*73.5*tt) + .25*np.sin(2*np.pi*58.3*tt) * (1 + .3*np.sin(2*np.pi*.4*tt)))
PENTA = [293.7, 329.6, 392.0, 440.0, 523.3, 587.3]
R = np.random.default_rng(5)
for a, b, step, g_ in [(SC[1], SC[3], .3, .045), (SC[4], SC[5], .22, .05)]:
    t = a + .2
    while t < b - .3:
        tone(t, PENTA[R.integers(len(PENTA))], .5, g_, 6); t += step * R.choice([1, 1, 2])
for a, b in [(SC[3], SC[4]), (SC[5], SC[6])]:
    t = a + .3
    while t < b - .3:
        tone(t, PENTA[R.integers(3)] / 2, 1.2, .045, 3); t += .9
nz(0, TOTAL, 300, 1800, .025, 21, .2)
# ---- 0 ฮุก ----
put(0.0, "pro_impact/deep", .9); tone(0.0, 1046, .6, .12, 8); tone(.02, 1568, .5, .06, 9)   # ช้อนกระทบชาม แก๊ง
for k in range(6): tone(.4 + k * .5, 880 + (k % 3) * 220, .25, .04, 14)                       # ช้อนชามทั้งเมือง
put(K["only"] - .1, "riser/dark", .5)
put(K["surv"], "impact/punch", .7); tone(K["surv"] + .1, 1318, .8, .08, 4)
nz(.5, 2.0, 40, 300, .2, 5, 2, .5)                                                             # ฟ้าร้องไกล
put(K["end"] + .17, "pro_impact/deep", .8); put(K["end"] + .17, "cut_hit/sub", .6)
for i in range(1, len(SC)):
    put(SC[i] - .1, "whoosh_fast/whip", .35, i); nz(SC[i] - .05, .3, 2000, 8000, .08, 30 + i, 4)
# ---- 1 ทวน ----
nz(K["naga1"], 1.4, 2500, 9000, .08, 41, 1.5, .2); put(K["yonok"], "impact/punch", .6)
# ---- 2 ลากแห ----
nz(SC[2], SCE[2] - SC[2], 300, 2500, .08, 51, .2, .3)
for t in np.arange(K["heavy"], K["what"], .6): nz(t, .25, 200, 1200, .12, int(t * 40), 5)    # เชือกตึง ฮึบ
nz(K["what"], 1.0, 300, 5000, .4, 52, 3, .02); put(K["what"], "whoosh_big/thump", .6)          # น้ำกระฉอก
put(K["eel"], "pro_impact/deep", .7); nz(K["eel"] + .2, 1.2, 600, 3000, .12, 53, 2, .3)       # ฮือฮา
# ---- 3 เตือน ----
put(K["never"], "pro_whoosh_big/windy", .35, 6); tone(K["notfish"], 1760, 1.5, .05, 2); growl(K["notfish"] + .3, 1.4, .25)
# ---- 4 แจก กิน ----
for t in np.arange(K["cut"], K["cut"] + 1.2, .25): nz(t, .05, 1200, 5000, .2, int(t * 90), 12)  # มีดสับ
nz(K["share"], 1.5, 800, 4000, .06, 61, 1, .2)
for t in np.arange(K["lord"], SCE[4] - .3, .4): tone(t, 1046 + (int(t * 10) % 3) * 200, .2, .035, 16)
put(K["alleat"], "impact/punch", .5)
# ---- 5 แม่ม่าย ----
nz(K["sense"] + 1.5, .2, 100, 900, .4, 71, 8)                                                   # ประตูปิด
tone(K["widow"], 784, 2.5, .05, 1.2)
# ---- 6 ฟ้าร้อง 3 ครั้ง ----
for j, t in enumerate([K["th1"], K["th2"], K["th3"]]): thunder(t, .5 + j * .2, 81 + j)
put(K["th3"] + .2, "cut_hit/rumble", .7)
# ---- 7 ดินแยก + CTA ----
put(K["crack"] + .2, "pro_impact/rumble", 1.0); nz(K["crack"] + .2, 2.0, 30, 300, .7, 91, 1.5, .02)
nz(K["crack"] + .7, 1.5, 150, 3000, .3, 92, 2.5, .1)
put(K["ep3"] - .1, "pro_impact/deep", .8)
for k in range(3): put(K["follow"] + k * .25, "cut_hit/kick", .5, k + 3)
tone(K["follow"] + .8, 1318, .3, .12, 10); tone(K["cmt"], 1568, .3, .12, 10)
out = out / max(1, np.abs(out).max() / .9)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", TOTAL)
