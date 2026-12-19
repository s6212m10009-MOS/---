"""SFX + เพลงพื้นหลังของตอน 053 สังเคราะห์ด้วย numpy (ไม่มีปัญหาลิขสิทธิ์) แล้วมิกซ์กับเสียงพากย์
  python render.py --events-only   (ได้ video/events.json เวลาเหตุการณ์ตรงกับแอนิเมชัน)
  python make_sfx.py               ->  video/audio_el/mix.wav (48kHz สเตอริโอ, ลดเพลงอัตโนมัติขณะพากย์)"""
import json, subprocess, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
V = HERE / "video"
SR = 48000
TOTAL = json.loads((V / "timing.json").read_text(encoding="utf-8"))["total"]
EV = json.loads((V / "events.json").read_text(encoding="utf-8"))
rng = np.random.default_rng(52)
n = int(SR * TOTAL)
sfx = np.zeros(n)


def put(t, x, gain=1.0):
    k = int(t * SR)
    if 0 <= k < n:
        x = x[: n - k]
        sfx[k:k + len(x)] += x * gain


def tt(d):
    return np.arange(int(d * SR)) / SR


def lp(x, fc):  # low-pass แบบ one-pole (เวกเตอร์ผ่าน FFT ให้เร็ว)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(np.fft.rfft(x) / (1 + 1j * f / fc), len(x))


def whoosh(d=.55):
    t = tt(d); e = np.sin(np.pi * t / d) ** 2
    x = rng.standard_normal(len(t))
    lo, hi = lp(x, 600), lp(x, 3500)
    mix = lo * (1 - t / d) + hi * (t / d)
    return mix * e / np.abs(mix).max()


def boom(d=1.6):
    t = tt(d)
    body = np.sin(2 * np.pi * (55 * t - 18 * t * t)) * np.exp(-t * 3.2)
    crack = lp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 9)
    rumble = lp(rng.standard_normal(len(t)), 180) * np.exp(-t * 1.8) * 3
    x = body + .6 * crack / np.abs(crack).max() + rumble / np.abs(rumble).max() * .5
    return x / np.abs(x).max()


def pop(d=.14):
    t = tt(d)
    return np.sin(2 * np.pi * (900 - 2500 * t) * t) * np.exp(-t * 30)


def stamp(d=.5):
    t = tt(d)
    x = np.sin(2 * np.pi * 85 * t) * np.exp(-t * 14) + .5 * lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 25)
    return x / np.abs(x).max()


def ding(d=1.2):
    t = tt(d)
    return (np.sin(2 * np.pi * 1318.5 * t) + .5 * np.sin(2 * np.pi * 1975.5 * t)) * np.exp(-t * 4) / 1.5


def rise(d=1.0):
    t = tt(d)
    return np.sin(2 * np.pi * (200 * t + 300 * t * t)) * (t / d) ** 1.5 * np.exp(-((t - d) * 8) ** 2 * (t > d - .1))


for t0 in EV["whoosh"]:
    put(t0 - .2, whoosh(), .35)
for t0 in EV["pop"]:
    put(t0, pop(), .35)
for t0 in EV["boom"]:
    put(t0 - .03, boom(), .55)
for t0 in EV["stamp"]:
    put(t0 + .12, stamp(), .6)
for t0 in EV["ding"]:
    put(t0, ding(), .25)
for t0 in EV["rise"]:
    put(t0 - .2, rise(), .18)

# เพลงพื้นหลัง: โดรนไมเนอร์ (D) + พัลส์จังหวะ 100 BPM ให้รู้สึกตึง ๆ แบบข่าว
t = np.arange(n) / SR
drone = sum(np.sin(2 * np.pi * f * t + p) * a for f, a, p in [(73.42, .5, 0), (110.0, .3, 1), (146.83, .22, 2), (174.61, .12, .5)])
drone *= .75 + .25 * np.sin(2 * np.pi * t / 8)
beat = 60 / 100
ph = (t % beat) / beat
kick = np.sin(2 * np.pi * 60 * (t % beat) * (1 - ph * .5)) * np.exp(-(t % beat) * 18)
tick = lp(rng.standard_normal(n), 6000) * np.exp(-((t + beat / 2) % beat) * 60) * .15
music = drone * .5 + kick * .7 + tick
music *= np.clip(t / 1.5, 0, 1) * np.clip((TOTAL - t) / 2.0, 0, 1)
music /= np.abs(music).max()

# เสียงพากย์ + ducking
VO = V / "audio_el" / "vo.wav"
if VO.exists():
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(VO), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    vo = np.frombuffer(raw, dtype="<f4").astype(np.float64)[:n]
else:  # ยังไม่มีเสียงพากย์: ทำพรีวิวเพลง+SFX อย่างเดียว
    print("ไม่พบ vo.wav — มิกซ์เพลง+SFX อย่างเดียว (พรีวิว)")
    vo = np.zeros(0)
vo = np.pad(vo, (0, n - len(vo)))
env = np.convolve(np.abs(vo) + 1e-9, np.ones(int(SR * .25)) / int(SR * .25), mode="same")
duck = 1 - .6 * np.clip(env / (env.max() * .15), 0, 1)
duck = np.convolve(duck, np.ones(int(SR * .15)) / int(SR * .15), mode="same")
out = vo * 1.0 + music * .16 * duck + sfx * .9
out = out / max(np.abs(out).max(), 1e-9) * .95
st = np.stack([out, out], 1)
(V / "audio_el").mkdir(parents=True, exist_ok=True)
with wave.open(str(V / "audio_el" / "mix.wav"), "wb") as w:
    w.setparams((2, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((st * 32767).astype("<i2").tobytes())
print("mix.wav", round(TOTAL, 2), "วินาที")
