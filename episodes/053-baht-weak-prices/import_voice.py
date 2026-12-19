"""นำเข้าเสียงพากย์ที่สร้างเองนอกเครื่อง (เช่น Google AI Studio) -> video/audio_el/NN_t.wav, vo.wav, video/timing.json
รับได้ 2 แบบ: 6 ไฟล์ (หนึ่งไฟล์ต่อหนึ่งบรรทัด เรียงตามชื่อ) หรือไฟล์เดียวที่พูดครบ 6 บรรทัด (ตัดแบ่งที่ช่วงเงียบยาวที่สุด 5 ช่วง)
เวลาซับแต่ละท่อน: แบ่งช่วงที่มีเสียงตามสัดส่วนจำนวนตัวอักษรใน TTS แล้วขยับไปหาจุดเสียงเบาที่ใกล้ที่สุด
  python import_voice.py ไฟล์1.wav ... ไฟล์6.wav [--tempo 1.25]
  python import_voice.py ไฟล์รวม.wav [--tempo 1.25]"""
import argparse, json, re, subprocess, sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lines import TTS, CAPS  # noqa: E402

AUD = HERE / "video" / "audio_el"
SR = 44100
GAP, LEAD, TAIL = 0.28, 0.35, 2.0
THAI = re.compile(r"[\u0E00-\u0E7F]+")

ap = argparse.ArgumentParser()
ap.add_argument("files", nargs="+")
ap.add_argument("--tempo", type=float, default=1.25)
a = ap.parse_args()
sys.stdout.reconfigure(encoding="utf-8")
AUD.mkdir(parents=True, exist_ok=True)


def decode(path, tempo=1.0):
    af = ["-af", f"atempo={tempo}"] if tempo != 1.0 else []
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), *af, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, dtype="<f4").astype(np.float64)


def envelope(x, win=0.03):
    w = max(1, int(SR * win))
    return np.convolve(np.abs(x), np.ones(w) / w, mode="same")


def trim(x, pad=0.06):
    env = envelope(x)
    v = np.where(env > env.max() * 0.05)[0]
    if len(v) == 0:
        return x
    s, e = max(0, v[0] - int(pad * SR)), min(len(x), v[-1] + int(pad * SR))
    return x[s:e]


def split_one(x, n):
    """ตัดไฟล์รวมเป็น n ท่อน ที่ช่วงเงียบยาวที่สุด n-1 ช่วง"""
    env = envelope(x, 0.05)
    quiet = env < env.max() * 0.03
    runs, k = [], 0
    while k < len(quiet):
        if quiet[k]:
            j = k
            while j < len(quiet) and quiet[j]:
                j += 1
            if k > 0 and j < len(quiet):
                runs.append((j - k, (k + j) // 2))
            k = j
        else:
            k += 1
    if len(runs) < n - 1:
        sys.exit(f"หาช่วงเงียบได้แค่ {len(runs)} ช่วง ตัดเป็น {n} บรรทัดไม่ได้ ส่งเป็นไฟล์แยกบรรทัดดีกว่า")
    cuts = sorted(c for _, c in sorted(runs, reverse=True)[: n - 1])
    print("ตัดที่วินาที", [round(c / SR, 2) for c in cuts])
    return np.split(x, cuts)


def chunk_char_starts(text, chunks):  # ตำแหน่งตัวอักษรที่แต่ละท่อนซับเริ่ม (เหมือน make_voice_eleven.py)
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


def spoken_len(s):  # นับเฉพาะตัวอักษรที่ออกเสียง (ไม่นับช่องว่าง/เครื่องหมาย)
    return len(re.sub(r"[\s!?,.]", "", s))


if len(a.files) == 1:
    parts = split_one(decode(a.files[0], a.tempo), len(TTS))
elif len(a.files) == len(TTS):
    parts = [decode(f, a.tempo) for f in sorted(a.files)]
    print("ลำดับไฟล์:", [Path(f).name for f in sorted(a.files)])
else:
    sys.exit(f"ต้องมี 1 ไฟล์ หรือ {len(TTS)} ไฟล์ (ได้ {len(a.files)})")

t, timing, clips = LEAD, [], []
for i, (text, x) in enumerate(zip(TTS, parts)):
    x = trim(x)
    with wave.open(str(AUD / f"{i:02}_t.wav"), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -.98, .98) * 32767).astype("<i2").tobytes())
    d = len(x) / SR
    env = envelope(x)
    starts_c = chunk_char_starts(text, CAPS[i])
    total_c = spoken_len(text)
    rel = [spoken_len(text[:s]) / total_c for s in starts_c]
    st = []
    for k, r in enumerate(rel):
        if k == 0:
            st.append(0.0); continue
        guess = r * d
        lo, hi = max(int((guess - .35) * SR), 0), min(int((guess + .35) * SR), len(env) - 1)
        s = (lo + int(np.argmin(env[lo:hi]))) / SR if hi > lo else guess
        st.append(max(s, st[-1] + .45))
    caps = [[round(t + st[k], 3), round(t + (st[k + 1] if k + 1 < len(st) else d + .25), 3)] for k in range(len(st))]
    timing.append({"n": i + 1, "text": text, "start": round(t, 3), "end": round(t + d, 3), "caps": caps})
    clips.append((t, x))
    t += d + GAP

total = round(timing[-1]["end"] + TAIL, 2)
n = int(SR * total) + 1
sp = np.zeros(n)
for at, x in clips:
    k = int(at * SR)
    sp[k:k + len(x)] += x[: n - k]
sp = sp / max(np.abs(sp).max(), 1e-9) * .89
with wave.open(str(AUD / "vo.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((sp * 32767).astype("<i2").tobytes())
(HERE / "video" / "timing.json").write_text(json.dumps({"total": total, "lines": timing}, ensure_ascii=False, indent=1), encoding="utf-8")
for e in timing:
    print(f"{e['n']}: {e['start']:6.2f}-{e['end']:6.2f}")
print("total", total, "· ต่อไป: python build.py && python render.py --events-only && python make_sfx.py && python render.py && python make_cover.py")
