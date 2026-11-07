"""พากย์ EP.056 ด้วย ElevenLabs (Duang, eleven_v3) ทีละบรรทัด -> story01/audio/th/lines/NN.wav (16-bit mono) + raw/NN.json (เวลาตัวอักษร)
บทอ่านจาก script.md บรรทัดรูปแบบ  N. "ข้อความ" — ...   รันด้วย C:\ev\Scripts\python.exe make_voice_el.py [--redo 3 5]
คีย์อ่านจาก ../../.env.local ไม่พิมพ์ออกหน้าจอ"""
import argparse, base64, json, os, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from elevenlabs import ElevenLabs, VoiceSettings

HERE = Path(__file__).resolve().parent
OUT = HERE / "story01" / "audio" / "th"
SR = 44100
sys.stdout.reconfigure(encoding="utf-8")
for l in (HERE.parent.parent / ".env.local").read_text(encoding="utf-8-sig").splitlines():
    if "=" in l and not l.lstrip().startswith("#"):
        k, v = l.split("=", 1); os.environ[k.strip()] = v.strip().strip('"')
ap = argparse.ArgumentParser()
ap.add_argument("--redo", type=int, nargs="*", default=[])
a = ap.parse_args()
TAGS = ["[dramatic]", "[serious]", "[serious]", "[serious]", "[dramatic]", "[serious]", "[serious]", "[serious]", "[dramatic]"]
texts = [m.group(1) for l in (HERE / "script.md").read_text(encoding="utf-8").splitlines() if (m := re.match(r'^\d\. "(.+?)"', l))]
assert len(texts) == 9, len(texts)
client = ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])
for i, text in enumerate(texts):
    mp3, js, wav = OUT / "raw" / f"{i+1:02}.mp3", OUT / "raw" / f"{i+1:02}.json", OUT / "lines" / f"{i+1:02}.wav"
    if not mp3.exists() or (i + 1) in a.redo:
        print(f"TTS {i+1}: {len(text)} ตัวอักษร", flush=True)
        r = client.text_to_speech.convert_with_timestamps(
            voice_id="jucSqawHKM1rUNf78oZQ", model_id="eleven_v3", output_format="mp3_44100_128",
            text=f"{TAGS[i]} {text}", voice_settings=VoiceSettings(stability=0.0, similarity_boost=0.8))
        mp3.write_bytes(base64.b64decode(r.audio_base_64))
        al, chars, depth = r.alignment, [], 0
        for c, s, e in zip(al.characters, al.character_start_times_seconds, al.character_end_times_seconds):
            if c == "[": depth += 1
            elif c == "]": depth -= 1
            elif depth == 0: chars.append({"t": round(s, 3), "d": round(e - s, 3), "w": c})
        js.write_text(json.dumps(chars, ensure_ascii=False), encoding="utf-8")
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(mp3), "-af", "loudnorm=I=-16:TP=-1.5:LRA=8", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.frombuffer(raw, dtype="<f4")
    with wave.open(str(wav), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        w.writeframes((np.clip(x, -.98, .98) * 32767).astype("<i2").tobytes())
    print(f"{i+1}: {len(x)/SR:.1f}s")
