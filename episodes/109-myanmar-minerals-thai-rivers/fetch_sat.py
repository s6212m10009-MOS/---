"""ภาพดาวเทียม Esri World Imagery -> video/assets/pN.webp (equirectangular ขอบจาง) + video/patches.json
  แผ่น 0 = ไทยทั้งประเทศ z8, แผ่น 1–3 = จุดซูม z12 (เปิ่งเคลิ่ง / สามเหลี่ยมทองคำ / แหลมฉบัง)
เครดิต: Esri, Maxar, Earthstar Geographics"""
import io, json, math, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image

H = Path(__file__).resolve().parent
A = H / "video" / "assets"
# ชื่อ, z, px/องศา, lon0, lon1, lat0, lat1, ขอบจาง
SPOTS = [("thai", 8, 170, 92.0, 108.0, 5.0, 24.0, 0.04),
         ("pk", 12, 2400, 98.38, 98.80, 15.60, 16.00, 0.12),   # ด่านบ้านเปิ่งเคลิ่ง อ.อุ้มผาง
         ("gt", 12, 2400, 99.85, 100.30, 20.15, 20.55, 0.12),  # สามเหลี่ยมทองคำ เชียงแสน
         ("lc", 12, 2400, 100.70, 101.08, 12.90, 13.25, 0.12)]  # ท่าเรือแหลมฉบัง


def tile(z, x, y):
    for k in range(5):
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
for k, (name, Z, PXDEG, L0, L1, B0, B1, edge) in enumerate(SPOTS):
    n = 2 ** Z
    tx = lambda lon: (lon + 180) / 360 * n
    ty = lambda lat: (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    X0, X1, Y0, Y1 = int(tx(L0)), int(tx(L1)), int(ty(B1)), int(ty(B0))
    W, Hh = X1 - X0 + 1, Y1 - Y0 + 1
    print(name, W * Hh, "tiles", flush=True)
    merc = Image.new("RGB", (W * 256, Hh * 256))
    jobs = [(i, j) for i in range(W) for j in range(Hh)]
    with ThreadPoolExecutor(6) as ex:
        for (i, j), im in zip(jobs, ex.map(lambda ij: tile(Z, X0 + ij[0], Y0 + ij[1]), jobs)):
            merc.paste(im, (i * 256, j * 256))
    M = np.asarray(merc)
    ow, oh = round((L1 - L0) * PXDEG), round((B1 - B0) * PXDEG)
    lons = L0 + (np.arange(ow) + .5) / PXDEG
    lats = B1 - (np.arange(oh) + .5) / PXDEG
    px = ((lons + 180) / 360 * n - X0) * 256
    py = ((1 - np.arcsinh(np.tan(np.radians(lats))) / np.pi) / 2 * n - Y0) * 256
    out = Image.fromarray(M[np.clip(py.astype(int), 0, M.shape[0] - 1)][:, np.clip(px.astype(int), 0, M.shape[1] - 1)])
    feather(out, edge).save(A / f"p{k}.webp", quality=84)
    meta.append({"name": name, "lon0": L0, "lon1": L1, "lat0": B0, "lat1": B1})

(H / "video" / "patches.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
print("done")
