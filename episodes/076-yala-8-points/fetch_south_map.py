"""ภาพดาวเทียมจริง Esri World Imagery z11 ยะลา-สงขลา-สตูล -> video/assets/south-map.jpg
แปลงจาก Web Mercator เป็น lon/lat ตรง (equirectangular) ให้วางบนแผนที่ 10 หน่วย/องศาได้ตรง
(เครดิต: Esri, Maxar, Earthstar Geographics)"""
import io, math, urllib.request
import numpy as np
from PIL import Image, ImageEnhance

Z = 11; n = 2 ** Z
LON0, LON1, LAT0, LAT1 = 98.9, 102.4, 5.0, 8.0  # ตะวันตก ตะวันออก ใต้ เหนือ
PXDEG = 1400  # ความละเอียดภาพผลลัพธ์ ต่อองศา


def tx(lon): return (lon + 180) / 360 * n
def ty(lat): return (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


X0, X1 = int(tx(LON0)), int(tx(LON1)); Y0, Y1 = int(ty(LAT1)), int(ty(LAT0))
W, H = X1 - X0 + 1, Y1 - Y0 + 1
print("tiles", W, "x", H, flush=True)
merc = Image.new("RGB", (W * 256, H * 256))
for i in range(W):
    for j in range(H):
        r = urllib.request.Request(f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{Z}/{Y0+j}/{X0+i}",
                                   headers={"User-Agent": "thai-short-video-map/1.0 (personal educational shorts)"})
        merc.paste(Image.open(io.BytesIO(urllib.request.urlopen(r).read())).convert("RGB"), (i * 256, j * 256))
M = np.asarray(merc)
ow, oh = round((LON1 - LON0) * PXDEG), round((LAT1 - LAT0) * PXDEG)
lons = LON0 + (np.arange(ow) + .5) / PXDEG
lats = LAT1 - (np.arange(oh) + .5) / PXDEG
px = ((lons + 180) / 360 * n - X0) * 256
py = ((1 - np.arcsinh(np.tan(np.radians(lats))) / np.pi) / 2 * n - Y0) * 256
out = M[np.clip(py.astype(int), 0, M.shape[0] - 1)][:, np.clip(px.astype(int), 0, M.shape[1] - 1)]
im = Image.fromarray(out)
im = ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.1)).enhance(0.9)
im.save("video/assets/south-map.jpg", quality=88)
open("video/assets/south-map-origin.txt", "w").write(f"{LON0} {LON1} {LAT0} {LAT1} Esri World Imagery z{Z}")
print(im.size)
