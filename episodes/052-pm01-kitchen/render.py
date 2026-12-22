"""เรนเดอร์ video/index.html ด้วย Chromium (Playwright)
  python render.py                      -> video/renders/silent.mp4 (1080x1920 30fps)
  python render.py --at 1 5.5 --out d   -> ภาพนิ่ง d/0001.00.png ไว้ตรวจ"""
import argparse, base64, subprocess
from multiprocessing import Pool
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE / "video" / "renders"
FPS = 30


def page_of(p):
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.on("pageerror", lambda e: print("JS:", e, flush=True))
    pg.goto((HERE / "video" / "index.html").as_uri())
    pg.wait_for_function("window.READY===true", timeout=20000)
    return pg


def grab(pg, t, kind="jpeg"):
    s = pg.evaluate(f"t=>{{render(t);return document.getElementById('c').toDataURL('image/{kind}',.95)}}", t)
    return base64.b64decode(s.split(",", 1)[1])


def part(job):
    k, a, b = job
    dst = OUT / f"part{k}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(dst)], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        pg = page_of(p)
        for f in range(a, b):
            ff.stdin.write(grab(pg, f / FPS))
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg ล้มเหลว")
    return dst


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--at", type=float, nargs="*")
    ap.add_argument("--out", type=Path, default=OUT / "stills")
    ap.add_argument("--cover", action="store_true", help="-> cover-out/cover-916.png")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    if a.cover:
        (HERE / "cover-out").mkdir(exist_ok=True)
        with sync_playwright() as p:
            pg = page_of(p)
            s = pg.evaluate("()=>{cover();return document.getElementById('c').toDataURL('image/png')}")
            (HERE / "cover-out" / "cover-916.png").write_bytes(base64.b64decode(s.split(",", 1)[1]))
    elif a.at:
        a.out.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as p:
            pg = page_of(p)
            for t in a.at:
                (a.out / f"{t:07.2f}.png").write_bytes(grab(pg, t, "png"))
    else:
        import json
        n = round(json.loads((HERE / "timing.json").read_text())["total"] * FPS)
        e = [round(n * k / a.jobs) for k in range(a.jobs + 1)]
        with Pool(a.jobs) as pool:
            parts = pool.map(part, [(k, e[k], e[k + 1]) for k in range(a.jobs)])
        (OUT / "parts.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(OUT / "parts.txt"), "-c", "copy", str(OUT / "silent.mp4")], check=True)
        for p in parts + [OUT / "parts.txt"]:
            p.unlink()
        print("เสร็จ", n, "เฟรม")
