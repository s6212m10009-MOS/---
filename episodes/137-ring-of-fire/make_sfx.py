"""เสียงประกอบสังเคราะห์ (numpy ล้วน) ตามคิวใน video/cues.json -> video/audio_gm/sfx.wav
  python make_sfx.py   (รันหลัง build.py)"""
import json, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
cu = json.loads((HERE / "video" / "cues.json").read_text(encoding="utf-8"))
C, SC, SCE, TOTAL = cu["CUE"], cu["SC"], cu["SCE"], cu["TOTAL"]
SR = 48000
out = np.zeros(int(SR * (TOTAL + 1)))
rng = np.random.default_rng(137)


def lp(x, a):  # one-pole low-pass (a ใกล้ 1 = ทึบ)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc = acc * a + x[i] * (1 - a); y[i] = acc
    return y


def lp_fast(x, win):
    c = np.cumsum(np.concatenate([[0], x]))
    m = (c[win:] - c[:-win]) / win
    return np.concatenate([m, np.zeros(len(x) - len(m))])


def put(t, x, g=1.0):
    k = int(t * SR)
    if k >= len(out):
        return
    n = min(len(x), len(out) - k)
    out[k:k + n] += x[:n] * g


def env(n, a, r):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    e *= np.exp(-np.arange(n) / (r * SR)); return e


def boom(dur=2.5, f0=55, g=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (f0 * t - 18 * t * t)) * np.exp(-t / 0.9)
    noise = lp_fast(rng.standard_normal(n), 40) * 3 * np.exp(-t / 0.5)
    crack = rng.standard_normal(n) * np.exp(-t / 0.05) * 0.5
    return (sub + noise + crack) * g


def rumble(dur, g=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = lp_fast(rng.standard_normal(n), 300) * 12
    x *= (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t)) * np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.6)
    return x * g


def whoosh(dur, up=True, g=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    a = lp_fast(x, 60) * 4; b = lp_fast(x, 8)
    k = t / dur if up else 1 - t / dur
    y = a * (1 - k) + b * k
    return y * np.sin(np.pi * t / dur) ** 2 * g * 0.6


def ping(f=880, g=0.35):
    n = int(1.2 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.01 * t)) * np.exp(-t / 0.35) * g


def pop(g=0.4):
    n = int(0.18 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (500 * t + 900 * t * t)) * np.exp(-t / 0.05) * g


def hiss(dur, g=0.3):
    n = int(dur * SR); x = rng.standard_normal(n)
    cr = (rng.random(n) > 0.9993) * rng.standard_normal(n) * 6  # เปลวไฟแตกเปาะแปะ
    y = (x - lp_fast(x, 20)) * 0.3 + lp_fast(cr, 30) * 8
    t = np.arange(n) / SR
    return y * np.minimum(1, t / 0.3) * np.minimum(1, (dur - t) / 0.4) * g


def spinup(t0, t1, g=0.6):  # เสียงลมหมุนเร่ง (คลื่นรอบความถี่สูงขึ้น)
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; u = t / (t1 - t0)
    rate = 2 + 10 * u ** 2
    ph = 2 * np.pi * np.cumsum(rate) / SR
    x = lp_fast(rng.standard_normal(n), 25) * 3 * (0.5 + 0.5 * np.sin(ph) ** 2)
    put(t0, x * np.minimum(1, t / 0.4) * np.minimum(1, (t1 - t0 - t) / 0.5) * g)


# ฮุค: บูมเฟรมแรก + ลมหมุนเร่ง
put(0.0, boom(2.2, 45, 0.9)); spinup(0.1, 4.9, 0.7)
put(C["home"], ping(990))
# เปลี่ยนฉาก: ลมผ่าน
for i in range(2, len(SC)):
    put(SC[i] - 0.3, whoosh(1.2, True, 0.5))
put(C["ring"], hiss(C["horse"] - C["ring"] + 0.8, 0.35))
for k in range(10):
    put(C["volc"] + k * 0.14, pop(0.25))
put(C["quake"], rumble(2.0, 0.5))
for k in ("q34", "q910", "nosum", "k4800", "app", "high", "cmt", "date", "us"):
    put(C[k] - 0.1, pop(0.45))
# ตัมโบรา / กรากะตัว
put(C["tboom"], boom(3.0, 50, 1.2)); put(C["tboom"] + 0.6, rumble(2.4, 0.5))
put(C["kboom"], boom(3.0, 60, 1.3))
for k in range(3):
    put(C["sound"] + k * 0.45, boom(1.2, 90, 0.35))
# ชิลี + คลื่นข้ามแปซิฟิก
put(C["c95"], rumble(2.2, 0.9)); put(C["c95"], boom(1.5, 40, 0.6))
put(C["c95"] + 0.6, whoosh(SCE[6] - C["c95"], False, 0.5))
# ญี่ปุ่น 2011
put(C["jp"], rumble(2.6, 1.0)); put(C["jp"], boom(1.6, 42, 0.6))
put(C["sink"], rumble(1.2, 0.5))
put(C["skater"] + 0.7, whoosh(0.8, True, 0.6))
spinup(C["faster"] - 0.3, C["us"] + 1.5, 0.8)
put(C["us"] - 0.1, ping(1320, 0.4))
for k, f in (("thai", 660), ("hot", 880)):
    put(C[k], ping(f))
put(C["hot"] + 0.3, ping(990)); put(C["hot"] + 0.6, ping(1100))

out = out[: int(SR * TOTAL)]
out = out / max(1e-9, np.abs(out).max()) * 0.9
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx.wav", round(TOTAL, 2), "s")
