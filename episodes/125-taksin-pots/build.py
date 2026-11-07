"""ตอน 125 พยัคฆ์น้อย — สร้าง video/data.js (เวลาเปลี่ยนฉาก + ซับที่ซิงก์กับเสียง) และเขียนความยาวลง index.html
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice_el.py)"""
import json, re, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
N = len(LINES)

body = (HERE / "script.md").read_text(encoding="utf-8").split("## ซับ", 1)[1]
rows = [re.sub(r"^\d+\.\s*", "", l).strip() for l in body.splitlines() if re.match(r"^\d+\.", l)]
assert len(rows) == N, len(rows)


def chunk(text, limit=22):
    parts, cur = [], ""
    for w in re.findall(r"\S*\[[^\]]*\]\S*|\S+", text):
        if cur and len(re.sub(r"[\[\]]", "", cur + " " + w)) > limit:
            parts.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        parts.append(cur)
    return parts


CAPS = [chunk(r) for r in rows]
SR = 16000


def envelope(wav):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.abs(np.frombuffer(raw, dtype="<f4"))
    win = int(SR * 0.03)
    return np.convolve(x, np.ones(win) / win, mode="same")


SYNC = []
for i, chunks in enumerate(CAPS):
    env = envelope(V / "audio_gm" / f"{i:02}_t.wav")
    voiced = np.where(env > env.max() * 0.08)[0]
    t0, t1 = voiced[0] / SR, voiced[-1] / SR
    w = [len(re.sub(r"[\s\[\]]", "", c)) for c in chunks]
    cuts, acc = [], 0
    for k in range(len(chunks) - 1):
        acc += w[k]
        t = t0 + (t1 - t0) * acc / sum(w)
        a, b = max(int((t - .4) * SR), int(t0 * SR)), min(int((t + .4) * SR), int(t1 * SR))
        cuts.append((a + int(np.argmin(env[a:b]))) / SR if b > a else t)
    starts = [t0] + cuts
    for k in range(1, len(starts)):
        starts[k] = max(starts[k], starts[k - 1] + .6)
    off = LINES[i]["start"]
    SYNC.append([[round(off + s, 2), round(off + (starts[k + 1] if k + 1 < len(starts) else t1 + .35), 2)] for k, s in enumerate(starts)])

SC = [0.0] + [round(LINES[i]["start"] - 0.25, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
LABELS = ["บทนำ · ทุบหม้อข้าว", "ฉาก 01 · ตีฝ่าวงล้อม", "ฉาก 02 · เมืองจันทบุรี", "ฉาก 03 · คำสั่งเย็นวันนั้น", "ฉาก 04 · ตีสาม", "ฉาก 05 · ไม่เหลือทางถอย"]
# ความดังเสียงพากย์ 30 fps สำหรับขยับปาก (0..1)
ev = envelope(V / "audio_gm" / "vo.wav")
hop = SR // 30
fr = ev[: len(ev) // hop * hop].reshape(-1, hop).mean(1)
fr = np.clip(fr / (np.percentile(fr[fr > fr.max() * 0.05], 90) + 1e-9), 0, 1.2)
ENV = [round(float(x), 2) for x in fr]
def kw(li, word, nth=0):
    ch = json.loads((V / "audio_gm" / f"{li:02}.json").read_text(encoding="utf-8"))
    txt = "".join(c["w"] for c in ch); k = -1
    for _ in range(nth + 1):
        k = txt.index(word, k + 1)
    return round(LINES[li]["start"] + ch[k]["t"] / timing["tempo"], 2)


KW = dict(eat=kw(0, "กินให้อิ่ม"), smash=kw(0, "ทุบหม้อ"), you=kw(0, "ถ้าคุณ"), meal=kw(0, "มื้อเดียว"), three=kw(0, "ตีสาม"), why=kw(0, "ทำไม"),
          year=kw(1, "ปีสองพัน"), ayut=kw(1, "กรุงศรี"), tak=kw(1, "พระยาตาก"), east=kw(1, "หัวเมือง"),
          chan=kw(2, "จันทบุรี"), gate=kw(2, "ปิดประตู"), few=kw(2, "น้อยกว่า"), food=kw(2, "เสบียง"),
          eve=kw(3, "เย็นวันนั้น"), eat2=kw(3, "กินข้าวให้อิ่ม"), smash2=kw(3, "ทุบหม้อ"), tonight=kw(3, "คืนนี้"), breakfast=kw(3, "ข้าวเช้า"), die=kw(3, "ตายด้วยกัน"),
          three2=kw(4, "ตีสาม"), eleph=kw(4, "ช้างพัง"), ram=kw(4, "พุ่งชน"), climb=kw(4, "ปีนกำแพง"), fallc=kw(4, "จันทบุรีแตก"), dawn=kw(4, "ฟ้าสาง"),
          ship=kw(5, "ต่อเรือ"), back=kw(5, "กู้กรุง"), noret=kw(5, "ไม่เหลือทางถอย"), win=kw(5, "ชนะ"), q=kw(5, "ถ้าเป็นคุณ"), cmt=kw(5, "พิมพ์"))
print(KW)
# จังหวะทุบหม้อ/ฟัน (ใช้ร่วมกันทั้งภาพและเสียง)
HITS = []
def seg(a, b, step, kind, p0=0):
    t, k = a, 0
    while t < b:
        HITS.append(dict(t=round(t + 0.05 * ((k * 7919) % 5 - 2), 3), kind=kind, side=(1 if k % 2 == 0 else -1), k=k, p=p0 + k)); t += step; k += 1
seg(0.15, KW["you"] - 0.1, 0.42, "pot0")              # ฮุก: หม้อ 0.. แตกทีละใบ
seg(KW["smash2"] + 0.15, KW["tonight"] - 0.2, 0.2, "pot")  # คำสั่ง: ทุบทุกใบ
seg(KW["ram"] + 1.0, KW["climb"] - 0.1, 0.34, "battle")    # สู้ที่ประตู
seg(KW["climb"] + 0.2, KW["fallc"] - 0.2, 0.42, "battle2") # สู้บนกำแพง
HITS.append(dict(t=round(KW["ram"] + 0.35, 3), kind="ram", side=1, k=0, p=0))
HITS = [h for h in HITS if h["kind"] not in ("pot0", "pot") or h["p"] < 20]
HITS.sort(key=lambda h: h["t"])
FIGHT = [[0, KW["you"] - 0.1], [KW["smash2"] - 0.1, KW["tonight"] - 0.1], [KW["eleph"] - 0.3, KW["fallc"] + 0.3]]
print(len(HITS), "hits", sum(1 for h in HITS if h["kind"] == "pot"), "pots")
DATA = dict(KW=KW, HITS=HITS, FIGHT=FIGHT, TOTAL=TOTAL, SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, LABELS=LABELS, ENV=ENV)
(V / "data.js").write_text("window.D = " + json.dumps(DATA, ensure_ascii=False) + ";\n", encoding="utf-8")
html = (V / "index.html").read_text(encoding="utf-8")
html = re.sub(r'data-duration="[\d.]+"', f'data-duration="{TOTAL}"', html)
(V / "index.html").write_text(html, encoding="utf-8")
print("data.js ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i], len(CAPS[i]), "ซับ")
