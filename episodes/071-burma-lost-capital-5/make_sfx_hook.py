"""SFX ฮุก ep.071: กลองศึก + ไฟลุก + กระดาษพลิก + ตราครั่ง 5 ที + บูมเลข 5  -> video/audio_gm/sfx.wav"""
import json, sys, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, lfilter
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "earshot-main" / "earshot-main"))
import earshot.forge.bank as bank
SR = 48000
T = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L0 = T["total"], T["lines"][0]
CH = json.loads((HERE / "video" / "audio_gm" / "00.json").read_text(encoding="utf-8")); TXT = L0["text"]
W = lambda w: L0["start"] + CH[TXT.find(w)]["t"] / T["tempo"]
END = L0["start"] + (CH[-1]["t"] + CH[-1]["d"]) / T["tempo"]
out = np.zeros(int(SR * (TOTAL + 1))); tt = np.arange(len(out)) / SR
def put(t, sid, gain=1.0, seed=1):
    x = bank.render(sid, seed=seed)[0].mean(axis=1); k = int(t * SR); x = x[: len(out) - k]; out[k:k + len(x)] += x * gain
def nz(t, dur, lo, hi, gain, seed, decay=6):
    n = np.random.default_rng(seed).standard_normal(int(dur * SR))
    y = lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"), n)
    env = np.exp(-np.linspace(0, decay, len(y))) * np.minimum(1, np.arange(len(y)) / (0.01 * SR))
    k = int(t * SR); y = (y / np.abs(y).max() * env * gain)[: len(out) - k]; out[k:k + len(y)] += y
# ดรอนต่ำ + ไฟปะทุเป็นพื้น (ดังขึ้นตอนขอบลุกไฟ)
out += np.interp(tt, [0, W("มากกว่า"), W("มากกว่า") + .4, TOTAL], [.05, .05, .09, .03]) * (np.sin(2*np.pi*55*tt) + .5*np.sin(2*np.pi*82.5*tt))
R = np.random.default_rng(3)
for t in np.sort(R.uniform(0, TOTAL, 70)):
    nz(t, .03, 1500, 6000, .05 if t < W("มากกว่า") else .11, int(t * 1000), 12)
nz(0, TOTAL, 80, 600, .05, 11, .3)  # เสียงไฟคำราม
# กลองศึก
put(0.0, "pro_impact/deep", .9); put(0.02, "pro_whoosh_big/gritty", .35, 2)
for t in [1.2, 2.0]: put(t, "cut_hit/kick", .35, int(t * 10))
put(W("สองครั้ง") - .05, "impact/punch", .7)  # ตราแตก x2
put(W("แต่รู้") - .3, "whoosh_fast/whip", .6); nz(W("แต่รู้") - .25, .35, 2000, 8000, .12, 5, 4)  # กระดาษพลิก
put(W("มากกว่า") - .15, "pro_whoosh_big/swell", .55, 3)  # ไฟลุกพรึ่บ
for k in range(5): put(W("ห้าครั้ง") - .04 + k * .13, "cut_hit/punch" if k % 2 else "impact/punch", .75, k + 1)
put(END + .02, "impact/blast", .9); put(END + .02, "cut_hit/sub", .8)
out = out / max(1, np.abs(out).max() / .9)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", TOTAL)
