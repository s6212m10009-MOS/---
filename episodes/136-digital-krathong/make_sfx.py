"""SFX + เพลงประกอบไทย (ขลุ่ย ระนาด ฉิ่ง กลอง) ของตอน 136 ลอยกระทงดิจิทัล
  python make_sfx.py  ->  video/audio_gm/sfx.wav, video/audio_gm/music.wav (ยาวเท่า timing_gm.json)
เวลาเหตุการณ์อ่านจาก video/cues.json ที่ build.py เขียน — ต้องรัน build.py ก่อน
เพลงแต่งใหม่ด้วยบันไดเสียงเพนทาโทนิก ไม่ใช้ทำนองเพลงลอยกระทงเดิม (ลิขสิทธิ์)"""
import json, sys, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, lfilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "earshot-main" / "earshot-main"))
import earshot.forge.bank as bank

SR = 48000
A = HERE / "video" / "audio_gm"
TOTAL = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))["total"]
J = json.loads((HERE / "video" / "cues.json").read_text(encoding="utf-8"))
SC, EV, CHIPT = J["SC"], J["EV"], J["CHIPT"]
N = len(SC)
n = int(SR * (TOTAL + 0.5))
sfx, mus = np.zeros(n), np.zeros(n)
rng = np.random.default_rng(136)


def add(buf, t, x, g=1.0):
    k = int(max(0, t) * SR)
    if k >= n: return
    x = x[: n - k]; buf[k:k + len(x)] += x * g


def put(t, sid, g=1.0, seed=1):
    x = bank.render(sid, seed=seed)[0]; x = x.mean(axis=1) if x.ndim > 1 else x
    add(sfx, t, x, g)


def band(x, lo, hi):
    return lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"), x)


def noise(dur, lo, hi, decay=4, attack=0.01):
    y = band(rng.standard_normal(int(dur * SR)), lo, hi); y /= np.abs(y).max() + 1e-9
    tt = np.arange(len(y)) / SR
    return y * np.exp(-tt * decay) * np.minimum(1, tt / attack)


def tt_(dur): return np.arange(int(dur * SR)) / SR


# ---------- เครื่องดนตรีสังเคราะห์ ----------
def khlui(f, dur, g=.18):  # ขลุ่ย: ไซน์ + vibrato + ลมหายใจ
    t = tt_(dur); vib = 1 + .006 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / .25)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    y = np.sin(ph) + .25 * np.sin(2 * ph) + .08 * np.sin(3 * ph)
    env = np.minimum(1, t / .07) * np.minimum(1, (dur - t) / .12)
    br = band(rng.standard_normal(len(t)), f * 1.5, min(f * 6, 20000)) * .04
    return (y + br) * env * g


def ranat(f, g=.22):  # ระนาด: ตีสั้น partial ไม่ประสาน
    t = tt_(.7)
    y = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + .5 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t * 14) + .2 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 25)
    return y * np.minimum(1, t / .002) * g


def ching(open_=True, g=.12):
    t = tt_(1.6 if open_ else .12)
    y = sum(a * np.sin(2 * np.pi * f * t) for f, a in [(2480, 1), (3710, .7), (5130, .5), (6920, .3)])
    return y * np.exp(-t * (2.2 if open_ else 40)) * np.minimum(1, t / .001) * g


def klong(g=.5):  # กลองทัด/ตะโพน: ไซน์ตกเสียง + ตบ
    t = tt_(.5); f = 70 + 80 * np.exp(-t * 18)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) + noise(.5, 200, 2000, 30) * .25) * g


def drone(dur, g=.12, f=55):
    t = tt_(dur)
    y = np.sin(2 * np.pi * f * t) + .6 * np.sin(2 * np.pi * f * 1.5 * t * 1.003) + .3 * np.sin(2 * np.pi * f * 2.01 * t)
    return y * (1 + .25 * np.sin(2 * np.pi * .3 * t)) * np.minimum(1, t / 1.0) * np.minimum(1, (dur - t) / .4) * g


def beat(g=.35):  # หัวใจ ตุบ-ตุบ
    return np.concatenate([klong(g)[: int(.18 * SR)], np.zeros(int(.04 * SR)), klong(g * .7)[: int(.3 * SR)]])


def tick(f=1500, g=.05):
    t = tt_(.04); return np.sin(2 * np.pi * f * t) * np.exp(-t * 80) * g


P = [261.6, 293.7, 329.6, 392.0, 440.0, 523.3, 587.3, 659.3, 784.0]  # โด เร มี ซอล ลา (เพนทาโทนิก)


def melody(t0, t1, notes, step, inst="khlui", g=1.0):
    t, k = t0, 0
    while t < t1 - .2:
        f = P[notes[k % len(notes)]]
        if inst == "khlui": add(mus, t, khlui(f, step * .95), g)
        else: add(mus, t, ranat(f * 2), g)
        t += step; k += 1



def ambience(t0, t1, lo, hi, g):
    d = t1 - t0; x = band(rng.standard_normal(int(d * SR)), lo, hi); x /= np.abs(x).max() + 1e-9
    tt = np.arange(len(x)) / SR
    x *= (1 + .3 * np.sin(2 * np.pi * .4 * tt)) * np.minimum(1, tt / .4) * np.minimum(1, (d - tt) / .4)
    add(sfx, t0, x, g)


def chime(t, g=.08, notes=(784, 988, 1318)):
    for k, f in enumerate(notes):
        tb = tt_(.6); add(sfx, t + k * .08, np.sin(2 * np.pi * f * tb) * np.exp(-tb * 6), g)


def splash(t, g=.3): add(sfx, t, noise(.7, 300, 3500, 5, .02), g)


# ===== ฉากเปลี่ยน =====
for k, t in enumerate([EV["dusk"], EV["night"], EV["dawn"], EV["reveal"], EV["split"], EV["lesson"], EV["cta"]]):
    put(t - .1, "whoosh_fast/whip", .3, k)
# ===== A ฮุค กลางคืน: ฝูงคนพึมพำ + น้ำ + จังหวะจอ =====
ambience(0, EV["dusk"], 250, 1800, .07); ambience(0, EV["dusk"], 120, 700, .05)
add(mus, 0, drone(EV["dusk"], .07, 55))
melody(0.1, EV["q5"] - .3, [4, 5, 7, 5, 4, 2], .5, "khlui", .7)
add(mus, 0, ching(True), .6)
put(EV["q5"] - .05, "impact/punch", .5)
for k in range(3): add(sfx, EV["q5"] + .2 + k * .3, tick(1500, .05))      # นาฬิกาเดิน
put(EV["who"] - .05, "cut_hit/sub", .5)
put(EV["stamp"], "impact/punch", .8)
for k in range(6): add(sfx, EV["allTap"] + k * .05, tick(2400 + k * 120, .07))  # ทุกคนกดพร้อมกัน
put(EV["first"] - .4, "riser/dark", .3)
# ===== B 17:00 เย็น: ขลุ่ยเหงา + เสียงเดินผ่าน =====
ambience(EV["dusk"], EV["night"], 200, 1400, .05)
melody(EV["dusk"] + .2, EV["night"] - .3, [2, 3, 4, 3, 2, 1, 2, 0], .62, "khlui", .75)
add(mus, EV["dusk"], drone(EV["night"] - EV["dusk"], .05, 65.4))
for k in range(int((EV["night"] - EV["walk"] + 1) / .32)):
    add(sfx, EV["walk"] - 1 + k * .32, noise(.06, 400, 2500, 50), .12)
add(sfx, EV["phones"], tick(1800, .05)); add(sfx, EV["phones"] + .15, tick(1800, .05))
# ===== C 20:00 กดปุ่ม กระทงแสง =====
ambience(EV["night"], EV["dawn"], 250, 1800, .07)
add(mus, EV["night"], drone(EV["dawn"] - EV["night"], .06, 55))
melody(EV["night"] + .2, EV["ask"] - .3, [4, 5, 4, 3, 4, 5, 7, 5], .4, "ranat", .35)
for k in range(5): add(sfx, EV["tap"] + k * .07, tick(2600, .07))
chime(EV["float"], .1, (1046, 1318, 1568, 2093))
put(EV["ask"] - .1, "cut_hit/sub", .35)
add(mus, EV["ask"], khlui(P[2], 1.8), .9)
# ===== D 05:00 ฟ้าสาง เรือ =====
d = EV["reveal"] - EV["dawn"]
eng = band(rng.standard_normal(int(d * SR)), 50, 260); eng /= np.abs(eng).max()
te = np.arange(len(eng)) / SR
eng *= (1 + .5 * np.sin(2 * np.pi * 11 * te)) * np.minimum(1, te / 1.0) * np.clip((EV["empty"] - EV["dawn"] - te) / 1.5 + .3, .15, 1)
add(sfx, EV["dawn"], eng, .22)
ambience(EV["dawn"], EV["reveal"], 600, 4000, .03)                         # นกเช้า/ลมเบาๆ
for k, f in enumerate([2600, 3100, 2800]): tb = tt_(.12); add(sfx, EV["dawn"] + 1 + k * .9, np.sin(2 * np.pi * f * (1 + .1 * tb) * tb) * np.exp(-tb * 25), .05)
add(mus, EV["dawn"], drone(d, .07, 49))
splash(EV["net"] + .6, .35)
put(EV["ghost"], "riser/dark", .3)
splash(EV["lift"] + .3, .25)
for k in range(4): add(sfx, EV["lift"] + .9 + k * .45, noise(.05, 1500, 5000, 60), .12)  # หยดน้ำ
put(EV["empty"] - .05, "pro_impact/deep", .7)
# ===== E เฉลย =====
put(EV["crew"], "impact/punch", .7)
for k in range(int(1.6 / .06)): add(sfx, EV["count"] - .2 + k * .06, tick(1400 + k * 25, .05))
put(EV["count"] + 1.4, "pro_impact/deep", .7)
for k, nt in enumerate([2, 3, 4, 5]): add(mus, EV["reveal"] + .1 + k * .09, ranat(P[nt] * 2, .22))
t = EV["reveal"] + .5
while t < EV["split"] - .3: add(mus, t, klong(.28)); add(mus, t + .3, ching(False, .06)); t += .6
add(sfx, EV["small"], tick(900, .1))
# ===== F พลิกมุม =====
melody(EV["split"] + .1, EV["lesson"] - .3, [4, 3, 2, 1, 2, 3, 2, 0], .7, "khlui", .7)
chime(EV["p1"], .08); add(sfx, EV["p2"], tick(600, .12)); add(sfx, EV["p3"], tick(600, .12))
# ===== G-H บทเรียน + ปิด อบอุ่น =====
a, e = EV["lesson"], TOTAL
melody(a + .2, e - 1.6, [4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3], .55, "khlui", .8)
melody(a + .2, e - 1.6, [2, 4, 5, 4, 3, 4, 2, 0], .275, "ranat", .4)
t = a + .2
while t < e - 1.6: add(mus, t, ching(False, .05)); add(mus, t + .275, ching(True, .035)); t += .55
add(mus, e - 1.5, ching(True, .16))
for c in ("c1", "c2", "c3", "c4"): add(sfx, EV[c], tick(1568, .1))
for t in CHIPT: put(t, "cut_hit/kick", .25)
ambience(EV["cta"], TOTAL, 120, 700, .04)

# ===== ลดเพลงตอนมีเสียงพากย์ =====
with wave.open(str(A / "vo.wav")) as w:
    vo = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32767
vo = np.pad(np.abs(vo), (0, max(0, n - len(vo))))[:n]
w_ = int(SR * .3); cs = np.concatenate([[0], np.cumsum((vo > .02).astype(float))])  # ค่าเฉลี่ยเคลื่อนที่แบบเร็ว
act = (cs[np.clip(np.arange(n) + w_ // 2, 0, n)] - cs[np.clip(np.arange(n) - w_ // 2, 0, n)]) / w_
mus *= 1 - .45 * np.clip(act, 0, 1)


def save(name, x):
    x = x / max(1, np.abs(x).max() / .9)
    with wave.open(str(A / name), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((x * 32767).astype("<i2").tobytes())


save("sfx.wav", sfx); save("music.wav", mus)
print("sfx + music", TOTAL)
