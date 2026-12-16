"""เรนเดอร์ video/index.html เป็น MP4 แบบเฟรมต่อเฟรมด้วย Playwright (Chromium) แล้วรวมเสียงด้วย ffmpeg
  python render.py                 -> video/renders/hormuz-tankers-fire.mp4
  python render.py --stills 3,12   -> video/stills/t03.00.png ... (ดูตัวอย่างบางเวลา)"""
import argparse, json, os, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
V = HERE / "video"
ap = argparse.ArgumentParser()
ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--stills", default="")
ap.add_argument("--events-only", action="store_true")
ap.add_argument("--out", default=str(V / "renders" / "hormuz-tankers-fire.mp4"))
a = ap.parse_args()
TOTAL = json.loads((V / "timing.json").read_text(encoding="utf-8"))["total"]

with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:  # เครื่องที่มี Chromium ติดตั้งไว้แล้ว (เช่น คลาวด์) แต่เวอร์ชันไม่ตรงกับ playwright ของ Python
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/opt/pw-browsers/chromium"))
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    pg.goto((V / "index.html").as_uri())
    pg.wait_for_function("window.READY === true")
    (V / "events.json").write_text(json.dumps(pg.evaluate("window.EVENTS")), encoding="utf-8")  # ให้ make_sfx.py ใช้
    if a.events_only:
        b.close(); raise SystemExit
    if a.stills:
        (V / "stills").mkdir(exist_ok=True)
        for s in a.stills.split(","):
            t = float(s)
            pg.evaluate(f"R({t})")
            pg.screenshot(path=str(V / "stills" / f"t{t:05.2f}.png"))
        b.close(); raise SystemExit
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    silent = V / "renders" / "_silent.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(a.fps), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(silent)], stdin=subprocess.PIPE)
    n = int(TOTAL * a.fps)
    for f in range(n):
        pg.evaluate(f"R({f / a.fps})")
        ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        if f % 150 == 0:
            print(f"{f}/{n}", flush=True)
    ff.stdin.close(); ff.wait(); b.close()

mix = V / "audio_el" / "mix.wav"
src = mix if mix.exists() else V / "audio_el" / "vo.wav"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(src), "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                "-shortest", "-movflags", "+faststart", a.out], check=True)
silent.unlink()
print("เสร็จ", a.out)
