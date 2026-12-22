"""ประกอบ video/index.html ของตอน 052 จาก video/scene.txt + timing.json + ฟอนต์แบรนด์
  npm i @fontsource/anuphan @fontsource/chonburi     (ที่ไหนก็ได้ แล้วชี้ด้วย FONT_DIR=.../node_modules/@fontsource)
  python build.py"""
import base64, json, os
from pathlib import Path
from lines import CAPS

HERE = Path(__file__).resolve().parent
FD = Path(os.environ.get("FONT_DIR", HERE / "node_modules" / "@fontsource"))
FACES = [("Anu", 700, "anuphan/files/anuphan-thai-700-normal"), ("Anu", 600, "anuphan/files/anuphan-thai-600-normal"),
         ("AnuL", 700, "anuphan/files/anuphan-latin-700-normal"), ("AnuL", 600, "anuphan/files/anuphan-latin-600-normal"),
         ("Chon", 400, "chonburi/files/chonburi-thai-400-normal"), ("ChonL", 400, "chonburi/files/chonburi-latin-400-normal")]
css = "".join(f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode((FD / (p + '.woff2')).read_bytes()).decode()})}}" for n, w, p in FACES)
timing = json.loads((HERE / "timing.json").read_text())
data = json.dumps({**timing, "caps": CAPS}, ensure_ascii=False)
js = (HERE / "video" / "scene.txt").read_text(encoding="utf-8")
(HERE / "video" / "index.html").write_text(
    f"<!doctype html><meta charset=utf-8><title>052 PM0.1</title><style>{css}body{{margin:0;background:#000}}canvas{{display:block}}</style>"
    f"<canvas id=c width=1080 height=1920></canvas><script>const D={data};\n{js}</script>", encoding="utf-8")
print("video/index.html", timing["total"], "วินาที")
