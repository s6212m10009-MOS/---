"""สร้าง video/index.html ตอน 064 (น้ำประปาหยุด 3 วัน) — ภาพฮุกจาก Gemini + ถังแบ่งน้ำ 4 ก้อน + ซับตามเวลาตัวอักษรจริง
  python build.py  (ต้องมี video/timing_gm.json, video/audio_gm/NN.json, vo.wav, sfx.wav)"""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L = T["total"], T["lines"]
N = len(L)
SC = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]

# ---------- ซับ: ตัดตามช่องว่าง รวมเป็นท่อน <= 22 ตัวอักษร เวลาจากตัวอักษรจริง ----------
CAPS = []
for i, ln in enumerate(L):
    chars = json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8"))
    text = ln["text"]
    assert len(chars) == len(text), (i, len(chars), len(text))
    words, pos = [], 0
    for w in text.split(" "):
        words.append((w, pos))
        pos += len(w) + 1
    chunks, cur = [], None
    for w, p in words:
        if cur and len(cur[0]) + len(w) <= 22:
            cur = (cur[0] + " " + w, cur[1], p + len(w) - 1)
        else:
            if cur:
                chunks.append(cur)
            cur = (w, p, p + len(w) - 1)
    chunks.append(cur)
    off = ln["start"]
    out = []
    for k, (s, a, b) in enumerate(chunks):
        t0 = off + chars[a]["t"]
        t1 = off + (chars[chunks[k + 1][1]]["t"] if k + 1 < len(chunks) else chars[b]["t"] + chars[b]["d"] + 0.2)
        out.append([re.sub(r"(\S*ลิตร\S*)", r"<y>\1</y>", s), round(t0, 2), round(t1, 2)])
    CAPS.append(out)

TAGS = ["ประปาหยุด <r>3 วัน</r>", "น้ำ <r>25 ลิตร</r> แบ่ง 4 ก้อน", "1 · <r>น้ำดื่ม</r>", "2 · <r>ทำอาหาร</r>", "3 · <r>ล้างแผล</r>",
        "4 · <r>ห้องน้ำ</r>", "ลำดับ <r>ความสำคัญ</r>", "บ้านคุณ · <r>มีกี่ลิตร?</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))

SEG = [("ดื่ม", 6, "#4cc3ff"), ("อาหาร", 3, "#ffd23f"), ("แผล", 1, "#1f9d55"), ("ห้องน้ำ", 15, "#9a7bff")]
seg_html = "".join(f'<div class="seg" id="seg{k}" style="flex:{v};background:{c}"><b>{v}</b><small>{n}</small></div>' for k, (n, v, c) in enumerate(SEG))

CARDS = [
    None,
    '<div class="big"><y>25</y> ลิตร</div><div class="sub">ต่อคน · 3 วัน</div><div class="note">ขั้นต่ำสากล ≈ 12 ลิตร (CDC)</div>',
    '<div class="big"><y>6</y> ลิตร</div><div class="sub">น้ำดื่ม · วันละ 2 ลิตร</div><div class="note">แยกขวด ปิดฝา ห้ามใช้อย่างอื่น</div>',
    '<div class="big"><y>3</y> ลิตร</div><div class="sub">ทำอาหาร · วันละ 1 ลิตร</div><div class="note">ใช้จานกระดาษ ลดการล้าง</div>',
    '<div class="big"><y>1</y> ลิตร</div><div class="sub">ล้างแผล + ล้างมือ</div><div class="note">รอเลือดหยุด → ราดน้ำสะอาดเบาๆ</div>',
    '<div class="big"><y>15</y> ลิตร</div><div class="sub">ห้องน้ำ · ที่เหลือ</div><div class="note">ราดเฉพาะเวลาจำเป็น</div>',
    '<div class="rank"><div><i>1</i>น้ำดื่ม</div><div><i>2</i>ล้างแผล</div><div><i>3</i>ทำอาหาร</div><div><i>4</i>ห้องน้ำ</div></div>',
    '<div class="big" style="font-size:150px"><y>กี่ลิตร?</y></div><div class="sub">บ้านคุณมีน้ำสำรอง</div><div class="note">คอมเมนต์บอกกัน · ข้อมูลทั่วไป</div>',
]
cards_html = "\n".join(f'<div id="c{i}" class="card">{c}</div>' for i, c in enumerate(CARDS) if c)

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, TOTAL=TOTAL)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%TAGS%%": tags_html, "%%SEGS%%": seg_html, "%%CARDS%%": cards_html,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
