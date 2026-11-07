"""SFX + music ตอน 083 ด้วย numpy ให้ตรงกับ timeline ใน build.py
  python make_sfx.py  -> video/audio_gm/sfx.wav, music.wav"""
import json, sys, wave
from pathlib import Path
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SR = 48000
timing = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL = timing["total"]
L = timing["lines"]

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


# --- คิวจาก build.py ---
C = json.loads((HERE / "video" / "cues.json").read_text(encoding="utf-8"))
SC, SCE = C["SC"], C["SCE"]


def wind(dur=3.0):
    n = int(SR * dur); t = np.linspace(0, 1, n)
    x = lowpass(rng.standard_normal(n), 600)
    return x / (np.abs(x).max() + 1e-9) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t)) * env(n, 0.8, 1.0) * 0.5


put(0.05, sparkle(), 0.7)
for k, t in enumerate(C["hook_pops"]):
    put(t, pop(420 + 60 * k, 900 + 80 * k, 0.12), 0.8)
put(C["t_pink"], sparkle(), 1.0); put(C["t_pink"] + 0.15, ding(), 0.6)
put(C["t_save"], pop(600, 1300, 0.12), 0.9)
for i in range(1, len(SC)):
    put(SC[i] - 0.2, whoosh(1.1), 0.8)
    put(SC[i] + 1.0, pop(700, 1200, 0.1), 0.6)
for i in (1, 3, 4, 5):
    put(SC[i] + 0.8, wind(min(4.0, SCE[i] - SC[i] - 1.2)), 0.45)
for sel, t in C["rev"]:
    put(t, pop(520, 1000, 0.13), 0.65)
for t in C["sparks"]:
    put(t, sparkle(), 0.9); put(t + 0.35, sparkle(), 0.6)
put(C["t_q"], ding(), 0.8)
out = out[: int(SR * TOTAL)]

# เพลงสดใส: arpeggio เมเจอร์ C-G-Am-F ~100 bpm + pad นุ่ม
n = len(out); tt = np.arange(n) / SR
music = np.zeros(n)
BPM = 100; step = 60 / BPM / 2
CH = [[261.6, 329.6, 392.0, 523.3], [196.0, 246.9, 293.7, 392.0], [220.0, 261.6, 329.6, 440.0], [174.6, 220.0, 261.6, 349.2]]
k = 0
for bt in np.arange(0.0, TOTAL, step):
    ch = CH[int(bt / (step * 8)) % 4]
    f = ch[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]
    m = int(SR * 0.5); t = np.arange(m) / SR
    pl = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 7) * 0.32
    a = int(bt * SR); music[a:a + m] += pl[: max(0, n - a)]
    k += 1
for c in range(int(TOTAL / (step * 8)) + 1):
    ch = CH[c % 4]; a = int(c * step * 8 * SR); m = int(step * 8 * SR)
    t = np.arange(m) / SR
    pad = sum(np.sin(2 * np.pi * f / 2 * t) for f in ch[:3]) * 0.07 * env(m, 0.4, 0.4)
    music[a:a + m] += pad[: max(0, n - a)]
for bt in np.arange(0.0, TOTAL, step * 2):
    a = int(bt * SR); m = int(0.12 * SR); t = np.arange(m) / SR
    hat = (rng.standard_normal(m) - lowpass(rng.standard_normal(m), 4000)) * np.exp(-t * 50) * 0.08
    music[a:a + m] += hat[: max(0, n - a)]
music *= np.minimum(1, np.minimum(tt / 0.3, (TOTAL - tt) / 1.5))


def save(name, x, peak):
    x = x / max(float(np.abs(x).max()), 1e-9) * peak
    with wave.open(str(HERE / "video" / "audio_gm" / name), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -.98, .98) * 32767).astype("<i2").tobytes())


save("sfx.wav", out, 0.9)
save("music.wav", music, 0.7)
print("sfx/music OK", round(TOTAL, 2), "s")
