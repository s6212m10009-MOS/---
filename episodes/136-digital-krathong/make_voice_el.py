"""พากย์ script.md ด้วย ElevenLabs ทีละบรรทัด พร้อมเวลาต่อตัวอักษร (ไม่ต้องใช้ whisper)
ผลลัพธ์รูปแบบเดียวกับ make_voice_gemini.py เพื่อให้ build.py ของ ep.052 ใช้ต่อได้:
  video/audio_gm/NN.mp3 (ต้นฉบับ), NN.json (เวลาตัวอักษร), NN_t.wav, vo.wav, video/timing_gm.json
คีย์อ่านจาก ../../.env.local ไม่พิมพ์ออกหน้าจอ  รันด้วย C:\\ev\\Scripts\\python.exe
  C:\\ev\\Scripts\\python.exe make_voice_el.py [--voice-id jucSqawHKM1rUNf78oZQ] [--tempo 1.0] [--redo 3]
"""
import argparse, base64, json, os, subprocess, sys, wave
from pathlib import Path
import numpy as np
from elevenlabs import ElevenLabs, VoiceSettings

HERE = Path(__file__).resolve().parent
AUD = HERE / "video" / "audio_gm"
SR, GAP, LEAD, TAIL = 48000, 0.38, 0.30, 1.6  # ep.134: เสียงเริ่มเร็ว (ฮุคต้องติดตั้งแต่วิแรก)
sys.stdout.reconfigure(encoding="utf-8")

for l in (HERE.parent.parent / ".env.local").read_text(encoding="utf-8-sig").splitlines():
    if "=" in l and not l.lstrip().startswith("#"):
        k, v = l.split("=", 1)
        os.environ[k.strip()] = v.strip().strip('"')

ap = argparse.ArgumentParser()
ap.add_argument("--voice-id", default="jucSqawHKM1rUNf78oZQ")  # Duang โทนเล่าเรื่องจริงจัง
ap.add_argument("--model", default="eleven_v3")
ap.add_argument("--tempo", type=float, default=1.0)
ap.add_argument("--stability", type=float, default=0.5, help="v3: 0=Creative 0.5=Natural 1=Robust")
ap.add_argument("--plain", action="store_true", help="ไม่ใส่แท็กอารมณ์")
ap.add_argument("--redo", type=int, nargs="*", default=[], help="สร้างบรรทัดนี้ใหม่ (นับจาก 1)")
a = ap.parse_args()
# แท็กอารมณ์ eleven_v3 ต่อบรรทัด (ผู้ใช้เลือกแบบดราม่า 2026-11-08) ตัดออกจากเวลาตัวอักษรใน NN.json
TAGS = ["[curious, intriguing]", "[sincere, curious]", "[warm storytelling]", "[warm, a little sad]", "[gentle storytelling]", "[quiet, suspenseful]", "[revealing, serious]", "[reflective, bittersweet]", "[warm, sincere]", "[friendly, inviting]"]  # ep.136

body = (HERE / "script.md").read_text(encoding="utf-8").split("## เช็กฮุค", 1)[0]  # ep.134: บรรทัด "> " ในแต่ละฉาก
texts = [l[2:].strip() for l in body.splitlines() if l.startswith("> ")]
AUD.mkdir(parents=True, exist_ok=True)
client = ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])


def decode(p):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(p), "-af", "loudnorm=I=-16:TP=-1.5:LRA=8",
                                   "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, dtype="<f4").astype(np.float64)


def write_wav(p, x):
    with wave.open(str(p), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -.98, .98) * 32767).astype("<i2").tobytes())


prev = []
for i, text in enumerate(texts):
    mp3, js = AUD / f"{i:02}.mp3", AUD / f"{i:02}.json"
    if not mp3.exists() or (i + 1) in a.redo:
        print(f"TTS {i+1}: {len(text)} ตัวอักษร", flush=True)
        r = client.text_to_speech.convert_with_timestamps(
            voice_id=a.voice_id, model_id=a.model, output_format="mp3_44100_128",
            text=text if a.plain or i >= len(TAGS) else f"{TAGS[i]} {text}",
            voice_settings=VoiceSettings(stability=a.stability, similarity_boost=0.8),
            **({} if a.model == "eleven_v3" else {"previous_text": " ".join(prev[-1:]) or None}))
        mp3.write_bytes(base64.b64decode(r.audio_base_64))
        al = r.alignment
        chars, depth = [], 0
        for c, s, e in zip(al.characters, al.character_start_times_seconds, al.character_end_times_seconds):
            if c == "[":
                depth += 1
            elif c == "]":
                depth -= 1
            elif depth == 0:
                chars.append({"t": round(s, 3), "d": round(e - s, 3), "w": c})
        while chars and chars[0]["w"] == " ":
            chars.pop(0)
        js.write_text(json.dumps(chars, ensure_ascii=False), encoding="utf-8")
    prev.append(text)

t, timing, clips, trims = LEAD, [], [], []
for i, text in enumerate(texts):
    x = decode(AUD / f"{i:02}.mp3")
    if a.tempo != 1.0:
        tmp = AUD / f"{i:02}_raw.wav"
        write_wav(tmp, x)
        x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(tmp), "-af", f"atempo={a.tempo}",
                                                   "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]), dtype="<f4").astype(np.float64)
    lvl = np.convolve(np.abs(x), np.ones(480) / 480, mode="same")  # ตัดเงียบหัวบรรทัด (v3 ชอบเว้นหายใจก่อนพูด ~1.4 วิ)
    k0 = max(0, int(np.argmax(lvl > lvl.max() * 0.05)) - int(SR * 0.04))
    k1 = len(x) - int(np.argmax(lvl[::-1] > lvl.max() * 0.05)) + int(SR * 0.25)  # ตัดเงียบท้ายบรรทัด (v3 บางทีค้าง 2-3 วิ)
    x = x[k0:min(len(x), k1)]
    trims.append(round(k0 / SR, 3))
    write_wav(AUD / f"{i:02}_t.wav", x)
    d = len(x) / SR
    timing.append({"n": i + 1, "text": text, "start": round(t, 3), "end": round(t + d, 3), "trim": trims[-1]})
    clips.append((t, x))
    t += d + GAP
total = round(timing[-1]["end"] + TAIL, 2)
sp = np.zeros(int(SR * total) + 1)
for at, x in clips:
    k = int(at * SR)
    sp[k:k + len(x)] += x[: len(sp) - k]
write_wav(AUD / "vo.wav", sp)
(HERE / "video" / "timing_gm.json").write_text(json.dumps({"total": total, "tempo": a.tempo, "voice": a.voice_id, "model": a.model,
                                                           "lines": timing}, ensure_ascii=False, indent=1), encoding="utf-8")
for e in timing:
    print(f"{e['n']}: {e['start']:6.2f}-{e['end']:6.2f}  ({e['end']-e['start']:.1f}s)")
print("total", total)
