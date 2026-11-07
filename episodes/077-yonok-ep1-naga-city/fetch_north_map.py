"""ภาพดาวเทียม Esri World Imagery z9 ภาคเหนือตอนบน (เชียงราย เชียงแสน แม่จัน โขง) -> video/assets/north-map.jpg
เครดิต: Esri, Maxar, Earthstar Geographics"""
import io, math, urllib.request
from PIL import Image, ImageEnhance
Z = 9; n = 2 ** Z
def tile(lon, lat):
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
x0, y0 = tile(98.4, 21.9); x1, y1 = tile(101.6, 18.6)
X0, Y0, X1, Y1 = int(x0), int(y0), int(x1), int(y1)
W, H = X1 - X0 + 1, Y1 - Y0 + 1
print("tiles", X0, Y0, W, H)
im = Image.new("RGB", (W * 256, H * 256))
for i in range(W):
    for j in range(H):
        r = urllib.request.Request(f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{Z}/{Y0+j}/{X0+i}", headers={"User-Agent": "thai-short-video-map/1.0 (personal educational shorts)"})
        im.paste(Image.open(io.BytesIO(urllib.request.urlopen(r).read())).convert("RGB"), (i * 256, j * 256))
im = ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.1)).enhance(0.85)
im.save("video/assets/north-map.jpg", quality=90)
open("video/assets/north-map-origin.txt", "w").write(f"{X0} {Y0} {Z} {W} {H}")
print(im.size)
