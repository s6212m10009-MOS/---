"""พากย์ตอน 053 ด้วย ElevenLabs (with-timestamps) -> video/audio_el/NN.mp3, NN.json, NN_t.wav, vo.wav, video/timing.json
คีย์: ELEVENLABS_API_KEY จาก .env.local (หรือพร็อกซีใส่ให้)
  python make_voice_eleven.py [--voice jucSqawHKM1rUNf78oZQ] [--model eleven_v3] [--tempo 1.12]
ไฟล์ NN.mp3 ที่มีอยู่แล้วจะไม่สร้างซ้ำ (ไม่เสียเครดิตซ้ำ) ลบไฟล์นั้นถ้าอยากพากย์บรรทัดนั้นใหม่"""
import argparse, base64, json, os, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lines import TTS, CAPS  # noqa: E402

AUD = HERE / "video" / "audio_el"
SR = 44100
GAP, LEAD, TAIL = 0.28, 0.35, 2.0

ap = argparse.ArgumentParser()
ap.add_argument("--voice", default="jucSqawHKM1rUNf78oZQ")  # Duang - Deep, Engaging Storyteller (th, ชาย)
ap.add_argument("--model", default="eleven_v3")
ap.add_argument("--tempo", type=float, default=1.12)
a = ap.parse_args()
sys.stdout.reconfigure(encoding="utf-8")
AUD.mkdir(parents=True, exist_ok=True)
try:
    from dotenv import load_dotenv
    load_dotenv(HERE.parent.parent / ".env.local")
except ImportError:
    pass
KEY = os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")


def synth(i, text):
    mp3, js = AUD / f"{i:02}.mp3", AUD / f"{i:02}.json"
    if mp3.exists() and js.exists():
        return json.loads(js.read_text(encoding="utf-8"))
    print("TTS", i, len(text), "ตัวอักษร", flush=True)
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{a.voice}/with-timestamps?output_format=mp3_44100_128",
        headers={"xi-api-key": KEY, "Content-Type": "application/json"},
        json={"text": text, "model_id": a.model, "language_code": "th",
              "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}},
        timeout=300)
    r.raise_for_status()
    d = r.json()
    mp3.write_bytes(base64.b64decode(d["audio_base64"]))
    al = d.get("normalized_alignment") or d["alignment"]
    js.write_text(json.dumps(al, ensure_ascii=False), encoding="utf-8")
    return al


def decode(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, dtype="<f4").astype(np.float64)


THAI = re.compile(r"[\u0E00-\u0E7F]+")


def chunk_starts(text, chunks):
    """หาตำแหน่งตัวอักษรใน TTS ที่ท่อนซับแต่ละท่อนเริ่มพูด"""
    pos, out, prev_end = 0, [], 0
    for k, c in enumerate(chunks):
        plain = re.sub(r"[\[\]]", "", c).strip()
        runs = THAI.findall(plain)
        if k == 0:
            start = 0
        elif not THAI.match(plain):  # ท่อนขึ้นต้นด้วยตัวเลข: เริ่มต่อจากท่อนก่อน
            start = prev_end
        else:
            start = text.find(runs[0], pos)
            assert start >= 0, (c, text[pos:])
        last = text.find(runs[-1], max(start, pos))
        assert last >= 0, (c, runs[-1])
        prev_end = pos = last + len(runs[-1])
        out.append(start)
    return out


t, timing, clips = LEAD, [], []
for i, text in enumerate(TTS):
    al = synth(i, text)
    src = AUD / f"{i:02}_t.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(AUD / f"{i:02}.mp3"), "-af", f"atempo={a.tempo}",
                    "-ar", str(SR), "-ac", "1", str(src)], check=True)
    x = decode(src)
    d = len(x) / SR
    chars, cst, cen = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    joined = "".join(chars)
    starts = chunk_starts(joined, CAPS[i])
    st = [round(t + cst[s] / a.tempo, 3) for s in starts]
    voiced_end = round(t + max(cen) / a.tempo, 3)
    caps = [[st[k], st[k + 1] if k + 1 < len(st) else voiced_end + .25] for k in range(len(st))]
    timing.append({"n": i + 1, "text": text, "start": round(t, 3), "end": round(t + d, 3), "caps": caps})
    clips.append((t, x))
    t += d + GAP
total = round(timing[-1]["end"] + TAIL, 2)
n = int(SR * total) + 1
sp = np.zeros(n)
for at, x in clips:
    k = int(at * SR)
    sp[k:k + len(x)] += x[: n - k]
peak = np.abs(sp).max()
sp = sp / peak * 0.89 if peak > 0 else sp
with wave.open(str(AUD / "vo.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((sp * 32767).astype("<i2").tobytes())
(HERE / "video" / "timing.json").write_text(json.dumps({"total": total, "lines": timing}, ensure_ascii=False, indent=1), encoding="utf-8")
for e in timing:
    print(f"{e['n']}: {e['start']:6.2f}-{e['end']:6.2f}  caps {[c[0] for c in e['caps']]}")
print("total", total)
