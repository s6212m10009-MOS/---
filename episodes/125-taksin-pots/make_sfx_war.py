"""ดนตรีศึกไทย + SFX ต่อสู้ (ชุดสงครามไทย ep.119–121)
อ่าน video/data.js: KW (เวลาคำ), HITS (จังหวะฟัน/ต่อย/ยิง ใช้ร่วมกับภาพ), FIGHT (ช่วงต่อสู้ → ดนตรีเร่ง)
  python make_sfx_war.py  -> video/audio_gm/sfx.wav, music.wav
ดนตรี: ช่วงปกติ = ระนาดทุ้มเบา ๆ + โดรน · ช่วงต่อสู้ = ระนาดเอกรัว + ตะโพน/กลองทัด + ปี่ (สังเคราะห์ทั้งหมด)"""
import json, sys, wave
from pathlib import Path
import numpy as np
from scipy.signal import lfilter, butter

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
A = HERE / "video" / "audio_gm"
SR = 48000
D = json.loads((HERE / "video" / "data.js").read_text(encoding="utf-8")[11:-2])
TOTAL, SC, SCE, KW, HITS, FIGHT = D["TOTAL"], D["SC"], D["SCE"], D["KW"], D["HITS"], D["FIGHT"]
EXTRA = json.loads((HERE / "sfx_extra.json").read_text(encoding="utf-8")) if (HERE / "sfx_extra.json").exists() else []
rng = np.random.default_rng(int(HERE.name[:3]))
n = int(SR * (TOTAL + 1))
sfx, mus = np.zeros(n), np.zeros(n)


def put(buf, t, x, g=1.0):
    k = int(t * SR)
    if k < 0:
        x = x[-k:]; k = 0
    if k < len(buf):
        x = x[: len(buf) - k]; buf[k:k + len(x)] += x * g


tt = lambda d: np.arange(int(d * SR)) / SR
noise = lambda d: rng.standard_normal(int(d * SR))
def lp(x, fc): b, a = butter(2, fc / (SR / 2)); return lfilter(b, a, x)
def hp(x, fc): b, a = butter(2, fc / (SR / 2), "high"); return lfilter(b, a, x)
def bp(x, lo, hi): b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); return lfilter(b, a, x)


# ---------- SFX ----------
def whoosh(d=0.28): t = tt(d); return hp(noise(d), 900) * np.sin(np.pi * t / d) ** 2 * 0.35
def clash():
    t = tt(0.9); x = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * dc) for f, a, dc in [(2210, 1, 7), (3390, 0.8, 9), (4780, 0.6, 12), (6120, 0.4, 16), (1530, 0.5, 6)])
    return (x * 0.18 + hp(noise(0.9), 2500) * np.exp(-t * 40) * 0.5) * 0.9
def punch():
    t = tt(0.25); return (np.sin(2 * np.pi * (90 + 120 * np.exp(-t * 30)) * t) * np.exp(-t * 18) * 0.9 + lp(noise(0.25), 1800) * np.exp(-t * 45) * 0.8)
def slap(): t = tt(0.12); return bp(noise(0.12), 1200, 5000) * np.exp(-t * 50) * 0.9
def grunt(f0=None):
    d = 0.35; t = tt(d); f = (f0 or rng.uniform(140, 220)) * (1 - 0.25 * t / d); ph = np.cumsum(f) / SR
    v = (2 * (ph % 1) - 1); v = bp(v, 300, 2500) + bp(v, 600, 1100) * 1.5
    return v * np.sin(np.pi * t / d) ** 0.5 * 0.35
def crowd(d=1.5, g=0.3):
    t = tt(d); x = np.zeros_like(t)
    for _ in range(10):
        f = rng.uniform(170, 360); x += np.sin(2 * np.pi * (f + 25 * np.sin(t * rng.uniform(2, 6))) * t) * rng.uniform(0.3, 1)
    return (bp(x, 250, 2500) + bp(noise(d), 400, 3000) * 2) * np.sin(np.pi * t / d) ** 0.6 * g * 0.25
def drum(g=1.0): t = tt(0.9); return (np.sin(2 * np.pi * (62 + 50 * np.exp(-t * 14)) * t) * np.exp(-t * 5) + lp(noise(0.9), 900) * np.exp(-t * 30) * 0.4) * g
def gong(d=4.5):
    t = tt(d); x = sum(a * np.sin(2 * np.pi * f * t * (1 + 0.004 * np.exp(-t))) * np.exp(-t * dc) for f, a, dc in [(110, 1, 0.9), (167, 0.6, 1.2), (233, 0.5, 1.5), (311, 0.35, 2), (447, 0.25, 2.6)])
    return x * 0.35 * np.minimum(1, t * 200)
def crack():  # ดาบหัก: เสียงโลหะแตก + ก้องยาว
    t = tt(2.0); x = hp(noise(2.0), 3000) * np.exp(-t * 25) * 1.2
    x += sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 2.5) for f in (1870, 2930, 4410)) * 0.15
    return x
def gun():
    t = tt(0.6); return (lp(noise(0.6), 3000) * np.exp(-t * 22) * 1.4 + np.sin(2 * np.pi * (70 + 80 * np.exp(-t * 20)) * t) * np.exp(-t * 9) * 0.9)
def boom():
    t = tt(2.5); return (np.sin(2 * np.pi * (40 + 60 * np.exp(-t * 6)) * t) * np.exp(-t * 1.8) * 1.2 + lp(noise(2.5), 1200) * np.exp(-t * 2.5) * 1.2) * 0.9
def pot():  # หม้อดินแตก: กระแทกทึบ + เศษกระเบื้องกระจาย
    t = tt(0.7); x = bp(noise(0.7), 700, 6000) * np.exp(-t * 14) * 1.1 + np.sin(2 * np.pi * (140 + 90 * np.exp(-t * 40)) * t) * np.exp(-t * 25) * 0.8
    for _ in range(6):
        d = rng.uniform(0.05, 0.45); k = int(d * SR); r = tt(0.08); x[k:k + len(r)] += bp(rng.standard_normal(len(r)), 2500, 9000) * np.exp(-r * 70) * rng.uniform(0.2, 0.5)
    return x
def trumpet():  # ช้างร้อง
    d = 1.6; t = tt(d); f = 520 + 260 * np.sin(np.pi * t / d) + 18 * np.sin(2 * np.pi * 7 * t); ph = np.cumsum(f) / SR
    v = sum(np.sin(2 * np.pi * k * ph) / k for k in range(1, 10)); v = bp(v, 400, 4500) + bp(noise(d), 800, 3000) * 0.3
    return v * np.minimum(1, t / 0.12) * np.minimum(1, (d - t) / 0.3) * 0.5
def wood():  # ประตูไม้พัง
    t = tt(1.4); x = lp(noise(1.4), 2500) * np.exp(-t * 6) * 1.2 + np.sin(2 * np.pi * (60 + 40 * np.exp(-t * 8)) * t) * np.exp(-t * 3) * 1.0
    for _ in range(8):
        k = int(rng.uniform(0, 0.8) * SR); r = tt(0.05); x[k:k + len(r)] += bp(rng.standard_normal(len(r)), 1500, 6000) * np.exp(-r * 90) * 0.6
    return x
def bell():  # ระฆังเวทีมวย
    t = tt(1.6); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * dc) for f, dc in [(1320, 2.2), (2980, 3.5), (4210, 5)]) * 0.18


# ลมพื้นหลัง
w = lp(noise(TOTAL + 1), 400); w *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * np.arange(len(w)) / SR) ** 2
put(sfx, 0, w / np.abs(w).max() * 0.12)
# เสียงต่อสู้ตาม HITS
for h in HITS:
    k = h["kind"]
    if k in ("hook", "battle", "battle2", "sword"):
        put(sfx, h["t"] - 0.22, whoosh(), 0.8); put(sfx, h["t"], clash(), 0.9)
        if h["k"] % 2 == 0: put(sfx, h["t"] - 0.05, grunt(170), 0.8)
        else: put(sfx, h["t"] + 0.08, grunt(230), 0.6)
    elif k in ("box", "muay"):
        put(sfx, h["t"] - 0.15, whoosh(0.18), 0.6); put(sfx, h["t"], punch(), 1.0); put(sfx, h["t"] + 0.01, slap(), 0.5)
        if h["k"] % 3 == 0: put(sfx, h["t"] + 0.1, crowd(1.2, 0.5))
    elif k == "gun":
        put(sfx, h["t"], gun(), 0.7 + 0.3 * rng.random())
    elif k in ("pot0", "pot"):
        put(sfx, h["t"] - 0.18, whoosh(0.2), 0.5); put(sfx, h["t"], pot(), 0.9 if k == "pot0" else 0.6)
        if k == "pot0" and h["k"] % 2 == 0: put(sfx, h["t"] + 0.05, grunt(180), 0.6)
    elif k == "ram":
        put(sfx, h["t"], wood(), 1.2); put(sfx, h["t"], boom(), 0.8); put(sfx, h["t"] + 0.2, crowd(2.0, 0.7))
    elif k == "boom":
        put(sfx, h["t"], boom(), 1.0)
for e in EXTRA:  # [เวลา, ชนิด, ความดัง]
    f = dict(gong=lambda: gong(4.5), drum=lambda: drum(1.2), crack=crack, crowd=lambda: crowd(2.2, 0.6), bell=bell, boom=boom, trumpet=trumpet, wood=wood)[e[1]]
    put(sfx, e[0], f(), e[2])

# ---------- ดนตรี ----------
base = 196.0  # G3
PENT = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24]
fr = lambda s: base * 2 ** (s / 12)
def ranat(f, d=0.5, g=0.25):  # ระนาด: ไม้ตีเสียงกลวง
    t = tt(d); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 28) + 0.2 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t * 14)) * g
def pi_note(f, d, g=0.12):  # ปี่: ลิ้นคู่ เสียงแหลมสั่น
    t = tt(d); ph = np.cumsum(f * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * t))) / SR
    v = sum(np.sin(2 * np.pi * k * ph) / k ** 0.8 for k in range(1, 9))
    env = np.minimum(1, t / 0.06) * np.minimum(1, (d - t) / 0.1)
    return bp(v, 500, 4000) * env * g
def in_fight(t): return any(a <= t < b for a, b in FIGHT)
# 1) ช่วงปกติ: ระนาดทุ้มช้า + โดรน
dr = np.arange(n) / SR
mus += (np.sin(2 * np.pi * base / 2 * dr) + 0.4 * np.sin(2 * np.pi * base * 0.75 * dr)) * 0.035
phr = [3, 4, 5, 4, 3, 2, 1, 2, 0, 1, 2, 4, 3, 2, 1, 0]
t, k = 0.2, 0
while t < TOTAL - 1:
    if not in_fight(t): put(mus, t, ranat(fr(PENT[phr[k % 16]]), 1.2, 0.22))
    t += 0.48; k += 1
# 2) ช่วงต่อสู้: ระนาดเอกรัว 8 โน้ต/วิ + ตะโพน + ปี่
for a, b in FIGHT:
    t, k = a, 0
    run = [0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7, 8, 7]
    while t < b:
        put(mus, t, ranat(fr(PENT[run[k % 16]] + 12), 0.3, 0.2)); put(mus, t + 0.0625, ranat(fr(PENT[run[k % 16]] + 7), 0.25, 0.1))
        t += 0.125; k += 1
    t, k = a, 0
    while t < b:  # ตะโพน: ทุ้ม-ตบ-ทุ้มทุ้ม-ตบ
        if k % 4 in (0, 2, 3): put(mus, t, drum(0.55 if k % 4 else 0.8))
        if k % 4 in (1, 3): put(mus, t + 0.02, slap(), 0.35)
        t += 0.25; k += 1
    t, k = a, 0
    mel = [7, 9, 12, 9, 7, 4, 7, 9]
    while t < b - 0.3:
        dd = min(0.75, b - t); put(mus, t, pi_note(fr(mel[k % 8] + 12), dd)); t += 0.75; k += 1
    put(mus, b - 0.05, gong(3.0), 0.5)
# จบด้วยกลิสซานโดระนาด
for j, s in enumerate(reversed(PENT)):
    put(mus, TOTAL - 1.6 + j * 0.05, ranat(fr(s), 1.0, 0.2))

# ---------- ducking ใต้เสียงพากย์ ----------
with wave.open(str(A / "vo.wav")) as wv:
    vo = np.frombuffer(wv.readframes(wv.getnframes()), dtype="<i2").astype(float) / 32768
venv = lp(np.abs(np.pad(vo, (0, max(0, n - len(vo))))[:n]), 6)
duck = 1 - 0.5 * np.clip(venv / (venv.max() * 0.35), 0, 1)
fight_mask = np.array([1.0 if in_fight(i / SR) else 0.0 for i in range(0, n, SR // 10)]).repeat(SR // 10)[:n]
fight_mask = np.pad(fight_mask, (0, n - len(fight_mask)))
fight_mask = lp(fight_mask, 3)


def save(name, x, peak=0.9):
    x = x / (np.abs(x).max() + 1e-9) * peak
    with wave.open(str(A / name), "wb") as wv:
        wv.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        wv.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


save("sfx.wav", sfx * (0.7 + 0.3 * duck))
save("music.wav", mus * duck * (0.75 + 0.5 * fight_mask))
print("sfx/music", TOTAL, "วินาที ·", len(HITS), "hits ·", len(FIGHT), "ช่วงต่อสู้")
