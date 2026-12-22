"""ประกอบ video/index.html ของตอน 052 จาก video/scene.txt + timing.json + video/thailand.txt (เส้นขอบ Natural Earth) + ฟอนต์ Kanit
  npm i @fontsource/kanit     (ที่ไหนก็ได้ แล้วชี้ด้วย FONT_DIR=.../node_modules/@fontsource)
  python build.py"""
import base64, json, os
from pathlib import Path
from lines import CAPS

HERE = Path(__file__).resolve().parent
FD = Path(os.environ.get("FONT_DIR", HERE / "node_modules" / "@fontsource"))
FACES = [(n, w, f"kanit/files/kanit-{sub}-{w}-normal") for n, sub in (("Kan", "thai"), ("KanL", "latin")) for w in (600, 800)]
css = "".join(f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode((FD / (p + '.woff2')).read_bytes()).decode()})}}" for n, w, p in FACES)
timing = json.loads((HERE / "timing.json").read_text())
data = json.dumps({**timing, "caps": CAPS, "thailand": json.loads((HERE / "video" / "thailand.txt").read_text())}, ensure_ascii=False)
js = (HERE / "video" / "scene.txt").read_text(encoding="utf-8")
(HERE / "video" / "index.html").write_text(
    f"<!doctype html><meta charset=utf-8><title>052 PM0.1</title><style>{css}body{{margin:0;background:#000}}canvas{{display:block}}</style>"
    f"<canvas id=c width=1080 height=1920></canvas><script>const D={data};\n{js}</script>", encoding="utf-8")
print("video/index.html", timing["total"], "วินาที")
