"""ตอน 080 คนธรรมดาใช้ AI 48 ตัว หาพีระมิดมายาใต้ป่า (ค้นพบซ้ำ) — แผนที่ดาวเทียมจริงเต็มจอ + ฉาก chibi ในกรอบเล็ก (แบบ ep.070)
python build.py -> video/index.html  (ต้องมี video/timing_gm.json, audio_gm/NN.json จาก make_voice_el.py,
assets จาก fetch_maps.py + make_lidar.py)"""
import json, re, math as _m
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L, TEMPO = T["total"], T["lines"], T.get("tempo", 1.0)
N = len(L)
SC = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
INK, SKIN = "#14202e", "#ffd9b0"
FEAT = json.loads((V / "assets" / "feat.json").read_text(encoding="utf-8"))
F = {k: (x, y + 140) for k, (x, y) in FEAT["F"].items()}  # ภาพเริ่มที่ y=140 ใน viewBox

# ---------- ซับ ----------
SHOW = [("สี่สิบแปด", " 48 "), ("พันสองร้อย", " 1,200 "), ("แปดเมตร", " 8 เมตร"), ("สองพันยี่สิบห้า", " 2025"), ("เอไอ", " AI "),
        ("ไลดาร์", " LiDAR"), ("นาซา", " NASA ")]
HI = r"(AI|LiDAR|NASA|48|1,200|8 เมตร|2025|พีระมิด\S*|ไม่ใช่นักโบราณคดี|คืนเดียว|ไม่มีในทะเบียน|ค้นพบซ้ำ|ไม่ถึงสามวัน|ป่าในไทย\S*)"
CAPS = []
for i, ln_ in enumerate(L):
    chars = json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8"))
    text = ln_["text"]; assert len(chars) == len(text), (i, len(chars), len(text))
    words, pos = [], 0
    for w in text.split(" "):
        words.append((w, pos)); pos += len(w) + 1
    chunks, cur = [], None
    for w, p in words:
        if cur and len(cur[0]) + len(w) <= 24: cur = (cur[0] + " " + w, cur[1], p + len(w) - 1)
        else:
            if cur: chunks.append(cur)
            cur = (w, p, p + len(w) - 1)
    chunks.append(cur)
    out = []
    for k, (s, a, b) in enumerate(chunks):
        t0 = ln_["start"] + chars[a]["t"] / TEMPO
        t1 = ln_["start"] + (chars[chunks[k + 1][1]]["t"] if k + 1 < len(chunks) else chars[b]["t"] + chars[b]["d"] + 0.2) / TEMPO
        for x, y in SHOW: s = s.replace(x, y)
        s = re.sub(r" {2,}", " ", s).strip()
        out.append([re.sub(HI, r"<y>\1</y>", s), round(t0, 2), round(min(t1, ln_["end"] + 0.3), 2)])
    CAPS.append(out)

# ---------- ตัวละคร chibi (เหมือน ep.069/070) ----------
def kid(p, x, y, s=1.0, shirt="#4cc3ff", face="smile", hat="", extra=""):
    mouth = {"smile": "M-22,26 Q0,46 22,26", "o": "M-10,32 a10,12 0 1,0 20,0 a10,12 0 1,0 -20,0",
             "sad": "M-22,40 Q0,22 22,40", "flat": "M-18,34 H18"}[face]
    eye = {"smile": '<ellipse cx="-26" cy="4" rx="8" ry="11" fill="#14202e"/><ellipse cx="26" cy="4" rx="8" ry="11" fill="#14202e"/><circle cx="-23" cy="0" r="3" fill="#fff"/><circle cx="29" cy="0" r="3" fill="#fff"/>',
           "o": '<ellipse cx="-26" cy="4" rx="9" ry="13" fill="#14202e"/><ellipse cx="26" cy="4" rx="9" ry="13" fill="#14202e"/><circle cx="-23" cy="-1" r="4" fill="#fff"/><circle cx="29" cy="-1" r="4" fill="#fff"/>',
           "sad": '<ellipse cx="-26" cy="8" rx="8" ry="10" fill="#14202e"/><ellipse cx="26" cy="8" rx="8" ry="10" fill="#14202e"/><path d="M-40,-14 L-14,-6 M40,-14 L14,-6" stroke="#14202e" stroke-width="5" stroke-linecap="round"/>',
           "flat": '<ellipse cx="-26" cy="4" rx="8" ry="10" fill="#14202e"/><ellipse cx="26" cy="4" rx="8" ry="10" fill="#14202e"/><path d="M-40,-12 L-14,-8 M40,-12 L14,-8" stroke="#14202e" stroke-width="5" stroke-linecap="round"/>'}[face]
    hair = ('<g fill="none" stroke="#14202e" stroke-width="7" stroke-linecap="round">'
            '<path d="M-14,-72 Q-24,-100 -30,-112"/><path d="M0,-74 Q0,-104 4,-120"/><path d="M14,-72 Q26,-98 36,-108"/></g>') if not hat else ""
    return (f'<g id="{p}" transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="4" rx="70" ry="16" fill="rgba(0,0,0,.28)"/>'
            f'<path d="M-18,-70 L-20,-6 M18,-70 L20,-6" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            f'<ellipse cx="-22" cy="-4" rx="18" ry="9" fill="{INK}"/><ellipse cx="22" cy="-4" rx="18" ry="9" fill="{INK}"/>'
            f'<g id="{p}-al"><path d="M-44,-132 L-68,-86" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="-70" cy="-82" r="12" fill="{SKIN}" stroke="{INK}" stroke-width="4"/></g>'
            f'<rect x="-48" y="-152" width="96" height="94" rx="38" fill="{shirt}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-30" y="-140" width="30" height="40" rx="14" fill="#fff" opacity=".25"/>'
            f'<g id="{p}-ar"><path d="M44,-132 L68,-86" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="70" cy="-82" r="12" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>{extra}</g>'
            f'<g id="{p}-head" transform="translate(0,-226)"><defs><radialGradient id="{p}-g" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff0dc"/><stop offset=".6" stop-color="{SKIN}"/><stop offset="1" stop-color="#e8a878"/></radialGradient></defs>'
            f'{hair}<circle r="86" fill="url(#{p}-g)" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="-52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/><ellipse cx="52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/>'
            f'<g id="{p}-eyes">{eye}</g><path id="{p}-mouth" d="{mouth}" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>{hat}</g></g>')

def label(x, y, txt, col="#fff", bg="#14202e", size=44, w=None, i=""):
    w = w or (len(txt) * size * 0.62 + 40)
    return (f'<g transform="translate({x},{y})"><g {f"id=\"{i}\"" if i else ""}><rect x="{-w/2}" y="{-size*0.8}" width="{w}" height="{size*1.35}" rx="16" fill="{bg}" stroke="{col}" stroke-width="4"/>'
            f'<text x="0" y="{size*0.28}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{txt}</text></g></g>')

def bg(top, bot): return f'<defs><linearGradient id="bg{top[1:]}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="1080" height="1100" fill="url(#bg{top[1:]})"/>'

def img(name, i="", extra=""):
    return f'<image {f"id=\"{i}\"" if i else ""} href="assets/{name}.png" x="0" y="140" width="1080" height="869" preserveAspectRatio="none" {extra}/>'

def sim(): return '<g transform="translate(940,980)"><rect x="-120" y="-24" width="240" height="40" rx="10" fill="rgba(0,0,0,.6)"/><text y="6" text-anchor="middle" font-size="26" font-weight="600" fill="#fff">ภาพจำลอง</text></g>'

def survey_plane(i, x, y, s=1.0):
    return (f'<g id="{i}"><g transform="translate({x},{y}) scale({s})">'
            f'<g id="{i}-laser" opacity=".9">' + "".join(f'<path d="M{dx * 0.25},16 L{dx},560" stroke="#ff3b3b" stroke-width="4" opacity=".75"/>' for dx in range(-180, 181, 45)) + '</g>'
            f'<path d="M-30,-6 L-80,-70 H-50 L20,-6Z" fill="#ffd23f" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-130,0 Q-130,-26 -96,-26 H100 Q146,-26 150,0 Q146,26 100,26 H-96 Q-130,26 -130,0Z" fill="#f4f4f8" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-140,-4 L-170,-56 H-140 L-104,-18Z" fill="#2c6fd6" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="-20" y="18" width="40" height="18" rx="6" fill="{INK}"/>'
            f'<path d="M120,-16 Q138,-14 142,-4 H120Z" fill="#4cc3ff" stroke="{INK}" stroke-width="3"/></g></g>')

S = {}
# 0 ฮุก: ป่าเขียว ถูกลอกออกเป็นภาพไลดาร์ เห็นพีระมิด
S[0] = (img("forest") + f'<defs><clipPath id="c0"><rect id="s0-clip" x="0" y="140" width="0" height="869"/></clipPath></defs>'
        + f'<g clip-path="url(#c0)">{img("lidar")}</g><rect id="s0-scan" x="-6" y="140" width="12" height="869" fill="#ff3b3b" opacity=".9"/>'
        + f'<g id="s0-ring" transform="translate({F["pyramid"][0]},{F["pyramid"][1]})" opacity="0"><circle r="150" fill="none" stroke="#ffd23f" stroke-width="10" stroke-dasharray="26 14"/></g>'
        + label(190, 230, "48 AI", "#14202e", "#ffd23f", 64, 250, "s0-ai") + sim())
# 1 เปรู: ภูเขา + น้องกกถามแชท
S[1] = (bg("#8fd3ff", "#fef3d6")
        + '<path d="M0,760 L170,470 L300,640 L470,380 L640,620 L790,430 L1080,720 V1100 H0Z" fill="#7d8f6a" stroke="#14202e" stroke-width="6"/>'
        + '<path d="M420,450 L470,380 L520,450 L490,440 L470,460 L450,440Z M745,500 L790,430 L830,495 L805,485 L790,500 L770,486Z" fill="#fff"/>'
        + '<path d="M0,880 Q300,800 600,860 T1080,840 V1100 H0Z" fill="#9bb86a" stroke="#14202e" stroke-width="6"/>'
        + kid("k1", 210, 1000, 1.2, "#ff7a45", "o", extra='<rect x="60" y="-140" width="40" height="70" rx="8" fill="#2c3e57" stroke="#14202e" stroke-width="4"/>')
        + '<g id="s1-q" transform="translate(640,330)"><g class="pp"><rect x="-300" y="-70" width="600" height="140" rx="30" fill="#fff" stroke="#14202e" stroke-width="6"/>'
        + '<text y="-8" text-anchor="middle" font-size="40" font-weight="800" fill="#14202e">เมืองโบราณที่หายไป</text><text y="42" text-anchor="middle" font-size="40" font-weight="800" fill="#14202e">หาเจอได้ยังไง?</text></g></g>'
        + '<g id="s1-a" transform="translate(700,560)"><g class="pp"><rect x="-230" y="-60" width="460" height="120" rx="30" fill="#16a34a" stroke="#14202e" stroke-width="6"/>'
        + '<text y="20" text-anchor="middle" font-size="56" font-weight="800" fill="#fff">ใช้ LiDAR</text></g></g>'
        + label(870, 230, "เปรู", "#fff", "#c8102e", 46, 160))
# 2 เครื่องบินยิงเลเซอร์ ป่าหายเหลือพื้นดิน
S[2] = (img("lidar") + f'<defs><clipPath id="c2"><rect id="s2-clip" x="0" y="140" width="1080" height="869"/></clipPath></defs>'
        + f'<g clip-path="url(#c2)">{img("forest")}</g>' + survey_plane("s2-plane", -200, 260, 0.9)
        + label(540, 960, "ลบต้นไม้ออก = เห็นพื้นดิน", "#fff", "#14202e", 40, 560, "s2-lab") + sim())
# 3 ตาราง 48 ภาพ ให้ AI สแกน
cw, ch = FEAT["cw"], FEAT["ch"]; hi, hj = FEAT["hit"]
cells = "".join(f'<rect class="s3c" id="s3c{i}_{j}" x="{i*cw+4}" y="{140+j*ch+4}" width="{cw-8}" height="{ch-8}" fill="#4cff9a" opacity="0"/>' for i in range(8) for j in range(6))
S[3] = (img("grid") + cells
        + f'<rect id="s3-hit" x="{hi*cw}" y="{140+hj*ch}" width="{cw}" height="{ch}" fill="none" stroke="#ffd23f" stroke-width="10" opacity="0"/>'
        + '<g transform="translate(540,940)"><rect x="-330" y="-48" width="660" height="80" rx="20" fill="rgba(14,22,34,.9)" stroke="#4cff9a" stroke-width="4"/>'
        + '<text id="s3-cnt" y="10" text-anchor="middle" font-size="40" font-weight="800" fill="#4cff9a">AI 48 ตัว · ดูแล้ว 0 รูป</text></g>')
# 4 ภาพไลดาร์ + ป้ายสิ่งที่เจอ
def flag(i, x, y, txt, dx=0, dy=-90, col="#ffd23f", r=60):
    return (f'<g id="{i}" transform="translate({x},{y})"><g class="pp"><circle r="{r}" fill="none" stroke="{col}" stroke-width="8"/>'
            + (f'<path d="M0,{r if dy > 0 else -r} L{dx*0.5},{dy - 30 if dy > 0 else dy + 30}" stroke="{col}" stroke-width="5"/>{label(dx, dy, txt, "#14202e", col, 40)}' if txt else "") + '</g></g>')
S[4] = (f'<g id="s4-img">{img("lidar")}</g>'
        + flag("s4-f0", *F["plaza"], "ลานกว้าง", -10, 120, "#ffffff", 80)
        + flag("s4-f1", *F["pyramid"], "พีระมิดทรงรี ≥ 8 ม.", 230, 30, "#ffd23f", 115)
        + flag("s4-f2", *F["water"], "บ่อน้ำ?", -60, 120, "#4cc3ff", 70)
        + "".join(flag(f"s4-h{k}", *F[f"house{k}"], "บ้าน" if k == 0 else "", 0, -70, "#ff7a45", 42) for k in range(3))
        + label(880, 420, "ขอบหน้าผา", "#fff", "#14202e", 34, 220, "s4-cliff") + sim())
# 5 ส่งรายงาน -> INAH ตอบ
S[5] = (bg("#e9eef5", "#c9d6e6")
        + '<g id="s5-mail" transform="translate(220,420)"><rect x="-120" y="-78" width="240" height="156" rx="14" fill="#fff" stroke="#14202e" stroke-width="7"/><path d="M-120,-78 L0,10 L120,-78" fill="none" stroke="#14202e" stroke-width="7"/>'
        + '<text y="62" text-anchor="middle" font-size="30" font-weight="800" fill="#c8102e">ES</text></g>'
        + '<g transform="translate(820,330)"><rect x="-140" y="-110" width="280" height="220" rx="18" fill="#fff" stroke="#14202e" stroke-width="7"/><rect x="-140" y="-110" width="280" height="60" rx="18" fill="#ff4d4d" stroke="#14202e" stroke-width="7"/>'
        + '<text y="-66" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">ต.ค.</text><text id="s5-day" y="70" text-anchor="middle" font-size="120" font-weight="800" fill="#14202e">20</text></g>'
        + '<g id="s5-letter" transform="translate(540,760)"><g class="pp"><rect x="-430" y="-150" width="860" height="300" rx="20" fill="#fffdf4" stroke="#14202e" stroke-width="7"/>'
        + '<text x="-390" y="-90" font-size="34" font-weight="800" fill="#5a6676">ตอบกลับจาก INAH (เม็กซิโก)</text>'
        + '<text x="-390" y="-20" font-size="42" font-weight="800" fill="#14202e">ณ ตำแหน่งในรายงาน</text>'
        + '<text x="-390" y="50" font-size="46" font-weight="800" fill="#c8102e">ไม่พบแหล่งที่ขึ้นทะเบียน</text>'
        + '<text x="-390" y="112" font-size="28" font-weight="600" fill="#5a6676">21 ต.ค. · ความหมายโดยสรุป</text></g></g>')
# 6 หักมุม: งานวิจัย 2025 เคยทำแผนที่ไว้แล้ว
S[6] = (bg("#2a1e3a", "#4a2a5a")
        + '<g id="s6-paper" transform="translate(700,610) scale(.85)"><g class="pp"><rect x="-300" y="-330" width="600" height="660" rx="16" fill="#fff" stroke="#14202e" stroke-width="7"/>'
        + '<text x="-260" y="-260" font-size="34" font-weight="800" fill="#14202e">งานวิจัยปี 2025</text><text x="-260" y="-212" font-size="28" font-weight="600" fill="#5a6676">Estrada-Belli et al.</text>'
        + f'<image href="assets/lidar.png" x="-260" y="-180" width="520" height="418" preserveAspectRatio="none"/>'
        + '<circle cx="10" cy="-45" r="70" fill="none" stroke="#ff3b3b" stroke-width="8"/>'
        + '<path d="M-260,280 H200 M-260,300 H120" stroke="#9aa7b4" stroke-width="8"/></g></g>'
        + kid("k6", 170, 1000, 1.1, "#ff7a45", "o")
        + '<g id="s6-stamp" transform="translate(250,250) rotate(-10)"><g class="pp"><rect x="-200" y="-56" width="400" height="112" rx="14" fill="none" stroke="#ff3b3b" stroke-width="10"/>'
        + '<text y="22" text-anchor="middle" font-size="56" font-weight="800" fill="#ff3b3b">อัปเดต 11 พ.ย.</text></g></g>')
# 7 ค้นพบ -> ค้นพบซ้ำ + นาฬิกา 72 ชม.
S[7] = (bg("#fff3d0", "#ffe3a0")
        + '<g transform="translate(540,360)"><text text-anchor="middle" y="40" font-size="150" font-weight="800" fill="#9aa7b4">ค้นพบครั้งแรก</text>'
        + '<path id="s7-strike" d="M-470,0 L470,0" stroke="#ff3b3b" stroke-width="22" stroke-linecap="round" pathLength="1"/></g>'
        + '<g id="s7-re" transform="translate(540,600)"><g class="pp"><text text-anchor="middle" y="50" font-size="170" font-weight="800" fill="#16a34a" stroke="#14202e" stroke-width="8" paint-order="stroke fill">ค้นพบซ้ำ</text></g></g>'
        + '<g id="s7-clock" transform="translate(540,880)"><g class="pp"><rect x="-260" y="-70" width="520" height="140" rx="70" fill="#14202e"/>'
        + '<circle cx="-180" r="44" fill="#fff" stroke="#ffd23f" stroke-width="6"/><path id="s7-hand" d="M-180,0 V-32" stroke="#14202e" stroke-width="8" stroke-linecap="round"/>'
        + '<text x="40" y="22" text-anchor="middle" font-size="64" font-weight="800" fill="#ffd23f">&lt; 72 ชม.</text></g></g>')
# 8 ป่าไทย + คอมเมนต์
S[8] = (bg("#9ad8ff", "#e8f7ff")
        + '<path d="M0,620 Q160,470 320,580 T640,540 T1080,600 V1100 H0Z" fill="#2f7d3a" stroke="#14202e" stroke-width="6"/>'
        + '<path d="M0,760 Q260,640 520,740 T1080,720 V1100 H0Z" fill="#3f9a45" stroke="#14202e" stroke-width="6"/>'
        + "".join(f'<g id="s8-q{k}" transform="translate({x},{y})"><g class="pp"><circle r="46" fill="#ffd23f" stroke="#14202e" stroke-width="6"/><text y="20" text-anchor="middle" font-size="60" font-weight="800" fill="#14202e">?</text></g></g>' for k, (x, y) in enumerate([(430, 470), (720, 420), (930, 560)]))
        + kid("k8", 220, 1000, 1.3, "#ff7a45", "smile")
        + '<g id="s8-btn" transform="translate(700,870)"><rect x="-290" y="-70" width="580" height="140" rx="70" fill="#1d6fe0" stroke="#fff" stroke-width="7"/><text y="22" text-anchor="middle" font-size="54" font-weight="800" fill="#fff">คอมเมนต์บอกหน่อย</text></g>')

# ---------- แผนที่ดาวเทียมจริง (world z4 + ภาพละเอียดซ้อน) ----------
MP = json.loads((V / "assets" / "maps.json").read_text(encoding="utf-8"))
WZ, WX0, WY0 = MP["world"]["z"], MP["world"]["x0"], MP["world"]["y0"]
MAPW, MAPH = MP["world"]["w"] * 256, MP["world"]["h"] * 256
def P(lon, lat):
    n = 2 ** WZ
    tx = (lon + 180) / 360 * n; ty = (1 - _m.asinh(_m.tan(_m.radians(lat))) / _m.pi) / 2 * n
    return round((tx - WX0) * 256, 2), round((ty - WY0) * 256, 2)
def sub_img(name):
    m = MP[name]; f = 2 ** (m["z"] - WZ)
    x, y = (m["x0"] / f - WX0) * 256, (m["y0"] / f - WY0) * 256
    return f'<img src="assets/{name}.png" style="position:absolute;left:{x:.3f}px;top:{y:.3f}px;width:{m["w"]*256/f:.3f}px;height:{m["h"]*256/f:.3f}px"/>'
def mpin(i, lon, lat, txt="", col="#ff4d4d", r=18, dy=-56, fs=32, dx=0, ring=0):
    x, y = P(lon, lat)
    lab = (f'<g transform="translate({dx},{dy})"><rect x="{-len(txt)*fs*0.32-18}" y="{-fs*0.8}" width="{len(txt)*fs*0.64+36}" height="{fs*1.5}" rx="12" fill="#14202e" stroke="{col}" stroke-width="3"/>'
           f'<text y="{fs*0.32}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="#fff">{txt}</text></g>') if txt else ""
    rg = f'<circle class="rg" r="{ring}" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-width="6" stroke-dasharray="22 12"/>' if ring else ""
    dot = f'<circle class="pc" r="{r}" fill="{col}" stroke="#fff" stroke-width="5"/>' if r else ""
    return f'<g class="pin" id="{i}" data-x="{x}" data-y="{y}">{rg}{dot}{lab}</g>'
MAYA = (-89.6, 18.2)      # เขตป่ามายาที่ราบต่ำ (โดยประมาณ ไม่ใช่พิกัดจุดที่เจอ)
PERU = (-72.0, -13.5)
MEXC = (-99.13, 19.43)
OV = {}
OV[0] = mpin("m0-p", *MAYA, "ป่ามายา · เม็กซิโก", "#ffd23f", 0, -230, 34, 0, 190)
OV[1] = mpin("m1-peru", *PERU, "เปรู", "#ff4d4d", 18, -56, 36) + mpin("m1-maya", *MAYA, "เขตมายา", "#ffd23f", 14, -50, 30)
OV[2] = mpin("m2-p", *MAYA, "", "#ffd23f", 0, 0, 30, 0, 190)
OV[3] = mpin("m3-p", *MAYA, "ไลดาร์ NASA ~1,200 ตร.กม.", "#4cff9a", 0, -240, 32, 0, 190)
OV[4] = mpin("m4-p", *MAYA, "พิกัดจริง ไม่เปิดเผย", "#ffd23f", 0, -200, 32, 0, 150)
OV[5] = mpin("m5-p", *MEXC, "INAH · เม็กซิโกซิตี", "#ff4d4d", 18, -56, 32) + mpin("m5-m", *MAYA, "", "#ffd23f", 0, 0, 30, 0, 90)
OV[6] = mpin("m6-p", *MAYA, "ทำแผนที่ไว้แล้ว ปี 2025", "#ff3b3b", 0, -230, 34, 0, 190)
OV[7] = mpin("m7-p", *MAYA, "ค้นพบซ้ำ", "#16a34a", 0, -230, 36, 0, 190)
OV[8] = (mpin("m8-a", 98.9, 18.6, "?", "#ffd23f", 20, -60, 40) + mpin("m8-b", 99.0, 15.4, "?", "#ffd23f", 20, -60, 40)
         + mpin("m8-c", 101.4, 14.4, "?", "#ffd23f", 20, -60, 40))
OVHTML = "".join(f'<g id="ov{i}" style="opacity:0">{OV[i]}</g>' for i in range(N))
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/world.jpg" width="{MAPW}" height="{MAPH}"/>{sub_img("maya")}{sub_img("thai")}'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif;overflow:visible">{OVHTML}</svg></div>')
FOC = [(-89.6, 17.6, 9.0), (-82.0, 3.0, 1.25), (-89.6, 17.4, 6.5), (-89.6, 17.4, 7.5), (-89.6, 17.6, 12.0),
       (-94.5, 18.0, 4.0), (-89.6, 17.6, 9.0), (-89.6, 17.6, 7.0), (100.6, 15.6, 6.0)]
CAM = [[*P(a, b), c] for a, b, c in FOC]
MID = [*P(5.0, 20.0), 0.42]   # ฉาก 8 บินผ่านโลกจากเม็กซิโกมาไทย

SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515">{S[i]}</svg>' for i in range(N))
TAGS = ["AI 48 ตัว · <r>หาพีระมิด</r>", "เริ่มจาก · <r>คำถามเดียว</r>", "LiDAR · <r>ลบป่าออก</r>", "48 AI · <r>ดูทั้งคืน</r>", "เจอแล้ว · <r>ใต้ป่า</r>",
        "ทางการตอบ · <r>ไม่มีในทะเบียน</r>", "หักมุม · <r>มีคนเจอก่อน</r>", "ค้นพบ<r>ซ้ำ</r> · ใน 3 วัน", "ป่าไทย · <r>จะเจออะไร?</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(TAGS))

JS = r'''
      for (var i = 0; i < N; i++) {
        var s = SC[i], e = SCE[i];
        tl.set("#sc" + i, { opacity: 1 }, s); tl.set("#sc" + i, { opacity: 0 }, e);
        if (i > 0) tl.fromTo("#sc" + i, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.45, ease: "power2.out", immediateRender: false }, s);
        tl.to("#sc" + i, { scale: 1.05, duration: Math.max(0.5, e - s), ease: "none", transformOrigin: "50% 60%" }, s + 0.4);
        if (i > 0) tl.fromTo("#t" + i, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, s + 0.05);
        if (i < N - 1) tl.set("#t" + i, { opacity: 0 }, e - 0.05);
        var kk = document.querySelectorAll("#sc" + i + " g[id^=\"k\"]");
        for (var q = 0; q < kk.length; q++) if (/^k\d+$/.test(kk[q].id)) tl.fromTo("#" + kk[q].id + "-head", { rotation: -4, transformOrigin: "50% 100%" }, { rotation: 4, duration: 0.7, yoyo: true, repeat: Math.ceil((e - s) / 0.7), ease: "sine.inOut", immediateRender: false }, s);
      }
      var at = function (i, f) { return SC[i] + f * (SCE[i] - SC[i]); };
      var pop = function (sel, t) { tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2.5)", immediateRender: false }, t); };

      // ---- แผนที่จริง (กล้องซูมต่อฉาก) ----
      var plane = document.getElementById("mapplane"), CY = 640, cam = { fx: D.CAM[0][0], fy: D.CAM[0][1], s: D.CAM[0][2] };
      function applyCam() {
        plane.style.transform = "translate(" + (540 - cam.fx * cam.s) + "px," + (CY - cam.fy * cam.s) + "px) scale(" + cam.s + ")";
        var pins = document.querySelectorAll(".pin"); for (var q = 0; q < pins.length; q++) { var el = pins[q]; el.setAttribute("transform", "translate(" + el.dataset.x + "," + el.dataset.y + ") scale(" + (1 / cam.s).toFixed(4) + ")"); }
      }
      applyCam();
      for (var i = 0; i < N; i++) {
        var c = D.CAM[i];
        tl.set("#ov" + i, { opacity: 1 }, SC[i]); tl.set("#ov" + i, { opacity: 0 }, SCE[i]);
        if (i === 8) {
          tl.to(cam, { fx: D.MID[0], fy: D.MID[1], s: D.MID[2], duration: 1.1, ease: "power2.in", onUpdate: applyCam }, SC[8] - 0.3);
          tl.to(cam, { fx: c[0], fy: c[1], s: c[2], duration: 1.4, ease: "power2.out", onUpdate: applyCam }, SC[8] + 0.8);
          continue;
        }
        tl.to(cam, { fx: c[0], fy: c[1], s: c[2], duration: i === 0 ? 0.01 : 1.3, ease: "power2.inOut", onUpdate: applyCam }, i === 0 ? 0 : SC[i] - 0.1);
        tl.to(cam, { s: c[2] * 1.08, duration: Math.max(0.5, SCE[i] - SC[i] - 1.7), ease: "none", onUpdate: applyCam }, SC[i] + 1.6);
      }
      ["#m0-p", "#m2-p", "#m3-p", "#m4-p", "#m6-p", "#m7-p"].forEach(function (id, k) { var ii = [0, 2, 3, 4, 6, 7][k];
        tl.fromTo(id + " .rg", { scale: 0.9, transformOrigin: "50% 50%" }, { scale: 1.08, duration: 0.6, yoyo: true, repeat: Math.ceil((SCE[ii] - SC[ii]) / 0.6), ease: "sine.inOut", immediateRender: false }, SC[ii]); });
      ["#m1-peru", "#m5-p"].forEach(function (id, k) { var ii = [1, 5][k];
        tl.fromTo(id + " .pc", { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.6, duration: 0.5, yoyo: true, repeat: Math.ceil((SCE[ii] - SC[ii]) / 0.5), ease: "sine.inOut", immediateRender: false }, SC[ii]); });
      ["#m8-a", "#m8-b", "#m8-c"].forEach(function (id, k) { tl.fromTo(id, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, SC[8] + 2.3 + k * 0.4); });

      // 0 ฮุก: ลอกป่าเป็นไลดาร์ (เริ่มทันที เฟรมแรกเห็นป่า+แผนที่)
      tl.to("#s0-clip", { attr: { width: 1080 }, duration: 2.6, ease: "power1.inOut" }, 0.4);
      tl.fromTo("#s0-scan", { x: 0 }, { x: 1080, duration: 2.6, ease: "power1.inOut", immediateRender: false }, 0.4);
      tl.to("#s0-scan", { opacity: 0, duration: 0.2 }, 3.0);
      tl.to("#s0-ring", { opacity: 1, duration: 0.3 }, 3.1);
      tl.fromTo("#s0-ring", { scale: 1.4, transformOrigin: "0px 0px" }, { scale: 1, duration: 0.5, ease: "back.out(2)", immediateRender: false }, 3.1);
      tl.fromTo("#s0-ai", { scale: 0.4, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)", immediateRender: false }, 1.0);
      // 1 แชทถาม-ตอบ
      pop("#s1-q .pp", SC[1] + 1.2); pop("#s1-a .pp", at(1, 0.78));
      tl.fromTo("#k1-ar", { rotation: 0, transformOrigin: "44px -132px" }, { rotation: -20, duration: 0.4, ease: "power2.out", immediateRender: false }, SC[1] + 0.5);
      // 2 เครื่องบินบินผ่าน ป่าหายตามหลัง
      tl.fromTo("#s2-plane", { x: 0 }, { x: 1500, duration: SCE[2] - SC[2] - 0.6, ease: "none", immediateRender: false }, SC[2] + 0.3);
      tl.fromTo("#s2-clip", { attr: { x: 0 } }, { attr: { x: 1080 }, duration: SCE[2] - SC[2] - 0.6, ease: "none", immediateRender: false }, SC[2] + 0.3);
      tl.fromTo("#s2-plane-laser", { opacity: 0.4 }, { opacity: 1, duration: 0.1, yoyo: true, repeat: 50, immediateRender: false }, SC[2] + 0.3);
      pop("#s2-lab", at(2, 0.6));
      // 3 สแกน 48 ช่อง ตามลำดับสุ่มคงที่ + ตัวนับ
      var cells = document.querySelectorAll(".s3c"), order = [], seed = 7;
      for (var q3 = 0; q3 < cells.length; q3++) order.push(q3);
      order.sort(function (a, b) { seed = (seed * 9301 + 49297) % 233280; return (a * 7 + seed) % 11 - 5; });
      var dur3 = (SCE[3] - SC[3]) * 0.7;
      order.forEach(function (ci, k) { var t = SC[3] + 0.4 + k * dur3 / cells.length;
        tl.fromTo(cells[ci], { opacity: 0 }, { opacity: 0.45, duration: 0.08, yoyo: true, repeat: 1, immediateRender: false }, t); });
      var cnt = { v: 0 }, cntEl = document.getElementById("s3-cnt");
      tl.to(cnt, { v: 48, duration: dur3, ease: "none", onUpdate: function () { cntEl.textContent = "AI 48 ตัว · ดูแล้ว " + Math.round(cnt.v) + " รูป"; } }, SC[3] + 0.4);
      tl.to("#s3-hit", { opacity: 1, duration: 0.2 }, SC[3] + 0.5 + dur3);
      tl.fromTo("#s3-hit", { strokeWidth: 10 }, { strokeWidth: 18, duration: 0.25, yoyo: true, repeat: 5, immediateRender: false }, SC[3] + 0.6 + dur3);
      // 4 ป้ายสิ่งที่เจอ ตามคำพูด
      tl.fromTo("#s4-img", { scale: 1.25, transformOrigin: "560px 470px" }, { scale: 1, duration: 1.2, ease: "power2.out", immediateRender: false }, SC[4]);
      pop("#s4-cliff", at(4, 0.12)); pop("#s4-f0 .pp", at(4, 0.28)); pop("#s4-f1 .pp", at(4, 0.42)); pop("#s4-f2 .pp", at(4, 0.62));
      for (var h4 = 0; h4 < 3; h4++) pop("#s4-h" + h4 + " .pp", at(4, 0.72) + h4 * 0.2);
      // 5 อีเมลบิน + ปฏิทิน 20 -> 21 + จดหมายตอบ
      tl.fromTo("#s5-mail", { x: 0, y: 0, rotation: 0 }, { x: 680, y: -120, rotation: 12, opacity: 0, duration: 1.2, ease: "power2.in", immediateRender: false }, SC[5] + 0.6);
      tl.call(function () { document.getElementById("s5-day").textContent = "20"; }, null, SC[5]);
      tl.call(function () { document.getElementById("s5-day").textContent = "21"; }, null, at(5, 0.45));
      tl.fromTo("#s5-day", { scale: 1.5, transformOrigin: "820px 370px" }, { scale: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }, at(5, 0.45));
      pop("#s5-letter .pp", at(5, 0.55));
      // 6 กระดาษงานวิจัย + ตราประทับ
      pop("#s6-paper .pp", SC[6] + 1.0);
      tl.fromTo("#s6-stamp .pp", { scale: 2.2, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.25, ease: "power3.in", immediateRender: false }, SC[6] + 0.3);
      // 7 ขีดฆ่า -> ค้นพบซ้ำ -> นาฬิกา
      tl.set("#s7-strike", { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
      tl.to("#s7-strike", { strokeDashoffset: 0, duration: 0.4, ease: "power2.in" }, SC[7] + 0.9);
      tl.fromTo("#s7-re .pp", { scale: 1.8, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.3, ease: "power3.in", immediateRender: false }, SC[7] + 1.6);
      pop("#s7-clock .pp", at(7, 0.65));
      tl.fromTo("#s7-hand", { rotation: 0, svgOrigin: "-180 0" }, { rotation: 1080, duration: 2.0, ease: "power1.inOut", immediateRender: false }, at(7, 0.65));
      // 8 เครื่องหมายคำถาม + ปุ่มคอมเมนต์
      for (var q8 = 0; q8 < 3; q8++) { pop("#s8-q" + q8 + " .pp", SC[8] + 0.8 + q8 * 0.35); tl.to("#s8-q" + q8 + " .pp", { y: -14, duration: 0.6, yoyo: true, repeat: 5, ease: "sine.inOut" }, SC[8] + 1.4 + q8 * 0.2); }
      tl.fromTo("#s8-btn", { scale: 0.3, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2.5)", immediateRender: false }, at(8, 0.55));
      tl.fromTo("#s8-btn", { scale: 1 }, { scale: 1.08, duration: 0.4, yoyo: true, repeat: 3, immediateRender: false, transformOrigin: "0px 0px" }, at(8, 0.55) + 0.5);
'''
DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, TOTAL=TOTAL, CAM=CAM, MID=MID, MAPW=MAPW, MAPH=MAPH)
tpl = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%SCENES%%": SCENES, "%%LOW%%": "", "%%MAP%%": MAPHTML, "%%TAGS%%": tags_html, "%%SCENEJS%%": JS, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    tpl = tpl.replace(k, v)
(V / "index.html").write_text(tpl, encoding="utf-8")
if __name__ == "__main__":
    print("เขียน video/index.html", TOTAL, "วินาที")
