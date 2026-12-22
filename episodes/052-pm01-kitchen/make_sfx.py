"""เพลงพื้น + เอฟเฟกต์ของตอน 052 สังเคราะห์ด้วย numpy ให้ตรงกับ timing.json แล้วรวมกับเสียงพากย์ (ถ้ามี) และภาพ
  python make_sfx.py            -> audio/music.wav, audio/sfx.wav
  python make_sfx.py --mux OUT  -> รวมกับ video/renders/silent.mp4 (-14 LUFS)"""
import argparse, json, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt

HERE = Path(__file__).resolve().parent
SR = 48000
T = json.loads((HERE / "timing.json").read_text())
TOTAL, L = T["total"], T["lines"]
Q = [l["chunks"] for l in L]
S = [0.0] + [l["start"] - .18 for l in L[1:]]
rng = np.random.default_rng(52)
n_all = int(SR * TOTAL)
sfx, mus = np.zeros(n_all), np.zeros(n_all)


def put(buf, t, x, g=1.0):
    k = int(t * SR)
    if 0 <= k < n_all:
        x = x[:n_all - k]
        buf[k:k + len(x)] += x * g


def tt(d): return np.arange(int(SR * d)) / SR
def filt(x, f, kind): return sosfilt(butter(2, f, kind, fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(SR * d))


def whoosh(d=.5):
    t = np.linspace(0, 1, int(SR * d)); x = noise(d); lo, hi = filt(x, 500, "low") * 2, filt(x, [900, 4200], "band")
    return (lo * (1 - t) + hi * t) * np.sin(np.pi * t) ** 2 * .6


def thud():
    t = tt(.6); return np.sin(2 * np.pi * np.cumsum(46 + 90 * np.exp(-t * 20)) / SR) * np.exp(-t * 6.5) + filt(noise(.6), 2200, "low") * np.exp(-t * 55) * .5


def pop(f=520):
    t = tt(.13); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.1 * np.minimum(t / .06, 1))) / SR) * np.exp(-t * 26) * .7


def bell(f=1174, d=1.6):
    t = tt(d); return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * k) for m, a, k in [(1, .5, 3), (2.01, .25, 5), (2.99, .14, 7), (4.2, .07, 11)])


def tick(f=2400):
    t = tt(.03); return np.sin(2 * np.pi * f * t) * np.exp(-t * 170) * .5


def sizzle(d):
    x = filt(noise(d), 3200, "high") * .16
    for _ in range(int(d * 26)):
        k = rng.integers(0, len(x) - 900); x[k:k + 800] += filt(rng.standard_normal(800), 2500, "high") * np.exp(-np.arange(800) / 110) * rng.uniform(.15, .5)
    f = int(.25 * SR); x[:f // 5] *= np.linspace(0, 1, f // 5); x[-f:] *= np.linspace(1, 0, f)
    return x


# ---------- เอฟเฟกต์ ----------
put(sfx, 0, sizzle(S[1] + .1), .9); put(sfx, .02, thud(), .8); put(sfx, Q[0][1], thud(), .7)
for s in S[1:]:
    put(sfx, s - .22, whoosh(.55), .55)
put(sfx, Q[0][2] - .1, whoosh(1.8), .8); put(sfx, Q[0][2] + 1.5, thud(), .8)      # ดิ่งลงบ้าน
put(sfx, Q[1][0], pop(), .7)
for i in range(14):                              # ลูกศรวัดความกว้างเส้นผม
    put(sfx, Q[1][1] + .1 + i * .035, tick(1500 + i * 90), .5)
for k in (2, 3):                                 # ซูมเข้าเมือง / เข้าสนามบอล
    put(sfx, Q[1][k] - .15, whoosh(1.0), .7); put(sfx, Q[1][k] + .7, thud(), .7)
for k in (1, 2, 3, 5, 6, 7):
    put(sfx, Q[2][k] - .08, pop(400 + 50 * k), .8)
put(sfx, Q[2][4] - .1, whoosh(1.1), .7)
put(sfx, Q[2][7], sizzle(max(.6, S[3] - Q[2][7])), .5)
for at in (Q[3][1], Q[3][3], Q[3][3] + .45):
    put(sfx, at, pop(360), .7)
for i in range(int((S[4] - Q[3][2]) / .8)):      # หัวใจเต้น
    put(sfx, Q[3][2] + i * .8, thud(), .32); put(sfx, Q[3][2] + i * .8 + .2, thud(), .2)
put(sfx, Q[4][0], thud(), 1.0); put(sfx, Q[4][1] + .1, pop(480), .6); put(sfx, Q[4][1] + .3, pop(560), .6); put(sfx, Q[4][2], bell(784), .5)
for i in range(8):                              # หมุดปักทั่วโลก
    put(sfx, S[5] + .75 + i * .07, pop(480 + 45 * i), .35)
put(sfx, S[5] + 1.0, whoosh(.3), .5); put(sfx, Q[5][1], bell(1174), .5); put(sfx, Q[5][2], bell(1397), .5)
for i, q in enumerate(Q[6]):
    put(sfx, q - .03, bell([784, 880, 988, 1047, 1174][i], .9), .42); put(sfx, q - .05, pop(500), .4)
for i in range(1, 4):
    put(sfx, Q[7][i] - .05, pop(440 + 90 * i), .8)
put(sfx, TOTAL - 1.55, bell(1174, 1.5), .4); put(sfx, TOTAL - 1.5, sizzle(1.5), .7)

# ---------- เพลง: เมเจอร์ 112 BPM กลองนุ่ม + มาริมบา + แพด ----------
B = 60 / 112
CH = [(50, 57, 62, 66), (47, 54, 59, 62), (43, 55, 59, 62), (45, 57, 61, 64)]   # D Bm G A
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
turn, calm = S[4], S[6]


def marimba(m):
    t = tt(.5); f = hz(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + .3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 26)) * .5


bar = 4 * B
for b in range(int(TOTAL / bar) + 1):
    ch, t0 = CH[b % 4], b * bar
    t = tt(bar + .5); e = np.minimum(t / .5, 1) * np.minimum((bar + .5 - t) / .5, 1)
    pad = sum(np.sin(2 * np.pi * hz(m) * t + p) + .4 * np.sin(2 * np.pi * hz(m) * 1.004 * t) for p, m in enumerate(ch)) * e
    put(mus, t0, filt(pad, 1400, "low"), .055)
    for s in range(8):
        at = t0 + s * B / 2
        if turn - .15 < at < turn + 1.2:         # เงียบก่อนจุดพลิก
            continue
        m = ch[[0, 2, 1, 3, 2, 3, 1, 2][s]] + 12 + (12 if at > calm and s % 2 else 0)
        put(mus, at, marimba(m), .20 if s % 2 else .27)
        if s % 4 == 0: put(mus, at, thud(), .30)
        if s % 4 == 0:
            x = tt(B * 1.6); put(mus, at, np.sin(2 * np.pi * hz(ch[0] - 12) * x) * np.exp(-x * 2.4), .24)
        if s % 2: put(mus, at, filt(noise(.06), 7000, "high") * np.exp(-tt(.06) * 70), .07)
        if s in (2, 6): put(mus, at, filt(noise(.12), [1200, 5200], "band") * np.exp(-tt(.12) * 32), .12)
a, b = int((turn - .15) * SR), int((turn + 1.15) * SR)
mus[a:b] *= .25
f = int(.8 * SR); mus[-f:] *= np.linspace(1, .25, f)


def save(p, x):
    with wave.open(str(p), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((np.tanh(x) * .95 * 32767).astype("<i2").tobytes())


ap = argparse.ArgumentParser(); ap.add_argument("--mux"); a = ap.parse_args()
A = HERE / "audio"; A.mkdir(exist_ok=True)
save(A / "music.wav", mus); save(A / "sfx.wav", sfx * .7)
if a.mux:
    vo = A / "vo.wav"
    inp = ["-i", str(HERE / "video/renders/silent.mp4"), "-i", str(A / "music.wav"), "-i", str(A / "sfx.wav")]
    if vo.exists() and T["voice"]:
        inp += ["-i", str(vo)]
        fc = "[3]asplit[v][k];[1]volume=.55[m];[m][k]sidechaincompress=threshold=.03:ratio=5:attack=15:release=260[d];[2]volume=.5[s];[v][d][s]amix=3:normalize=0"
    else:
        fc = "[1]volume=1[m];[2]volume=.8[s];[m][s]amix=2:normalize=0"
    fl = fc + ",aresample=48000"
    r = subprocess.run(["ffmpeg", "-hide_banner", *inp, "-filter_complex", fl + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    ln = f",loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},aresample=48000,alimiter=limit=.75:level=false:attack=2:release=60[o]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", fl + ln, "-map", "0:v", "-map", "[o]", "-c:v", "libx264", "-preset", "fast", "-crf", "21", "-maxrate", "14M", "-bufsize", "28M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.mux], check=True)
    print("เขียน", a.mux)
