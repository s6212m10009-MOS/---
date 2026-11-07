"""SFX + เพลงประกอบไทย (ขลุ่ย ระนาด ฉิ่ง กลอง) ของตอน 100 ลอยกระทงปีนี้ ระวังสารหนู
  python make_sfx.py  ->  video/audio_gm/sfx.wav, video/audio_gm/music.wav (ยาวเท่า timing_gm.json)
เวลาเหตุการณ์อ่านจาก video/steps.json ที่ build.py เขียน — ต้องรัน build.py ก่อน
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
J = json.loads((HERE / "video" / "steps.json").read_text(encoding="utf-8"))
SC, SCE, HK = J["SC"], J["SCE"], J["HK"]
ST = {int(k): v for k, v in J.items() if k.isdigit()}
N = len(SC)
n = int(SR * (TOTAL + 0.5))
sfx, mus = np.zeros(n), np.zeros(n)
rng = np.random.default_rng(100)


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


# ===== 0 เปิดเต็มจอ 0–1.45: คืนลอยกระทงสวย -> ช็อก =====
add(sfx, 0, noise(1.0, 200, 1500, .5, .2), .12)                       # น้ำไหล
melody(0.0, 0.85, [4, 5, 7, 5], .21, "khlui", 1.1)
add(mus, 0.0, ching(True), .9)
put(0.85, "pro_impact/deep", .9); put(0.85, "cut_hit/sub", .6)          # เพลงหยุดกึก + ตึ้ง
add(sfx, 0.9, noise(.6, 300, 4000, 6), .25)                            # น้ำเดือดปุด
for k in range(4): add(sfx, 0.95 + k * .1, noise(.08, 400, 1200, 30), .25)
put(1.25, "whoosh_fast/whip", .5)
# ===== 0 ฮุกบนเวที: ดรอนตึง + หัวใจ -> "อย่าเพิ่ง" -> "สารหนู" =====
add(mus, 1.4, drone(SCE[0] - 1.4, .10))
t = 2.0
while t < HK["stop"] - .3: add(mus, t, beat(.3)); t += .75
put(HK["stop"] - .05, "impact/punch", .9); put(HK["stop"] - .05, "cut_hit/sub", .5)
put(HK["ars"] - .6, "riser/dark", .45)
for k in range(3):                                                      # สัญญาณเตือน 853+960 Hz
    tb = tt_(.35); add(sfx, HK["ars"] + k * .45, (np.sin(2 * np.pi * 853 * tb) + np.sin(2 * np.pi * 960 * tb)) * np.minimum(1, tb / .01) * np.minimum(1, (.35 - tb) / .02), .12)
put(HK["ars"], "pro_impact/deep", .8)
t = HK["ars"]
while t < SCE[0] - .2: add(mus, t, beat(.4)); t += .5
# ===== เปลี่ยนซีน =====
for i in range(1, N): put(SC[i] - .1, "whoosh_fast/whip", .35, i)
# ===== 1–2 ข่าว: ดรอน + หัวใจช้า + ติ๊กเครื่องตรวจ =====
add(mus, SC[1], drone(SCE[2] - SC[1], .09, 49))
t = SC[1] + .3
while t < SCE[2] - .3: add(mus, t, beat(.22)); t += .9
t = SC[1] + .2
while t < SCE[2] - .3: add(mus, t, tick(1700, .035)); t += .25
add(sfx, SC[1] + .1, tick(1320, .12)); add(sfx, SC[1] + .25, tick(1760, .12))   # ติ๊ดข่าว
for k in range(3): add(sfx, ST[1]["b"] + k * .25, tick(2200, .12))            # หมุดแดง 3 จุด
# ===== 3–6 สี่ข้อ: กลองคงที่ + ฉิ่งปิด + ระนาดตอนขึ้นข้อ =====
BPM = .6
for i in range(3, 7):
    a, e = SC[i], SCE[i]
    sil = (ST[5]["b"] - .35, ST[5]["b"] + 1.1) if i == 5 else None      # ข้อ 3 เงียบก่อน "ต้มน้ำ"
    t = a + .25
    while t < e - .25:
        if not (sil and sil[0] <= t < sil[1]):
            add(mus, t, klong(.32)); add(mus, t + BPM / 2, ching(False, .07))
        t += BPM
    for k, nt in enumerate([2, 3, 4, 5]): add(mus, a + .05 + k * .09, ranat(P[nt] * 2, .2))
    add(mus, a + .2, drone(e - a - .2, .05, 65.4))
add(sfx, ST[5]["b"] + 1.1, noise(1.5, 200, 1500, 1.2, .3), .18)        # น้ำเดือด
put(ST[5]["b"] + 1.0, "impact/punch", .6)
add(sfx, ST[4]["b"], noise(.8, 150, 2500, 4), .3)                       # น้ำกระโจน
for i in range(1, 7):
    put(ST[i]["stamp"], "impact/punch", .7, i)                          # ตราประทับ
    tb = tt_(.5); add(sfx, ST[i]["tip"], (np.sin(2 * np.pi * 1318 * tb) + .5 * np.sin(2 * np.pi * 1976 * tb)) * np.exp(-tb * 6), .08)  # ติ๊งแถบเขียว
# ===== 7 ปิด: ขลุ่ย + ระนาด + ฉิ่ง อบอุ่น =====
a, e = SC[N - 1], TOTAL
melody(a + .2, e - 1.6, [4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3], .55, "khlui", .9)
melody(a + .2, e - 1.6, [2, 4, 5, 4, 3, 4, 2, 0], .275, "ranat", .45)
t = a + .2
while t < e - 1.6: add(mus, t, ching(False, .06)); add(mus, t + .275, ching(True, .04)); t += .55
add(mus, e - 1.5, ching(True, .16))
for k, r in enumerate(ST[N - 1]["rules"]): add(sfx, r, tick(1568, .1))
for k in range(3): put(ST[N - 1]["share"] + k * .22, "cut_hit/kick", .45, k + 3)
tb = tt_(.6); add(sfx, ST[N - 1]["share"] + .8, np.sin(2 * np.pi * 1568 * tb) * np.exp(-tb * 6), .1)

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
