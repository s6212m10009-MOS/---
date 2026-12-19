"""หน้าปก 9:16 ของตอน 053 จากฉากกระดานค่าเงิน + หัวข้อตัวใหญ่ -> cover-out/baht-cover-916.png
  python make_cover.py   (ต้อง build.py ก่อน)"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE / "cover-out"
OUT.mkdir(exist_ok=True)
OVER = """
const o = document.createElement('div');
o.style.cssText = 'position:absolute;left:0;right:0;top:1190px;text-align:center;font-family:K;font-weight:900;-webkit-text-stroke:18px #050D1F;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.7)';
o.innerHTML = '<div style="font-size:118px;color:#fff;line-height:1.1">เงินเดือน<span style="color:#FFD45A">เท่าเดิม</span></div>' +
  '<div style="font-size:108px;color:#FFD45A;margin-top:20px">ของจะแพงขึ้นไหม?</div>';
document.getElementById('stage').appendChild(o);
['cap','cSal','est'].forEach(id => { const e = document.getElementById(id); if (e) e.style.display = 'none'; });
const b = document.getElementById('cBoard'); b.style.top = '420px';
"""
with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/opt/pw-browsers/chromium"))
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    pg.goto((HERE / "video" / "index.html").as_uri())
    pg.wait_for_function("window.READY === true")
    pg.evaluate("R(L[0].caps[3][0] - 0.4)")
    pg.evaluate(OVER)
    pg.screenshot(path=str(OUT / "baht-cover-916.png"))
    b.close()
print("เสร็จ", OUT / "baht-cover-916.png")
