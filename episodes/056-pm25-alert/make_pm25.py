"""056 มือถือเตือนฝุ่น แปลว่าอะไร -> timing.json, voice.wav, sfx.wav, mix.wav, film.html

เสียงพากย์ ElevenLabs (Mogul, k4CUDwtFMTKqVsr4eWgx, eleven_v4) ฉากละไฟล์ที่ voice/01.mp3 ... 07.mp3
สร้างเสียงใหม่แล้วต้องรัน getcues.py ก่อน (วินาทีที่แต่ละท่อนเริ่มพูด)
  python make_pm25.py
  node ~/.claude/skills/motion-kit/render/render.mjs film.html out.mp4 --no-audio   แล้วรวมกับ mix.wav
"""
import json, subprocess, urllib.request, wave
from pathlib import Path
import numpy as np

H = Path(__file__).resolve().parent
SR, LEAD, GAP, TAIL, TEMPO = 48000, .25, .3, 2.0, 1.2
FONTS = {"Kanit.ttf": "kanit/Kanit-ExtraBold.ttf", "Anuphan.ttf": "anuphan/Anuphan%5Bwght%5D.ttf"}
# (บทพูด, ซับ) แบ่งท่อนด้วย | ให้จำนวนเท่ากัน
LINES = [
    ("มือถือเตือนแบบนี้|อย่าเพิ่งกดตกลงแล้วลืม",) * 2,
    ("เช้านี้|อำเภอเมืองนครปฐม|ฝุ่นพีเอ็มสองจุดห้า|วัดได้แปดสิบเอ็ดจุดเก้า|เกินค่ามาตรฐานไทย|ไปสองเท่ากว่า",
     "เช้านี้|อำเภอเมืองนครปฐม|ฝุ่น PM2.5|วัดได้ 81.9|เกินค่ามาตรฐานไทย|ไป 2 เท่ากว่า"),
    ("ข้อความนี้ส่งเมื่อฝุ่นเกินเจ็ดสิบห้า|คือระดับสีแดง|มีผลต่อสุขภาพแล้ว|ไม่ใช่แค่ฟ้าหม่น",
     "ข้อความนี้ส่งเมื่อฝุ่นเกิน 75|คือระดับสีแดง|มีผลต่อสุขภาพแล้ว|ไม่ใช่แค่ฟ้าหม่น"),
    ("กรุงเทพก็เกินมาตรฐาน|กว่ายี่สิบพื้นที่|สาเหตุหนึ่งคือลมอ่อน|ฝุ่นเลยไม่ไปไหน",
     "กรุงเทพฯ ก็เกินมาตรฐาน|กว่า 20 พื้นที่|สาเหตุหนึ่งคือลมอ่อน|ฝุ่นเลยไม่ไปไหน"),
    ("วันนี้ทำสามอย่าง|หนึ่ง|งดออกกำลังกายกลางแจ้ง|สอง|ออกนอกบ้าน|ใส่เอ็นเก้าห้าให้แนบหน้า|สาม|ปิดหน้าต่าง|อยู่ห้องที่ฝุ่นน้อยที่สุด",
     "วันนี้ทำ 3 อย่าง|หนึ่ง|งดออกกำลังกายกลางแจ้ง|สอง|ออกนอกบ้าน|ใส่ N95 ให้แนบหน้า|สาม|ปิดหน้าต่าง|อยู่ห้องที่ฝุ่นน้อยที่สุด"),
    ("เด็ก|คนแก่|คนท้อง|คนเป็นหอบหืดหรือโรคหัวใจ|ต้องระวังเป็นพิเศษ|หายใจลำบาก|หรือแน่นหน้าอก|ไปหาหมอทันที",) * 2,
    ("ลมหนาวรอบใหม่|อาจช่วยได้ช่วงยี่สิบหกถึงยี่สิบเจ็ดธันวา|แต่ก่อนออกจากบ้าน|เช็กแอปแอร์โฟร์ไทยทุกเช้า|บ้านคุณวันนี้สีอะไร|คอมเมนต์บอกหน่อย",
     "ลมหนาวรอบใหม่|อาจช่วยได้ช่วง 26–27 ธ.ค.|แต่ก่อนออกจากบ้าน|เช็กแอป Air4Thai ทุกเช้า|บ้านคุณวันนี้สีอะไร?|คอมเมนต์บอกหน่อย"),
]


def decode(p):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(p), "-af", f"atempo={TEMPO}", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, "<f4").astype(float)


def save(p, x):
    x = np.atleast_2d(x.T).T
    with wave.open(str(p), "wb") as w:
        w.setparams((x.shape[1], 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -.98, .98) * 32767).astype("<i2").tobytes())


def main():
    CUES = json.loads((H / "cues.txt").read_text(encoding="utf-8"))
    t, rows, clips = LEAD, [], []
    for i, (say, cap) in enumerate(LINES):
        cap = cap.split("|")
        assert len(cap) == len(say.split("|")) == len(CUES[i]), f"ฉาก {i + 1}: จำนวนท่อนไม่ตรง"
        x = decode(H / "voice" / f"{i + 1:02}.mp3")
        rows.append({"cap": cap, "start": round(t, 3), "end": round(t + len(x) / SR, 3), "cues": [round(t + k / TEMPO, 3) for k in CUES[i]]})
        clips.append((t, x)); t += len(x) / SR + GAP
    total = round(rows[-1]["end"] + TAIL, 2)
    data = json.dumps({"total": total, "lines": rows}, ensure_ascii=False)
    (H / "timing.json").write_text(data, encoding="utf-8")
    N = int(total * SR); T = np.arange(N) / SR; v = np.zeros(N)
    for a, x in clips:
        k = int(a * SR); x = x[:N - k]; v[k:k + len(x)] += x
    save(H / "voice.wav", v)
    # ดนตรีสืบสวนเบา ๆ + เสียงกระดาษ/หมุด/ตราประทับ สังเคราะห์เอง (100 BPM)
    rng = np.random.default_rng(56); mix = np.zeros((N, 2))
    def put(sec, x, g=1., pan=0.):
        k = int(sec * SR); x = x[:max(0, N - k)]
        mix[k:k + len(x), 0] += x * g * (1 - max(pan, 0)); mix[k:k + len(x), 1] += x * g * (1 + min(pan, 0))
    def tt(d): return np.arange(int(d * SR)) / SR
    def pluck(f): q = tt(.6); return (np.sin(2 * np.pi * f * q) + .4 * np.sin(4 * np.pi * f * q) * np.exp(-q * 12)) * np.exp(-q * 8) * np.minimum(q / .004, 1)
    def bass(f): q = tt(.55); return (np.sin(2 * np.pi * f * q) + .3 * np.sin(4 * np.pi * f * q)) * np.exp(-q * 5) * np.minimum(q / .01, 1)
    def tik(): q = tt(.05); return rng.standard_normal(len(q)) * np.exp(-q * 130)
    def pin(): q = tt(.14); return np.sin(2 * np.pi * 330 * q) * np.exp(-q * 45) + .4 * rng.standard_normal(len(q)) * np.exp(-q * 160)
    def stamp(): q = tt(.5); return np.sin(2 * np.pi * (58 * q + 2.2 * (1 - np.exp(-q * 22)))) * np.exp(-q * 9) + .25 * rng.standard_normal(len(q)) * np.exp(-q * 60)
    def ding(f=1175): q = tt(.7); return (np.sin(2 * np.pi * f * q) + .4 * np.sin(3 * np.pi * f * q)) * np.exp(-q * 8)
    def buzz(): q = tt(.12); return np.sin(2 * np.pi * 165 * q) * np.sin(np.pi * q / .12) + .5 * np.sin(2 * np.pi * 880 * q) * np.exp(-q * 20)
    def wind(): q = tt(2.2); n = np.convolve(rng.standard_normal(len(q)), np.ones(60) / 60, "same") * 4; return n * np.sin(np.pi * q / 2.2) ** 2
    def paper():
        q = tt(.4); n = rng.standard_normal(len(q)); n = np.convolve(n, np.ones(10) / 10, "same"); return n * np.sin(np.pi * q / .4) ** 2 * (1 + .5 * np.sin(2 * np.pi * 23 * q))
    M = lambda m: 440 * 2 ** ((m - 69) / 12)
    B = 60 / 100; CH = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]; PAT = (0, 2, 1, 2, 0, 1, 2, 1)
    for n in range(int(total / (B / 2))):
        ch = CH[n // 16 % 4]
        put(n * B / 2, pluck(M(ch[PAT[n % 8]] + 12)), .05 if n % 2 else .075, .35 if n % 2 else -.35)
        if n % 8 in (0, 3): put(n * B / 2, bass(M(ch[0] - 24)), .2)
        if n % 2: put(n * B / 2, tik(), .05, .2)
    C = [r["cues"] for r in rows]
    for r in rows[1:]: put(r["start"] - .3, paper(), .7)
    for i, k in PINS: put(C[i][k], pin(), .5)
    for i, k in STAMPS: put(C[i][k], stamp(), .75)
    for i, k in DINGS: put(C[i][k], ding(), .13)
    for k in (0, .16, .32): put(.02 + k, buzz(), .2)
    for k in range(10): put(C[1][3] + k * .08, ding(500 + 60 * k), .04)
    for k in range(12): put(C[3][1] + k * .06, pin(), .16)
    put(C[6][0], wind(), .09)
    mix *= np.minimum(1, (total - T) / .9)[:, None]
    save(H / "sfx.wav", mix)
    G = ("[0]loudnorm=I=-16:TP=-2,aresample=48000,asplit[v][k];[1]volume=0.6[s];[s][k]sidechaincompress=threshold=0.05:ratio=3:attack=15:release=300[d];"
         "[v]aformat=channel_layouts=stereo[v2];[v2][d]amix=2:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(H / "voice.wav"), "-i", str(H / "sfx.wav"), "-filter_complex", G, "-map", "[a]", str(H / "mix.wav")], check=True)
    for name, src in FONTS.items():
        (H / "fonts").mkdir(exist_ok=True)
        if not (H / "fonts" / name).exists(): urllib.request.urlretrieve(f"https://raw.githubusercontent.com/google/fonts/main/ofl/{src}", H / "fonts" / name)
    (H / "film.html").write_text((H / "film_template.txt").read_text(encoding="utf-8").replace("__DATA__", data), encoding="utf-8")
    print("total", total)


# (ฉาก, ท่อน) ที่มีเสียงประกอบ
PINS = [(2, 0), (5, 0), (5, 1), (5, 2), (5, 3)]
STAMPS = [(0, 1), (1, 5), (2, 1), (4, 2), (5, 7)]
DINGS = [(4, 1), (4, 3), (4, 6), (4, 5), (4, 8), (6, 3), (6, 4)]

if __name__ == "__main__":
    main()
