"""SFX + ดนตรีสยอง EP.063 ด้วย numpy
  python make_sfx.py  ->  video/audio/sfx.wav, video/audio/music.wav (mono 48kHz)
ต้องมี video/sync.json และ video/timing_gm.json"""
import json, wave
from pathlib import Path
import sys as _sys; _sys.stdout.reconfigure(encoding="utf-8")
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "video" / "audio"
OUT.mkdir(parents=True, exist_ok=True)
SR = 48000
TOTAL = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))["total"]
sync = json.loads((HERE / "video" / "sync.json").read_text(encoding="utf-8"))
SC, SYNC = sync["SC"], sync["SYNC"]
ck = lambda l, k: SYNC[l][min(k, len(SYNC[l]) - 1)][0]
rng = np.random.default_rng(50)
out = np.zeros(int(SR * (TOTAL + 2)))


def put(t, x, g=1.0):
    k = int(t * SR)
    if 0 <= k < len(out):
        x = x[: len(out) - k]
        out[k:k + len(x)] += x * g


def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x); s = 0.0
    for i, v in enumerate(x):
        s = (1 - a) * v + a * s; y[i] = s
    return y


def norm(x, g=1.0):
    return x / (np.abs(x).max() + 1e-9) * g


def tt(d):
    return np.arange(int(SR * d)) / SR


def chew_one():  # เสียงเคี้ยวเปียก ๆ หนึ่งคำ
    t = tt(0.17); z = rng.standard_normal(len(t))
    wet = (lowpass(z, 1700) - lowpass(z, 220)) * np.exp(-t * 26) * (1 + 0.8 * np.sin(2 * np.pi * (70 + rng.random() * 50) * t))
    crunch = (z - lowpass(z, 2600)) * np.exp(-t * 80) * (0.25 + rng.random() * 0.35)
    return norm(wet + crunch, 1.0)


def chewing(a, b, g=1.0, rise=False):
    t = a
    while t < b:
        put(t, chew_one(), g * (0.7 + rng.random() * 0.3) * (0.5 + 0.5 * (t - a) / (b - a) if rise else 1))
        t += 0.2 + rng.random() * 0.1


def beat(g=1.0):
    t = tt(0.5)
    y = lambda o: np.sin(2 * np.pi * np.cumsum(55 + 40 * np.exp(-np.maximum(t - o, 0) * 28)) / SR) * np.exp(-np.maximum(t - o, 0) * 11) * (t >= o)
    return (y(0) + 0.7 * y(0.19)) * g


def heart(a, b, g=1.0, bpm=78):
    t = a
    while t < b:
        put(t, beat(), g); t += 60 / bpm


def stab(d=1.8):  # สติงเกอร์ตกใจ: คลัสเตอร์เสียงไม่ประสาน + แรงกระแทก
    t = tt(d)
    tone = sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate([233, 247, 311, 466, 494, 622]))
    tone = norm(tone) * np.exp(-t * 2.2) * np.minimum(1, t / 0.01)
    z = rng.standard_normal(len(t))
    hit = lowpass(z, 200) * np.exp(-t * 5) * 2.5 + (z - lowpass(z, 3000)) * np.exp(-t * 14) * 0.35
    sub = np.sin(2 * np.pi * np.cumsum(30 + 80 * np.exp(-t * 12)) / SR) * np.exp(-t * 2.4)
    return norm(tone * 0.8 + hit * 0.5 + sub * 1.1, 1.0)


def riser(d, f0=80, f1=900):
    t = tt(d); u = (t / d) ** 2.2
    f = f0 + (f1 - f0) * u
    z = rng.standard_normal(len(t))
    return norm((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + np.sin(2 * np.pi * np.cumsum(f * 1.06) / SR) * 0.5) * u + (lowpass(z, 5000) - lowpass(z, 900)) * u * 0.4, 0.8)


def creak():  # ไม้ลั่น
    t = tt(0.32)
    f = 190 + 150 * np.sin(2 * np.pi * 3 * t) + 60 * rng.random()
    saw = ((np.cumsum(f) / SR * 34) % 1) * 2 - 1  # แรงเสียดสีเป็นจังหวะถี่
    tone = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (saw > 0.2)
    return norm(lowpass(tone, 1500), 0.5) * np.sin(np.pi * t / 0.32)


def step():
    t = tt(0.16)
    return (np.sin(2 * np.pi * 95 * t) * np.exp(-t * 34) + lowpass(rng.standard_normal(len(t)), 900) * np.exp(-t * 50) * 0.5)


def chirp(f0, f1, d=0.09, g=0.6):
    t = tt(d); f = np.linspace(f0, f1, len(t))
    return np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 18) * g * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18) * g * 0.5


def ding(f=1046, d=1.1):
    t = tt(d)
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.01 * t)) * np.exp(-t * 4.5) * 0.6


def boot():
    y = np.zeros(int(SR * 1.2))
    for i, (a, b) in enumerate([(300, 500), (500, 760), (760, 1040), (1040, 1560)]):
        c = chirp(a, b, 0.14); k = int(i * 0.13 * SR); y[k:k + len(c)] += c
    d = ding(1568, 0.6); k = int(0.52 * SR); y[k:k + len(d)] += d[: len(y) - k]
    return y


def ping():
    t = tt(0.7)
    return np.sin(2 * np.pi * 1320 * t) * np.exp(-t * 7) * 0.7 + np.sin(2 * np.pi * 660 * t) * np.exp(-t * 11) * 0.3


def alarm():
    t = tt(0.18)
    return np.sign(np.sin(2 * np.pi * 880 * t)) * np.minimum(1, (0.18 - t) * 60) * 0.4


def rooster():
    t = tt(1.5); u = t / 1.5
    f = 520 + 340 * np.sin(np.pi * np.minimum(u * 1.3, 1)) - 150 * u
    x = sum(np.sin(2 * np.pi * k * np.cumsum(f) / SR) / k for k in (1, 2, 3))
    return norm(lowpass(x, 3000), 0.5) * np.sin(np.pi * u) ** 0.5


# ---------- วางเสียงตามเรื่อง ----------
def whoosh(d=0.35):
    t = tt(d); z = rng.standard_normal(len(t))
    return norm((lowpass(z, 2500) - lowpass(z, 300)) * np.sin(np.pi * t / d) ** 2, 0.8)


def patter(a, n=40, g=0.5):  # ข้าวสารร่วงกระทบพื้นไม้
    for i in range(n):
        t = tt(0.03); z = rng.standard_normal(len(t))
        put(a + rng.random() * 0.7, (z - lowpass(z, 3500)) * np.exp(-t * 160), g * (0.4 + rng.random() * 0.6))


def snore(a, b, g=0.4):
    t = a
    while t < b:
        d = 1.3; x = tt(d); z = rng.standard_normal(len(x))
        put(t, lowpass(z, 260) * np.sin(np.pi * x / d) ** 2 * (1 + 0.6 * np.sin(2 * np.pi * 28 * x)), g); t += 2.3


def click():
    t = tt(0.06); z = rng.standard_normal(len(t))
    return (z - lowpass(z, 2000)) * np.exp(-t * 90) + np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 120) * 0.5


def buzz(d=1.2):
    t = tt(d)
    return np.sign(np.sin(2 * np.pi * 100 * t)) * 0.08 * np.minimum(1, t / 0.05) * np.exp(-t * 1.5)


heart(0.2, ck(0, 3), 0.75, 96)
chewing(0.3, ck(0, 2), 0.35)
put(ck(0, 2), creak(), 0.3)                               # เปิดมุ้ง
put(ck(0, 3), stab(1.4), 0.7)
put(SC[1] + 0.25, whoosh(), 0.8)                           # ปา
put(SC[1] + 0.5, stab(1.0), 0.45)
patter(SC[1] + 0.55, 70, 0.55)
a_ = ck(1, 3) - 0.05                                       # ไม่ไหม้: เงียบชั่วครู่
put(ck(1, 4), beat(), 0.6)
for k in range(5):
    put(SC[2] + 0.4 + k * 0.55, click(), 0.25)            # เก็บทีละเม็ด
put(ck(2, 2), stab(1.6), 0.8)
put(SC[3] + 0.3, ding(660, 1.0), 0.25)
put(ck(4, 2) - 0.6, riser(0.6, 70, 400), 0.4)
put(ck(4, 2), stab(1.8), 0.9)
put(SC[5], boot(), 0.4)
a = SC[5] + 0.2
while a < SC[6] - 0.4:
    put(a, alarm(), 0.3); a += 0.6
put(ck(5, 4), stab(1.2), 0.6)
heart(SC[6], SC[7] - 0.2, 0.85, 88)
chewing(SC[6] + 0.6, ck(6, 2), 0.8, rise=True)
snore(ck(6, 2), SC[7] - 0.2, 0.45)
put(SC[7] - 0.05, click(), 0.9); put(SC[7], buzz(), 0.6)  # สวิตช์ไฟ
put(ck(7, 3), stab(1.2), 0.55)
put(ck(8, 1), ping(), 0.5)
for k in range(5):
    put(ck(8, 2) + 0.2 + k * 0.35, step(), 0.25)
put(ck(8, 4) + 0.6, creak(), 0.35)                         # ประตูหลังแง้ม
for k in range(2):
    put(ck(8, 4) + 0.3 + k * 0.4, chirp(620, 980, 0.11), 0.5)
put(SC[9] + 0.2, ding(1568, 1.4), 0.5); put(SC[9] + 0.32, ding(2093, 1.4), 0.34)
put(ck(9, 3), chirp(300, 180, 0.2), 0.5)
for k in range(2):
    put(ck(9, 3) + 0.35 + k * 0.4, ping(), 0.6)
put(SC[10] + 0.1, chirp(800, 500, 0.15), 0.5)
for k in range(2, 4):
    put(ck(10, k), chirp(700 + 120 * k, 1000 + 120 * k, 0.12), 0.55); put(ck(10, k), beat(), 0.5)
put(ck(10, 5), ding(1046, 0.8), 0.4)
put(ck(10, 6), ding(1318, 0.9), 0.5); put(ck(10, 6) + 0.12, ding(1760, 0.9), 0.4)
put(TOTAL - 1.6, chew_one(), 0.9); put(TOTAL - 1.3, chew_one(), 0.9)

out = out[: int(SR * TOTAL)]
n = len(out); t = np.arange(n) / SR
# เบดกลางคืน: จิ้งหรีด + ลม
z = rng.standard_normal(n)
wind = (lowpass(z, 900) - lowpass(z, 120)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t))
cr = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 26 * t) > 0.2) * (np.sin(2 * np.pi * 1.4 * t) > 0)
day = (t >= SC[7]) & (t < SC[9])
cr = cr * np.where(day, 0, 1)
out = norm(out, 0.8) + norm(wind, 0.11) + cr * 0.012
a, b = int((ck(4, 1) + 0.3) * SR), int((ck(4, 2) - 0.6) * SR)     # ย่าเงียบไปนาน
out[a:b] *= 0.12


def save(name, x):
    with wave.open(str(OUT / name), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


save("sfx.wav", norm(out, 0.82))

# ดนตรี: โดรนต่ำไม่ประสาน ไต่ขึ้นตามความตึง เงียบตอนฮุกหลังซับปาก และเงียบก่อนเฉลยโหวต
dr = sum(np.sin(2 * np.pi * f * t + p) * a_ for f, p, a_ in [(49, 0, .5), (51.9, 1.1, .4), (98, 2, .25), (146.8, .4, .16), (155.6, 1.7, .14)])
dr *= 0.7 + 0.3 * np.sin(2 * np.pi * 0.09 * t)
sys_on = ((t >= SC[5]) & (t < SC[6])) | ((t >= SC[9]) & (t < SC[10]))
pulse = np.sin(2 * np.pi * 220 * t) * (((t * 4) % 1) < .18) * 0.1 * sys_on
tension = np.clip(t / SC[2], 0, 1) * 0.35 + np.clip((t - SC[6]) / (SC[7] - SC[6]), 0, 1) * 0.5 * (t < SC[7]) + 0.25 * ((t >= SC[7]) & (t < SC[9]))
high = (np.sin(2 * np.pi * 622 * t) + np.sin(2 * np.pi * 659 * t)) * 0.05 * tension
mus = (dr + high) * (0.75 + tension) + pulse
mus *= np.minimum(1, t / 1.0) * np.minimum(1, (TOTAL - t) / 1.5)
save("music.wav", norm(mus, 0.5))
print("sfx + music", TOTAL)
