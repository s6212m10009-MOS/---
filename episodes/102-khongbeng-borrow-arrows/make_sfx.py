"""SFX + ดนตรีจีน (พิณกู่เจิงสังเคราะห์) ตอน 102 ด้วย numpy ให้ตรงกับ scene.js
  python make_sfx.py  -> video/audio_gm/sfx.wav, music.wav"""
import json, sys, wave
from pathlib import Path
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
A = HERE / "video" / "audio_gm"
SR = 48000
timing = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL = timing["total"]
L = timing["lines"]
SC = [0.0] + [L[i]["start"] - 0.25 for i in range(1, 6)]
SCE = SC[1:] + [TOTAL]
at = lambda i, f: SC[i] + f * (SCE[i] - SC[i])
rng = np.random.default_rng(102)
n = int(SR * (TOTAL + 1))
sfx, mus = np.zeros(n), np.zeros(n)


def put(buf, t, x, g=1.0):
    k = int(t * SR)
    if 0 <= k < len(buf):
        x = x[: len(buf) - k]
        buf[k:k + len(x)] += x * g


def tt(d):
    return np.arange(int(d * SR)) / SR


def lp(x, a):  # one-pole low-pass
    y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x):
        s += a * (v - s); y[i] = s
    return y


def noise(d):
    return rng.standard_normal(int(d * SR))


def whoosh(d=0.35):
    t = tt(d); e = np.sin(np.pi * t / d) ** 2
    x = noise(d) - lp(noise(d), 0.05)
    return x * e * 0.25


def thunk():
    t = tt(0.12)
    return (np.sin(2 * np.pi * (180 - 600 * t) * t) * np.exp(-t * 45) * 0.6 + lp(noise(0.12), 0.3) * np.exp(-t * 60) * 0.5)


def drum(g=1.0):
    t = tt(0.9)
    body = np.sin(2 * np.pi * (70 + 40 * np.exp(-t * 12)) * t) * np.exp(-t * 5.5)
    hit = lp(noise(0.9), 0.15) * np.exp(-t * 30) * 0.4
    return (body + hit) * g


def gong(d=4.5):
    t = tt(d); x = np.zeros_like(t)
    for f, a, dec in [(110, 1, 0.9), (167, 0.6, 1.2), (233, 0.5, 1.5), (311, 0.35, 2), (447, 0.25, 2.6)]:
        x += a * np.sin(2 * np.pi * f * t * (1 + 0.004 * np.exp(-t))) * np.exp(-t * dec)
    return x * 0.35 * np.minimum(1, t * 200)


def pluck(f, d=2.2, g=0.3):  # Karplus–Strong แบบพิณ
    N = int(SR / f); buf = rng.uniform(-1, 1, N); out = np.zeros(int(d * SR))
    for i in range(len(out)):
        out[i] = buf[i % N]
        buf[i % N] = 0.996 * 0.5 * (buf[i % N] + buf[(i + 1) % N])
    return out * g


# ---------- ลม + น้ำ ตลอดเรื่อง ----------
wind = lp(noise(TOTAL + 1), 0.01)
wind *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * np.arange(len(wind)) / SR) ** 2
put(sfx, 0, wind / np.abs(wind).max() * 0.18)
for k in range(int(TOTAL / 1.7)):
    put(sfx, k * 1.7 + rng.uniform(0, 0.6), lp(noise(0.5), 0.08) * np.sin(np.pi * tt(0.5) / 0.5) * 0.12)

# ---------- ฮุก: ฆ้อง + ฝนธนู ----------
put(sfx, 0.0, gong(), 0.9)
t = 0.15
while t < SCE[0] - 0.2:
    put(sfx, t, whoosh(), 0.8); put(sfx, t + 0.3, thunk(), 0.7); t += rng.uniform(0.18, 0.4)

# ---------- ฉาก 1: ฆ้องเบาตอน "โทษคือตาย" ----------
put(sfx, at(1, 0.74), gong(3.5), 0.6)

# ---------- ฉาก 2: ทหารยกหุ่นฟาง (เสียงฟางกรอบ) ----------
for k in range(14):
    tk = at(2, 0.25 + k * 0.035)
    put(sfx, tk, lp(noise(0.18), 0.4) * np.exp(-tt(0.18) * 18) * 0.25)

# ---------- ฉาก 3-4: กลองศึก ----------
t = at(3, 0.45)
while t < SCE[4] - 0.2:
    g = 0.9 if t < SC[4] else 1.0
    put(sfx, t, drum(g)); put(sfx, t + 0.23, drum(g * 0.55)); t += 1 / 1.1
# ฝนธนูฉาก 4
t = SC[4] + 0.2
while t < SCE[4] - 0.4:
    put(sfx, t, whoosh(0.3), 0.7); put(sfx, t + 0.28, thunk(), 0.6); t += rng.uniform(0.07, 0.18)
# หันเรือ: ไม้ลั่น
tk = at(4, 0.55); ct = tt(0.9)
put(sfx, tk, np.sin(2 * np.pi * (90 + 30 * np.sin(ct * 7)) * ct) * np.exp(-ct * 2.5) * 0.3 * (1 + 0.5 * np.sign(np.sin(2 * np.pi * 28 * ct))))
# ---------- ฉาก 5: ฆ้องฟ้าสาง ----------
put(sfx, SC[5] + 0.1, gong(5), 0.7)

# ---------- ดนตรี: พิณเพนทาโทนิก + เสียงโดรน ----------
base = 146.83  # D3
scale = [0, 3, 5, 7, 10, 12, 15, 17]
fr = lambda s: base * 2 ** (s / 12)
drone_t = np.arange(n) / SR
mus += (np.sin(2 * np.pi * base / 2 * drone_t) + 0.5 * np.sin(2 * np.pi * base * 0.75 * drone_t)) * 0.05
phr = [[5, 4, 3, 1, 0], [3, 4, 5, 7, 5], [1, 3, 2, 0], [4, 3, 1, 3, 0]]
t, k = 0.3, 0
while t < TOTAL - 2:
    i = 0 if t < SC[1] else 1 if t < SC[3] else 2 if t < SC[5] else 3
    step = [0.55, 0.75, 0.42, 0.85][i]
    p = phr[(k // 5) % 4][k % len(phr[(k // 5) % 4])]
    put(mus, t, pluck(fr(scale[p]), 2.4, 0.32))
    if k % 5 == 4:
        put(mus, t, pluck(fr(scale[p]) * 2, 2.4, 0.12))
        t += step
    t += step; k += 1
# จบด้วยกลิสซานโด
for j, s in enumerate(reversed(scale)):
    put(mus, TOTAL - 1.9 + j * 0.06, pluck(fr(s), 2.0, 0.22))

# ---------- ducking ใต้เสียงพากย์ ----------
with wave.open(str(A / "vo.wav")) as w:
    vo = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(float) / 32768
venv = lp(np.abs(np.pad(vo, (0, max(0, n - len(vo))))[:n]), 0.0008)
duck = 1 - 0.55 * np.clip(venv / (venv.max() * 0.35), 0, 1)


def save(name, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.9
    with wave.open(str(A / name), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


save("sfx.wav", sfx * (0.6 + 0.4 * duck))
save("music.wav", mus * duck)
print("sfx/music", TOTAL, "วินาที")
