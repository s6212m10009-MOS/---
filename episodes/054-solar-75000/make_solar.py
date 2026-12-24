"""054 โซลาร์บ้าน รัฐช่วย 75,000 -> timing.json, voice.wav, sfx.wav, mix.wav, film.html

เสียงพากย์ ElevenLabs (Mogul, k4CUDwtFMTKqVsr4eWgx, eleven_v4) ไฟล์ละบรรทัดที่ voice/01.mp3 ... 10.mp3
ต้องแก้ CUES เมื่อสร้างเสียงใหม่ (วินาทีที่แต่ละท่อนเริ่มพูด จากเวลาคำที่ ElevenLabs ส่งมา)
  python make_solar.py
  node ~/.claude/skills/motion-kit/render/render.mjs film.html out.mp4 --no-audio   แล้วรวมกับ mix.wav
"""
import json, subprocess, urllib.request, wave
from pathlib import Path
import numpy as np

H = Path(__file__).resolve().parent
SR, LEAD, GAP, TAIL, TEMPO = 48000, .25, .16, 1.9, 1.2
# (บทพูด, ซับ) แบ่งท่อนด้วยช่องว่าง / |
LINES = [
    ("รัฐช่วยติดโซลาร์บ้าน สูงสุดเจ็ดหมื่นห้าพันบาท แต่ถ้าเลือกผิดขนาด อาจต้องควักเงินก่อนเป็นแสน", "รัฐช่วยติดโซลาร์บ้าน|สูงสุด 75,000 บาท|แต่ถ้าเลือกผิดขนาด|อาจต้องควักเงินก่อนเป็นแสน"),
    ("คณะรัฐมนตรีเพิ่งปรับเกณฑ์ใหม่ จากห้าหมื่น เป็นเจ็ดหมื่นห้า และเริ่มติดได้ ที่สามกิโลวัตต์", "ครม. เพิ่งปรับเกณฑ์ใหม่|จาก 50,000|เป็น 75,000|และเริ่มติดได้|ที่ 3 กิโลวัตต์"),
    ("ติดสามกิโลวัตต์แบบไม่กู้ รัฐจ่ายให้ช่างโดยตรง ถ้าราคาไม่เกินวงเงิน เราไม่ต้องจ่ายเพิ่ม", "ติด 3 กิโลวัตต์แบบไม่กู้|รัฐจ่ายให้ช่างโดยตรง|ถ้าราคาไม่เกินวงเงิน|เราไม่ต้องจ่ายเพิ่ม"),
    ("แต่ถ้าติดห้ากิโลวัตต์แบบไม่กู้ ต้องจ่ายเต็มก่อน ราวหนึ่งแสนสี่หมื่นบาท แล้วค่อยรับเงินคืนทีหลัง", "แต่ถ้าติด 5 กิโลวัตต์แบบไม่กู้|ต้องจ่ายเต็มก่อน|ราว 140,000 บาท|แล้วค่อยรับเงินคืนทีหลัง"),
    ("แล้วคุ้มไหม สามกิโลวัตต์ ผลิตไฟได้ราว สามร้อยหกสิบหน่วยต่อเดือน", "แล้วคุ้มไหม?|3 กิโลวัตต์|ผลิตไฟได้ราว|360 หน่วยต่อเดือน"),
    ("ถ้าใช้เองหมด ประหยัดราวหนึ่งพันสี่ร้อยบาท แต่ถ้าขายหมด ได้ไม่ถึงแปดร้อย", "ถ้าใช้เองหมด|ประหยัดราว 1,400 บาท|แต่ถ้าขายหมด|ได้ไม่ถึง 800"),
    ("เพราะรัฐรับซื้อ หน่วยละสองบาทยี่สิบ ถูกกว่าไฟที่เราซื้อ บ้านที่ใช้ไฟกลางวัน จึงคุ้มกว่า", "เพราะรัฐรับซื้อ|หน่วยละ 2.20 บาท|ถูกกว่าไฟที่เราซื้อ|บ้านที่ใช้ไฟกลางวัน|จึงคุ้มกว่า"),
    ("ก่อนสมัคร เช็กสามข้อ มิเตอร์บ้านเป็นชื่อเรา ยังไม่เคยใช้สิทธิ์นี้ และช่างขึ้นทะเบียนกับการไฟฟ้า", "ก่อนสมัคร|เช็ก 3 ข้อ|มิเตอร์บ้านเป็นชื่อเรา|ยังไม่เคยใช้สิทธิ์นี้|และช่างขึ้นทะเบียนกับการไฟฟ้า"),
    ("ลงทะเบียนได้ถึง สามสิบเอ็ดมีนาคม ที่เว็บการไฟฟ้าเท่านั้น ใครขอโอทีพี หรือขอค่าจองสิทธิ์ อย่าให้เด็ดขาด", "ลงทะเบียนได้ถึง|31 มีนาคม|ที่เว็บการไฟฟ้าเท่านั้น|ใครขอ OTP|หรือขอค่าจองสิทธิ์|อย่าให้เด็ดขาด"),
    ("แล้วบ้านคุณล่ะ ใช้ไฟกลางวัน หรือกลางคืน มากกว่ากัน", "แล้วบ้านคุณล่ะ|ใช้ไฟกลางวัน|หรือกลางคืน|มากกว่ากัน?"),
]
CUES = json.loads((H / "cues.txt").read_text())
FONTS = {"Anuphan.ttf": "anuphan/Anuphan%5Bwght%5D.ttf", "Kanit.ttf": "kanit/Kanit-ExtraBold.ttf"}


def decode(p):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(p), "-af", f"atempo={TEMPO}", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, "<f4").astype(float)


def save(p, x):
    x = np.atleast_2d(x.T).T
    with wave.open(str(p), "wb") as w:
        w.setparams((x.shape[1], 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -.98, .98) * 32767).astype("<i2").tobytes())


t, rows, clips = LEAD, [], []
for i, (say, cap) in enumerate(LINES):
    cap = cap.split("|")
    assert len(cap) == len(say.split()) == len(CUES[i]), f"บรรทัด {i + 1}: จำนวนท่อนไม่ตรง"
    x = decode(H / "voice" / f"{i + 1:02}.mp3")
    rows.append({"cap": cap, "start": round(t, 3), "end": round(t + len(x) / SR, 3), "cues": [round(t + k / TEMPO, 3) for k in CUES[i]]})
    clips.append((t, x)); t += len(x) / SR + GAP
total = round(rows[-1]["end"] + TAIL, 2)
data = json.dumps({"total": total, "lines": rows}, ensure_ascii=False)
(H / "timing.json").write_text(data, encoding="utf-8")
N = int(total * SR); T = np.arange(N) / SR
v = np.zeros(N)
for a, x in clips:
    k = int(a * SR); x = x[:N - k]; v[k:k + len(x)] += x
save(H / "voice.wav", v)

# เสียงประกอบ + ดนตรีเบา ๆ สังเคราะห์เอง (มาริมบา 104 BPM)
rng = np.random.default_rng(54); mix = np.zeros((N, 2))
def put(sec, x, g=1., pan=0.):
    k = int(sec * SR); x = x[:max(0, N - k)]
    mix[k:k + len(x), 0] += x * g * (1 - max(pan, 0)); mix[k:k + len(x), 1] += x * g * (1 + min(pan, 0))
def tt(d): return np.arange(int(d * SR)) / SR
def mar(f, d=.7): q = tt(d); return (np.sin(2 * np.pi * f * q) + .25 * np.sin(2 * np.pi * 3.9 * f * q) * np.exp(-q * 18)) * np.exp(-q * 6) * np.minimum(q / .004, 1)
def bass(f): q = tt(.5); return np.sin(2 * np.pi * f * q) * np.exp(-q * 5) * np.minimum(q / .01, 1)
def pop(): q = tt(.12); return np.sin(2 * np.pi * (420 * q + 1500 * q * q)) * np.exp(-q * 28)
def ding(f=1320): q = tt(.7); return (np.sin(2 * np.pi * f * q) + .5 * np.sin(2 * np.pi * f * 1.5 * q)) * np.exp(-q * 8)
def thud(): q = tt(.45); return np.sin(2 * np.pi * (62 * q + 2 * (1 - np.exp(-q * 20)))) * np.exp(-q * 9)
def whoosh(): q = tt(.5); n = rng.standard_normal(len(q)); n = np.convolve(n, np.ones(24) / 24, "same"); return n * np.sin(np.pi * q / .5) ** 2
M = lambda m: 440 * 2 ** ((m - 69) / 12)
B = 60 / 104; CH = [(60, 64, 67, 72), (55, 62, 67, 71), (57, 64, 69, 72), (53, 60, 65, 69)]; PAT = (0, 2, 1, 3, 2, 1, 3, 2)
for n in range(int(total / (B / 2))):
    ch = CH[n // 8 % 4]; put(n * B / 2, mar(M(ch[PAT[n % 8]] + 12)), .085 if n % 2 == 0 else .055, .35 if n % 2 else -.35)
    if n % 4 == 0: put(n * B / 2, bass(M(ch[0] - 24 + (12 if ch[0] < 57 else 0))), .16)
C = [r["cues"] for r in rows]
for k in range(6): put(.05 + k * .22, pop(), .22, -.4 + k * .16)
for r in rows[1:]: put(r["start"] - .22, whoosh(), .5)
for i, k in ((0, 1), (1, 2), (1, 4), (2, 3), (4, 3), (5, 1), (6, 4), (7, 2), (7, 3), (7, 4), (8, 1), (9, 1), (9, 2)): put(C[i][k], ding(1320 if k % 2 else 1175), .16)
for i, k in ((0, 2), (3, 1), (6, 2), (8, 3), (8, 5)): put(C[i][k], thud(), .75)
for k in range(5): put(C[2][1] + k * .22, ding(1760 + 120 * k), .07); put(C[3][3] + k * .16, ding(1760 + 120 * k), .07)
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
