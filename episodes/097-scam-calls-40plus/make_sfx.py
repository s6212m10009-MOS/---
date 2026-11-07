"""SFX + เพลงพื้นหลังของตอน 097 (เดิมจาก 074/096) ด้วย numpy ให้ตรงจังหวะกับ timeline ใน template.html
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
SC = [0.0] + [L[i]["start"] - 0.2 for i in range(1, 9)]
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


STEPS = json.loads((HERE / "video" / "steps.json").read_text(encoding="utf-8"))
HK = STEPS["HK"]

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




def buzz(dur=0.9):  # มือถือสั่น
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.sign(np.sin(2 * np.pi * 150 * t)) * 0.3 + np.sin(2 * np.pi * 300 * t) * 0.2
    gate = ((t % 0.45) < 0.3).astype(float)
    return lowpass(y * gate, 1200) * 1.6


def ringtone(dur=1.0):  # เสียงเรียกเข้า: มาริมบา 4 โน้ตวน
    y = np.zeros(int(SR * dur)); notes = [659, 784, 988, 784]
    for k in range(int(dur / 0.16)):
        n = int(SR * 0.3); t = np.arange(n) / SR; f = notes[k % 4]
        x = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 40)) * np.exp(-t * 12) * 0.5
        o = int(k * 0.16 * SR); y[o:o + n] += x[: len(y) - o]
    return y


def stamp_hit():  # ตราประทับกระแทก
    n = int(SR * 0.5); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(60 + 140 * np.exp(-t * 30)) / SR) * np.exp(-t * 10)
    slap = lowpass(rng.standard_normal(n), 4000) * np.exp(-t * 45)
    return (body + slap * 0.8) * 0.9


def alarm(dur=0.6):  # เตือนแดง: บี๊บสองจังหวะ
    y = np.zeros(int(SR * dur))
    for k in range(2):
        n = int(SR * 0.18); t = np.arange(n) / SR
        o = int(k * 0.24 * SR); y[o:o + n] += np.sign(np.sin(2 * np.pi * 988 * t)) * env(n, 0.005, 0.03) * 0.25
    return lowpass(y, 5000)


def dtmf9():
    n = int(SR * 0.18); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 852 * t) + np.sin(2 * np.pi * 1477 * t)) * env(n, 0.005, 0.03) * 0.3


def drain(dur=1.2):  # เงินไหลออก: ติ๊กเร็วขึ้นแล้วเสียงไถลลง
    y = np.zeros(int(SR * dur)); tt = 0.0; k = 0
    while tt < dur - 0.05:
        n = int(SR * 0.04); t = np.arange(n) / SR
        o = int(tt * SR); y[o:o + n] += np.sin(2 * np.pi * (1800 - k * 25) * t) * np.exp(-t * 90) * 0.4
        tt += max(0.035, 0.14 - k * 0.008); k += 1
    n = len(y); t = np.arange(n) / SR
    return y + np.sin(2 * np.pi * np.cumsum(500 * np.exp(-t * 1.5) + 60) / SR) * np.exp(-t * 1.2) * 0.25


def type_ticks(dur=1.4):
    y = np.zeros(int(SR * dur))
    for k in range(int(dur / 0.09)):
        n = int(SR * 0.02); o = int(k * 0.09 * SR + rng.uniform(0, 0.02) * SR)
        y[o:o + n] += lowpass(rng.standard_normal(n), 5000) * np.exp(-np.arange(n) / SR * 300) * 0.5
    return y


# ฮุก
put(0.0, ringtone(max(0.8, HK["cop"])), 0.8); put(0.0, buzz(max(0.8, HK["cop"])), 0.6)
put(HK["launder"], alarm(), 0.9); put(HK["launder"], thud(), 0.7)
put(HK["transfer"], alarm(), 0.7)
put(HK["seven"], stinger(), 0.9)
put(HK["save"], click_save(), 0.9)
CALL = {1, 3, 5, 6}
for i in range(1, 8):
    s = STEPS[str(i)]
    put(SC[i] - 0.1, whoosh(0.6), 0.45)
    if i in CALL:
        put(SC[i] + 0.1, ringtone(0.9), 0.55); put(SC[i] + 0.1, buzz(0.9), 0.45)
    else:
        put(SC[i] + 0.15, ding(), 0.35)
    put(s["b"], pop(500, 950, 0.12), 0.7)
    put(s["c"], pop(420, 820, 0.14), 0.7)
    put(s["crook"], whoosh(0.5), 0.5)
    put(s["stamp"] + 0.22, stamp_hit(), 1.0)
    put(s["tip"], ding(), 0.45)
put(STEPS["4"]["c"] + 0.5, drain(1.2), 0.9)
for k in range(6):
    put(STEPS["6"]["c"] + 0.25 + k * 0.5, dtmf9(), 0.5)
put(STEPS["7"]["c"] + 0.3, type_ticks(1.4), 0.7)
for t_ in STEPS["8"]["rules"]:
    put(t_, plop(), 0.8)
put(STEPS["8"]["dial"], ding(), 0.5)
put(STEPS["8"]["share"], whoosh_send(), 0.8)

out = out[: int(SR * TOTAL)]
out = out / max(float(np.abs(out).max()), 1e-9) * 0.7


def save(name, x):
    with wave.open(str(HERE / "video" / "audio_gm" / name), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((x * 32767).astype("<i2").tobytes())


save("sfx.wav", out)
# เพลง: เบสตึงเครียดเต้นเป็นจังหวะ (ซีน 1-7) แล้วสว่างขึ้นตอนสรุป
n = int(SR * TOTAL); t = np.arange(n) / SR
pad = sum(np.sin(2 * np.pi * f * t + p) * a for f, p, a in [(55, 0, 0.5), (65.4, 1.1, 0.3), (110, 2.0, 0.25), (130.8, 0.4, 0.12)])
pulse = (np.sin(2 * np.pi * 55 * t) * np.exp(-((t * 2.0) % 1.0) * 6)) * 0.6
tense = np.clip(1 - (t - SC[8]) / 2.0, 0, 1)
pad = pad * 0.7 + pulse * tense
bright = np.clip((t - SC[8]) / 3.0, 0, 1)
pad += bright * (np.sin(2 * np.pi * 220 * t) * 0.15 + np.sin(2 * np.pi * 277.2 * t) * 0.1 + np.sin(2 * np.pi * 329.6 * t) * 0.1)
pad *= np.minimum(1, t / 1.0) * np.minimum(1, (TOTAL - t) / 2.0)
save("music.wav", pad / np.abs(pad).max() * 0.5)
print("sfx + music", round(TOTAL, 2), "s")
