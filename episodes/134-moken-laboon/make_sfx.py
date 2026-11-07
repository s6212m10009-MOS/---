"""SFX สังเคราะห์ของตอน 134 (ไม่ใช้ไฟล์นอก) อ่านเวลาเหตุการณ์จาก video/cues.json -> video/audio_gm/sfx.wav
  ฮุค: บูมเปิด + เสียงคลื่นคำรามไกลๆ โตขึ้น + ฝีเท้าวิ่งบนทราย
  แผนที่: วูชซูม + ปิ๊งหมุด · หมู่บ้าน: คลื่นซัดฝั่ง -> เสียงดูดทะเลถอย -> เงียบ + นกบินหนี + ปลาดิ้น + ชัตเตอร์มือถือ
  ผู้นำ: สติงก์ + หัวใจเต้น + ฝีเท้า · คลื่น: คำรามก่อตัว + ซัด + ไม้หัก + น้ำไหลเชี่ยว
  ตำนาน: ฆ้อง + กลองลึก + น้ำถอย · บทเรียน: กระดิ่งต่อข้อ · ป๊อปชิป · ทุกอย่างหลบเสียงพากย์"""
import json, subprocess, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
AUD = HERE / "video" / "audio_gm"
C = json.loads((HERE / "video" / "cues.json").read_text(encoding="utf-8"))
EV, TOTAL = C["EV"], C["TOTAL"]
SR = 48000
N = int(SR * TOTAL) + 1
rng = np.random.default_rng(134)
out = np.zeros(N)


def t(s): return int(max(0, s) * SR)


def add(at, x, g=1.0):
    k = t(at)
    if k >= N: return
    out[k:k + len(x)] += g * x[:N - k]


def noise(d): return rng.standard_normal(int(d * SR))


def lp(x, fc):  # one-pole low-pass (ใช้ซ้ำได้หลายรอบ)
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc; y[i] = acc
    return y


def lp_fast(x, fc, n=2):
    from scipy.signal import butter, lfilter
    b, a = butter(n, fc / (SR / 2), "low")
    return lfilter(b, a, x)


def hp_fast(x, fc, n=2):
    from scipy.signal import butter, lfilter
    b, a = butter(n, fc / (SR / 2), "high")
    return lfilter(b, a, x)


def bp_fast(x, f1, f2, n=2):
    from scipy.signal import butter, lfilter
    b, a = butter(n, [f1 / (SR / 2), f2 / (SR / 2)], "band")
    return lfilter(b, a, x)


def env(d, a=0.01, r=0.3, shape=1.0):
    n = int(d * SR); e = np.ones(n)
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr) ** shape
    return e


def norm(x, peak=1.0): return x / max(np.abs(x).max(), 1e-9) * peak


def boom(d=1.6, f0=70, f1=32):
    n = int(d * SR); tt = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-tt * 3)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.2)
    s += lp_fast(noise(d), 300) * np.exp(-tt * 6) * 0.6
    return norm(s)


def thump(d=0.09, f=110):
    n = int(d * SR); tt = np.arange(n) / SR
    return norm(np.sin(2 * np.pi * f * tt) * np.exp(-tt * 45) + lp_fast(noise(d), 900) * np.exp(-tt * 60) * 0.5)


def steps(t0, t1, every=0.17, g=0.35):
    k = 0
    while t0 + k * every < t1:
        add(t0 + k * every + rng.uniform(-.01, .01), thump(0.08, rng.uniform(90, 130)) * 0.7 + bp_fast(noise(0.08), 1500, 5000) * np.exp(-np.arange(int(.08 * SR)) / SR * 50) * 0.25, g)
        k += 1


def surf(d, level=1.0):
    n = int(d * SR); tt = np.arange(n) / SR
    am = 0.45 + 0.55 * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 5.5 - np.pi / 2)) ** 2
    return norm(lp_fast(noise(d), 1200) * am) * level


def whoosh(d=0.9, f0=300, f1=3000, rev=False):
    x = noise(d); n = len(x)
    seg = 8; y = np.zeros(n)
    for k in range(seg):
        a, b = k * n // seg, (k + 1) * n // seg
        fc = f0 * (f1 / f0) ** (k / (seg - 1))
        y[a:b] = bp_fast(x, fc * .6, min(fc * 1.6, SR / 2 - 100))[a:b]
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    y = norm(y * e)
    return y[::-1] if rev else y


def ping(f=1320, d=0.9):
    tt = np.arange(int(d * SR)) / SR
    return norm((np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 2.01 * tt)) * np.exp(-tt * 5))


def bell(f=880, d=1.6):
    tt = np.arange(int(d * SR)) / SR
    s = sum(a * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * (2.5 + m)) for m, a in [(1, 1), (2.76, .45), (5.4, .2)])
    return norm(s)


def gong(f=82, d=4.5):
    tt = np.arange(int(d * SR)) / SR
    s = sum(a * np.sin(2 * np.pi * f * m * tt + 0.3 * np.sin(2 * np.pi * 3 * tt)) * np.exp(-tt * (0.6 + .25 * m)) for m, a in [(1, .9), (1.48, .5), (2.13, .4), (2.9, .25), (4.1, .15)])
    return norm(s * np.minimum(1, tt / 0.01))


def splash(d=0.25):
    tt = np.arange(int(d * SR)) / SR
    return norm(bp_fast(noise(d), 600, 4000) * np.exp(-tt * 20))


def flap(d=0.7):
    x = np.zeros(int(d * SR))
    for k in range(int(d / 0.09)):
        b = bp_fast(noise(0.05), 300, 2500) * np.exp(-np.arange(int(.05 * SR)) / SR * 60)
        s = int(k * 0.09 * SR); x[s:s + len(b)] += b
    return norm(x)


def chirp(d=0.18, f0=2600, f1=3600):
    tt = np.arange(int(d * SR)) / SR
    f = np.linspace(f0, f1, len(tt))
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / d) ** 2)


def shutter():
    return norm(np.concatenate([bp_fast(noise(.025), 2000, 9000) * np.exp(-np.arange(int(.025 * SR)) / SR * 150), np.zeros(int(.05 * SR)),
                                bp_fast(noise(.03), 1500, 7000) * np.exp(-np.arange(int(.03 * SR)) / SR * 120)]))


def crack():
    d = .35; tt = np.arange(int(d * SR)) / SR
    return norm(bp_fast(noise(d), 300, 3500) * np.exp(-tt * 14) + np.sin(2 * np.pi * 180 * tt) * np.exp(-tt * 25) * .5)


def pop():
    tt = np.arange(int(.12 * SR)) / SR
    return norm(np.sin(2 * np.pi * (500 + 900 * tt / .12) * tt) * np.exp(-tt * 35))


# ---------- ฮุค ----------
add(0, boom(1.8), 0.85)                                      # บูมเปิดเฟรมแรก
d = EV["map0"] + 0.2
tt = np.arange(int(d * SR)) / SR
add(0, norm(lp_fast(noise(d), 160)) * (0.25 + 0.75 * (tt / d) ** 1.6) * env(d, .05, .3), 0.5)   # คำรามไกลๆ โตขึ้น
add(0.3, surf(d - 0.3) * env(d - 0.3, .5, .4), 0.10)
steps(0.05, 4.4, 0.17, 0.30)
add(EV["hookShock"] - 0.05, boom(1.2, 60, 35), 0.35)
for k, at in enumerate([1.2, 2.9]):
    add(at, chirp(0.2, 2400 + 300 * k, 3300), 0.10)

# ---------- แผนที่ ----------
add(EV["map0"] - 0.1, whoosh(1.3, 250, 4000), 0.45)
add(EV["map0"] + 1.4, ping(1320), 0.30)

# ---------- หมู่บ้าน: คลื่นซัดฝั่ง -> ทะเลถอย -> เงียบ ----------
d = EV["recede"] + 1.2 - EV["cut"]
add(EV["cut"], surf(d) * env(d, .2, 1.1), 0.28)
add(EV["recede"] - 0.2, whoosh(2.6, 2500, 120), 0.40)          # เสียงดูดทะเลถอย
add(EV["recede"] + 0.3, lp_fast(noise(2.4), 90) * env(2.4, .6, 1.2), 0.30)
d = EV["waveScene"] - (EV["recede"] + 2.5)
add(EV["recede"] + 2.5, norm(bp_fast(noise(d), 200, 900)) * env(d, 1, 1) * 0.6, 0.06)   # ลมเงียบๆ
add(EV["recede"] + 1.0, flap(0.9), 0.22); add(EV["recede"] + 1.3, flap(0.7), 0.16)
for k in range(10):
    add(EV["fish"] + k * 0.55 + rng.uniform(0, .25), splash(), 0.10)
add(EV["photo"], shutter(), 0.30); add(EV["photo"] + 0.35, shutter(), 0.25)
# ผู้นำ: สติงก์ + หัวใจ + ฝีเท้าวิ่ง
add(EV["shock"] - 0.5, whoosh(0.55, 300, 3000, rev=True), 0.25)
add(EV["shock"], boom(1.5, 90, 40), 0.50)
add(EV["shock"], ping(660, 1.4) * .5 + ping(990, 1.4) * .3, 0.20)
k = 0
while EV["shock"] + 0.9 + k * 0.62 < EV["run"]:
    at = EV["shock"] + 0.9 + k * 0.62
    add(at, thump(0.12, 55), 0.40); add(at + 0.16, thump(0.12, 50), 0.28); k += 1
steps(EV["run"], EV["run"] + 2.3, 0.16, 0.30)

# ---------- คลื่น ----------
d = EV["wave0"] - EV["waveScene"] + 0.6
tt = np.arange(int(d * SR)) / SR
add(EV["waveScene"], norm(lp_fast(noise(d), 140)) * (tt / d) ** 2, 0.55)         # ก่อตัว
d = 5.5; tt = np.arange(int(d * SR)) / SR
roar = norm(lp_fast(noise(d), 900) * 0.7 + lp_fast(noise(d), 120) * 1.2) * np.minimum(1, tt / 0.5) * np.exp(-np.maximum(0, tt - 2.2) * 0.9)
add(EV["wave0"], roar, 0.75)
add(EV["waveHit"], boom(2.2, 55, 28), 0.85)
for k, hx in enumerate([60, 300, 540, 780]):
    u = np.sqrt((hx + 40) / 1620); add(EV["wave0"] + u * EV["waveDur"] + 0.05, crack(), 0.30)
d = C["SC"][6] - (EV["wave0"] + 3.0)
add(EV["wave0"] + 3.0, norm(bp_fast(noise(d), 150, 1600)) * env(d, .8, 1.5), 0.22)      # น้ำไหลเชี่ยว

# ---------- ตำนาน ----------
add(C["SC"][6] + 0.1, gong(82, 5), 0.55)
add(EV["laboon"], boom(1.4, 75, 38), 0.45)
add(EV["laboon"] + 0.05, gong(110, 3), 0.25)
add(EV["recedeL"], whoosh(1.6, 1800, 200), 0.22)
add(EV["runL"], thump(0.15, 70), 0.3)

# ---------- บทเรียน + CTA ----------
for at, f in [(EV["c1"] - .1, 880), (EV["c2"] - .1, 990), (EV["c3"] - .1, 1175)]:
    add(at, bell(f), 0.22)
add(EV["cta"] + 0.1, bell(1320, 1.4) * .6 + bell(1760, 1.4) * .4, 0.18)
for at in C["CHIPT"]:
    add(at, pop(), 0.12)

# ---------- หลบเสียงพากย์ ----------
vo = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(AUD / "vo.wav"), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]), dtype="<f4")
vo = np.pad(np.abs(vo), (0, max(0, N - len(vo))))[:N]
def mavg(x, w):  # ค่าเฉลี่ยเคลื่อนที่ด้วย cumsum (np.convolve ช้ามากกับ kernel ยาว)
    c = np.cumsum(np.concatenate([np.zeros(w // 2 + 1), x, np.zeros(w)]))
    return (c[w:w + len(x)] - c[:len(x)]) / w


e = mavg(vo, int(SR * .2))
talk = mavg(np.clip(e / (e.max() * .12), 0, 1), int(SR * .3))
out *= 1.0 - 0.35 * talk
out = np.tanh(out * 1.1) / np.tanh(1.1)
out = norm(out, 0.9)
with wave.open(str(AUD / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx.wav", round(TOTAL, 2), "s")
