"""SFX + เพลงพื้นหลังของตอน 081 ด้วย numpy ให้ตรงจังหวะกับ timeline ใน template.html
  python make_sfx.py  ->  video/audio_gm/sfx.wav, video/audio_gm/music.wav (mono 48kHz ยาวเท่า timing_gm.json)
เวลาของเหตุการณ์คำนวณจาก timing_gm.json แบบเดียวกับ build.py (ฉากเริ่ม = เริ่มบรรทัดเสียง - 0.2 วินาที)"""
import json, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SR = 48000
timing = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL = timing["total"]
L = timing["lines"]
SC = [0.0] + [L[i]["start"] - 0.2 for i in range(1, 12)]
SCE = SC[1:] + [TOTAL]
at = lambda i, f: SC[i] + f * (SCE[i] - SC[i])
rng = np.random.default_rng(11)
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


def plop():  # ของตกลงกระเป๋า: ตุ้บนุ่มๆ + กริ๊กเบาๆ
    n = int(SR * 0.3); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(140 + 120 * np.exp(-t * 25)) / SR) * np.exp(-t * 14)
    tick = lowpass(rng.standard_normal(n), 3000) * np.exp(-t * 90) * 0.5
    return (body + tick) * 0.9


def tick():
    n = int(SR * 0.05); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90) * 0.5


def ding():
    n = int(SR * 0.9); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1320 * t) + 0.5 * np.sin(2 * np.pi * 1980 * t)) * np.exp(-t * 5) * 0.5


def siren(dur=2.0):  # ไซเรนเตือนภัย: โทนวนขึ้นลง 520-880 Hz
    n = int(SR * dur); t = np.arange(n) / SR
    f = 700 + 180 * np.sin(2 * np.pi * 0.9 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.05, 0.4) * 0.45


def powerdown(dur=1.4):  # ไฟตก: โทนไถลลง + ฮัมหาย
    n = int(SR * dur); t = np.arange(n) / SR
    f = 900 * np.exp(-t * 2.6) + 50
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2) * 0.6


def zipper(dur=0.6):  # ซิป: คลิกถี่ๆ
    y = np.zeros(int(SR * dur))
    for k in range(int(dur / 0.026)):
        o = int(k * 0.026 * SR)
        n = int(SR * 0.012)
        y[o:o + n] += lowpass(rng.standard_normal(n), 4500) * np.exp(-np.arange(n) / SR * 400) * 0.6
    return y



def thunder(dur=2.4):  # ฟ้าร้อง: เสียงต่ำคำรามไล่ลง
    n = int(SR * dur); t = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 160) * np.exp(-t * 1.3) * 2.0 + lowpass(rng.standard_normal(n), 700) * np.exp(-t * 4) * 0.5
    y *= 1 + 0.4 * np.sin(2 * np.pi * 7 * t) * np.exp(-t)
    return y / (np.abs(y).max() + 1e-9) * 0.9


ITEMS = json.loads((HERE / "video" / "items.json").read_text())

# ฮุก: ไฟดับจริง (ฮัมไฟ -> กระพริบ -> ตัดมืด) / น้ำหยุด / เน็ตหลุด
def hum(dur):
    n = int(SR * dur); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 100 * t) * 0.5 + np.sin(2 * np.pi * 200 * t) * 0.25 + np.sin(2 * np.pi * 300 * t) * 0.12) * 0.5


def zap(dur=0.08):
    n = int(SR * dur); t = np.arange(n) / SR
    return lowpass(rng.standard_normal(n), 6000) * np.exp(-t * 40) * 0.9


def glitch(dur=0.35):
    y = np.zeros(int(SR * dur))
    for k in range(7):
        o = int(rng.uniform(0, dur - 0.06) * SR); n = int(SR * rng.uniform(0.01, 0.05))
        y[o:o + n] += rng.standard_normal(n) * np.hanning(n) * 0.6
    return y


def dc_beeps():  # เน็ตหลุด: 2 โทนลดลง
    out_ = np.zeros(int(SR * 0.6))
    for i_, f in enumerate((880, 523)):
        n = int(SR * 0.16); t = np.arange(n) / SR
        k = int(i_ * 0.2 * SR)
        out_[k:k + n] += np.sin(2 * np.pi * f * t) * env(n, 0.005, 0.05) * 0.6
    return out_


def pipe_cough():  # น้ำหยุดไหล: ฟี้ด ตุ้บ แล้วเงียบ
    n = int(SR * 0.9); t = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 900) * np.exp(-t * 4.5) * (1 + 0.8 * np.sin(2 * np.pi * 14 * t))
    return y / (np.abs(y).max() + 1e-9) * 0.6


rng = np.random.default_rng(11)

def fridge_hum(dur):  # คอมเพรสเซอร์ตู้เย็นครางต่ำ
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 58 * t) * 0.6 + np.sin(2 * np.pi * 116 * t) * 0.3 + lowpass(rng.standard_normal(n), 400) * 0.25
    return y * (1 + 0.15 * np.sin(2 * np.pi * 3 * t)) * 0.5


def fridge_die(dur=0.9):  # ตู้เย็นดับ: ครางไถลลง + กึก
    n = int(SR * dur); t = np.arange(n) / SR
    f = 58 * np.exp(-t * 1.6) + 18
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.5) * 0.8
    y[:int(SR * 0.05)] += lowpass(rng.standard_normal(int(SR * 0.05)), 2000) * 0.8
    return y


def flies(dur=1.6):  # แมลงวันตอมของเน่า: ฮัมสั่นๆ 2 ตัว บินวน
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.zeros(n)
    for f0, r in ((205, 5.3), (238, 7.1)):
        f = f0 + 22 * np.sin(2 * np.pi * r * t) + 8 * np.sin(2 * np.pi * 31 * t)
        ph = 2 * np.pi * np.cumsum(f) / SR
        saw = sum(np.sin(ph * h) / h for h in range(1, 7))
        y += saw * (0.55 + 0.45 * np.sin(2 * np.pi * (r / 4) * t + f0))
    return y / (np.abs(y).max() + 1e-9) * env(n, 0.15, 0.4) * 0.55


def squelch():  # ของเน่ายุบ: เสียงเละต่ำ
    n = int(SR * 0.35); t = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 500) * np.exp(-t * 12) * (1 + np.sin(2 * np.pi * 40 * t))
    return y / (np.abs(y).max() + 1e-9) * 0.7


def stinger():  # ตูม + ประกาย: เปิดหัวข้อ
    n = int(SR * 1.6); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(38 + 90 * np.exp(-t * 14)) / SR) * np.exp(-t * 2.6)
    hit = lowpass(rng.standard_normal(n), 3000) * np.exp(-t * 18) * 0.6
    shine = sum(np.sin(2 * np.pi * f * t) for f in (880, 1320, 1760)) * np.exp(-t * 3) * 0.12
    return (boom + hit + shine) * 0.9


def click_save():  # กดบันทึก: คลิก + ติ๊ง
    n = int(SR * 0.6); t = np.arange(n) / SR
    c = lowpass(rng.standard_normal(n), 5000) * np.exp(-t * 300) * 0.8
    d = np.sin(2 * np.pi * 1568 * t) * np.exp(-t * 7) * 0.45 * (t > 0.06)
    return c + d


def whoosh_send():  # ส่งให้ที่บ้าน: วืดขึ้นสูง
    n = int(SR * 0.5); t = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 4000) * np.sin(np.pi * t / 0.5) ** 2
    return y / (np.abs(y).max() + 1e-9) * 0.5 + np.sin(2 * np.pi * np.cumsum(600 + 1400 * t / 0.5) / SR) * np.sin(np.pi * t / 0.5) * 0.15



def crackle(dur):  # ไฟลุกเปรี๊ยะๆ: เสียงลมไฟต่ำ + ประทุถี่ๆ
    n = int(SR * dur); t = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 300) * 1.2 * (1 + 0.3 * np.sin(2 * np.pi * 3 * t))
    for k in range(int(dur * 22)):
        o = int(rng.uniform(0, dur - 0.02) * SR); m = int(SR * rng.uniform(0.003, 0.012))
        y[o:o + m] += rng.standard_normal(m) * rng.uniform(0.6, 1.6)
    return y / (np.abs(y).max() + 1e-9) * env(n, 0.3, 0.4) * 0.7


def ignite():  # ไฟพรึ่บ: วืดดังขึ้น + ตูม
    n = int(SR * 1.2); t = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 1200) * np.minimum(t / 0.08, 1) * np.exp(-t * 2.5)
    y += np.sin(2 * np.pi * np.cumsum(40 + 70 * np.exp(-t * 10)) / SR) * np.exp(-t * 3) * 0.8
    return y / (np.abs(y).max() + 1e-9) * 0.9


def handle_rattle():  # ดึงประตูไม่ออก: กึก กึก กึก
    y = np.zeros(int(SR * 0.9))
    for k in range(4):
        o = int(k * 0.2 * SR); m = int(SR * 0.08); tt_ = np.arange(m) / SR
        y[o:o + m] += (lowpass(rng.standard_normal(m), 2500) * 0.8 + np.sin(2 * np.pi * 180 * tt_) * 0.5) * np.exp(-tt_ * 50)
    return y


def hiss(dur=1.4):  # ควันพ่น: ฟู่
    n = int(SR * dur); t = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 7000) - lowpass(rng.standard_normal(n), 1500)
    return y / (np.abs(y).max() + 1e-9) * env(n, 0.1, 0.6) * 0.5


def glass():  # กระจกแตก: กริ๊งหลายเสียงถี่ๆ
    n = int(SR * 0.9); t = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 9000) * np.exp(-t * 20)
    for f in (2900, 3700, 4400, 5200, 6100):
        o = int(rng.uniform(0, 0.25) * SR); m = n - o
        y[o:] += np.sin(2 * np.pi * f * t[:m]) * np.exp(-t[:m] * rng.uniform(8, 14)) * 0.3
    return y / (np.abs(y).max() + 1e-9) * 0.8


def fire_roar(dur, t_ign):  # ไฟไหม้จริง: คำรามต่ำ + ลมไฟกลาง + ประทุแตกเปรี๊ยะ ดังขึ้นหลังไฟลุก
    n = int(SR * dur); t = np.arange(n) / SR
    lo = lowpass(rng.standard_normal(n), 220)
    mid = lowpass(rng.standard_normal(n), 1800) - lowpass(rng.standard_normal(n), 500)
    flick = 1 + 0.45 * np.sin(2 * np.pi * 2.3 * t) * np.sin(2 * np.pi * 0.7 * t + 1) + 0.25 * np.sin(2 * np.pi * 5.1 * t)
    y = (lo / (np.abs(lo).max() + 1e-9) * 1.0 + mid / (np.abs(mid).max() + 1e-9) * 0.55) * flick
    for k in range(int(dur * 30)):  # ประทุ
        o = int(rng.uniform(0, dur - 0.03) * SR); m = int(SR * rng.uniform(0.002, 0.015))
        y[o:o + m] += rng.standard_normal(m) * rng.uniform(0.5, 2.2) * (1.0 if o / SR > t_ign else 0.4)
    for k in range(int(dur * 2)):  # ปุ! ของในรถแตก
        o = int(rng.uniform(t_ign, dur - 0.2) * SR); m = int(SR * 0.12); tt_ = np.arange(m) / SR
        y[o:o + m] += lowpass(rng.standard_normal(m), 1500) * np.exp(-tt_ * 35) * 2.5
    lvl = np.where(t < t_ign, 0.25, 0.25 + 0.75 * np.minimum((t - t_ign) / 0.15, 1))
    y = y * lvl
    return y / (np.abs(y).max() + 1e-9) * env(n, 0.05, 0.8)


def whoomph():  # ไฟลุกพรึ่บ: ดูดอากาศ -> พรึ่บ -> ตูมต่ำ
    pre, n = int(SR * 0.3), int(SR * 1.6)
    y = np.zeros(pre + n)
    sw = lowpass(rng.standard_normal(pre), 2500) * np.linspace(0, 1, pre) ** 3
    y[:pre] += sw * 0.7
    t = np.arange(n) / SR
    burst = lowpass(rng.standard_normal(n), 900) * np.minimum(t / 0.03, 1) * np.exp(-t * 2.2) * 1.4
    burst += (lowpass(rng.standard_normal(n), 5000) - lowpass(rng.standard_normal(n), 1200)) * np.exp(-t * 6) * 0.7
    sub = np.sin(2 * np.pi * np.cumsum(32 + 60 * np.exp(-t * 9)) / SR) * np.exp(-t * 2.4) * 1.3
    y[pre:] += burst + sub
    return y / (np.abs(y).max() + 1e-9)


# ฮุกรถ EV ไฟไหม้ (เวลาตามเสียงใหม่): ไฟไหม้ .88 / ของ 7 อย่าง 1.5 / ไฟดับ 4.38 / ประตู 5.63 / ควันพิษ 7.34 / กดบันทึก 9.24
put(0.0, fire_roar(SC[1] + 0.6, 0.88), 1.0)
put(0.88 - 0.3, whoomph(), 1.3)
put(0.0, siren(SC[1] - 0.3), 0.2)
put(1.45, stinger(), 0.7)
put(4.38, powerdown(1.0), 0.8)
for tt_ in (4.38, 4.46, 4.52):
    put(tt_, zap(), 0.8)
put(5.63, handle_rattle(), 1.0)
put(7.34, hiss(1.6), 0.9)
put(7.39, thud(), 0.5)
put(9.2, click_save(), 0.9)
# ฉากย่อย: whoosh เปิดฉาก + pop ต่อชิ้น (ตรงกับ template: SC + 0.4 + k*0.14)
for i in range(1, 12):
    put(SC[i] - 0.1, whoosh(0.7), 0.5)
    for k in range(ITEMS[str(i)]):
        put(SC[i] + 0.4 + k * 0.14, plop() if k % 2 == 0 else pop(450 + 40 * k, 900, 0.12), 0.7)
put(SC[1] + 3.6, glass(), 0.5)           # มุมกระจกข้าง
put(SC[2] + 3.0, handle_rattle(), 0.6)   # ปุ่มกดไม่ได้
put(SC[3] + 3.4, thud(), 0.7)            # แบตไหม้ อย่าดับเอง
put(SC[4] + 2.2, hiss(1.0), 0.6)         # ควันพิษ
put(SC[7] + 1.6, ding(), 0.5)            # โทร 199
put(SC[9] + 3.0, glass(), 0.9)           # ทุบกระจกข้าง
put(SC[9] + 4.4, thud(), 0.6)            # ห้ามย้อนกลับ
put(SC[10] + 2.6, ding(), 0.5)           # โทร 199
put(SC[10] + 5.8, ignite(), 0.5)         # ลุกซ้ำ
for k in range(7):
    put(SC[11] + 0.7 + k * 0.46 + 0.42, plop(), 0.7)   # ของหล่นลงท้ายรถ
put(SC[11] + 0.4, click_save(), 0.8)
put(SC[11] + 1.6, whoosh_send(), 0.8)
put(SC[11] + 4.0, ding(), 0.8)

out = out[: int(SR * TOTAL)]
out = out / max(float(np.abs(out).max()), 1e-9) * 0.6
nn = len(out)
tt = np.arange(nn) / SR
hiss = rng.standard_normal(nn)
bed = lowpass(hiss, 6000) - lowpass(hiss, 900)
bed *= 0.55 + 0.25 * np.sin(2 * np.pi * 0.31 * tt)
bed *= np.clip(1 - (tt - (SC[1] - 0.8)) / 1.2, 0, 1)  # เสียงฝุ่น/ลม เฉพาะช่วงฮุก แล้วจางหายก่อนซีน 2
out = out + bed / np.abs(bed).max() * 0.22
out = out / max(float(np.abs(out).max()), 1e-9) * 0.7


def save(name, x):
    with wave.open(str(HERE / "video" / "audio_gm" / name), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((x * 32767).astype("<i2").tobytes())


save("sfx.wav", out)
n = int(SR * TOTAL); t = np.arange(n) / SR
pad = sum(np.sin(2 * np.pi * f * t + p) * a for f, p, a in [(55, 0, 0.5), (82.4, 1.1, 0.35), (110, 2.0, 0.3), (164.8, 0.4, 0.15)])
pad *= 0.65 + 0.35 * np.sin(2 * np.pi * 0.12 * t)
bright = np.clip((t - SC[11]) / 3.0, 0, 1)
pad += bright * (np.sin(2 * np.pi * 220 * t) * 0.15 + np.sin(2 * np.pi * 277.2 * t) * 0.1 + np.sin(2 * np.pi * 329.6 * t) * 0.1)
pad *= np.minimum(1, t / 1.5) * np.minimum(1, (TOTAL - t) / 2.0)
save("music.wav", pad / np.abs(pad).max() * 0.5)
print("sfx + music", round(TOTAL, 2), "s")
