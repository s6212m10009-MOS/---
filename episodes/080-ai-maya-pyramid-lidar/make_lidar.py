"""ภาพไลดาร์จำลอง (hillshade พื้นดินเปลือย) สำหรับฉากในกรอบ — วาดเอง ไม่ใช่ข้อมูลจริง
video/assets/lidar.png  1080x869  พื้นดิน + ขอบหน้าผา + ลาน + พีระมิดทรงรี + ลานยก + แอ่งน้ำ + ฐานบ้าน 3 หลัง
video/assets/forest.png 1080x869  เรือนยอดป่าเขียว (ก่อนลอกต้นไม้)
video/assets/grid.png   1080x869  ตาราง 6x8 = 48 ภาพย่อย ให้เอไอ 48 ตัวสแกน
video/assets/feat.json  ตำแหน่งสิ่งก่อสร้างบนภาพ lidar (ใช้วางป้าย)"""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom
OUT = Path(__file__).resolve().parent / "video" / "assets"
W, H = 1080, 869
R = np.random.default_rng(80)


def fbm(h, w, seed, oct=6):
    r = np.random.default_rng(seed); z = np.zeros((h, w))
    for o in range(oct):
        s = 2 ** (o + 2); n = r.standard_normal((h // s + 3, w // s + 3))
        z += zoom(n, s, order=3)[:h, :w] * (s / 2 ** (oct + 1)) ** 1.1
    return z


def shade(z, az=315, alt=40):
    gy, gx = np.gradient(z)
    sl = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
    a, b = np.radians(az), np.radians(alt)
    s = np.sin(b) * np.cos(sl) + np.cos(b) * np.sin(sl) * np.cos(a - asp)
    return np.clip(s, 0, 1)


yy, xx = np.mgrid[0:H, 0:W].astype(float)
z = fbm(H, W, 1) * 6
# ขอบหน้าผา: ด้านขวาต่ำลงชัน
edge = 760 + 40 * np.sin(yy / 140) + gaussian_filter(fbm(H, W, 2, 3), 6) * 8
z += -30 / (1 + np.exp(-(xx - edge) / 12))
F = {}
def bump(cx, cy, rx, ry, hgt, sharp=6, rot=0.0):
    c, s = np.cos(rot), np.sin(rot)
    u = ((xx - cx) * c + (yy - cy) * s) / rx; v = (-(xx - cx) * s + (yy - cy) * c) / ry
    d = np.sqrt(u * u + v * v)
    return hgt * np.clip(1 - d ** sharp, 0, 1) ** 0.7 + 0 * d
# ลานปรับระดับ (แบน)
plaza = (np.abs(xx - 470) < 150) & (np.abs(yy - 470) < 110)
pm = gaussian_filter(plaza.astype(float), 22)
z = z * (1 - pm) + (gaussian_filter(z, 60) + 1.5) * pm; F["plaza"] = (470, 520)
# พีระมิดทรงรี (ขั้นบันได)
for k, (rx, ry, h) in enumerate([(120, 90, 9), (95, 70, 9), (70, 52, 9), (45, 34, 9)]):
    z += bump(560, 330, rx, ry, h, 14, 0.3)
F["pyramid"] = (560, 330)
# ลานยกติดพีระมิด
z += bump(400, 330, 70, 45, 4, 16, 0.3); F["court"] = (400, 330)
# แอ่งก้นแบน (บ่อน้ำ)
z -= bump(300, 600, 75, 55, 9, 12); F["water"] = (300, 600)
# ฐานบ้าน 3 หลัง
for k, (cx, cy) in enumerate([(650, 640), (180, 330), (660, 140)]):
    z += bump(cx, cy, 34, 26, 6, 16, R.uniform(-.5, .5)); F[f"house{k}"] = (cx, cy)
z = gaussian_filter(z, 1.2)
hs = shade(z * 1.6)
img = (np.clip(hs * 0.85 + 0.12, 0, 1) * 255)
rgb = np.stack([img * 0.96, img * 0.98, img * 1.02], -1).clip(0, 255).astype(np.uint8)
OUT.mkdir(parents=True, exist_ok=True)
Image.fromarray(rgb).save(OUT / "lidar.png")
# เรือนยอดป่า
c = fbm(H, W, 7, 5); c2 = gaussian_filter(R.standard_normal((H, W)), 3)
blob = (c - c.min()) / (c.max() - c.min()) * 0.6 + np.clip(c2 * 2, -.3, .3)
g = np.stack([30 + 40 * blob, 80 + 90 * blob, 30 + 35 * blob], -1)
g = g * (0.75 + 0.4 * shade(gaussian_filter(c2, 2.5) * 25 + c * 4))[..., None]
Image.fromarray(g.clip(0, 255).astype(np.uint8)).save(OUT / "forest.png")
# ตาราง 48 ภาพย่อย
grid = np.full((H, W, 3), 14, np.uint8); cw, ch = W // 8, H // 6
for i in range(8):
    for j in range(6):
        t = fbm(ch, cw, 100 + i * 6 + j, 4) * 6
        if (i, j) == (5, 2):
            t += bump(cw / 2, ch / 2, 30, 22, 8, 8)[:0].sum() if False else 0
        s = shade(gaussian_filter(t, 1.5) * 0.9)
        tile = (np.clip(s * .85 + .12, 0, 1) * 255).astype(np.uint8)
        grid[j * ch + 3:(j + 1) * ch - 3, i * cw + 3:(i + 1) * cw - 3] = tile[3:-3, 3:-3, None]
# ช่องที่เจอ: ย่อภาพ lidar จริงใส่
small = np.array(Image.fromarray(rgb).crop((260, 160, 860, 760)).resize((cw - 6, ch - 6)))
grid[2 * ch + 3:3 * ch - 3, 5 * cw + 3:6 * cw - 3] = small
Image.fromarray(grid).save(OUT / "grid.png")
(OUT / "feat.json").write_text(json.dumps({"F": F, "hit": [5, 2], "cw": cw, "ch": ch}), encoding="utf-8")
print("ok", F)
