"""SFX + ดนตรีจีน (พิณกู่เจิงสังเคราะห์) ตอน 114 ด้วย numpy ให้ตรงกับ scene.js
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
rng = np.random.default_rng(114)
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


# ---------- เวลาคำสำคัญจาก data.js ----------
KW = json.loads((HERE / "video" / "data.js").read_text(encoding="utf-8")[11:-2])["KW"]


def crackle(d, g=0.12):
    x = np.zeros(int(d * SR))
    for _ in range(int(d * 40)):
        k = rng.integers(0, len(x) - 400); x[k:k + 400] += rng.standard_normal(400) * np.exp(-np.arange(400) / 60) * rng.uniform(0.2, 1)
    return lp(noise(d), 0.03) * 0.3 * g + x * g


def hoof():
    t = tt(0.09); return np.sin(2 * np.pi * 120 * t) * np.exp(-t * 60) * 0.5 + lp(noise(0.09), 0.3) * np.exp(-t * 80) * 0.3


def boom():
    t = tt(3.0)
    sub = np.sin(2 * np.pi * (38 + 60 * np.exp(-t * 6)) * t) * np.exp(-t * 1.6)
    crack = noise(3.0) * np.exp(-t * 9) * 0.9 + lp(noise(3.0), 0.04) * np.exp(-t * 1.2) * 1.4
    return (sub * 1.2 + crack) * 0.9


def clink():
    t = tt(0.25); return sum(np.sin(2 * np.pi * f * t) for f in (2200, 3150, 4400)) * np.exp(-t * 30) * 0.08


def caw():
    t = tt(0.32); f = 520 + 120 * np.sin(np.pi * t / 0.32)
    saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
    return (lp(saw, 0.25) + noise(0.32) * 0.15) * np.sin(np.pi * t / 0.32) ** 0.6 * 0.25


def creak(d=1.6):
    ct = tt(d); return np.sin(2 * np.pi * (70 + 25 * np.sin(ct * 5)) * ct) * np.exp(-ct * 1.2) * 0.3 * (1 + 0.6 * np.sign(np.sin(2 * np.pi * 24 * ct)))


# ---------- ลม ตลอดเรื่อง ----------
wind = lp(noise(TOTAL + 1), 0.01)
wind *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * np.arange(len(wind)) / SR) ** 2
put(sfx, 0, wind / np.abs(wind).max() * 0.16)

# ---------- ฮุก: ฆ้อง + ไฟลุก + ม้าศึก ----------
put(sfx, 0.0, gong(), 0.9)
put(sfx, 0.0, crackle(SCE[0]), 1.0)
t = 0.1
while t < SCE[0] * 0.5:
    for o in (0, 0.11, 0.2, 0.27):
        put(sfx, t + o, hoof(), 0.5)
    t += 0.42
# ---------- ฉาก 1: กลองศึกตอนทัพมาถึง ----------
put(sfx, KW["y1232"] - 0.1, gong(3.5), 0.55)
t = KW["y1232"]
while t < SCE[1] - 0.2:
    put(sfx, t, drum(0.8)); put(sfx, t + 0.23, drum(0.45)); t += 1 / 1.1
# ---------- ฉาก 2: ขุด → โซ่ → ตูม ----------
t = SC[2] + 0.3
while t < KW["bomb"]:
    put(sfx, t, lp(noise(0.25), 0.2) * np.exp(-tt(0.25) * 10) * 0.35); t += rng.uniform(0.5, 0.9)
t = KW["chain"] - 0.1
while t < KW["boom"] - 0.1:
    put(sfx, t, clink()); t += 0.17
put(sfx, KW["chain"] - 0.1, noise(KW["boom"] - KW["chain"]) * 0.04)  # ชนวนฟู่
put(sfx, KW["boom"] - 0.05, boom(), 1.0)
for k in range(10):
    put(sfx, KW["boom"] + 0.5 + k * rng.uniform(0.08, 0.2), thunk(), 0.3)
# ---------- ฉาก 3: เงียบ อีกา โลงศพ ----------
for tk in (SC[3] + 1.2, SC[3] + 1.6, KW["fifty"] + 0.4, KW["corpse"] + 1.0, KW["corpse"] + 1.35):
    put(sfx, tk, caw(), 0.8)
put(sfx, KW["fifty"] - 0.15, gong(4), 0.45)
t = KW["corpse"] - 0.3
while t < SCE[3]:
    put(sfx, t, hoof(), 0.25); t += 0.55
# ---------- ฉาก 4: คืนหนี → ประตูเปิด → กลอง → ฆ้อง ----------
put(sfx, SC[4], crackle(KW["surrender"] - SC[4]), 0.8)
t = SC[4] + 0.4
while t < KW["surrender"] - 0.3:
    put(sfx, t, hoof(), 0.35); put(sfx, t + 0.13, hoof(), 0.3); t += 0.5
put(sfx, KW["surrender"] - 0.05, creak(), 0.9)
t = KW["surrender"] + 0.6
while t < KW["kill"] - 0.2:
    put(sfx, t, drum(0.7)); t += 0.6
put(sfx, KW["kill"] - 0.05, gong(3.5), 0.9)
put(sfx, KW["saved"] - 0.1, gong(5), 0.5)
# ---------- ฉาก 5: ฆ้องรุ่งเช้า ----------
put(sfx, SC[5] + 0.1, gong(5), 0.6)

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
