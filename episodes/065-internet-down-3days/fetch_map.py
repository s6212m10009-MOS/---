"""ดึงภาพดาวเทียมจริง Esri World Imagery (z14, 6x6 แผ่น) -> video/assets/bkk-map.jpg  (เครดิต: Esri, Maxar, Earthstar Geographics)"""
import io, math, urllib.request
from PIL import Image, ImageOps, ImageEnhance
Z = 14; n = 2 ** Z
lon, lat = 100.5185, 13.7700
tx = (lon + 180) / 360 * n; ty = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
X0, Y0 = int(tx) - 2, int(ty) - 2
print("X0,Y0", X0, Y0)
im = Image.new("RGB", (1536, 1536))
for i in range(6):
    for j in range(6):
        r = urllib.request.Request(f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{Z}/{Y0+j}/{X0+i}", headers={"User-Agent": "thai-short-video-bkk/1.0 (personal educational shorts)"})
        im.paste(Image.open(io.BytesIO(urllib.request.urlopen(r).read())).convert("RGB"), (i * 256, j * 256))
dark = ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.1)).enhance(0.72).resize((1600, 1600), Image.LANCZOS)
dark.save("video/assets/bkk-map.jpg", quality=90)
open("video/assets/map-origin.txt", "w").write(f"{X0} {Y0} {Z}")
