"""ทำเสียงพากย์จากเว็บ Google AI Studio แบบกึ่งอัตโนมัติ ใช้ได้กับทุกตอน ไม่ต้องมี API key

  python auto_voice.py 051              # ใส่เลขตอน หรือโฟลเดอร์ตอน
  python auto_voice.py 051 --dry-run    # ดูบทที่จะพากย์อย่างเดียว
  python auto_voice.py 051 --file a.wav # ใช้ไฟล์ที่โหลดไว้แล้ว (หลายชุดใส่หลายไฟล์ตามลำดับ)
  python auto_voice.py 051 --redo       # ไม่ชอบเสียงเดิม ขอโหลดใหม่

โปรแกรมทำให้: อ่านบท -> คัดลอกบทลงคลิปบอร์ด -> เปิดเว็บ -> รอไฟล์ใหม่ใน Downloads -> ตัดเป็นบรรทัด -> จับเวลา
คุณทำเอง:     ล็อกอินเว็บไว้ เลือกเสียง วางบท กด Run แล้วกดดาวน์โหลด

บทมาจาก lines.py (ตัวแปร TTS), script.md หรือ narration-th.txt ตามลำดับ
ผลลัพธ์ชื่อเดิมที่ build.py ใช้: video/audio_gm/NN.wav, NN_t.wav, vo.wav และ video/timing_gm.json
พร้อมซับแยกบรรทัด video/audio_gm/vo.srt
"""

import argparse
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import time
import wave
import webbrowser
from pathlib import Path

import numpy as np

import make_voice_gemini as G

ROOT = Path(__file__).resolve().parent
URL = "https://aistudio.google.com/generate-speech"
AUDIO_EXT = {".wav", ".mp3", ".m4a", ".ogg"}
RATE = 24000
GAP, LEAD = 0.3, 0.25


def find_episode(name):
    p = Path(name)
    if p.is_dir():
        return p.resolve()
    hits = sorted(d for d in (ROOT / "episodes").glob(f"{name}*") if d.is_dir())
    if len(hits) != 1:
        sys.exit(f"หาตอน {name} ไม่เจอ" if not hits else f"{name} ตรงกับหลายตอน: {', '.join(h.name for h in hits)}")
    return hits[0]


def section(text, heading):
    """เนื้อหาใต้หัวข้อ ## จนถึงหัวข้อ ## ถัดไป"""
    m = re.search(rf"^## {heading}[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def read_lines(ep):
    """คืนค่า (บรรทัดพากย์, ชื่อไฟล์ที่มา)"""
    p = ep / "lines.py"
    if p.exists():
        spec = importlib.util.spec_from_file_location("episode_lines", p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if getattr(mod, "TTS", None):
            return [t.strip() for t in mod.TTS], p.name
    p = ep / "script.md"
    if p.exists():
        md = p.read_text(encoding="utf-8-sig")
        for heading, pat in (("เสียงพากย์ทั้งเรื่อง", r"^> (.+)$"), ("บทพากย์", r"^\d+\.\s+(.+)$")):
            out = [t.strip() for t in re.findall(pat, section(md, heading), re.M) if t.strip()]
            if out:
                return out, p.name
    p = ep / "narration-th.txt"
    if p.exists():
        out = [t.strip() for t in p.read_text(encoding="utf-8-sig").splitlines() if t.strip()]
        if out:
            return out, p.name
    sys.exit(f"ไม่พบบทพากย์ใน {ep.name} (ต้องมี lines.py, script.md หัวข้อ '## เสียงพากย์ทั้งเรื่อง' หรือ narration-th.txt)")


def copy_clipboard(text):
    cmd, data = {"win32": (["clip"], text.encode("utf-16")),
                 "darwin": (["pbcopy"], text.encode("utf-8"))}.get(sys.platform, (["xclip", "-sel", "c"], text.encode("utf-8")))
    try:
        subprocess.run(cmd, input=data, check=True, stdout=subprocess.DEVNULL)
        return True
    except (OSError, subprocess.CalledProcessError):
        return False


def wait_download(folder, minutes):
    """รอไฟล์เสียงที่เพิ่งโผล่ในโฟลเดอร์ จนขนาดนิ่ง (โหลดเสร็จ)"""
    def scan():
        out = {}
        for p in folder.iterdir():
            if p.suffix.lower() in AUDIO_EXT:
                try:
                    st = p.stat()
                except OSError:
                    continue
                out[p] = (st.st_size, st.st_mtime_ns)
        return out

    before, last = scan(), {}
    end = time.time() + minutes * 60
    while time.time() < end:
        time.sleep(1)
        now = {p: s for p, s in scan().items() if before.get(p) != s and s[0] > 0}
        ready = [p for p, s in now.items() if last.get(p) == s]
        if ready:
            return max(ready, key=lambda p: now[p][1])
        last = now
    sys.exit(f"รอ {minutes} นาทีแล้วยังไม่มีไฟล์เสียงใหม่ใน {folder}\nรันคำสั่งเดิมอีกครั้ง หรือระบุไฟล์เองด้วย --file")


def import_audio(src, dst, chars):
    tmp = dst.with_suffix(".part")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-ac", "1", "-ar", str(RATE),
                        "-c:a", "pcm_s16le", "-f", "wav", str(tmp)], capture_output=True, text=True)
    if r.returncode:
        tmp.unlink(missing_ok=True)
        sys.exit(f"เปิดไฟล์เสียงไม่ได้: {src}\n{r.stderr.strip()}")
    with wave.open(str(tmp)) as w:
        sec = w.getnframes() / RATE
    if not 4 <= chars / max(sec, 0.01) <= 35:
        tmp.unlink()
        sys.exit(f"{src.name} ยาว {sec:.1f} วินาที ไม่สมกับบท {chars} ตัวอักษร น่าจะผิดไฟล์ — จึงยังไม่ใช้\n"
                 "รันใหม่แล้วโหลดไฟล์ที่ถูก หรือระบุเองด้วย --file")
    tmp.replace(dst)
    print(f"  ได้ไฟล์ {src.name} ({sec:.1f} วินาที)", flush=True)


def split_by_silence(batch, idx, texts, out):
    """แบ่งบรรทัดที่ช่วงเงียบยาวสุด ใกล้ตำแหน่งที่คาดจากจำนวนตัวอักษร (วิธีเดียวกับตอน 024)"""
    with wave.open(str(batch)) as w:
        pcm = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2")
    win = int(RATE * 0.03)
    env = np.convolve(np.abs(pcm.astype(np.float64)), np.ones(win) / win, mode="same")
    loud = env > env.max() * 0.04
    voiced = np.flatnonzero(loud)
    if not len(voiced):
        sys.exit("ไฟล์เสียงเงียบทั้งไฟล์")
    v0, v1 = voiced[0] / RATE, voiced[-1] / RATE
    ends = np.flatnonzero(np.diff(voiced) > RATE * 0.25)
    runs = [(voiced[k] / RATE, voiced[k + 1] / RATE) for k in ends]
    size = [len(t.replace(" ", "")) for t in texts]
    cuts = [max(v0 - 0.15, 0)]
    for k in range(1, len(texts)):
        want = v0 + (v1 - v0) * sum(size[:k]) / sum(size)
        cand = [(b - a - 0.25 * abs((a + b) / 2 - want), (a + b) / 2) for a, b in runs
                if abs((a + b) / 2 - want) <= 2 and (a + b) / 2 > cuts[-1] + 0.5]
        if not cand:
            print(f"  เตือน: ไม่เจอช่วงเงียบก่อนบรรทัด {idx[k] + 1} แบ่งตามสัดส่วนแทน ควรฟังตรวจ", flush=True)
        cuts.append(max(cand)[1] if cand else max(want, cuts[-1]))
    cuts.append(min(v1 + 0.2, len(pcm) / RATE))
    for i, a, b in zip(idx, cuts, cuts[1:]):
        write_wav(out / f"{i:02}.wav", pcm[int(a * RATE):int(b * RATE)], RATE)


def write_wav(path, pcm, rate):
    with wave.open(str(path), "wb") as w:
        w.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        w.writeframes(pcm.astype("<i2").tobytes())


def assemble(texts, aud, tempo, tail):
    """เร่งความเร็ว วางต่อกัน แล้วเขียน vo.wav, timing_gm.json และ vo.srt"""
    t, timing, clips = LEAD, [], []
    for i, text in enumerate(texts):
        dst = aud / f"{i:02}_t.wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(aud / f"{i:02}.wav"), "-af", f"atempo={tempo}", str(dst)], check=True)
        x = G.decode(dst)
        d = len(x) / G.SR
        timing.append({"n": i + 1, "text": text, "start": round(t, 3), "end": round(t + d, 3)})
        clips.append((t, x))
        t += d + GAP
    total = round(timing[-1]["end"] + tail, 2)
    speech = np.zeros(int(G.SR * total) + 1)
    for at, x in clips:
        k = int(at * G.SR)
        speech[k:k + len(x)] += x[:len(speech) - k]
    write_wav(aud / "vo.wav", np.clip(speech, -.98, .98) * 32767, G.SR)
    (aud.parent / "timing_gm.json").write_text(
        json.dumps({"total": total, "lines": timing}, ensure_ascii=False, indent=1), encoding="utf-8")

    def stamp(s):
        ms = round(s * 1000)
        return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
    (aud / "vo.srt").write_text("\n".join(
        f"{e['n']}\n{stamp(e['start'])} --> {stamp(e['end'])}\n{e['text']}\n" for e in timing), encoding="utf-8")
    for e in timing:
        print(f"{e['n']:2}: {e['start']:6.2f}-{e['end']:6.2f}  {e['text'][:50]}")
    print(f"เสร็จแล้ว {total} วินาที -> {aud / 'vo.wav'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episode", help="เลขตอน เช่น 051 หรือโฟลเดอร์ตอน")
    ap.add_argument("--voice", default=G.VOICE, help="ชื่อเสียงที่จะให้เลือกบนเว็บ")
    ap.add_argument("--style", default=G.STYLE)
    ap.add_argument("--tempo", type=float, default=1.25, help="ความเร็ว (ค่าเริ่มต้น 1.25)")
    ap.add_argument("--tail", type=float, default=1.6, help="เงียบท้ายคลิป (วินาที)")
    ap.add_argument("--downloads", type=Path, default=Path.home() / "Downloads")
    ap.add_argument("--file", type=Path, nargs="+", help="ใช้ไฟล์ที่โหลดไว้แล้ว ไม่ต้องเปิดเว็บ")
    ap.add_argument("--split", choices=["auto", "whisper", "silence"], default="auto",
                    help="วิธีหาจุดตัดบรรทัด (auto = whisper ถ้าติดตั้งไว้)")
    ap.add_argument("--wait", type=float, default=15, help="รอไฟล์นานสุดกี่นาทีต่อชุด")
    ap.add_argument("--redo", action="store_true", help="โหลดเสียงใหม่แม้มีของเดิม")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    ep = find_episode(a.episode)
    texts, src = read_lines(ep)
    groups = G.batches(range(len(texts)), [{"parts": [(t, t)]} for t in texts])
    print(f"{ep.name}: {len(texts)} บรรทัด {sum(map(len, texts))} ตัวอักษร จาก {src} แบ่ง {len(groups)} ชุด")
    if a.dry_run:
        for i, t in enumerate(texts, 1):
            print(f"{i:2}. {t}")
        return
    if a.file and len(a.file) != len(groups):
        sys.exit(f"ต้องใส่ --file {len(groups)} ไฟล์ ตามลำดับชุด")
    if not a.file and not a.downloads.is_dir():
        sys.exit(f"ไม่พบโฟลเดอร์ {a.downloads} — ระบุด้วย --downloads")

    aud = ep / "video" / "audio_gm"
    if (aud / "vo.wav").exists() and not list(aud.glob("web-*.wav")) and not a.redo:
        sys.exit(f"ตอนนี้มีเสียงที่ทำไว้ด้วยวิธีอื่นอยู่แล้ว: {aud / 'vo.wav'}\nถ้าต้องการทับ ให้เพิ่ม --redo")
    aud.mkdir(parents=True, exist_ok=True)

    use_whisper = a.split == "whisper" or (a.split == "auto" and importlib.util.find_spec("faster_whisper"))
    raws = []
    for n, g in enumerate(groups):
        text = "\n".join(texts[i] for i in g)
        # ชื่อไฟล์ผูกกับเนื้อบท: แก้บทแล้วจะขอไฟล์ใหม่เอง ส่วนชุดที่ไม่ได้แก้ใช้ของเดิม
        raw = aud / f"web-{hashlib.sha1(text.encode()).hexdigest()[:10]}.wav"
        raws.append(raw)
        if a.file:
            import_audio(a.file[n], raw, len(text))
        elif a.redo or not raw.exists():
            print(f"\n=== ชุด {n + 1}/{len(groups)} ===")
            if copy_clipboard(text):
                print("คัดลอกบทแล้ว กดวาง (Ctrl+V) ได้เลย")
            else:
                print(f"คัดลอกอัตโนมัติไม่ได้ ให้คัดลอกข้อความนี้:\n\n{text}\n")
            print(f"1. เลือกโหมดผู้พูดคนเดียว เสียง {a.voice}\n2. ช่องสไตล์: {a.style}\n"
                  f"3. วางบท กด Run แล้วกดดาวน์โหลด\nกำลังรอไฟล์ใน {a.downloads} ...", flush=True)
            webbrowser.open(URL)
            import_audio(wait_download(a.downloads, a.wait), raw, len(text))

    if use_whisper:
        from faster_whisper import WhisperModel
        model = WhisperModel(G.WHISPER, device="cpu", compute_type="int8")
    for g, raw in zip(groups, raws):
        bt = [texts[i] for i in g]
        if use_whisper:
            G.split_batch(raw, g, bt, G.transcribe(model, raw, " ".join(bt)), aud)
        else:
            split_by_silence(raw, g, bt, aud)
    assemble(texts, aud, a.tempo, a.tail)


if __name__ == "__main__":
    main()
