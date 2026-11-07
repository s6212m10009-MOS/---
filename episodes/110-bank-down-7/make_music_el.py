"""เพลงประกอบการเล่า (ElevenLabs Music, บรรเลงล้วน) -> video/audio_gm/music.wav
  C:\\ev\\Scripts\\python.exe make_music_el.py [--redo] [--prompt "..."]
เก็บต้นฉบับไว้ที่ video/audio_gm/music_el.mp3 · เพลงสังเคราะห์เดิมสำรองเป็น music_synth.wav
หลบเสียงพากย์อัตโนมัติ (ducking) จาก vo.wav ให้เสียงพากย์ชัด"""
import argparse, json, os, shutil, subprocess, wave
from pathlib import Path
import numpy as np
from elevenlabs import ElevenLabs

HERE = Path(__file__).resolve().parent
AUD = HERE / "video" / "audio_gm"
SR = 48000
for l in (HERE.parent.parent / ".env.local").read_text(encoding="utf-8-sig").splitlines():
    if "=" in l and not l.lstrip().startswith("#"):
        k, v = l.split("=", 1)
        os.environ[k.strip()] = v.strip().strip('"')

PROMPT = ("Instrumental background score for a Thai short video explainer about a bank system outage. "
          "Opens with 4 seconds of urgent tense pulsing synth and ticking percussion, then settles into a steady, "
          "curious, light modern underscore: soft plucked synths, gentle marimba, warm pads, light electronic beat around 100 BPM, "
          "background-friendly with lots of space for narration, no lead melody competing with voice. "
          "Final 6 seconds lift into a hopeful, reassuring resolution. No vocals.")

ap = argparse.ArgumentParser()
ap.add_argument("--redo", action="store_true")
ap.add_argument("--prompt", default=PROMPT)
a = ap.parse_args()
total = json.loads((HERE / "video" / "timing_gm.json").read_text(encoding="utf-8"))["total"]
src = AUD / "music_el.mp3"
if not src.exists() or a.redo:
    client = ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])
    print("แต่งเพลง", round(total + 1), "วินาที ...", flush=True)
    audio = client.music.compose(prompt=a.prompt, music_length_ms=int((total + 1) * 1000), force_instrumental=True)
    src.write_bytes(b"".join(audio))

if (AUD / "music.wav").exists() and not (AUD / "music_synth.wav").exists():
    shutil.copy(AUD / "music.wav", AUD / "music_synth.wav")


def pcm(p):
    return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(p), "-af", "loudnorm=I=-16:TP=-1.5",
                                                  "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]), dtype="<f4").astype(np.float64)


m = pcm(src)
n = int(SR * total)
m = np.pad(m, (0, max(0, n - len(m))))[:n]
vo = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(AUD / "vo.wav"), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]), dtype="<f4")
vo = np.pad(np.abs(vo), (0, max(0, n - len(vo))))[:n]
env = np.convolve(vo, np.ones(int(SR * .25)) / (SR * .25), mode="same")
talk = np.clip(env / (env.max() * .15), 0, 1)
talk = np.convolve(talk, np.ones(int(SR * .4)) / (SR * .4), mode="same")  # นุ่มขึ้น ไม่กระตุก
gain = 1.0 - 0.45 * talk  # ตอนพูด เพลงลดลง ~45%
t = np.arange(n) / SR
gain *= np.minimum(1, t / 0.15) * np.minimum(1, (total - t) / 1.5)
out = m * gain
out = out / max(np.abs(out).max(), 1e-9) * 0.8
with wave.open(str(AUD / "music.wav"), "wb") as w:
    w.setparams((1, 2, SR, 0, "NONE", "not compressed"))
    w.writeframes((out * 32767).astype("<i2").tobytes())
print("music.wav", round(total, 2), "s")
