"""SFX ฮุก ep.077: ดรอนลึกลับ + น้ำสะเทือนเฟรมแรก + เมืองจม (น้ำทะลัก/บูมต่ำ) + ลมหวีด + ฟ้าร้อง+คำรามต่ำตอนพญานาค + บูมการ์ดชื่อตอน -> video/audio_gm/sfx.wav"""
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
    x = bank.render(sid, seed=seed)[0].mean(axis=1); k = int(max(0, t) * SR); x = x[: len(out) - k]; out[k:k + len(x)] += x * gain
def nz(t, dur, lo, hi, gain, seed, decay=6, attack=0.01):
    n = np.random.default_rng(seed).standard_normal(int(dur * SR))
    y = lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"), n)
    env = np.exp(-np.linspace(0, decay, len(y))) * np.minimum(1, np.arange(len(y)) / (attack * SR))
    k = int(t * SR); y = (y / np.abs(y).max() * env * gain)[: len(out) - k]; out[k:k + len(y)] += y
SINK, NAGA = W("จมหาย"), W("พญานาค")
# ดรอนลึกลับ (ไมเนอร์) ดังขึ้นตอนพญานาค
amp = np.interp(tt, [0, NAGA - .2, NAGA + .2, TOTAL], [.06, .07, .12, .05])
out += amp * (np.sin(2*np.pi*49*tt) + .5*np.sin(2*np.pi*73.5*tt) + .25*np.sin(2*np.pi*58.3*tt) * (1 + .3*np.sin(2*np.pi*.4*tt)))
nz(0, TOTAL, 300, 1800, .03, 21, .2)       # ลมกลางคืน
for t in np.arange(0.4, TOTAL, 0.9):        # จิ้งหรีด
    nz(t, .05, 4200, 6000, .025, int(t * 100), 8)
# เฟรมแรก: น้ำสะเทือน "ตุ้บ"
put(0.0, "pro_impact/deep", .9); put(0.0, "cut_hit/sub", .5); nz(0.02, .9, 200, 1500, .25, 3, 5, .03)
# เมืองจม: บูมต่ำ + ซับดิ่ง + น้ำทะลัก
put(SINK - .05, "pro_impact/rumble", .9); put(SINK, "downlifter/sub_sink", .8)
nz(SINK, 1.8, 120, 2500, .45, 7, 3, .15)   # น้ำทะลัก
nz(SINK + .3, 1.2, 600, 4000, .15, 8, 4, .2)
# "ไม่ใช่คน": ลมหวีดขึ้น
put(W("ไม่ใช่คน") - .1, "riser/dark", .55)
put(W("ไม่ใช่คน") + .1, "pro_whoosh_big/windy", .45, 4)
# พญานาค: ฟ้าร้อง + คำรามต่ำ + เกล็ดเสียดสี
put(NAGA - .05, "impact/blast", .9); nz(NAGA - .02, 2.2, 40, 400, .7, 11, 2.5, .005)  # ฟ้าร้อง
nz(NAGA + .02, .25, 1500, 7000, .35, 12, 6)                                          # แตกเปรี๊ยะ
g = np.zeros(int(1.6 * SR)); tg = np.arange(len(g)) / SR
g = (np.sin(2*np.pi*(58 + 6*np.sin(2*np.pi*7*tg))*tg) * (1 + .6*np.random.default_rng(5).standard_normal(len(g)) * .3)) * np.minimum(1, tg / .15) * np.exp(-tg * 1.4) * .5
k = int((NAGA + .35) * SR); out[k:k + len(g)] += g[: len(out) - k]                  # คำรามต่ำ
nz(NAGA + .1, 1.0, 2500, 9000, .08, 13, 3, .2)                                       # เกล็ดเสียดสี
# การ์ดชื่อตอน
put(END + .47, "pro_impact/deep", .8); put(END + .47, "cut_hit/sub", .6)
out = out / max(1, np.abs(out).max() / .9)
with wave.open(str(HERE / "video" / "audio_gm" / "sfx.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed")); w.writeframes((out * 32767).astype("<i2").tobytes())
print("sfx", TOTAL)
