"""ภาพดาวเทียม Esri World Imagery z12 รอบดอย 7 ลูก -> video/assets/doiN.webp (equirectangular, ขอบจางโปร่งใส)
และ north-feather.webp (north-map.jpg ทำขอบจาง) + video/doi.json (ขอบเขตแต่ละภาพ หน่วยองศา)
เครดิต: Esri, Maxar, Earthstar Geographics"""
import io, json, math, time, urllib.request
from pathlib import Path
import numpy as np
from PIL import Image

H = Path(__file__).resolve().parent
A = H / "video" / "assets"
Z = 12; n = 2 ** Z; PXDEG = 2600
DOI = [("ดอยอินทนนท์", 98.487, 18.588), ("ดอยหลวงเชียงดาว", 98.875, 19.400), ("ดอยอ่างขาง", 99.045, 19.900),
       ("ปางอุ๋ง", 97.940, 19.490), ("ภูชี้ฟ้า", 100.450, 19.850), ("ดอยเสมอดาว", 100.700, 18.570), ("ดอยผ้าห่มปก", 99.130, 20.080)]
DL, DUP, DDN = 0.32, 0.30, 0.58   # ครึ่งความกว้าง / เหนือ / ใต้ จุดกลาง (องศา)


def tx(lon): return (lon + 180) / 360 * n
def ty(lat): return (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


def tile(z, x, y):
    for k in range(4):
        try:
            r = urllib.request.Request(f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
                                       headers={"User-Agent": "thai-short-video-map/1.0 (personal educational shorts)"})
            return Image.open(io.BytesIO(urllib.request.urlopen(r, timeout=30).read())).convert("RGB")
        except Exception:
            time.sleep(1 + k)
    raise RuntimeError(f"tile {z}/{x}/{y}")


def feather(img, edge=0.12):
    w, h = img.size
    fx = np.clip(np.minimum(np.arange(w), w - 1 - np.arange(w)) / (w * edge), 0, 1)
    fy = np.clip(np.minimum(np.arange(h), h - 1 - np.arange(h)) / (h * edge), 0, 1)
    a = (np.outer(fy, fx) ** 0.8 * 255).astype(np.uint8)
    out = img.convert("RGBA"); out.putalpha(Image.fromarray(a)); return out


meta = []
for k, (name, lon, lat) in enumerate(DOI, 1):
    L0, L1, B0, B1 = lon - DL, lon + DL, lat - DDN, lat + DUP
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
    feather(out, 0.1).save(A / f"doi{k}.webp", quality=82)
    meta.append({"name": name, "lon": lon, "lat": lat, "lon0": L0, "lon1": L1, "lat0": B0, "lat1": B1})
feather(Image.open(A / "north-map.jpg"), 0.06).save(A / "north-feather.webp", quality=82)
(H / "video" / "doi.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
print("done")
