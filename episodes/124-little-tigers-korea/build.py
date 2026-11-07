"""ตอน 124 พยัคฆ์น้อย — สร้าง video/data.js (เวลาเปลี่ยนฉาก + ซับที่ซิงก์กับเสียง) และเขียนความยาวลง index.html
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
LABELS = ["บทนำ · พยัคฆ์น้อย", "ฉาก 01 · สงครามเกาหลี", "ฉาก 02 · เนินพอร์คช็อป", "ฉาก 03 · หลายคืนติดกัน", "ฉาก 04 · เนินไม่แตก", "ฉาก 05 · วัดกันที่ใจ"]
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


KW = dict(you=kw(0, "คุณรู้ไหม"), tiger=kw(0, "พยัคฆ์น้อย"), small=kw(0, "ตัวเล็กกว่า"), far=kw(0, "เกือบสี่พัน"), stood=kw(0, "ไม่มีใครถอย"), wait=kw(0, "รอฟัง"), year=kw(1, "ปีสองพัน"),
          un=kw(1, "สหประชาชาติ"), cold=kw(1, "ความหนาว"), y95=kw(2, "ปลายปี"), hill=kw(2, "พอร์คช็อป"), attack=kw(2, "ทหารจีน"), nights=kw(2, "หลายคืน"), shoot=kw(3, "ยิงต้าน"),
          grenade=kw(3, "ระเบิดมือ"), melee=kw(3, "ประชิดตัว"), back=kw(3, "ถอยกลับ"), held=kw(4, "ไม่แตก"), lt=kw(4, "ลิตเติล"), pt=kw(4, "หรือพยัคฆ์"), big=kw(5, "ตัวใหญ่"), heart=kw(5, "ที่ใจ"),
          q=kw(5, "ถ้าวันนี้"), cmt=kw(5, "บอกเรา"))
print(KW)
# จังหวะฟัน/ต่อย (ใช้ร่วมกันทั้งภาพและเสียง)
HITS = []
def seg(a, b, step, kind):
    t = a
    k = 0
    while t < b:
        HITS.append(dict(t=round(t + 0.06 * ((k * 7919) % 5 - 2), 3), kind=kind, side=(1 if k % 2 == 0 else -1), k=k)); t += step; k += 1
seg(0.5, KW["wait"] - 0.4, 0.34, "gun")
seg(KW["nights"] - 0.3, KW["held"] - 0.3, 0.24, "gun")
for x in (1.6, 4.2, 7.0): HITS.append(dict(t=x, kind="boom", side=-1, k=0))
for x in (KW["grenade"] + 0.3, KW["grenade"] + 1.1, KW["melee"] + 0.5, KW["back"]): HITS.append(dict(t=round(x, 3), kind="boom", side=1, k=0))
HITS.sort(key=lambda h: h["t"])
FIGHT = [[0, KW["wait"] - 0.15], [KW["nights"] - 0.5, KW["held"] - 0.1]]
print(len(HITS), "hits")
DATA = dict(KW=KW, HITS=HITS, FIGHT=FIGHT, TOTAL=TOTAL, SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, LABELS=LABELS, ENV=ENV)
(V / "data.js").write_text("window.D = " + json.dumps(DATA, ensure_ascii=False) + ";\n", encoding="utf-8")
html = (V / "index.html").read_text(encoding="utf-8")
html = re.sub(r'data-duration="[\d.]+"', f'data-duration="{TOTAL}"', html)
(V / "index.html").write_text(html, encoding="utf-8")
print("data.js ·", TOTAL, "วินาที")
for i in range(N):
    print(i + 1, SC[i], "→", SCE[i], len(CAPS[i]), "ซับ")
