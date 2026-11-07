"""ปรับสีภาพละเอียด (maya/thai) ให้เข้ากับ world.jpg และทำขอบจาง -> video/assets/{name}.png (ต้องรัน fetch_maps.py ก่อน)"""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
A = Path(__file__).resolve().parent / "video" / "assets"
M = json.loads((A / "maps.json").read_text())
W = np.asarray(Image.open(A / "world.jpg"), float)
w = M["world"]
for name in ("maya", "thai"):
    m = M[name]; f = 2 ** (m["z"] - w["z"])
    im = np.asarray(Image.open(A / f"{name}.jpg"), float)
    x0, y0 = round((m["x0"] / f - w["x0"]) * 256), round((m["y0"] / f - w["y0"]) * 256)
    ww, hh = round(m["w"] * 256 / f), round(m["h"] * 256 / f)
    ref = W[y0:y0 + hh, x0:x0 + ww]
    small = np.asarray(Image.fromarray(im.astype(np.uint8)).resize((ww, hh), Image.LANCZOS), float)
    # จับคู่สีแบบเฉพาะที่ (low-pass ratio) ให้กลืนกับแผนที่หลัก
    ratio = (gaussian_filter(ref, (6, 6, 0)) + 8) / (gaussian_filter(small, (6, 6, 0)) + 8)
    ratio = np.asarray(Image.fromarray(np.clip(ratio * 100, 0, 255).astype(np.uint8)).resize((im.shape[1], im.shape[0]), Image.BILINEAR), float) / 100
    out = np.clip(im * ratio, 0, 255)
    H, Wd = im.shape[:2]; b = int(min(H, Wd) * 0.12)
    ax = np.minimum(np.arange(Wd), np.arange(Wd)[::-1]) / b; ay = np.minimum(np.arange(H), np.arange(H)[::-1]) / b
    alpha = np.clip(np.minimum.outer(ay, ax), 0, 1)
    alpha = alpha * alpha * (3 - 2 * alpha)
    Image.fromarray(np.dstack([out, alpha * 255]).astype(np.uint8), "RGBA").save(A / f"{name}.png", optimize=True)
    print(name, "ok")
