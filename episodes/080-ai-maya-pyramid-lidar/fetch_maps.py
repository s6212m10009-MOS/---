"""ภาพดาวเทียมจริง Esri World Imagery (ไม่มีเมฆ) -> video/assets/  (เครดิต: Esri, Maxar, Earthstar Geographics)
world.jpg  z4 ครอบเม็กซิโก/เปรู -> ยุโรป -> ไทย (ระนาบหลักของกล้อง)
maya.jpg   z8 คาบสมุทรยูคาทาน/ป่ามายา (วางซ้อนบนระนาบหลัก ให้ซูมใกล้แล้วยังคม)
thai.jpg   z7 ประเทศไทย (วางซ้อนเหมือนกัน)
maps.json  ตำแหน่งแต่ละภาพ"""
import io, json, math, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageEnhance
OUT = Path(__file__).resolve().parent / "video" / "assets"


def tile(z, lon, lat):
    n = 2 ** z
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


def get(args):
    z, x, y = args
    r = urllib.request.Request(f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
                               headers={"User-Agent": "short-video-map/1.0"})
    err = None
    for _ in range(4):
        try:
            return args, Image.open(io.BytesIO(urllib.request.urlopen(r, timeout=30).read())).convert("RGB")
        except Exception as e:
            err = e
    raise err


def fetch(name, z, lon0, lat0, lon1, lat1):
    x0, y0 = tile(z, lon0, lat0); x1, y1 = tile(z, lon1, lat1)
    X0, Y0, X1, Y1 = int(x0), int(y0), int(x1), int(y1)
    W, H = X1 - X0 + 1, Y1 - Y0 + 1
    print(name, "tiles", W * H, flush=True)
    im = Image.new("RGB", (W * 256, H * 256))
    with ThreadPoolExecutor(8) as ex:
        for (_, x, y), t in ex.map(get, [(z, X0 + i, Y0 + j) for i in range(W) for j in range(H)]):
            im.paste(t, ((x - X0) * 256, (y - Y0) * 256))
    im = ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.1)).enhance(0.9)
    im.save(OUT / f"{name}.jpg", quality=85)
    return {"z": z, "x0": X0, "y0": Y0, "w": W, "h": H}


OUT.mkdir(parents=True, exist_ok=True)
M = {"world": fetch("world", 4, -112, 58, 118, -28),
     "maya": fetch("maya", 8, -93.5, 22.0, -86.5, 15.5),
     "thai": fetch("thai", 7, 96.5, 21.0, 106.5, 5.0)}
(OUT / "maps.json").write_text(json.dumps(M), encoding="utf-8")
print(M)
