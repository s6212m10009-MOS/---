"""จับเวลาซับแบบประมาณ (ยังไม่มีเสียงพากย์) -> video/timing.json ที่มี "estimated": true
ใช้ทำภาพ/พรีวิวไปก่อน พอได้เสียงจริงให้รันสคริปต์พากย์ ซึ่งจะเขียน timing.json ทับด้วยเวลาจริง
  python make_timing_estimate.py [--cps 13.5]"""
import argparse, json, re
from pathlib import Path
from lines import TTS, CAPS

HERE = Path(__file__).resolve().parent
GAP, LEAD, TAIL = 0.28, 0.35, 2.0
ap = argparse.ArgumentParser()
ap.add_argument("--cps", type=float, default=13.5, help="ตัวอักษรต่อวินาที (ElevenLabs Duang 1.12x ≈ 13.5)")
a = ap.parse_args()
THAI = re.compile(r"[\u0E00-\u0E7F]+")


def chunk_starts(text, chunks):  # เหมือนใน make_voice_eleven.py
    pos, out, prev_end = 0, [], 0
    for k, c in enumerate(chunks):
        plain = re.sub(r"[\[\]]", "", c).strip()
        runs = THAI.findall(plain)
        if k == 0:
            start = 0
        elif not THAI.match(plain):
            start = prev_end
        else:
            start = text.find(runs[0], pos)
            assert start >= 0, (c, text[pos:])
        last = text.find(runs[-1], max(start, pos))
        assert last >= 0, (c, runs[-1])
        prev_end = pos = last + len(runs[-1])
        out.append(start)
    return out


t, lines = LEAD, []
for i, text in enumerate(TTS):
    d = len(text) / a.cps
    st = [round(t + s / a.cps, 3) for s in chunk_starts(text, CAPS[i])]
    caps = [[st[k], st[k + 1] if k + 1 < len(st) else round(t + d + .25, 3)] for k in range(len(st))]
    lines.append({"n": i + 1, "text": text, "start": round(t, 3), "end": round(t + d, 3), "caps": caps})
    t += d + GAP
total = round(lines[-1]["end"] + TAIL, 2)
(HERE / "video" / "timing.json").write_text(json.dumps({"total": total, "estimated": True, "lines": lines}, ensure_ascii=False, indent=1), encoding="utf-8")
print("ประมาณการ", total, "วินาที")
