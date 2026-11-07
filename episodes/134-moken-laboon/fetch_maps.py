"""ภาพดาวเทียมจริง Esri World Imagery สำหรับ ep.134 (ไม่มีเมฆ) -> video/assets/
  andaman.jpg  z8  ทะเลอันดามัน + ฝั่งไทย (ภาพกว้าง)
  surin.jpg    z13 หมู่เกาะสุรินทร์ (ภาพใกล้)
แปลง Web Mercator เป็น lon/lat ตรง (equirectangular) ขอบเขตบันทึกใน video/maps.json
เครดิต: Esri, Maxar, Earthstar Geographics"""
import io, json, math, time, urllib.request
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance

H = Path(__file__).resolve().parent
A = H / "video" / "assets"
A.mkdir(parents=True, exist_ok=True)
MAPS = [("andaman", 8, 94.0, 100.6, 6.0, 13.2, 300), ("surin", 13, 97.76, 97.98, 9.33, 9.49, 6000)]


def tile(z, x, y):
    for k in range(4):
        try:
            r = urllib.request.Request(f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
                                       headers={"User-Agent": "thai-short-video-map/1.0 (personal educational shorts)"})
            return Image.open(io.BytesIO(urllib.request.urlopen(r, timeout=30).read())).convert("RGB")
        except Exception:
            time.sleep(1 + k)
    raise RuntimeError(f"tile {z}/{x}/{y}")


meta = {}
for name, z, L0, L1, B0, B1, PXDEG in MAPS:
    n = 2 ** z
    tx = lambda lon: (lon + 180) / 360 * n
    ty = lambda lat: (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    X0, X1, Y0, Y1 = int(tx(L0)), int(tx(L1)), int(ty(B1)), int(ty(B0))
    W, Hh = X1 - X0 + 1, Y1 - Y0 + 1
    print(name, W * Hh, "tiles", flush=True)
    merc = Image.new("RGB", (W * 256, Hh * 256))
    for i in range(W):
        for j in range(Hh):
            merc.paste(tile(z, X0 + i, Y0 + j), (i * 256, j * 256))
    M = np.asarray(merc)
    ow, oh = round((L1 - L0) * PXDEG), round((B1 - B0) * PXDEG)
    lons = L0 + (np.arange(ow) + .5) / PXDEG
    lats = B1 - (np.arange(oh) + .5) / PXDEG
    px = ((lons + 180) / 360 * n - X0) * 256
    py = ((1 - np.arcsinh(np.tan(np.radians(lats))) / np.pi) / 2 * n - Y0) * 256
    im = Image.fromarray(M[np.clip(py.astype(int), 0, M.shape[0] - 1)][:, np.clip(px.astype(int), 0, M.shape[1] - 1)])
    im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.12)).enhance(1.15)
    im.save(A / f"{name}.jpg", quality=88)
    meta[name] = {"lon0": L0, "lon1": L1, "lat0": B0, "lat1": B1, "w": ow, "h": oh, "z": z}
    print(name, im.size)
(H / "video" / "maps.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
