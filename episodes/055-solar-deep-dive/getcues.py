"""เวลาเริ่มพูดของแต่ละท่อน -> cues.txt   python getcues.py ผลลัพธ์ElevenLabs.json ...
ฉากที่ ElevenLabs ส่งเวลาคำมาใช้ค่านั้น ฉากยาวที่ไม่ส่งมาให้ใช้ช่วงหยุดในเสียง + ความยาวข้อความ (พิมพ์ค่าคลาดเคลื่อนของวิธีนี้กับฉากที่รู้คำตอบไว้ตรวจ)"""
import json, re, subprocess, sys
import numpy as np
from make_expose import LINES, H
z = lambda s: re.sub(r"[\s|?]", "", s)
units = lambda s: len(re.sub(r"[\u0E31\u0E34-\u0E3A\u0E47-\u0E4E]", "", z(s)))

def pauses(i):
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(H / "voice" / f"{i + 1:02}.mp3"), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"]), "<f4")
    e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, "same"))[::80] + 1e-6)
    q = e < -36; out = []; a = None
    for k, v in enumerate(q):
        if v and a is None: a = k
        if not v and a is not None:
            if out and a * .005 - out[-1][0] < .06: d = out.pop()[1]; out.append((k * .005, d + (k - a) * .005))
            elif (k - a) * .005 >= .04: out.append((k * .005, (k - a) * .005))
            a = None
    return [p for p in out if p[0] > .3], len(x) / 16000

def align(i):
    segs = LINES[i][0].split("|"); c, end = pauses(i); u = [units(s) for s in segs]
    r = (end - .3 * len(segs)) / sum(u); n = len(segs)
    pts = [(0, 0)] + c + [(end, 0)]; best = {(0, 0): (0, None)}
    for k in range(1, n + 1):
        ex = u[k - 1] * r + .25
        for b in range(1, len(pts)):
            if (k == n) != (b == len(pts) - 1): continue
            o = [(best[k - 1, a][0] + ((pts[b][0] - pts[a][0] - ex) / (ex ** .5 * .35)) ** 2 - 9 * min(pts[b][1], .35), a) for a in range(b) if (k - 1, a) in best]
            if o: best[k, b] = min(o)
    b = len(pts) - 1; path = []
    for k in range(n, 0, -1): b = best[k, b][1]; path.append(round(pts[b][0], 2))
    return path[::-1]

if __name__ == "__main__":
    G = []
    for f in sys.argv[1:]:
        s = open(f, encoding="utf-8").read(); G += json.JSONDecoder().raw_decode(s[s.index("{"):])[0]["media"]
    res = []
    for i, (say, _) in enumerate(LINES):
        m = next((g for g in G if g.get("words") and z(g["prompt"]) == z(say)), None); g = align(i)
        if m:
            at = [w["start"] for w in m["words"] if w["type"] == "word" for ch in z(w["text"])]
            assert len(at) == len(z(say)); k, c = 0, []
            for seg in say.split("|"): c.append(round(at[k], 2)); k += len(z(seg))
            print(i + 1, "คลาดเคลื่อน", [round(a - b, 2) for a, b in zip(g, c)])
        else: c = g; print(i + 1, "จากช่วงหยุด", list(zip(say.split("|"), c)))
        res.append(c)
    (H / "cues.txt").write_text(json.dumps(res).replace("], [", "],\n["), encoding="utf-8")
