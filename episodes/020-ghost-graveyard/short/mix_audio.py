"""รวม voice.wav + sfx.wav -> mix.wav (-14 LUFS) เสียงประกอบหรี่ลงเองตอนมีเสียงพูด: python mix_audio.py [mix.wav]"""
import subprocess, sys
G = ("[0]loudnorm=I=-16:TP=-2,aresample=48000,asplit[v][k];[1]volume=0.55[s];"
     "[s][k]sidechaincompress=threshold=0.05:ratio=3:attack=15:release=350[d];[v]aformat=channel_layouts=stereo[v2];"
     "[v2][d]amix=2:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "voice.wav", "-i", "sfx.wav", "-filter_complex", G, "-map", "[a]",
                sys.argv[1] if len(sys.argv) > 1 else "mix.wav"], check=True)
