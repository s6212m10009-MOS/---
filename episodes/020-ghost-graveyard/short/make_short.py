"""020 ป่าช้า ฉบับสั้น 9:16 -> timing.json, sfx.wav, voice.wav (ถ้ามีเสียง), film.html

เสียงพากย์: วางไฟล์ ElevenLabs (Mogul, k4CUDwtFMTKqVsr4eWgx, eleven_v4) ที่ voice/01.mp3 ... voice/09.mp3
แล้วรันซ้ำ ภาพ ซับ และเสียงประกอบจะเลื่อนตามเสียงจริงเอง ไม่มีไฟล์เสียง = ใช้เวลาประมาณ
  python make_short.py
  node ~/.claude/skills/motion-kit/render/render.mjs film.html out.mp4 --sfx sfx.wav [--voice voice.wav] --loudnorm
"""
import json, subprocess, urllib.request, wave
from pathlib import Path
import numpy as np

H = Path(__file__).resolve().parent
SR, LEAD, GAP, TAIL = 48000, 0.4, 0.3, 2.6
TEMPO = 1.08     # เร่งเสียงเล็กน้อยให้คลิปไม่เกิน 1 นาที
LINES = [
    "เขาหายไปสามวัน แต่ในความทรงจำ ผ่านไปแค่ห้านาที",
    "หมู่บ้านดอนไผ่ มีกฎข้อเดียว ห้ามเข้าป่าช้า หลังหกโมงเย็น",
    "แต่อ้วนไม่เชื่อ เขาท้าเพื่อนว่า จะปักธงแดง ที่หลุมกลางป่าช้า",
    "คืนเดือนมืด เขาเดินเข้าไปคนเดียว ข้างในเงียบ ไม่มีเสียงจิ้งหรีดสักตัว",
    "เขาปักธงลงบนหลุมไร้ชื่อ แล้วหัวเราะ เห็นไหม ไม่มีอะไรเลย",
    "พอหันหลังกลับ ใบไม้บนพื้น ก็ยุบเป็นรอยเท้าเปล่า ทีละรอย เดินตรงมาหาเขา",
    "ไฟฉายดับ แล้วมีเสียงหญิงแก่ กระซิบข้างหู ปักธงบนหัวฉัน แล้วจะไปไหนล่ะลูก",
    "เช้าวันต่อมา เขาตื่นหน้าประตูวัด เพื่อนบอกว่า มึงหายไปสามวันแล้วนะ",
    "ในมือเขา กำธงแดงผืนเดิมไว้แน่น ผืนที่เขาปักทิ้งไว้ ที่หลุม",
]
# วินาทีที่แต่ละท่อน (คั่นด้วยช่องว่าง) เริ่มพูดในไฟล์เสียงชุดปัจจุบัน จากเวลาของคำที่ ElevenLabs ส่งมา
# ถ้าสร้างเสียงใหม่ ต้องแก้ตัวเลขชุดนี้ด้วย
CUES = [
    [.08, 2.08, 3.60], [.16, 1.68, 3.12, 4.64], [.08, 1.64, 2.88, 4.12], [.16, 1.52, 3.28, 4.64], [.08, 2.40, 3.51, 4.24],
    [.16, 1.44, 2.76, 4.64, 5.84], [.08, 1.28, 2.64, 4.16, 5.92], [.16, 1.60, 3.16, 4.28], [.16, 1.36, 3.76, 5.52],
]
FONTS = {"Anuphan.ttf": "anuphan/Anuphan%5Bwght%5D.ttf", "Chonburi.ttf": "chonburi/Chonburi-Regular.ttf"}


def decode(p):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(p), "-af", f"atempo={TEMPO}", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, "<f4").astype(float)


def save(p, x):
    x = np.atleast_2d(x.T).T
    with wave.open(str(p), "wb") as w:
        w.setparams((x.shape[1], 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -.98, .98) * 32767).astype("<i2").tobytes())


def find_voice(i):
    return next((p for e in ("wav", "mp3") if (p := H / "voice" / f"{i:02}.{e}").exists()), None)


# ---- เวลา ----
files = [find_voice(i + 1) for i in range(len(LINES))]
if any(files) and not all(files):
    raise SystemExit(f"เสียงไม่ครบ ขาดบรรทัด {[i + 1 for i, f in enumerate(files) if not f]}")
real = all(files)
t, rows, clips = LEAD, [], []
for i, text in enumerate(LINES):
    x = decode(files[i]) if real else None
    d = len(x) / SR if real else len(text.replace(" ", "")) / 13 + text.count(" ") * .22
    rows.append({"text": text, "start": round(t, 3), "end": round(t + d, 3)})
    if real:
        rows[-1]["cues"] = [round(t + c / TEMPO, 3) for c in CUES[i]]
    clips.append((t, x))
    t += d + GAP
total = round(rows[-1]["end"] + TAIL, 2)
(H / "timing.json").write_text(json.dumps({"total": total, "real_voice": real, "lines": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
N = int(total * SR)
if real:
    v = np.zeros(N)
    for at, x in clips:
        k = int(at * SR); x = x[:N - k]; v[k:k + len(x)] += x
    k = int((rows[6]["cues"][3] - .1) * SR); e = int(rows[6]["end"] * SR)
    v[k:e] = np.clip(v[k:e] * 2, -.95, .95)      # ประโยคกระซิบเบากว่าปกติ เพิ่ม 6 dB
    save(H / "voice.wav", v)

# ---- เสียงประกอบ (สังเคราะห์เอง ไม่มีลิขสิทธิ์คนอื่น) ----
rng = np.random.default_rng(20)
T = np.arange(N) / SR
S = [r["start"] for r in rows]; E = [r["end"] for r in rows]
mix = np.zeros((N, 2))


def at(row, frac):
    return S[row] + (E[row] - S[row]) * frac


def put(sec, x, g=1., pan=0.):
    k = int(sec * SR); x = x[:max(0, N - k)]
    mix[k:k + len(x), 0] += x * g * (1 - max(pan, 0)); mix[k:k + len(x), 1] += x * g * (1 + min(pan, 0))


def band(n, lo, hi):
    f = np.fft.rfft(rng.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / SR)
    x = np.fft.irfft(f * ((q > lo) & (q < hi)), n); return x / np.abs(x).max()


def tt(d): return np.arange(int(d * SR)) / SR
def thud(f=60, d=.7): q = tt(d); return np.sin(2 * np.pi * (f * q + 25 * (1 - np.exp(-q * 18)) / 18)) * np.exp(-q * 7)
def heart(): x = np.zeros(int(.6 * SR)); a = thud(52, .3); x[:len(a)] += a; k = int(.24 * SR); x[k:k + len(a)] += a[:len(x) - k] * .7; return x
def leaf(): q = tt(.32); return band(len(q), 1500, 7000) * np.minimum(q / .04, 1) * np.exp(-q * 11)
def bell(f, d=4): q = tt(d); return sum(np.sin(2 * np.pi * f * m * q) * np.exp(-q * (1 + m * .7)) / (i + 1) for i, m in enumerate((1, 2.0, 2.76, 5.4))) / 2


def gate(a, b, fade=.4): return np.clip((T - a) / fade, 0, 1) * np.clip((b - T) / fade, 0, 1)


drone = (np.sin(2 * np.pi * 48 * T) + .6 * np.sin(2 * np.pi * 50.7 * T) + .3 * np.sin(2 * np.pi * 96.4 * T)) / 2
silence = gate(E[4] - .1, S[5] + .1, .05)
mix += (drone * .13 * (1 - silence) * (1 - .75 * gate(S[7], E[7], .5)))[:, None]
cricket = np.sin(2 * np.pi * 4300 * T) * (np.sin(2 * np.pi * 27 * T) > 0) * (np.sin(2 * np.pi * 1.3 * T) > -.2)
mix += (cricket * .022 * gate(S[1] - .3, at(3, .58), .08))[:, None]          # จิ้งหรีดหยุดกึกกลางฉาก 4
mix += (band(N, 200, 700) * .05 * gate(S[3], E[6], 1))[:, None]              # ลม
put(at(0, .75), thud(45, 1), .7)
put(at(1, .80), bell(210), .3)
for k in range(6): put(S[3] + .2 + k * .62, leaf(), .10, -.3 if k % 2 else .3)
put(at(4, .12), thud(80, .4), .7)
for k in range(5): put(at(5, .42 + k * .125), leaf(), .22 + k * .07, -.7 + k * .17); put(at(5, .42 + k * .125), thud(50, .3), .15 + k * .05)
q = tt(1.1); put(S[6] - .02, band(len(q), 900, 5200) * np.exp(-q * 5) * .5 + thud(38, 1.1), .6)
b = S[6] + .9
while b < E[6]: put(b, heart(), .5 if b < rows[6].get("cues", [0] * 3 + [E[6]])[3] - .3 else .16); b += .85
put(S[7], bell(420), .16); put(S[7] + .1, bell(630), .08)
for k in range(7): q = tt(.13); put(S[7] + .5 + k * .43 + rng.random() * .2, np.sin(2 * np.pi * (2700 * q + 900 * np.sin(2 * np.pi * 9 * q) / 57)) * np.sin(np.pi * q / .13), .035, rng.uniform(-.6, .6))
put(at(8, .72), thud(45, 1), .7); put(E[8] + .6, heart(), .8); put(E[8] + 1.5, heart(), .8)
if real: mix *= (1 - .6 * gate(rows[6]["cues"][3] - .2, E[6], .3))[:, None]   # หรี่ฉากหลังให้ได้ยินเสียงกระซิบ
mix *= np.minimum(1, (total - T) / .25)[:, None]
save(H / "sfx.wav", mix)

# ---- ฟอนต์ + หน้า HTML ----
(H / "fonts").mkdir(exist_ok=True)
for name, src in FONTS.items():
    if not (H / "fonts" / name).exists():
        urllib.request.urlretrieve(f"https://raw.githubusercontent.com/google/fonts/main/ofl/{src}", H / "fonts" / name)
(H / "film.html").write_text((H / "film_template.txt").read_text(encoding="utf-8").replace("__DATA__", json.dumps({"total": total, "lines": rows}, ensure_ascii=False)), encoding="utf-8")
print("total", total, "| เสียงจริง" if real else "| เวลาประมาณ ยังไม่มีเสียงพากย์")
