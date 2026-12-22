"""พากย์ตอน 052 -> audio/NN_t.wav, audio/vo.wav, timing.json
  python make_voice_gemini.py --draft     # ยังไม่มีเสียง: ประมาณเวลาจากจำนวนตัวอักษร (ทำภาพ/ซับก่อนได้)
  python make_voice_gemini.py             # พากย์จริงด้วย Gemini ทีละบรรทัด (8 คำขอ) เร่ง 1.25 เท่า
คีย์: ใช้ GEMINI_API_KEY ถ้ามี · บนคลาวด์ที่ proxy ใส่คีย์ให้เอง ไม่ต้องตั้งอะไร"""
import argparse, base64, json, os, re, subprocess, sys, time, urllib.error, urllib.request, wave
from pathlib import Path
import numpy as np
from lines import TTS, CAPS

HERE = Path(__file__).resolve().parent
AUD = HERE / "audio"
SR, GAP, LEAD, TAIL = 48000, 0.28, 0.2, 1.7
MODEL, VOICE = "gemini-3.8-flash-tts", "Sadaltager"
STYLE = "เล่าเรื่องสารคดีน่าติดตาม น้ำเสียงลึกลับนิดๆ จังหวะกระชับ ชัดถ้อยชัดคำ"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"


def synth(text, path):
    body = {"contents": [{"role": "user", "parts": [{"text": text, "speech_metadata": {"style": STYLE}}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"voice": VOICE}}}}
    for k in range(5):
        req = urllib.request.Request(URL, json.dumps(body).encode(), {
            "Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "set-by-proxy")})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180))
            part = r["candidates"][0]["content"]["parts"][0]["inlineData"]
            data = base64.b64decode(part["data"])
            if data[:4] == b"RIFF":
                path.write_bytes(data)
            else:  # PCM ดิบ
                m = re.search(r"rate=(\d+)", part.get("mimeType", ""))
                with wave.open(str(path), "wb") as w:
                    w.setparams((1, 2, int(m[1]) if m else 24000, 0, "NONE", "not compressed"))
                    w.writeframes(data)
            return
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")
            if e.code != 429 and e.code < 500 or "PerDay" in msg:
                sys.exit(f"Gemini ตอบ {e.code}: {msg[:400]}")
            print("รอโควตา", 25 * (k + 1), "วินาที", flush=True)
            time.sleep(25 * (k + 1))
    sys.exit("สร้างเสียงไม่สำเร็จ")


def load(src, tempo):
    af = f"silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={tempo},loudnorm=I=-16:TP=-1.5:LRA=8"
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(src), "-af", af, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, dtype="<f4").astype(float)


def save(path, x):
    with wave.open(str(path), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -.98, .98) * 32767).astype("<i2").tobytes())


def chunk_starts(x, chunks, d):
    """เวลาเริ่มของแต่ละท่อนซับ: แบ่งตามจำนวนตัวอักษร แล้วขยับไปจุดที่เสียงเงียบที่สุดใกล้ๆ"""
    w = [len(re.sub(r"[\s\[\]]", "", c[0])) + 2 for c in chunks]
    out, acc = [0.0], 0
    env = None if x is None else np.convolve(np.abs(x), np.ones(1440) / 1440, mode="same")
    for k in range(len(chunks) - 1):
        acc += w[k]
        t = d * acc / sum(w)
        if env is not None:
            a, b = int(max(t - .4, 0) * SR), int(min(t + .4, d) * SR)
            t = (a + int(np.argmin(env[a:b]))) / SR
        out.append(max(t, out[-1] + .45))
    return out


ap = argparse.ArgumentParser()
ap.add_argument("--draft", action="store_true")
ap.add_argument("--redo", type=int, nargs="*", default=[])
ap.add_argument("--tempo", type=float, default=1.25)
a = ap.parse_args()
AUD.mkdir(exist_ok=True)
t, rows, clips = LEAD, [], []
for i, text in enumerate(TTS):
    x = None
    if a.draft:
        n = sum(len(re.sub(r"[\s\[\]]", "", c[0])) for c in CAPS[i])
        d = max(2.6, n / 13 + .35 * len(CAPS[i]))
    else:
        src = AUD / f"{i:02}.wav"
        if i in a.redo or not src.exists():
            print("TTS", i, flush=True)
            synth(text, src)
        x = load(src, a.tempo)
        save(AUD / f"{i:02}_t.wav", x)
        d = len(x) / SR
        clips.append((t, x))
    rows.append({"start": round(t, 3), "end": round(t + d, 3), "chunks": [round(t + s, 3) for s in chunk_starts(x, CAPS[i], d)]})
    t += d + GAP
total = round(rows[-1]["end"] + TAIL, 2)
if clips:
    vo = np.zeros(int(SR * total) + 1)
    for at, x in clips:
        k = int(at * SR)
        vo[k:k + len(x)] += x[:len(vo) - k]
    save(AUD / "vo.wav", vo)
else:
    (AUD / "vo.wav").unlink(missing_ok=True)
(HERE / "timing.json").write_text(json.dumps({"total": total, "voice": bool(clips), "lines": rows}, indent=1))
for r in rows:
    print(r)
print("total", total)
