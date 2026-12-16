"""หน้าปก 9:16 ของตอน 052 จากฉากเรือไฟลุก + หัวข้อตัวใหญ่ -> cover-out/hormuz-cover-916.png
  python make_cover.py   (ต้อง build.py ก่อน)"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE / "cover-out"
OUT.mkdir(exist_ok=True)
OVER = """
const o = document.createElement('div');
o.style.cssText = 'position:absolute;left:0;right:0;top:1180px;text-align:center;font-family:K;font-weight:900;-webkit-text-stroke:18px #050D1F;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.7)';
o.innerHTML = '<div style="font-size:120px;color:#fff;line-height:1.1">เรือน้ำมัน <span style="color:#FFD45A">4 ลำ</span><br>ไฟลุกกลางฮอร์มุซ</div>' +
  '<div style="font-size:104px;color:#FFD45A;margin-top:20px">น้ำมันไทยขึ้นไหม?</div>';
document.getElementById('stage').appendChild(o);
['cap','l4','cPump','lIll','lUAE'].forEach(id => document.getElementById(id).style.display = 'none');
"""
with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/opt/pw-browsers/chromium"))
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    pg.goto((HERE / "video" / "index.html").as_uri())
    pg.wait_for_function("window.READY === true")
    pg.evaluate("R(4.4)")
    pg.evaluate(OVER)
    pg.screenshot(path=str(OUT / "hormuz-cover-916.png"))
    b.close()
print("เสร็จ", OUT / "hormuz-cover-916.png")
