"""SFX + music ตอน 129 ด้วย numpy ให้ตรงกับ timeline ใน build.py
  python make_sfx.py  -> video/audio_gm/sfx.wav, music.wav"""
import json, sys, wave
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "earshot-main" / "earshot-main"))
import earshot.forge.bank as bank

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SR = 48000
timing = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL = timing["total"]
L = timing["lines"]
SC = [0.0] + [L[i]["start"] - 0.2 for i in range(1, 6)]
SCE = SC[1:] + [TOTAL]
at = lambda i, f: SC[i] + f * (SCE[i] - SC[i])

rng = np.random.default_rng(7)
out = np.zeros(int(SR * (TOTAL + 1)))


def put(t, x, gain=1.0):
    k = int(t * SR)
    if k < 0 or k >= len(out):
        return
    x = x[: len(out) - k]
    out[k:k + len(x)] += x * gain


def env(n, a=0.01, r=0.1):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x); s = 0.0
    for i, v in enumerate(x):
        s = (1 - a) * v + a * s; y[i] = s
    return y


def whoosh(dur=0.9):
    n = int(SR * dur)
    x = rng.standard_normal(n)
    # กวาดความถี่ขึ้นแล้วลง: ผสมสัญญาณที่กรองต่ำสองระดับ
    lo, hi = lowpass(x, 500), lowpass(x, 3500)
    t = np.linspace(0, 1, n)
    sweep = np.sin(np.pi * t) ** 1.5
    y = lo * (1 - sweep) + hi * sweep
    return y / (np.abs(y).max() + 1e-9) * np.sin(np.pi * t) ** 1.2 * 0.6


def pop(f0=420, f1=900, dur=0.14):
    n = int(SR * dur); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * np.minimum(t / dur * 2, 1)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, dur * 0.7) * 0.7


def thud():
    n = int(SR * 0.45); t = np.arange(n) / SR
    f = 45 + 80 * np.exp(-t * 18)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    click = lowpass(rng.standard_normal(n), 2500) * np.exp(-t * 60) * 0.6
    return (body + click) * 0.9


def splash():
    n = int(SR * 0.6); t = np.arange(n) / SR
    return lowpass(rng.standard_normal(n), 2200) * np.exp(-t * 7) * env(n, 0.01, 0.1) * 0.7


def ding():
    n = int(SR * 0.9); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1320 * t) + 0.5 * np.sin(2 * np.pi * 1980 * t)) * np.exp(-t * 5) * 0.5


def tick():
    n = int(SR * 0.05); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90) * 0.5


def swish():
    return whoosh(0.35) * 0.6


def sparkle():
    y = np.zeros(int(SR * 0.7))
    for k, f in enumerate([1568, 2093, 2637, 3136]):
        n = int(SR * 0.3); t = np.arange(n) / SR
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) * 0.35
        o = int(k * 0.07 * SR); y[o:o + n] += s
    return y



def siren(dur=1.6):
    n = int(SR * dur); t = np.arange(n) / SR
    f = 700 + 300 * np.sin(2 * np.pi * 1.2 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.05, 0.3) * 0.35


def rush(dur=1.5, peak=0.8):
    n = int(SR * dur); t = np.linspace(0, 1, n)
    x = lowpass(rng.standard_normal(n), 900) * (t ** 1.5) * 0.9
    return x * env(n, 0.05, 0.25) * peak


def rain(dur=2.0):
    n = int(SR * dur)
    x = rng.standard_normal(n) - lowpass(rng.standard_normal(n), 3000)
    return x * 0.12 * env(n, 0.2, 0.4)


def buzz():
    n = int(SR * 0.4); t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * 150 * t)) * env(n, 0.005, 0.1) * 0.35


def riser(dur=0.6):
    n = int(SR * dur); t = np.linspace(0, 1, n)
    x = rng.standard_normal(n) * t ** 2
    return lowpass(x, 4000) / (np.abs(x).max() + 1e-9) * 0.7 + np.sin(2 * np.pi * np.cumsum(200 + 1200 * t ** 2) / SR) * t ** 2 * 0.3


def jet(dur=1.6):
    """เครื่องบินไอพ่นผ่าน: เสียงลมแรงขึ้น-ลง + เสียงหวีดลดความถี่ (doppler)"""
    n = int(SR * dur); t = np.linspace(0, 1, n)
    roar = lowpass(rng.standard_normal(n), 1400) * 1.4 + (rng.standard_normal(n) - lowpass(rng.standard_normal(n), 2500)) * 0.25
    whine = np.sin(2 * np.pi * np.cumsum(2400 - 1500 * t) / SR) * 0.12
    shape = np.exp(-((t - 0.55) ** 2) / 0.05)
    return (roar + whine) * shape * 0.8


def boom():
    n = int(SR * 1.4); t = np.arange(n) / SR
    low = np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-t * 10)) / SR) * np.exp(-t * 3.2)
    crack = lowpass(rng.standard_normal(n), 3000) * np.exp(-t * 14) * 0.9
    rumble = lowpass(rng.standard_normal(n), 300) * np.exp(-t * 2.5) * 1.6
    return (low + crack + rumble) * 0.9


def whistle(dur=0.8):
    n = int(SR * dur); t = np.linspace(0, 1, n)
    return np.sin(2 * np.pi * np.cumsum(1800 - 1100 * t) / SR) * env(n, 0.05, 0.05) * 0.25


def pen(dur=0.7):
    """ปากกาเซ็นแกรก: เสียงขูดเป็นจังหวะ"""
    n = int(SR * dur); t = np.arange(n) / SR
    x = rng.standard_normal(n) - lowpass(rng.standard_normal(n), 1800)
    strokes = (np.sin(2 * np.pi * 9 * t) > 0.1).astype(float) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t))
    return x * lowpass(strokes, 60) * env(n, 0.01, 0.1) * 0.5


def kaching():
    n = int(SR * 1.0); t = np.arange(n) / SR
    clk = lowpass(rng.standard_normal(int(SR * 0.06)), 4000) * 0.8
    bell = (np.sin(2 * np.pi * 2093 * t) + 0.6 * np.sin(2 * np.pi * 2637 * t) + 0.3 * np.sin(2 * np.pi * 3136 * t)) * np.exp(-t * 4) * 0.35
    y = np.zeros(n); y[:len(clk)] += clk; k = int(0.08 * SR); y[k:] += bell[: n - k]
    return y


def radio(dur=1.4):
    """วิทยุทหารเก่า: เสียงซ่า + พูดอู้อี้"""
    n = int(SR * dur); t = np.arange(n) / SR
    hiss = (rng.standard_normal(n) - lowpass(rng.standard_normal(n), 2000)) * 0.12
    talk = np.sign(np.sin(2 * np.pi * (180 + 60 * np.sin(2 * np.pi * 3 * t)) * t)) * lowpass((rng.random(n) > 0.5).astype(float), 8) * 0.18
    y = lowpass(hiss + talk, 3000)
    y[: int(SR * 0.05)] += rng.standard_normal(int(SR * 0.05)) * 0.3
    return y * env(n, 0.01, 0.05)


def oldplane(dur=2.5):
    """เครื่องบินสมัยเก่าบินผ่าน (low-pass หนัก)"""
    n = int(SR * dur); t = np.linspace(0, 1, n)
    drone = np.sin(2 * np.pi * np.cumsum(95 - 25 * t) / SR) + 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(48 - 12 * t) / SR))
    roar = lowpass(rng.standard_normal(n), 500) * 1.5
    return lowpass(drone * 0.4 + roar, 900) * np.sin(np.pi * t) ** 1.5 * 0.8


def radar():
    n = int(SR * 0.18); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1000 * t) * env(n, 0.005, 0.05) * 0.45


def rumble(dur=3.0):
    n = int(SR * dur); t = np.linspace(0, 1, n)
    return lowpass(rng.standard_normal(n), 120) * 3.0 * np.sin(np.pi * t) * 0.6


def coin():
    n = int(SR * 0.35); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 3520 * t) + np.sin(2 * np.pi * 4700 * t) * 0.6) * np.exp(-t * 14) * 0.35


def slam():
    return thud() * 1.1 + lowpass(rng.standard_normal(int(SR * 0.45)), 5000) * np.exp(-np.arange(int(SR * 0.45)) / SR * 40) * 0.5


def wind(dur=3.0):
    n = int(SR * dur); t = np.linspace(0, 1, n)
    x = lowpass(rng.standard_normal(n), 700) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.9 * t * dur / 3))
    return x * 1.6 * env(n, 0.6, 0.8)


def B(sid, seed=1):
    return bank.render(sid, seed=seed)[0].mean(axis=1)


def eas(dur=1.4):
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.sign(np.sin(2 * np.pi * 853 * t)) + np.sign(np.sin(2 * np.pi * 960 * t))
    return lowpass(y, 4000) * env(n, 0.01, 0.15) * 0.35


def geiger(dur=3.0, rate=14):  # เครื่องตรวจสารพิษ ติ๊กถี่สุ่ม
    n = int(SR * dur); y = np.zeros(n)
    for tt in np.cumsum(rng.exponential(1 / rate, int(dur * rate * 2))):
        k = int(tt * SR)
        if k >= n - 200: break
        y[k:k + 120] += rng.standard_normal(120) * np.exp(-np.arange(120) / 25)
    return y * 0.5


def thunder(dur=3.0):
    n = int(SR * dur); t = np.arange(n) / SR
    crack = (rng.standard_normal(n) - lowpass(rng.standard_normal(n), 1500)) * np.exp(-t * 9) * 0.8
    roll = lowpass(rng.standard_normal(n), 160) * 3.5 * np.exp(-t * 1.1) * (0.6 + 0.4 * np.sin(2 * np.pi * 2.3 * t))
    return (crack + roll) * env(n, 0.003, 0.6)


def heavy_rain(dur):
    n = int(SR * dur)
    hiss = rng.standard_normal(n) - lowpass(rng.standard_normal(n), 1800)
    body = lowpass(rng.standard_normal(n), 900) * 0.8
    return (hiss * 0.18 + body * 0.25) * env(n, 0.3, 0.6)


def surge(dur=2.0):  # น้ำซัดขึ้น
    n = int(SR * dur); t = np.linspace(0, 1, n)
    x = lowpass(rng.standard_normal(n), 600) * 2.2 + (rng.standard_normal(n) - lowpass(rng.standard_normal(n), 2500)) * 0.3
    return x * np.sin(np.pi * np.minimum(t * 1.6, 1)) ** 1.5 * env(n, 0.02, 0.5) * 0.7


def powerdown(dur=0.9):
    n = int(SR * dur); t = np.linspace(0, 1, n)
    return np.sin(2 * np.pi * np.cumsum(420 * (1 - t) ** 2 + 40) / SR) * env(n, 0.01, 0.2) * 0.45


# --- ep.128: เสียงเมือง + ฮัมไฟ -> ไฟกะพริบ -> ดับวูบ -> เงียบ / ลิฟต์ / แตรรถ / สัญญาณขาด / น้ำหยด / ding ตรา ---
CUE = json.loads((HERE / "video" / "cues.json").read_text(encoding="utf-8"))
BL, ST, WT = CUE["BLACK"], CUE["ST"], CUE["WATER"]


def hum(dur):
    n = int(SR * dur); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 100 * t) * 0.5 + np.sign(np.sin(2 * np.pi * 50 * t)) * 0.12) * env(n, 0.2, 0.02) * 0.4


def city(dur):
    n = int(SR * dur)
    return lowpass(rng.standard_normal(n), 400) * 1.4 * env(n, 0.3, 0.03)


def horn(f=420, dur=0.5):
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.sign(np.sin(2 * np.pi * f * t)) + np.sign(np.sin(2 * np.pi * f * 1.26 * t))
    return lowpass(y, 2500) * env(n, 0.01, 0.06) * 0.22


def bell(dur=1.6):  # กริ่งฉุกเฉินลิฟต์
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 1100 * t) * (np.sin(2 * np.pi * 22 * t) > 0)
    return y * env(n, 0.01, 0.1) * 0.3


def glitch(dur=0.8):
    n = int(SR * dur); y = np.zeros(n); k = 0
    while k < n:
        m = int(SR * rng.uniform(0.02, 0.08))
        if rng.random() > 0.4:
            y[k:k + m] = rng.standard_normal(min(m, n - k)) * 0.5 if rng.random() > 0.5 else np.sin(2 * np.pi * rng.uniform(800, 3000) * np.arange(min(m, n - k)) / SR) * 0.4
        k += m
    return y * env(n, 0.005, 0.05)


def drip():
    n = int(SR * 0.25); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(900 + 1400 * np.exp(-t * 30)) / SR) * np.exp(-t * 22) * 0.5




def firealarm(dur=2.5):  # กริ่งไฟไหม้ตึก (กริ่งรัว)
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 950 * t) * (np.sin(2 * np.pi * 18 * t) > -0.2) * (np.sin(2 * np.pi * 1.6 * t) > -0.6)
    return y * env(n, 0.01, 0.1) * 0.28


def glass(dur=1.0):
    n = int(SR * dur); y = np.zeros(n)
    for _ in range(40):
        k = int(rng.uniform(0, 0.6) * SR); m = int(SR * 0.06); tt = np.arange(m) / SR
        y[k:k + m] += np.sin(2 * np.pi * rng.uniform(3000, 7000) * tt) * np.exp(-tt * 60) * rng.uniform(0.2, 0.5)
    return y + (rng.standard_normal(n) - lowpass(rng.standard_normal(n), 4000)) * np.exp(-np.arange(n) / SR * 8) * 0.4


def crackle(dur):  # ไฟปะทุ
    n = int(SR * dur); y = lowpass(rng.standard_normal(n), 500) * 0.4
    for tt in np.cumsum(rng.exponential(0.05, int(dur * 25))):
        k = int(tt * SR)
        if k >= n - 300: break
        y[k:k + 300] += rng.standard_normal(300) * np.exp(-np.arange(300) / 40) * rng.uniform(0.3, 1)
    return y * env(n, 0.2, 0.3) * 0.5


def wrong():
    n = int(SR * 0.5); t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * 130 * t)) * env(n, 0.005, 0.08) * 0.35


put(0.0, hum(BL), 0.4)
put(BL - 0.05, B("sub_drop/808"), 1.0); put(BL, boom(), 1.0); put(BL, B("impact/deep"), 0.9); put(BL + 0.05, glass(1.2), 0.8)
put(BL + 0.35, B("impact/punch"), 0.8)
put(BL + 0.8, crackle(SC[1] - BL), 0.5); put(BL + 1.5, firealarm(SC[1] - BL - 1.5), 0.6)
for i in range(1, 6):
    put(SC[i] - 0.1, whoosh(1.0), 0.6)
    put(SCE[i] - 0.3, swish(), 0.45)
put(at(1, 0.0), firealarm(SCE[4] - SC[1]), 0.18)
# 1 ลิฟต์ผิด
put(at(1, 0.3), wrong(), 0.8)
for f in (0.3, 0.5, 0.66):
    put(at(1, f), thud(), 0.9)
# 2 บันได ถูก
put(at(2, 0.05), ding(), 0.6)
for f in (0.15, 0.45, 0.6):
    put(at(2, f), thud(), 0.8)
# 3 ก้มต่ำ
put(at(3, 0.02), crackle(SCE[3] - SC[3]), 0.35)
put(at(3, 0.12), slam(), 0.9); put(at(3, 0.66), slam(), 0.9)
# 4 ออกไม่ได้ + ไซเรนรถดับเพลิง
put(WT - 0.15, B("impact/deep"), 0.7)
put(at(4, 0.6), siren(3.0), 0.6)
# 5 ตรา
put(SC[5] + 0.9, B("impact/punch"), 0.6)
for tt in ST[:3]:
    put(tt, thud(), 0.8); put(tt + 0.05, ding(), 0.6)
put(ST[3], B("impact/punch"), 0.6); put(ST[3] + 0.05, sparkle(), 0.6)
put(TOTAL - 1.1, whoosh(1.0), 0.6)

out = out[: int(SR * TOTAL)]
n = len(out); t = np.arange(n) / SR
drone = np.sin(2 * np.pi * 55 * t) * 0.35 + np.sin(2 * np.pi * 82.4 * t) * 0.22 + np.sin(2 * np.pi * 110.5 * t) * 0.12
drone *= 0.65 + 0.35 * np.sin(2 * np.pi * 0.12 * t)
beat = np.zeros(n)
for bt in np.arange(0.4, TOTAL, 1.0):
    k = int(bt * SR); m = int(0.25 * SR); tt = np.arange(m) / SR
    beat[k:k + m] += (np.sin(2 * np.pi * 52 * tt) * np.exp(-tt * 14))[: n - k] * 0.5
music = (drone + beat) * np.minimum(1, np.minimum(t / 0.5, (TOTAL - t) / 1.2))


def save(name, x, peak):
    x = x / max(float(np.abs(x).max()), 1e-9) * peak
    with wave.open(str(HERE / "video" / "audio_gm" / name), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -.98, .98) * 32767).astype("<i2").tobytes())


# ducking: ลด SFX ลงตอนมีเสียงพากย์ ให้เสียงพูดชัด
with wave.open(str(HERE / "video" / "audio_gm" / "vo.wav")) as w:
    vo = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768
vo = np.abs(vo[: len(out)]); vo = np.pad(vo, (0, len(out) - len(vo)))
win = int(SR * 0.08); ve = np.convolve(vo, np.ones(win) / win, mode="same")
duck = 1 - 0.6 * np.clip(ve / (ve.max() * 0.15), 0, 1)
duck = np.convolve(duck, np.ones(int(SR * 0.05)) / int(SR * 0.05), mode="same")
out = out * duck
save("sfx.wav", out, 0.9)
save("music.wav", music, 0.7)
print("sfx/music OK", round(TOTAL, 2), "s")
