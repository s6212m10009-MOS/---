"""เส้นเขตประเทศ + จังหวัด (Natural Earth 10m) ในกรอบแผนที่ -> video/borders.json (path ในหน่วยแผนที่ 10 หน่วย/องศา)"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
NE = HERE.parent / "_shared" / "naturalearth"
B = (96.0, 105.5, 15.0, 21.8)
mx = lambda lon: round((lon + 180) * 10, 2)
my = lambda lat: round((90 - lat) * 10, 2)


def inb(ring):
    return any(B[0] <= x <= B[1] and B[2] <= y <= B[3] for x, y in ring)


def path(rings, close):
    out = []
    for r in rings:
        if len(r) < 2 or not inb(r):
            continue
        pts, last = [], None
        for x, y in r:
            p = (mx(x), my(y))
            if last is None or abs(p[0] - last[0]) + abs(p[1] - last[1]) > 0.08:
                pts.append(p); last = p
        out.append("M" + " L".join(f"{a},{b}" for a, b in pts) + ("Z" if close else ""))
    return " ".join(out)


prov = []
for f in json.load(open(NE / "ne_10m_admin_1_states_provinces.geojson", encoding="utf-8"))["features"]:
    p = f["properties"]
    if p.get("adm0_a3") != "THA":
        continue
    g = f["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    d = path([r for poly in polys for r in poly], True)
    if d:
        prov.append(dict(name=p["name"], th=p["name_local"].replace("จังหวัด", ""), d=d))
lines = []
for f in json.load(open(NE / "ne_10m_admin_0_boundary_lines_land.geojson", encoding="utf-8"))["features"]:
    g = f["geometry"]
    ls = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
    d = path(ls, False)
    if d:
        lines.append(d)
(HERE / "video" / "borders.json").write_text(json.dumps(dict(prov=prov, country=" ".join(lines)), ensure_ascii=False), encoding="utf-8")
print(len(prov), "จังหวัด", sum(len(p["d"]) for p in prov) // 1024, "KB ·", len(lines), "เส้นประเทศ")
