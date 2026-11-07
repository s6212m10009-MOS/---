"""แทนท่อน SFX ใน make_sfx.py (จาก ep.099) ด้วย SFX ของ ep.117 ลิฟต์ร่วง/ติดลิฟต์ (รันครั้งเดียว)"""
from pathlib import Path

p = Path(__file__).resolve().parent / "make_sfx.py"
s = p.read_text(encoding="utf-8")
a, b = s.index("hk_end = SC[1]"), s.index("out = out[: int(SR * TOTAL)]")

NEW = r'''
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
SNAP, FALL, DROP = HK["fire"] + 0.25, HK["wrong"] - HK["fire"] - 0.25, 14
# ฮุก: ไฟฮัม -> ไฟตัด -> สลิงขาด -> ร่วง (ลมหวีด + สั่น + ชั้นวิ่งผ่าน) -> เบรกเสียดสี + กึก! -> เงียบ -> งัดประตู -> อย่าเพิ่ง!
put(0.0, hum(HK["fire"] + 0.05), 0.8); put(0.0, B("impact/metal"), 0.5)
put(HK["fire"], zap(0.1), 0.9); put(HK["fire"], powerdown(0.9), 0.8)
put(SNAP, cable_snap(), 1.0); put(SNAP, B("impact/metal", 2), 0.7); put(SNAP, scream_hit(), 0.55)
put(SNAP + 0.05, wind_rush(FALL), 0.9); put(SNAP + 0.2, rattle(FALL - 0.2), 0.7)
r = B("riser/tension"); put(max(SNAP, HK["wrong"] - len(r) / SR), r, 0.5)
for k in range(1, DROP + 1):  # ชั้นวิ่งผ่าน: v = DROP*u^2 (power1.in)
    put(SNAP + FALL * (k / DROP) ** 0.5, whoosh(0.22), 0.35)
put(HK["wrong"] - 0.05, screech(1.1), 1.0); put(HK["wrong"] + 0.05, clunk(), 1.0)
put(HK["wrong"] + 0.05, B("impact/deep"), 0.9); put(HK["wrong"] + 0.05, B("sub_drop/808"), 0.8)
put(HK["brake"], pop(500, 950, 0.14), 0.7); put(HK["brake"] + 0.3, braam(1.6), 0.5)
put(HK["real"] - 0.15, whoosh(0.5), 0.5)
put(STEPS["0"]["b"], creak(HK["pry"] - STEPS["0"]["b"]), 0.8)
put(HK["pry"], stamp_hit(), 1.0); put(HK["pry"], B("impact/punch"), 0.7); put(HK["pry"], eas(0.9), 0.4)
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
put(S_(1, "b"), clunk(), 0.6); put(S_(1, "c"), zap(0.06), 0.5); put(S_(1, "c") + 0.05, hum(1.2) * np.linspace(1, 0, int(SR * 1.2)), 0.4)
put(S_(2, "b"), bell_ring(min(2.2, SCE[2] - S_(2, "b") - 0.2)), 0.8)
put(SC[3] + 0.3, ringback(1.0), 0.8); put(SC[3] + 2.3, ringback(1.0), 0.8)
for k in range(3):
    put(S_(3, "c") + 0.15 + k * 0.22, dtmf9(), 0.5)
put(SC[4] + 0.3, creak(1.2), 0.7); put(S_(4, "b"), clunk(), 0.4)
put(S_(4, "c"), clunk(), 1.0); put(S_(4, "c"), B("impact/metal"), 0.6); put(S_(4, "c") + 0.1, rattle(0.6), 0.6)
put(S_(5, "b"), fan_down(2.4), 0.9); put(S_(5, "c"), breath(min(3.0, SCE[5] - S_(5, "c"))), 0.7)
put(SC[6] + 0.3, low_batt(), 0.9); put(SC[6] + 1.5, low_batt(), 0.7)
put(S_(6, "c"), tick(), 0.9)
for kt in STEPS["KNOCKS"]:
    put(kt, knock_metal(), 0.9)
put(SC[8] + 0.2, chime(), 0.8)
for t_ in STEPS["8"]["rules"]:
    put(t_, plop(), 0.8)
put(STEPS["8"]["share"], whoosh_send(), 0.8)

'''
p.write_text(s[:a] + NEW + s[b:], encoding="utf-8")
print("ok")
