"""ปรับ build.py: แผนที่ดาวเทียมจริงด้านบนทุกฉาก + ภาพใหญ่ประกอบฉากในกรอบด้านล่าง (รันครั้งเดียว)"""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
p = HERE / "build.py"
s = p.read_text(encoding="utf-8")

# 1) S[1] -> ฉากไอคอนในกรอบ
a = s.index("import math as _m"); b = s.index("# 2 ลุงแร่")
s = s[:a] + '''ICP = [(210, 330), (870, 330), (210, 620), (870, 620)]
orb = "".join(f'<g id="s1-o{k}" transform="translate({x},{y})"><g class="pp"><circle r="86" fill="#fff" stroke="#14202e" stroke-width="7"/><g transform="scale(1.1)">{ic}</g></g></g>' for k, ((x, y), ic) in enumerate(zip(ICP, icons)))
S[1] = (bg("#ffd87a", "#fff3d0") + orb + kid("k1", 540, 1000, 1.9, "#ff7a45", "smile")
        + label(540, 215, "แร่แรร์เอิร์ธ", "#14202e", "#ffe34c", 70, 560, "s1-lab"))
''' + s[b:]

# 2) ตัดก้อนฉากล่างเดิม
a = s.index("# ---------- กรอบฉากประกอบด้านล่าง"); b = s.index("SCENES = ")
s = s[:a] + 'LOWHTML = ""\n' + s[b:]

# 3) ขนาดกรอบ
s = s.replace('viewBox="0 0 1080 1100" width="1080" height="1100">', 'viewBox="0 140 1080 869" width="920" height="740">')

# 4) ลบ JS เดิมที่อ้างเส้นแม่น้ำใน s1
s = re.sub(r'      \["s1-mk".*?\n', '', s)
s = re.sub(r'      tl\.fromTo\("#s1-mkl, #s1-kokl".*?\n', '', s)

# 5) แผนที่จริง + overlay + กล้อง
mapcode = r'''
import math as _m
TX0, TY0, TZ, TW, TH = map(int, (V / "assets" / "thai-map-origin.txt").read_text().split())
MAPW, MAPH = TW * 256, TH * 256
def P(lon, lat):
    n = 2 ** TZ
    tx = (lon + 180) / 360 * n; ty = (1 - _m.asinh(_m.tan(_m.radians(lat))) / _m.pi) / 2 * n
    return round((tx - TX0) * 256), round((ty - TY0) * 256)
def pth(pts): return "M" + " L".join(f"{x},{y}" for x, y in (P(*q) for q in pts))
MEK = [(100.09, 20.35), (100.42, 20.28), (100.5, 19.9), (100.9, 19.6), (101.1, 19.0), (101.5, 18.0), (101.9, 17.7), (102.7, 17.88), (103.5, 18.3), (104.2, 17.9), (104.8, 17.4), (104.75, 16.5), (105.2, 15.8), (105.55, 15.2)]
KOK = [(99.3, 20.15), (99.55, 20.05), (99.83, 19.92), (100.05, 20.05), (100.12, 20.3)]
SAI = [(99.88, 20.45), (99.95, 20.38), (100.08, 20.34)]
RUAK = [(99.75, 20.9), (99.92, 20.6), (100.09, 20.36)]
def ln(i, pts, col, w):
    return f'<path class="ln" id="{i}" data-w="{w}" d="{pth(pts)}" pathLength="1" fill="none" stroke="{col}" stroke-linecap="round" stroke-linejoin="round"/>'
def mpin(i, lon, lat, txt="", ic="", col="#ff4d4d", r=26, dy=-60):
    x, y = P(lon, lat)
    lab = (f'<g transform="translate(0,{dy})"><rect x="{-len(txt)*11-18}" y="-26" width="{len(txt)*22+36}" height="48" rx="12" fill="#14202e" stroke="{col}" stroke-width="3"/>'
           f'<text y="10" text-anchor="middle" font-size="32" font-weight="800" fill="#fff">{txt}</text></g>') if txt else ""
    return f'<g class="pin" id="{i}" data-x="{x}" data-y="{y}"><circle r="{r}" fill="{col}" stroke="#fff" stroke-width="5"/>{ic}{lab}</g>'
OV = {}
OV[0] = ln("m0-k", KOK, "#c6ff3a", 9) + ln("m0-s", SAI, "#c6ff3a", 9) + mpin("m0-p", 99.83, 19.92, "เชียงราย", "", "#ff4d4d", 14, -48)
OV[1] = "".join(mpin(f"m1-{k}", lon, lat, "", f'<g transform="scale(.42)">{ic}</g>', "#fff", 36, 0) for k, ((lon, lat), ic) in enumerate(zip([(100.5, 13.75), (101.2, 12.95), (102.1, 14.97), (102.8, 16.4)], icons)))
OV[2] = mpin("m2-p", 98.9, 21.4, "เหมืองแรร์เอิร์ธ", "", "#c6ff3a", 18, -56)
OV[3] = ln("m3-a", [(100.9, 25.0), (99.6, 25.6), (98.4, 25.5), (97.7, 25.4)], "#ffffff", 8) + mpin("m3-c", 101.3, 25.6, "จีน", "", "#e8564a", 12, -48) + mpin("m3-k", 97.4, 25.4, "คะฉิ่น", "", "#f2c200", 16, -52)
OV[4] = "".join(mpin(f"m4-{j}", lon, lat, "", "", "#ff4d4d", 16) for j, (lon, lat) in enumerate([(97.5, 25.5), (98.0, 24.8), (98.6, 23.9), (98.8, 22.5), (99.3, 21.8), (98.4, 21.3), (99.6, 20.9), (97.9, 24.2)]))
OV[5] = mpin("m5-p", 98.9, 21.3, "บ่อสารเคมี", "", "#19e0ff", 20, -56) + ln("m5-a", [(98.9, 21.3), (99.3, 22.5), (100.2, 23.8), (101.0, 25.0)], "#ffffff", 8)
OV[6] = ln("m6-k", KOK, "#c6ff3a", 10) + ln("m6-s", SAI, "#c6ff3a", 10) + ln("m6-r", RUAK, "#c6ff3a", 10) + ln("m6-m", MEK, "#c6ff3a", 10) + mpin("m6-p", 99.83, 19.92, "เชียงราย", "", "#ff4d4d", 14, -48)
OV[7] = "".join(mpin(f"m7-{k}", lon, lat, t, "", "#ff4d4d", 16, -50) for k, (lon, lat, t) in enumerate([(99.83, 19.92, "เชียงราย"), (102.74, 17.88, "หนองคาย"), (104.78, 17.4, "นครพนม")]))
OV[8] = mpin("m8-a", 100.9, 15.5, "ไทย", "", "#ff7a45", 12, -44) + mpin("m8-b", 96.9, 19.0, "พม่า", "", "#f2c200", 12, -44) + mpin("m8-c", 101.5, 24.5, "จีน", "", "#e8564a", 12, -44)
OV[9] = ln("m9-k", KOK, "#4cc3ff", 10) + ln("m9-m", MEK, "#4cc3ff", 10) + mpin("m9-p", 99.83, 19.92, "เชียงราย", "", "#4cff9a", 14, -48)
OVHTML = "".join(f'<g id="ov{i}" style="opacity:0">{OV[i]}</g>' for i in range(N))
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/thai-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">{OVHTML}</svg></div>')
FOC = [(99.9, 20.0, 1.5), (100.6, 13.2, 0.5), (99.0, 19.0, 0.75), (99.4, 24.0, 0.8), (98.6, 22.4, 1.0), (99.2, 21.2, 1.2), (101.0, 18.0, 0.72), (101.2, 17.6, 0.75), (100.6, 13.2, 0.5), (100.6, 13.2, 0.5)]
CAM = [[*P(a, b), c] for a, b, c in FOC]
'''
s = s.replace("SCENES = ", mapcode + "\nSCENES = ", 1)

mapjs = r'''
      // ---- แผนที่จริงด้านบน (กล้องซูมต่อฉาก) ----
      var plane = document.getElementById("mapplane"), VWH = 650, cam = { fx: D.CAM[0][0], fy: D.CAM[0][1], s: D.CAM[0][2] };
      function applyCam() {
        plane.style.transform = "translate(" + (540 - cam.fx * cam.s) + "px," + (VWH / 2 - cam.fy * cam.s) + "px) scale(" + cam.s + ")";
        var pins = document.querySelectorAll(".pin"); for (var q = 0; q < pins.length; q++) { var e = pins[q]; e.setAttribute("transform", "translate(" + e.dataset.x + "," + e.dataset.y + ") scale(" + (1 / cam.s).toFixed(4) + ")"); }
        var lns = document.querySelectorAll(".ln"); for (var q2 = 0; q2 < lns.length; q2++) lns[q2].setAttribute("stroke-width", (lns[q2].dataset.w / cam.s).toFixed(2));
      }
      applyCam();
      for (var i = 0; i < N; i++) {
        var c = D.CAM[i];
        tl.set("#ov" + i, { opacity: 1 }, SC[i]); tl.set("#ov" + i, { opacity: 0 }, SCE[i]);
        tl.to(cam, { fx: c[0], fy: c[1], s: c[2], duration: i === 0 ? 0.01 : 1.2, ease: "power2.inOut", onUpdate: applyCam }, i === 0 ? 0 : SC[i] - 0.1);
        tl.to(cam, { s: c[2] * 1.08, duration: Math.max(0.5, SCE[i] - SC[i] - 1.3), ease: "none", onUpdate: applyCam }, SC[i] + 1.1);
      }
      tl.set("#m0-k, #m0-s", { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
      tl.to("#m0-k", { strokeDashoffset: 0, duration: 2.2, ease: "power1.inOut" }, 0.6); tl.to("#m0-s", { strokeDashoffset: 0, duration: 1.5, ease: "power1.inOut" }, 1.4);
      ["m6-k", "m6-s", "m6-r", "m6-m"].forEach(function (id, k) { tl.set("#" + id, { strokeDasharray: 1, strokeDashoffset: 1 }, 0); tl.to("#" + id, { strokeDashoffset: 0, duration: k < 3 ? 2.2 : 3.2, ease: "power1.inOut" }, SC[6] + 1.2 + (k < 3 ? k * 0.5 : 3.4)); });
      ["m9-k", "m9-m"].forEach(function (id, k) { tl.set("#" + id, { strokeDasharray: 1, strokeDashoffset: 1 }, 0); tl.to("#" + id, { strokeDashoffset: 0, duration: 2.0 }, SC[9] + 0.3 + k * 0.3); });
      ["m3-a", "m5-a"].forEach(function (id, k) { tl.set("#" + id, { strokeDasharray: "0.015 0.02" }, 0); tl.fromTo("#" + id, { opacity: 0 }, { opacity: 1, duration: 0.6, immediateRender: false }, (k ? SC[5] + 4.0 : SC[3] + 3.0)); });
      for (var m = 0; m < 8; m++) tl.fromTo("#m4-" + m, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, SC[4] + 1.2 + m * 0.5);
      for (var f = 0; f < 3; f++) tl.fromTo("#mapred", { opacity: 0.4 }, { opacity: 0, duration: 0.35, immediateRender: false }, SC[4] + 0.2 + f * 0.7);
      for (var k4 = 0; k4 < 4; k4++) tl.fromTo("#m1-" + k4, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, SC[1] + 0.5 + k4 * 0.9);
'''
s = s.replace("      // 0 ฮุก: น้ำเปลี่ยนสี", mapjs + "      // 0 ฮุก: น้ำเปลี่ยนสี", 1)
s = s.replace("DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, TOTAL=TOTAL)", "DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, TOTAL=TOTAL, CAM=CAM)")
s = s.replace('"%%LOW%%": LOWHTML,', '"%%LOW%%": LOWHTML, "%%MAP%%": MAPHTML,')
p.write_text(s, encoding="utf-8")

tp = HERE / "template.html"
t = tp.read_text(encoding="utf-8")
t = t.replace('.sc { position: absolute; left: 0; top: 285px; opacity: 0; font-family: "Kanit", sans-serif; overflow: hidden; }',
 '.sc { position: absolute; left: 80px; top: 1140px; opacity: 0; font-family: "Kanit", sans-serif; overflow: hidden; border: 8px solid #ffd23f; border-radius: 36px; margin: -8px 0 0 -8px; background: #fff; z-index: 20; }\n'
 '      #mapwrap { position: absolute; left: 0; top: 285px; width: 1080px; height: 650px; overflow: hidden; background: #0e1a2a; }\n'
 '      #mapplane { position: absolute; left: 0; top: 0; transform-origin: 0 0; }\n'
 '      #mapplane img { display: block; }\n'
 '      #mapred { position: absolute; inset: 0; background: #ff1f3a; opacity: 0; }')
t = t.replace("top: 1400px; width: 1080px; height: 200px", "top: 950px; width: 1080px; height: 170px")
t = t.replace("%%SCENES%%\n%%LOW%%\n", '<div id="mapwrap">%%MAP%%<div id="mapred"></div></div>\n%%SCENES%%\n')
t = re.sub(r"#vig \{[^}]*\}", "#vig { position: absolute; left: 0; top: 285px; width: 1080px; height: 650px; pointer-events: none; box-shadow: inset 0 0 80px 20px rgba(14,26,42,.7); border-bottom: 6px solid #ffd23f; }", t, count=1)
tp.write_text(t, encoding="utf-8")
print("patched")
