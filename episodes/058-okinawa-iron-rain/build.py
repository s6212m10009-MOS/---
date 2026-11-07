"""สร้าง video/index.html ของ EP.058 ฝนเหล็กโอกินาว่า — แผนที่โลก 2.5D (พื้นแผนที่เอียง ทวีปนูน ป้ายตั้ง + ไดโอรามาไอโซเมตริก)
  python build.py   (ต้องมี video/timing_gm.json และ video/audio_gm/NN_t.wav จาก make_voice.py)
เขียน video/sync.json ไว้ให้ make_sfx.py ใช้จับจังหวะด้วย"""
import json, re, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL = timing["total"]
LINES = timing["lines"]
N = len(LINES)
WORLD = (V / "world-path.txt").read_text()
SR = 16000

# ---------- จับเวลาซับจากพลังงานเสียง (วิธีเดียวกับตอน 047) ----------
def envelope(wav):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.abs(np.frombuffer(raw, dtype="<f4"))
    win = int(SR * 0.03)
    return np.convolve(x, np.ones(win) / win, mode="same")


SPOKEN = {"13,000": "หนึ่งหมื่นสามพัน", "180,000": "หนึ่งแสนแปดหมื่น", "1,300": "หนึ่งพันสามร้อย", "81": "แปดสิบเอ็ด", "58": "ห้าสิบแปด", "24": "ยี่สิบสี่", "77": "เจ็ดสิบเจ็ด", "TF": "ทีเอฟ", "1": "หนึ่ง"}
SYNC = []
for i, chunks in enumerate(CAPS):
    env = envelope(V / "audio_gm" / f"{i:02}_t.wav")
    voiced = np.where(env > env.max() * 0.08)[0]
    t0, t1 = voiced[0] / SR, voiced[-1] / SR
    def plen(s):
        for a, b in SPOKEN.items():
            s = s.replace(a, b)
        return len(re.sub(r"[\s\[\]]", "", s))
    w = [plen(c[0]) for c in chunks]
    cuts, acc = [], 0
    for k in range(len(chunks) - 1):
        acc += w[k]
        t = t0 + (t1 - t0) * acc / sum(w)
        a, b = max(int((t - .4) * SR), int(t0 * SR)), min(int((t + .4) * SR), int(t1 * SR))
        cuts.append((a + int(np.argmin(env[a:b]))) / SR if b > a else t)
    starts = [t0] + cuts
    for k in range(1, len(starts)):
        starts[k] = max(starts[k], starts[k - 1] + .5)
    off = LINES[i]["start"]
    SYNC.append([[round(off + s, 2), round(off + (starts[k + 1] if k + 1 < len(starts) else t1 + .3), 2)] for k, s in enumerate(starts)])

SC = [0.0] + [round(LINES[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
ck = lambda li, ci: SYNC[li][min(ci, len(SYNC[li]) - 1)][0]

# ---------- เรขาคณิตแผนที่ ----------
mx = lambda lon: round((lon + 180) * 10 if lon > -30 else (lon + 540) * 10, 1)
my = lambda lat: round((90 - lat) * 10, 1)
PW, TILT, PLX, PLY, PERSPY, HORIZ = 1700, 58, -310, 150, 230, 380
OK = (mx(127.9), my(26.5))
KE = (mx(127.3), my(26.2))
HA = (mx(127.73), my(26.42))
CAM0 = [3000, 640, 2400]
CAM = [[OK[0], OK[1] + 12, 200], [OK[0] - 1, OK[1] + 5, 36], [OK[0] - 1, OK[1] + 5, 36], [KE[0] + 3, KE[1] + 3, 22], [HA[0] - 3, HA[1] + 3, 22], [OK[0], OK[1] + 8, 80]]


def to_plane(p, c):
    x0, y0 = c[0] - c[2] / 2, c[1] - c[2] / 2
    return round((p[0] - x0) / c[2] * PW, 1), round((p[1] - y0) / c[2] * PW, 1)


land = ""
for dy, col in [(16, "#02060e"), (11, "#061223"), (6, "#0b2238"), (3, "#123553")]:
    land += f'<use href="#wp" y="{dy}" fill="{col}"/><use href="#wp" x="3600" y="{dy}" fill="{col}"/>'
land += ('<use href="#wp" fill="#2a6a8e" stroke="#9fd8ff" stroke-width="1.4" stroke-opacity=".8" vector-effect="non-scaling-stroke"/>'
         '<use href="#wp" x="3600" fill="#2a6a8e" stroke="#9fd8ff" stroke-width="1.4" stroke-opacity=".8" vector-effect="non-scaling-stroke"/>')
grid = "".join(f'<path d="M{x},0 V1800" stroke="#5aa0d8" stroke-opacity=".12" stroke-width="1" vector-effect="non-scaling-stroke"/>' for x in range(1800, 5400, 50))
grid += "".join(f'<path d="M1800,{y} H5400" stroke="#5aa0d8" stroke-opacity=".12" stroke-width="1" vector-effect="non-scaling-stroke"/>' for y in range(300, 1500, 50))

# เกาะโอกินาว่า (ขอบคร่าวๆ ขยายให้เห็นชัด) + หมู่เกาะเครามะ
ISL = [(128.25, 26.87), (128.05, 26.70), (127.88, 26.62), (127.88, 26.50), (127.72, 26.42), (127.68, 26.25), (127.65, 26.10), (127.72, 26.08),
       (127.85, 26.12), (127.95, 26.25), (127.97, 26.40), (128.10, 26.55), (128.25, 26.75)]
isl_pts = " ".join(f"{mx(a)},{my(b)}" for a, b in ISL)
island = ""
for dy, col in [(2.4, "#1a0f08"), (1.7, "#3a2412"), (1.0, "#6a4222")]:
    island += f'<polygon points="{isl_pts}" transform="translate(0,{dy})" fill="{col}"/>'
island += f'<polygon id="isl" points="{isl_pts}" fill="#c98a4a" stroke="#ffe3b0" stroke-width="2" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>'
KER = [(127.28, 26.20, 1.6), (127.34, 26.17, 1.2), (127.25, 26.25, 1.0), (127.38, 26.23, 1.0)]
for lo, la, r in KER:
    island += f'<ellipse cx="{mx(lo)}" cy="{my(la)}" rx="{r * 1.6}" ry="{r}" fill="#c98a4a" stroke="#ffe3b0" stroke-width="1.5" vector-effect="non-scaling-stroke"/>'
beach = f'<path id="beach" d="M{mx(127.71)},{my(26.38)} Q{mx(127.69)},{my(26.42)} {mx(127.74)},{my(26.47)}" fill="none" stroke="#ffd23f" stroke-width="7" stroke-linecap="round" vector-effect="non-scaling-stroke" opacity="0"/>'

SHELLS = [(127.45, 26.62, 127.82, 26.52), (127.40, 26.50, 127.76, 26.45), (127.42, 26.38, 127.72, 26.38), (127.45, 26.28, 127.70, 26.28), (127.48, 26.18, 127.68, 26.18)]
shells = "".join(f'<path class="shell" d="M{mx(a)},{my(b)} L{mx(c)},{my(d)}" stroke="#ffd23f" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round" fill="none" vector-effect="non-scaling-stroke" opacity="0"/>' for a, b, c, d in SHELLS)
IMP = [(127.82, 26.52), (127.78, 26.46), (127.72, 26.38), (127.70, 26.28), (127.69, 26.17), (127.90, 26.60), (128.02, 26.68), (127.85, 26.36), (127.80, 26.22), (127.93, 26.50)]
imps = "".join(f'<circle class="imp" cx="{mx(a)}" cy="{my(b)}" r="0" fill="url(#gBoom)" opacity="0"/>' for a, b in IMP)
DEFS = (
    '<defs>'
    '<g id="ship">'
    '<polygon points="-1.15,-.18 .75,-.3 1.2,0 .75,.3 -1.15,.18" transform="translate(0,.18)" fill="#05101f"/>'
    '<polygon points="-1.15,-.3 .75,-.3 1.2,0 .75,.3 -1.15,.3" fill="#7e8da3" stroke="#fff" stroke-width="2" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>'
    '<rect x="-.35" y="-.17" width=".7" height=".34" fill="#c9d3e0" stroke="#1e1e24" stroke-width="1.5" vector-effect="non-scaling-stroke"/>'
    '<line x1=".45" y1="-.1" x2="1.0" y2="-.1" stroke="#1e1e24" stroke-width="3" vector-effect="non-scaling-stroke"/>'
    '<line x1=".45" y1=".1" x2="1.0" y2=".1" stroke="#1e1e24" stroke-width="3" vector-effect="non-scaling-stroke"/>'
    '<line x1="-.95" y1="0" x2="-.5" y2="0" stroke="#1e1e24" stroke-width="3" vector-effect="non-scaling-stroke"/>'
    '</g>'
    '<g id="jet">'
    '<polygon points=".25,0 -.45,-.95 -.8,-.95 -.4,0 -.8,.95 -.45,.95" transform="translate(0,.2)" fill="#05101f" opacity=".5"/>'
    '<polygon points=".25,0 -.45,-.95 -.8,-.95 -.4,0 -.8,.95 -.45,.95" fill="#e8eef7" stroke="#1e1e24" stroke-width="1.6" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>'
    '<ellipse cx="0" cy="0" rx="1.05" ry=".17" fill="#ffffff" stroke="#1e1e24" stroke-width="1.6" vector-effect="non-scaling-stroke"/>'
    '<polygon points="-.9,0 -1.15,-.38 -1.25,-.38 -1.1,0 -1.25,.38 -1.15,.38" fill="#e8eef7" stroke="#1e1e24" stroke-width="1.2" vector-effect="non-scaling-stroke"/>'
    '<circle cx=".55" cy="0" r=".07" fill="#e0243a"/>'
    '</g><g id="ship2"><use href="#ship" transform="scale(.55)"/></g></defs>')
FL = [(126.7 + (k % 7) * .07, 26.56 - (k // 7) * .11 - (k % 7) * .015) for k in range(21)]
fleet = "".join(f'<use class="fl" href="#ship2" x="{mx(a)}" y="{my(b)}" opacity="0"/>' for a, b in FL)
ships1 = "".join(f'<use class="sh1" href="#ship" x="{mx(a)}" y="{my(b)}" opacity="0"/>' for a, b, c, d in SHELLS)
PL = [(127.0, 26.30 + k * .07) for k in range(6)]
planes = "".join(f'<use class="pl" href="#jet" x="{mx(a)}" y="{my(b)}" opacity="0"/>' for a, b in PL)


def coast(la):
    return 127.68 + (la - 26.25) / .17 * .04 if la < 26.42 else 127.72 + (la - 26.42) / .08 * .16


SD = [(coast(26.36 + k * .0045), 26.36 + k * .0045) for k in range(24)]
soldiers = "".join(f'<g class="sd" opacity="0"><circle cx="{mx(a) - 0.5}" cy="{my(b)}" r=".3" fill="#fff" stroke="#1e1e24" stroke-width="1.5" vector-effect="non-scaling-stroke"/>'
                   f'<circle cx="{mx(a) - 0.5}" cy="{my(b)}" r=".12" fill="#e0243a"/></g>' for a, b in SD)
ringOK = f'<circle id="ringOK" cx="{OK[0]}" cy="{OK[1]}" r="40" fill="none" stroke="#e0243a" stroke-width="6" stroke-dasharray="14 9" vector-effect="non-scaling-stroke" opacity="0"/>'
ringKE = f'<circle id="ringKE" cx="{KE[0]}" cy="{KE[1]}" r="12" fill="none" stroke="#ffd23f" stroke-width="5" stroke-dasharray="10 7" vector-effect="non-scaling-stroke" opacity="0"/>'
MAPFX = DEFS + island + beach + shells + imps + ships1 + fleet + soldiers + planes + ringOK + ringKE


def stand(idn, html, cls="", stem=90):
    return f'<div class="stand" id="{idn}"><div class="sh"></div><div class="up"><div class="an"><div class="lab {cls}">{html}</div><div class="stem" style="height:{stem}px"></div><div class="dot"></div></div></div></div>'


STANDS_HTML = (stand("sOK", "โอกินาว่า", "red") + stand("sOK1", "โอกินาว่า", "red") + stand("sKE", "เครามะ", "hot") + stand("sHA", "ฮากุชิ", "red") + stand("sOK5", "โอกินาว่า", "red"))
STANDS = []


def show(idn, p, scene, t_in, t_out):
    for s in STANDS:
        if s["id"] == idn:
            break
    else:
        s = {"id": idn, "show": []}; STANDS.append(s)
    s["show"].append([scene, round(t_in, 2), round(t_out, 2), *to_plane(p, CAM[scene])])


show("sOK", OK, 0, ck(0, 4) + 0.3, SC[1] - 0.15)
show("sOK1", (OK[0], OK[1] - 6), 1, SC[1] + 0.4, SC[1] + 3.2)
show("sKE", KE, 3, SC[3] + 1.0, SCE[3] - 0.3)
show("sHA", HA, 4, SC[4] + 0.8, SCE[4] - 0.3)
show("sOK5", OK, 5, SC[5] + 1.5, TOTAL + 1)

TAGS = ["<r>1945</r> · โอกินาว่า", "<r>ฝนเหล็ก</r> · เรือประจัญบาน", "<r>ฟ้า</r> · กองเรือ TF 58", "<r>24 มี.ค.</r> · เครามะ", "<r>L-DAY</r> · 1 เม.ย. 1945", "ศึก<r>โอกินาว่า</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag">{t_}</div>' for i, t_ in enumerate(TAGS))
CARD = {1: 0, 2: 10, 3: 16, 4: 21}
vids = ""
for i, ms in CARD.items():
    vids += (f'<div id="vg{i}" class="vg"><video id="v{i}" playsinline data-has-audio="true" data-volume="0.6" data-start="{round(SC[i] + 0.2, 2)}" data-duration="{round(SCE[i] - SC[i] - 0.2, 2)}" '
             f'data-media-start="{ms}" data-track-index="{10 + i}" src="assets/navy.mp4"></video><div class="vcap">ภาพประกอบจากฟุตเทจยุคสงคราม</div></div>\n')

vb0 = f"{CAM0[0] - CAM0[2] / 2} {CAM0[1] - CAM0[2] / 2} {CAM0[2]} {CAM0[2]}"
DATA = dict(SC=SC, SCE=SCE, CAM0=CAM0, CAM=CAM, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, STANDS=STANDS)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%WORLD%%": WORLD, "%%LAND%%": land, "%%GRID%%": grid, "%%MAPFX%%": MAPFX, "%%STANDS%%": STANDS_HTML,
             "%%VGS%%": vids, "%%TAGS%%": tags_html, "%%VB0%%": vb0, "%%PW%%": str(PW), "%%TILT%%": str(TILT),
             "%%PLX%%": str(PLX), "%%PLY%%": str(PLY), "%%PERSPY%%": str(PERSPY), "%%HORIZ%%": str(HORIZ), "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
(V / "sync.json").write_text(json.dumps({"SC": SC, "SYNC": SYNC, "STANDS": STANDS}, ensure_ascii=False), encoding="utf-8")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
for i in range(N):
    print(i, SC[i], "->", SCE[i], [c[0] for c in SYNC[i]])
