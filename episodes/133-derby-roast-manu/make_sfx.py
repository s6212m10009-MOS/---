"""SFX ตอน 133 (สนามฟุตบอล; ฐานจากตอน 132) (ฟังก์ชันเสียงยกจาก ep.110) เดิมของตอน 097 (เดิมจาก 074/096) ด้วย numpy ให้ตรงจังหวะกับ timeline ใน template.html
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
N = len(L)
SC = [0.0] + [L[i]["start"] - 0.2 for i in range(1, N)]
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



# ---------- ตอน 133: สนามฟุตบอล ----------
CK = lambda i, k: None  # (ใช้เศษส่วนของซีนแทน เพราะเสียงไม่ต้องเป๊ะระดับตัวอักษร)


def whistle(dur=0.9):
    n = int(SR * dur); t = np.arange(n) / SR
    trill = 1 + 0.5 * np.sign(np.sin(2 * np.pi * 34 * t))
    f = 2900 + 60 * np.sin(2 * np.pi * 6 * t)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.55 + 0.45 * trill / 1.5) + 0.25 * np.sin(2 * np.pi * np.cumsum(f * 2) / SR)
    return y * env(n, 0.02, 0.15) * 0.6


def crowd(dur=3.0, peak=0.5, rise=0.35):
    n = int(SR * dur)
    x = lowpass(lowpass(rng.standard_normal(n), 2400), 1800)
    t = np.linspace(0, 1, n)
    e = np.minimum(1, t / rise) ** 1.5 * np.minimum(1, (1 - t) / 0.45) ** 1.2
    swell = 1 + 0.25 * np.sin(2 * np.pi * 7 * t)
    return x / (np.abs(x).max() + 1e-9) * e * swell * peak


def kick_snd():
    n = int(SR * 0.22); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (170 - 110 * t / 0.22) * t) * np.exp(-t * 22)
    slap = lowpass(rng.standard_normal(n), 3000) * np.exp(-t * 60) * 0.5
    return (body + slap) * 0.9


def net_swish():
    n = int(SR * 0.6)
    x = lowpass(rng.standard_normal(n), 1400) - lowpass(rng.standard_normal(n), 200)
    t = np.linspace(0, 1, n)
    return x / (np.abs(x).max() + 1e-9) * np.exp(-t * 5) * np.minimum(1, t * 40) * 0.5


def groan(dur=1.4):  # "อ๊าาา" คนดูผิดหวัง: โทนต่ำไหลลง + ลมหายใจ
    n = int(SR * dur); t = np.arange(n) / SR
    f = 260 - 90 * t / dur
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + 0.3 * lowpass(rng.standard_normal(n), 900)
    return y * env(n, 0.1, 0.5) * 0.5


def tap(f=1500):
    return tick() if "tick" in globals() else np.zeros(10)


put(0.0, crowd(SC[1] - 0.2, 0.22, 0.4), 0.5)                 # เสียงคนดูพื้นหลังตลอดฮุก
put(0.08, whistle(0.9), 0.8); put(0.15, B("impact/deep"), 0.6); put(0.18, stinger(), 0.6)
put(ck_ := at(0, 0.52), groan(1.6), 0.7)
for i in range(1, N):
    put(SC[i] - 0.1, whoosh(0.5), 0.45)
# ซีน1: ลูกเลี้ยง วิ่ง สไลด์ ล้ม ใบแดง
put(at(1, 0.50), thud(), 0.9); put(at(1, 0.50), whoosh(0.4), 0.5); put(at(1, 0.52), whistle(1.1), 0.9)
put(at(1, 0.72), stamp_hit(), 0.9); put(at(1, 0.72), crowd(2.6, 0.5, 0.2), 0.7)
# ซีน2: ซโซบอสไล 10' + วิทซ์ 13'
t_a, t_b = at(2, 0.40), at(2, 0.60)
for tg in (t_a, t_b):
    put(tg - 0.02, kick_snd(), 1.0); put(tg + 0.7, net_swish(), 0.9); put(tg + 0.7, crowd(2.8, 0.75, 0.12), 0.8); put(tg + 0.72, ding(), 0.5)
put(at(2, 0.80), groan(1.4), 0.5)
# ซีน3: โงมูฮา 66' + มูญอซ 82'
for tg in (at(3, 0.18), at(3, 0.55)):
    put(tg - 0.02, kick_snd(), 1.0); put(tg + 0.75, net_swish(), 0.9); put(tg + 0.75, crowd(2.2, 0.8, 0.1), 0.8); put(tg + 0.77, ding(), 0.5)
put(at(3, 0.82), whistle(1.4), 0.9); put(at(3, 0.85), crowd(2.4, 0.6, 0.2), 0.6)
# ซีน4: ตาราง
for k in range(4):
    put(at(4, 0.02 + 0.24 * k), pop(600 + 90 * k, 1000 + 90 * k, 0.12), 0.6)
put(at(4, 0.2), groan(1.4), 0.4); put(at(4, 0.78), crowd(2.0, 0.5, 0.2), 0.5)
# ซีน5: ใจหาย
put(at(5, 0.15), braam(2.2), 0.4); put(at(5, 0.3), groan(1.4), 0.5); put(at(5, 0.65), plop(), 0.7)
# ซีน6: CTA
put(at(6, 0.05), whoosh_send(), 0.5)
put(at(6, 0.25), pop(500, 900, 0.14), 0.7); put(at(6, 0.45), pop(600, 1100, 0.14), 0.7)
put(at(6, 0.72), click_save(), 0.9)

out = out[: int(SR * TOTAL)]
out = out / max(float(np.abs(out).max()), 1e-9) * 0.7
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", round(TOTAL, 2), "s")
