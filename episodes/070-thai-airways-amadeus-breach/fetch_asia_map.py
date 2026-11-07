"""ภาพดาวเทียมจริง Esri World Imagery z7 ครอบคลุมไทย -> ญี่ปุ่น -> video/assets/thai-map.jpg (เครดิต: Esri, Maxar, Earthstar Geographics)"""
import io, math, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageEnhance
Z = 7; n = 2 ** Z
def tile(lon, lat):
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
x0, y0 = tile(92.0, 41.5); x1, y1 = tile(145.5, -1.0)
X0, Y0, X1, Y1 = int(x0), int(y0), int(x1), int(y1)
W, H = X1 - X0 + 1, Y1 - Y0 + 1
print("tiles", X0, Y0, W, H, W * H)
def get(ij):
    i, j = ij
    r = urllib.request.Request(f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{Z}/{Y0+j}/{X0+i}", headers={"User-Agent": "short-video-map/1.0"})
    for _ in range(4):
        try:
            return ij, Image.open(io.BytesIO(urllib.request.urlopen(r, timeout=30).read())).convert("RGB")
        except Exception as e:
            err = e
    raise err
im = Image.new("RGB", (W * 256, H * 256))
with ThreadPoolExecutor(8) as ex:
    for (i, j), t in ex.map(get, [(i, j) for i in range(W) for j in range(H)]):
        im.paste(t, (i * 256, j * 256))
im = ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.1)).enhance(0.85)
im.save("video/assets/thai-map.jpg", quality=86)
open("video/assets/thai-map-origin.txt", "w").write(f"{X0} {Y0} {Z} {W} {H}")
print(im.size)
