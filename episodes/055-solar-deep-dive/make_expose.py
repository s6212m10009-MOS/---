"""055 แฉโซลาร์ล้านหลัง -> timing.json, voice.wav, sfx.wav, mix.wav, film.html

เสียงพากย์ ElevenLabs (Mogul, k4CUDwtFMTKqVsr4eWgx, eleven_v4) ฉากละไฟล์ที่ voice/01.mp3 ... 07.mp3
สร้างเสียงใหม่แล้วต้องรัน getcues.py ก่อน (วินาทีที่แต่ละท่อนเริ่มพูด)
  python make_expose.py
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
    ("เอกสารใบเดียว|ทำให้โครงการโซลาร์ห้าหมื่นล้าน|ถูกตั้งคำถามทั้งประเทศ|ช่างได้แสนหนึ่ง|แต่ราคาที่ประชาชนเห็น|คือแสนสี่|แล้วส่วนต่างไปไหน?",
     "เอกสารใบเดียว|ทำให้โครงการโซลาร์ 5 หมื่นล้าน|ถูกตั้งคำถามทั้งประเทศ|ช่างได้ 110,000|แต่ราคาที่ประชาชนเห็น|คือ 140,000|แล้วส่วนต่างไปไหน?"),
    ("เอกสารนี้เป็นแบบสำรวจ|ของการไฟฟ้าในเชียงใหม่|ถามช่างว่ารับงานห้ากิโลวัตต์|ที่ราคาแสนหนึ่งไหวไหม|รวมแวตแล้ว|ยังต่างจากราคาโครงการ|ราวสองหมื่นสองพันบาทต่อหลัง|การไฟฟ้าบอกว่าเป็นเอกสารภายใน|ส่วนกลางยังไม่รับรอง|และยกเลิกไปแล้ว|รัฐมนตรีสั่งสอบตั้งแต่ต้นพฤศจิกายน|แต่เราค้นแล้ว|ยังไม่เจอผลสอบที่เผยแพร่",
     "เอกสารนี้เป็นแบบสำรวจ|ของการไฟฟ้าในเชียงใหม่|ถามช่างว่ารับงาน 5 กิโลวัตต์|ที่ราคา 110,000 ไหวไหม|รวม VAT แล้ว|ยังต่างจากราคาโครงการ|ราว 22,000 บาทต่อหลัง|การไฟฟ้าบอกว่าเป็นเอกสารภายใน|ส่วนกลางยังไม่รับรอง|และยกเลิกไปแล้ว|รัฐมนตรีสั่งสอบตั้งแต่ต้น พ.ย.|แต่เราค้นแล้ว|ยังไม่เจอผลสอบที่เผยแพร่"),
    ("ต่อมา|สอสอฝ่ายค้านแถลงว่า|บริษัทที่ผ่านเกณฑ์ราวหกสิบแห่ง|ใช้ที่อยู่ซ้ำกัน|และอีกกว่าร้อยยี่สิบแห่ง|มีชื่อผู้ถือหุ้นไขว้กัน|ฝั่งรัฐชี้แจงว่า|ตอนขึ้นทะเบียน|ไม่ได้ตรวจว่าใครถือหุ้น|ดูแค่การเงิน|วิศวกร|และผลงาน|แต่นายกยืนยันว่าไม่ล็อกสเปก|และมีชื่อในรายชื่อ|ไม่ได้แปลว่าได้งาน|ต้องพูดให้ชัด|ถือหุ้นไขว้|ไม่ได้แปลว่าโกง|แต่ประชาชนมีสิทธิ์ถาม",
     "ต่อมา|สส. ฝ่ายค้านแถลงว่า|บริษัทที่ผ่านเกณฑ์ราว 60 แห่ง|ใช้ที่อยู่ซ้ำกัน|และอีกกว่า 120 แห่ง|มีชื่อผู้ถือหุ้นไขว้กัน|ฝั่งรัฐชี้แจงว่า|ตอนขึ้นทะเบียน|ไม่ได้ตรวจว่าใครถือหุ้น|ดูแค่การเงิน|วิศวกร|และผลงาน|แต่นายกฯ ยืนยันว่าไม่ล็อกสเปก|และมีชื่อในรายชื่อ|ไม่ได้แปลว่าได้งาน|ต้องพูดให้ชัด|ถือหุ้นไขว้|ไม่ได้แปลว่าโกง|แต่ประชาชนมีสิทธิ์ถาม"),
    ("ทีนี้มาคิดเลขกัน|งบมีห้าหมื่นล้าน|และเป็นเงินกู้|ถ้าจ่ายเต็มหลังละเจ็ดหมื่นห้า|จะได้แค่ราวหกแสนหกหมื่นหลัง|แต่เป้ายังเป็นหนึ่งล้าน|รัฐบอกว่าถ้าเงินหมด|ค่อยขอเพิ่ม",
     "ทีนี้มาคิดเลขกัน|งบมี 50,000 ล้าน|และเป็นเงินกู้|ถ้าจ่ายเต็มหลังละ 75,000|จะได้แค่ราว 660,000 หลัง|แต่เป้ายังเป็น 1 ล้าน|รัฐบอกว่าถ้าเงินหมด|ค่อยขอเพิ่ม"),
    ("อีกคำถามคือ|ช่างแถวบ้านได้งานไหม?|งานสามกิโลวัตต์|เจ้าของบ้านแทบไม่ต้องจ่าย|แต่ช่างต้องออกค่าของไปก่อน|รัฐลดเงินค้ำประกันจากห้าหมื่น|เหลือสามหมื่นต่อหลังแล้ว|แต่ฝ่ายที่วิจารณ์มองว่า|รายเล็กก็ยังแบกไม่ไหว",
     "อีกคำถามคือ|ช่างแถวบ้านได้งานไหม?|งาน 3 กิโลวัตต์|เจ้าของบ้านแทบไม่ต้องจ่าย|แต่ช่างต้องออกค่าของไปก่อน|รัฐลดเงินค้ำประกันจาก 50,000|เหลือ 30,000 ต่อหลังแล้ว|แต่ฝ่ายที่วิจารณ์มองว่า|รายเล็กก็ยังแบกไม่ไหว"),
    ("ข้อสุดท้าย|เจ็บที่สุด|คนถือบัตรสวัสดิการเข้าร่วมได้|แต่มีเงื่อนไขไม่รับเงินช่วยค่าไฟ|เดือนละสามร้อยสิบห้าบาท|นานยี่สิบปี|รวมแล้วสูงสุดเจ็ดหมื่นห้าพันหกร้อยบาท|มากกว่าเงินที่รัฐให้ติดโซลาร์เสียอีก",
     "ข้อสุดท้าย|เจ็บที่สุด|คนถือบัตรสวัสดิการเข้าร่วมได้|แต่มีเงื่อนไขไม่รับเงินช่วยค่าไฟ|เดือนละ 315 บาท|นาน 20 ปี|รวมแล้วสูงสุด 75,600 บาท|มากกว่าเงินที่รัฐให้ติดโซลาร์เสียอีก"),
    ("โครงการนี้ช่วยลดค่าไฟได้จริง|สำหรับหลายบ้าน|แต่เงินกู้ก้อนนี้|คนไทยต้องช่วยกันใช้คืน|เราจึงควรได้เห็นสามอย่าง|ผลสอบ|รายชื่อคนได้งาน|และจำนวนบ้านที่ติดเสร็จจริง|คุณอยากให้รัฐตอบข้อไหนก่อน|คอมเมนต์มา",
     "โครงการนี้ช่วยลดค่าไฟได้จริง|สำหรับหลายบ้าน|แต่เงินกู้ก้อนนี้|คนไทยต้องช่วยกันใช้คืน|เราจึงควรได้เห็น 3 อย่าง|ผลสอบ|รายชื่อคนได้งาน|และจำนวนบ้านที่ติดเสร็จจริง|คุณอยากให้รัฐตอบข้อไหนก่อน?|คอมเมนต์มา"),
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
    # ดนตรีสืบสวนเบา ๆ + เสียงกระดาษ/หมุด/ตราประทับ สังเคราะห์เอง (92 BPM ไมเนอร์)
    rng = np.random.default_rng(55); mix = np.zeros((N, 2))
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
    def paper():
        q = tt(.4); n = rng.standard_normal(len(q)); n = np.convolve(n, np.ones(10) / 10, "same"); return n * np.sin(np.pi * q / .4) ** 2 * (1 + .5 * np.sin(2 * np.pi * 23 * q))
    M = lambda m: 440 * 2 ** ((m - 69) / 12)
    B = 60 / 92; CH = [(57, 60, 64), (53, 57, 60), (50, 53, 57), (52, 56, 59)]; PAT = (0, 2, 1, 2, 0, 1, 2, 1)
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
    for k in range(14): put(C[3][4] + k * .09, ding(700 + 45 * k), .035)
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
PINS = [(0, 3), (0, 5), (1, 2), (1, 4), (1, 10), (2, 2), (2, 4), (2, 7), (2, 12), (3, 1), (4, 3), (4, 4), (5, 2), (6, 5), (6, 6), (6, 7)]
STAMPS = [(0, 6), (1, 9), (1, 12), (2, 8), (2, 17), (3, 5), (4, 8), (5, 6)]
DINGS = [(1, 6), (2, 9), (2, 10), (2, 11), (2, 18), (4, 6), (5, 4), (6, 0), (6, 8)]

if __name__ == "__main__":
    main()
