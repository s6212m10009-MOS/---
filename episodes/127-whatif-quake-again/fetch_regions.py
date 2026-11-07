"""ภาพดาวเทียม Esri World Imagery สำหรับ ep.127: ภูมิภาคเมียนมา-ไทย (z7) + ภาคตะวันตก กาญจนบุรี (z9)
-> video/assets/reg.webp, west.webp + video/patches.json  (bkk.webp/bkk.json ใช้ของ ep.106)
เครดิต: Esri, Maxar, Earthstar Geographics"""
import io, json, math, time, urllib.request
from pathlib import Path
import numpy as np
from PIL import Image

H = Path(__file__).resolve().parent
A = H / "video" / "assets"
REG = [("reg", 92.5, 104.5, 10.5, 24.5, 7, 110), ("west", 97.6, 101.4, 13.0, 16.2, 9, 420)]


def tile(z, x, y):
    for k in range(4):
        try:
            r = urllib.request.Request(f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
                                       headers={"User-Agent": "thai-short-video-map/1.0 (personal educational shorts)"})
            return Image.open(io.BytesIO(urllib.request.urlopen(r, timeout=30).read())).convert("RGB")
        except Exception:
            time.sleep(1 + k)
    raise RuntimeError(f"tile {z}/{x}/{y}")


def feather(img, edge):
    w, h = img.size
    fx = np.clip(np.minimum(np.arange(w), w - 1 - np.arange(w)) / (w * edge), 0, 1)
    fy = np.clip(np.minimum(np.arange(h), h - 1 - np.arange(h)) / (h * edge), 0, 1)
    a = (np.outer(fy, fx) ** 0.8 * 255).astype(np.uint8)
    out = img.convert("RGBA"); out.putalpha(Image.fromarray(a)); return out


meta = []
for name, L0, L1, B0, B1, Z, PXDEG in REG:
    n = 2 ** Z
    tx = lambda lon: (lon + 180) / 360 * n
    ty = lambda lat: (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    X0, X1, Y0, Y1 = int(tx(L0)), int(tx(L1)), int(ty(B1)), int(ty(B0))
    W, Hh = X1 - X0 + 1, Y1 - Y0 + 1
    print(name, W * Hh, "tiles", flush=True)
    merc = Image.new("RGB", (W * 256, Hh * 256))
    for i in range(W):
        for j in range(Hh):
            merc.paste(tile(Z, X0 + i, Y0 + j), (i * 256, j * 256))
    M = np.asarray(merc)
    ow, oh = round((L1 - L0) * PXDEG), round((B1 - B0) * PXDEG)
    lons = L0 + (np.arange(ow) + .5) / PXDEG
    lats = B1 - (np.arange(oh) + .5) / PXDEG
    px = ((lons + 180) / 360 * n - X0) * 256
    py = ((1 - np.arcsinh(np.tan(np.radians(lats))) / np.pi) / 2 * n - Y0) * 256
    out = Image.fromarray(M[np.clip(py.astype(int), 0, M.shape[0] - 1)][:, np.clip(px.astype(int), 0, M.shape[1] - 1)])
    feather(out, 0.08).save(A / f"{name}.webp", quality=84)
    meta.append({"name": name, "lon0": L0, "lon1": L1, "lat0": B0, "lat1": B1})
(H / "video" / "patches.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
print("done")
