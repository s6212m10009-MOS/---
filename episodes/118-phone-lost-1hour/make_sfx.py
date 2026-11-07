"""SFX + เพลงพื้นหลังของตอน 097 (เดิมจาก 074/096) ด้วย numpy ให้ตรงจังหวะกับ timeline ใน template.html
  python make_sfx.py  ->  video/audio_gm/sfx.wav, video/audio_gm/music.wav (mono 48kHz ยาวเท่า timing_gm.json)
เวลาของเหตุการณ์คำนวณจาก timing_gm.json แบบเดียวกับ build.py (ฉากเริ่ม = เริ่มบรรทัดเสียง - 0.2 วินาที)"""
import json, wave
from pathlib import Path
import numpy as np
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "earshot-main" / "earshot-main"))
import earshot.forge.bank as bank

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


def heartbeat(n_beats=3, bpm=110):  # หัวใจเต้นตุบๆ (ตึง-ตัก)
    per = 60 / bpm; y = np.zeros(int(SR * per * n_beats + SR * 0.4))
    for k in range(n_beats):
        for o, g in ((0.0, 1.0), (0.16, 0.7)):
            n = int(SR * 0.22); t = np.arange(n) / SR
            x = np.sin(2 * np.pi * np.cumsum(50 + 40 * np.exp(-t * 30)) / SR) * np.exp(-t * 18) * g
            q = int((k * per + o) * SR); y[q:q + n] += x
    return y * 0.9


def B(sid, seed=1):
    return bank.render(sid, seed=seed)[0].mean(axis=1)


def crash(dur=1.2):  # ชามกระเบื้องตกแตก + ช้อนกระเด้ง
    n = int(SR * dur); y = np.zeros(n); t = np.arange(n) / SR
    y += lowpass(rng.standard_normal(n), 7000) * np.exp(-t * 22) * 0.9  # แตก
    for k in range(26):  # เศษกระเบื้อง: partial สูงสั้นๆ กระจายเวลา
        o = int(SR * (abs(rng.normal(0, 0.12)) if k > 5 else 0)); m = int(SR * 0.25); tt = np.arange(m) / SR
        f = rng.uniform(1800, 7500)
        seg = np.sin(2 * np.pi * f * tt) * np.exp(-tt * rng.uniform(25, 60)) * rng.uniform(0.15, 0.45)
        y[o:o + m] += seg[: n - o]
    for k, o in enumerate((0.32, 0.55, 0.7, 0.8)):  # ช้อนกระเด้ง
        m = int(SR * 0.2); tt = np.arange(m) / SR; q = int(SR * o)
        y[q:q + m] += (np.sin(2 * np.pi * 2650 * tt) + 0.6 * np.sin(2 * np.pi * 4130 * tt)) * np.exp(-tt * 30) * 0.4 / (k + 1)
    return y / np.abs(y).max() * 0.95


def eas(dur=1.4):  # สัญญาณเตือนภัยฉุกเฉินจริง 853+960 Hz
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.sign(np.sin(2 * np.pi * 853 * t)) + np.sign(np.sin(2 * np.pi * 960 * t))
    return lowpass(y, 4000) * env(n, 0.01, 0.15) * 0.35


def braam(dur=2.2):  # เสียงทองเหลืองต่ำแบบหนังระทึก
    n = int(SR * dur); t = np.arange(n) / SR
    y = sum(((2 * ((f * t) % 1) - 1) * a) for f, a in ((41.2, 1), (41.6, .8), (82.4, .5), (123.6, .25)))
    y = lowpass(lowpass(y, 900), 900) * (1 + 0.3 * np.sin(2 * np.pi * 5 * t))
    return y / np.abs(y).max() * env(n, 0.04, 1.2) * 0.9


def tock(f=1100):
    n = int(SR * 0.08); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + lowpass(rng.standard_normal(n), 5000) * 0.4) * np.exp(-t * 70) * 0.7


def amb_siren(dur=4.0):  # รถพยาบาลวิ่งเข้ามา: ไฮ-โล + ดังขึ้น
    n = int(SR * dur); t = np.arange(n) / SR
    f = np.where((t % 1.2) < 0.6, 960, 770) * (1 + 0.02 * (1 - t / dur))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return lowpass(y, 3000) * np.linspace(0.15, 1, n) * env(n, 0.1, 0.8) * 0.4


def monitor_beep(f=1000):  # ปี๊บเครื่องวัดหัวใจ
    n = int(SR * 0.11); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * env(n, 0.003, 0.03) * 0.5


def flatline(dur=2.2):  # ปี๊ยาว เส้นตรง
    n = int(SR * dur); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1000 * t) + 0.15 * np.sin(2 * np.pi * 2000 * t)) * env(n, 0.005, 0.25) * 0.45


def scream_hit():  # stinger กรีดสูง + ตูม (แทนเสียงกรีดร้อง)
    n = int(SR * 1.2); t = np.arange(n) / SR
    f = 1400 + 500 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 2)
    y = sum(np.sin(2 * np.pi * np.cumsum(f * r) / SR) / r for r in (1, 1.5, 2.01)) * np.exp(-t * 3.5) * 0.35
    return y + lowpass(rng.standard_normal(n), 6000) * np.exp(-t * 9) * 0.5


def defib(dur=1.6):  # ชาร์จเครื่องกระตุกหัวใจ -> ตึง!
    n = int(SR * dur); t = np.arange(n) / SR
    whine = np.sin(2 * np.pi * np.cumsum(600 + 2600 * (t / dur) ** 1.5) / SR) * (t / dur) * 0.3
    return whine



# ================= ep.117 SFX: ลิฟต์ร่วง / ติดลิฟต์ =================
def bandpass(x, lo, hi):
    return lowpass(x, hi) - lowpass(x, lo)


def cable_snap():  # สลิงขาด: เปรี๊ยะ + เสียงสายสะบัดไถลลง + เหล็กสั่นค้าง
    n = int(SR * 1.4); t = np.arange(n) / SR
    crack = lowpass(rng.standard_normal(n), 9000) * np.exp(-t * 45) * 1.2
    f = 200 + 900 * np.exp(-t * 4)
    twang = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.03 * np.sin(2 * np.pi * 14 * t))) / SR) * np.exp(-t * 3) * 0.5
    ring = sum(np.sin(2 * np.pi * fr * t) * np.exp(-t * d) for fr, d in ((1320, 4), (2470, 6), (3710, 8))) * 0.15
    return crack + twang + ring


def wind_rush(dur):  # ลมหวีดตอนร่วง ดังและสูงขึ้นเรื่อยๆ
    n = int(SR * dur); u = np.linspace(0, 1, n)
    x = rng.standard_normal(n)
    lo, hi = lowpass(x, 300), lowpass(x, 2500)
    y = lo * (1 - u) + hi * u
    return y / (np.abs(y).max() + 1e-9) * (0.15 + 0.85 * u ** 1.5) * env(n, 0.05, 0.05)


def rattle(dur):  # ตัวลิฟต์สั่นกึกกัก
    n = int(SR * dur); y = np.zeros(n)
    tt = 0.0
    while tt < dur - 0.05:
        k = int(tt * SR); m = int(SR * 0.04); q = np.arange(m) / SR
        y[k:k + m] += (np.sin(2 * np.pi * rng.uniform(500, 1400) * q) + rng.standard_normal(m) * 0.5) * np.exp(-q * 120) * rng.uniform(.3, .8)
        tt += rng.uniform(0.03, 0.09)
    return y[:n] * 0.6


def screech(dur=1.0):  # เบรกเหล็กเสียดสีราง
    n = int(SR * dur); t = np.arange(n) / SR
    nz = bandpass(rng.standard_normal(n), 1500, 6000) * 0.8
    sq = sum(np.sin(2 * np.pi * np.cumsum(fr * (1 + 0.01 * rng.standard_normal(n).cumsum() / 400)) / SR) for fr in (2150, 3420)) * 0.35
    return (nz + sq) * env(n, 0.01, 0.45)


def clunk():  # เบรกจับ / ลิฟต์กระตุก: กึก!
    n = int(SR * 0.5); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(70 + 120 * np.exp(-t * 30)) / SR) * np.exp(-t * 9)
    metal = sum(np.sin(2 * np.pi * fr * t) * np.exp(-t * 18) for fr in (420, 980, 1730)) * 0.25
    return (body + metal + lowpass(rng.standard_normal(n), 4000) * np.exp(-t * 70) * 0.6) * 0.9


def bell_ring(dur):  # กระดิ่งไฟฟ้าฉุกเฉิน: กริ๊งรัว
    n = int(SR * dur); t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 1050 * t) + 0.6 * np.sin(2 * np.pi * 2790 * t) + 0.3 * np.sin(2 * np.pi * 4100 * t)
    gate = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 24 * t))
    burst = ((t % 1.0) < 0.75).astype(float)
    return tone * gate * burst * env(n, 0.01, 0.05) * 0.3


def creak(dur=1.2):  # งัดประตูเหล็ก: เอี๊ยด
    n = int(SR * dur); t = np.arange(n) / SR
    f = 260 + 120 * np.sin(2 * np.pi * 0.7 * t)
    grain = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 38 * t))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * grain + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 2.7) / SR) * grain
    return bandpass(y, 200, 3000) * env(n, 0.05, 0.3) * 0.6


def knock_metal():  # เคาะประตูลิฟต์: ปัง
    n = int(SR * 0.35); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * np.cumsum(110 + 60 * np.exp(-t * 40)) / SR) * np.exp(-t * 16)
    y += sum(np.sin(2 * np.pi * fr * t) * np.exp(-t * 22) for fr in (310, 740, 1290)) * 0.3
    return (y + lowpass(rng.standard_normal(n), 3000) * np.exp(-t * 80) * 0.5) * 0.9


def fan_down(dur=2.4):  # พัดลมหมุนช้าลงจนหยุด
    n = int(SR * dur); u = np.linspace(0, 1, n)
    rate = 40 * (1 - u) ** 1.5 + 0.5
    ph = np.cumsum(rate) / SR
    whir = bandpass(rng.standard_normal(n), 200, 1800) * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * ph))
    return whir * (1 - u) ** 1.2 * 0.5


def breath(dur=3.0):  # หายใจเข้าช้า ออกช้า
    n = int(SR * dur); t = np.arange(n) / SR
    e = np.sin(np.pi * np.clip(t / (dur / 2), 0, 1)) ** 2 * (t < dur / 2) + np.sin(np.pi * np.clip((t - dur / 2) / (dur / 2), 0, 1)) ** 2 * (t >= dur / 2) * 0.8
    return bandpass(rng.standard_normal(n), 400, 2500) * e * 0.35


def low_batt():  # แบตต่ำ: ปี๊บ 2 โทนลง
    out_ = []
    for f in (880, 660):
        n = int(SR * 0.16); t = np.arange(n) / SR
        out_.append(np.sin(2 * np.pi * f * t) * env(n, 0.005, 0.04) * 0.45); out_.append(np.zeros(int(SR * 0.06)))
    return np.concatenate(out_)


def ringback(dur=1.0):  # เสียงรอสาย 425 Hz
    n = int(SR * dur); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 425 * t) * env(n, 0.02, 0.05) * 0.3


def chime():  # ลิฟต์มาถึง: ติ๊ง-ด่อง
    out_ = np.zeros(int(SR * 1.4))
    for k, f in enumerate((1318.5, 1046.5)):
        n = int(SR * 1.0); t = np.arange(n) / SR
        q = int(SR * 0.32 * k)
        out_[q:q + n] += (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 3.5) * 0.4
    return out_


hk_end = SC[1]


def sonar():  # ค้นหาเครื่อง: ปิ๊ง
    n = int(SR * 0.7); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1480 * t) + 0.4 * np.sin(2 * np.pi * 2960 * t)) * np.exp(-t * 6) * 0.35


# ฮุก ep.118: แจ้งเตือนโอนออกรัว + เงินไหล -> โทรหาเครื่อง ไม่มีคนรับ -> ผิด! -> นาฬิกาเดิน -> อย่าเพิ่ง!
put(0.0, buzz(0.5), 0.8); put(0.0, ding(), 0.6); put(0.02, B("impact/punch"), 0.5)
for t_ in STEPS["HOOKTX"]:
    put(t_, buzz(0.4), 0.8); put(t_, ding(), 0.7); put(t_ + 0.05, drain(0.9), 0.7); put(t_, B("impact/punch", 2), 0.6)
tb = 0.3
while tb < HK["first"] - 0.1:
    put(tb, heartbeat(1, 120), 0.4); tb += 0.5
put(HK["first"] + 0.1, ringback(1.0), 0.9); put(HK["first"] + 1.5, ringback(0.9), 0.8)
put(HK["wrong"], stamp_hit(), 1.0); put(HK["wrong"], B("impact/deep"), 0.8); put(HK["wrong"] + 0.05, B("sub_drop/808"), 0.6)
k, tb = 0, HK["hour"] + 0.2
while tb < HK["stop"] - 0.1:
    put(tb, tock(1200 if k % 2 else 900), 0.7); tb += 0.45; k += 1
put(HK["one"], pop(500, 950, 0.14), 0.6)
put(HK["stop"], stamp_hit(), 1.0); put(HK["stop"], alarm(0.6), 0.6); put(HK["stop"], B("impact/punch"), 0.7)
r = B("riser/tension"); put(max(HK["stop"] + 0.4, HK["seven"] - len(r) / SR), r, 0.5)
put(HK["seven"], B("impact/deep", 2), 0.9); put(HK["seven"], stinger(), 0.6)
put(HK["save"], click_save(), 0.9)
for i in range(1, 8):
    st_ = STEPS[str(i)]
    put(SC[i] - 0.1, whoosh(0.6), 0.45)
    put(SC[i] + 0.15, ding(), 0.35)
    put(st_["b"], pop(500, 950, 0.12), 0.6)
    put(st_["c"], pop(420, 820, 0.14), 0.6)
    put(st_["stamp"] + 0.22, stamp_hit(), 1.0)
    put(st_["tip"], ding(), 0.45)
S_ = lambda i, k: STEPS[str(i)][k]
put(SC[1] + 0.3, ringback(1.0), 0.8); put(S_(1, "b"), clunk(), 0.6)
for k in range(3):
    put(S_(1, "c") + k * 0.15, plop(), 0.6)
put(S_(2, "b"), buzz(0.5), 0.7); put(S_(2, "b"), ding(), 0.6); put(S_(2, "c"), clunk(), 0.5)
tb = SC[3] + 0.3
while tb < S_(3, "b") - 0.2:
    put(tb, sonar(), 0.8); tb += 0.9
put(S_(3, "b"), clunk(), 0.6); put(S_(3, "c"), powerdown(0.7), 0.6)
put(S_(4, "b") + 0.3, type_ticks(1.4), 0.8); put(S_(4, "c"), whoosh_send(), 0.6)
put(SC[5] + 0.3, pop(600, 1000, 0.12), 0.7); put(SC[5] + 0.6, buzz(0.4), 0.6); put(S_(5, "b"), alarm(0.6), 0.5)
put(S_(5, "c"), ringback(0.9), 0.6)
for k in range(4):
    put(SC[6] + 0.25 + k * 0.22, dtmf9(), 0.5)
for k in range(3):
    put(S_(6, "c") + k * 0.25, tick(), 0.8)
for kt in STEPS["KNOCKS"][:6]:
    put(kt, tick(), 0.9); put(kt, pop(700, 900, 0.06), 0.4)
put(S_(7, "b"), clunk(), 0.6)
for t_ in STEPS["8"]["rules"]:
    put(t_, plop(), 0.8)
put(STEPS["8"]["share"], whoosh_send(), 0.8)

out = out[: int(SR * TOTAL)]
pk = max(float(np.abs(out).max()), 1e-9)
out = np.tanh(out / (pk * 0.3))  # ep.117: บีบให้ SFX ต่อเนื่อง (ลมหวีด สั่น เอี๊ยด) ดังขึ้น
_tt = np.arange(len(out)) / SR  # ลดเสียงใต้คำ "แต่ผิดครับ ลิฟต์มีเบรกนิรภัย" (หลังเสียงกึกแรก 0.2 วิ)
out *= 1 - 0.45 * np.clip((HK["first"] - _tt) / 0.3, 0, 1)  # ep.118: ลดใต้ประโยคแรก
out *= 1 - 0.5 * np.clip((_tt - HK["wrong"] - 0.2) / 0.1, 0, 1) * np.clip((HK["one"] - _tt) / 0.3, 0, 1)
out = out / max(float(np.abs(out).max()), 1e-9) * 0.7


def save(name, x):
    with wave.open(str(HERE / "video" / "audio_gm" / name), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((x * 32767).astype("<i2").tobytes())


save("sfx.wav", out)
# เพลง (ep.098 v2): โดรนมืด + พัลส์ตามหัวใจ + นาฬิกาเดินในซีน 1-7 แล้วสว่างขึ้นตอนสรุป
n = int(SR * TOTAL); t = np.arange(n) / SR
saw = lambda f: 2 * ((f * t) % 1) - 1
drone = lowpass(saw(55) + saw(55.4) * .8 + saw(82.4) * .35, 380) * 0.5
drone += np.sin(2 * np.pi * 27.5 * t) * 0.35
beat = 0.5 * 60 / 72
ph = t % beat
pulse = np.sin(2 * np.pi * 50 * t) * (np.exp(-ph * 14) + 0.6 * np.exp(-np.maximum(ph - 0.16, 0) * 14) * (ph > 0.16)) * 0.9
ticks = np.zeros(n)
for tk in np.arange(SC[1], SC[8], 0.5):
    m = int(SR * 0.04); q = int(tk * SR); ticks[q:q + m] += lowpass(rng.standard_normal(m), 6000) * np.exp(-np.arange(m) / SR * 120) * 0.25
hook = np.clip(1 - (t - SC[1]) / 0.5, 0, 1)
tense = np.clip(1 - (t - SC[8]) / 2.0, 0, 1)
pad = drone * (0.7 + 0.5 * hook) * tense + pulse * tense * (0.6 + 0.6 * hook) + ticks * tense
bright = np.clip((t - SC[8]) / 3.0, 0, 1)
pad += bright * (np.sin(2 * np.pi * 220 * t) * 0.15 + np.sin(2 * np.pi * 277.2 * t) * 0.1 + np.sin(2 * np.pi * 329.6 * t) * 0.1 + drone * 0.2)
pad *= np.minimum(1, t / 0.3) * np.minimum(1, (TOTAL - t) / 2.0)
save("music.wav", pad / np.abs(pad).max() * 0.5)
print("sfx + music", round(TOTAL, 2), "s")
