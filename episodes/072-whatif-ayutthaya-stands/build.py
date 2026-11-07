"""ตอน 072 What if กรุงศรีอยุธยาไม่เสียกรุงครั้งที่ 2 — แผนที่ย้อนยุค + น้องกกชุดตามยุคในกรอบ (ฟอร์แมต ep.071)
python build.py -> video/index.html  (ต้องมี video/timing_gm.json, video/audio_gm/NN.json จาก make_voice_el.py)
ตัวช่วยตัวละคร/แผนที่ยกมาจาก ep.071 (_helpers_chars.py, _helpers_map.py)"""
import json, re, math as _m
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L, TEMPO = T["total"], T["lines"], T.get("tempo", 1.0)
N = len(L)
SC = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
INK, SKIN, SEAL, GOLD, PAPER = "#2a1606", "#ffd9b0", "#b3261e", "#e8b23a", "#f3e2bd"
SHAN, MON, ARAK, BURM, BRIT = "#2e8b57", "#2c5fb3", "#7b3fa8", "#c0392b", "#9b1c1c"
QING = "#2c5fb3"
CHS = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]
def W(i, word):
    t = L[i]["text"]; k = t.find(word); assert k >= 0, (i, word)
    return round(L[i]["start"] + CHS[i][k]["t"] / TEMPO, 2)
END0 = round(L[0]["start"] + (CHS[0][-1]["t"] + CHS[0][-1]["d"]) / TEMPO, 2)
K = dict(notfall=W(0, "ไม่แตก"), bkk0=W(0, "กรุงเทพ"), end=END0,
         siege=W(1, "ทัพพม่า"), wall=W(1, "จนกำแพง"), burn=W(1, "เมืองถูกเผา"), docs=W(1, "และเอกสาร"),
         taksin=W(2, "พระเจ้าตาก"), thon=W(2, "แล้วตั้ง"), bkk=W(2, "ก่อนจะข้าม"),
         china=W(3, "ตอนนั้นจีน"), faster=W(3, "ถ้าจีน"), retreat=W(3, "พม่าอาจ"),
         wif=W(4, "ถ้ากรุงศรี"), capital=W(4, "เมืองหลวง"), bangkok=W(4, "ส่วนบางกอก"), port=W(4, "อาจเป็นแค่"), mega=W(4, "ไม่ใช่มหา"),
         wat=W(5, "วัด"), read=W(5, "เราอาจ"), live=W(5, "และอยุธยา"), kyoto=W(5, "แบบเกียว"),
         wait=W(6, "แต่เดี๋ยว"), lowland=W(6, "อยุธยาอยู่"), mega2=W(6, "ถ้าเป็น"), flood=W(6, "น้ำท่วมใหญ่"), worse=W(6, "อาจหนัก"),
         ayu8=W(7, "เมืองหลวงไทย"), bkk8=W(7, "หรือกรุง"), cmt=W(7, "คอมเมนต์"))

# ---------- ซับ ----------
SHOW = [("สองพันสามร้อยสิบ", "2310"), ("ปีห้าสี่", "ปี 54"), ("สิบล้าน", "10 ล้าน")]
HI = (r"(กรุงศรีอยุธยา|กรุงศรี|อยุธยา|กรุงเทพฯ!?\??|ไม่แตก…?|2310|พม่า|ถูกเผา|วอดไปเกือบหมด|พระเจ้าตาก|ธนบุรี|จีน|บางกอก|เมืองท่า\S*|10 ล้าน\S*|พงศาวดาร\S*|"
      r"เกียวโต\S*|เดี๋ยวก่อน!?|น้ำท่วม\S*|ปี 54|หลายเท่า|คอมเมนต์\S*)")
CAPS = []
for i, ln_ in enumerate(L):
    chars, text = CHS[i], ln_["text"]; assert len(chars) == len(text), (i, len(chars), len(text))
    words, pos = [], 0
    for w in text.split(" "): words.append((w, pos)); pos += len(w) + 1
    chunks, cur = [], None
    for w, p in words:
        if cur and len(cur[0]) + len(w) <= 24: cur = (cur[0] + " " + w, cur[1], p + len(w) - 1)
        else:
            if cur: chunks.append(cur)
            cur = (w, p, p + len(w) - 1)
    chunks.append(cur)
    for k, (s, a, b) in enumerate(chunks):
        t0 = ln_["start"] + chars[a]["t"] / TEMPO
        t1 = ln_["start"] + (chars[chunks[k + 1][1]]["t"] if k + 1 < len(chunks) else chars[b]["t"] + chars[b]["d"] + 0.2) / TEMPO
        for x, y in SHOW: s = s.replace(x, y)
        s = re.sub(r"([ก-๙])(\d)", r"\1 \2", s)
        last = k + 1 == len(chunks)
        CAPS.append([re.sub(HI, r"<y>\1</y>", s), round(0 if (i == 0 and k == 0) else t0, 2),
                     round((SCE[i] - 0.05 if i < N - 1 else TOTAL) if last else t1, 2)])

exec(open(HERE / "_helpers_chars.py", encoding="utf-8").read())
# ชุดเพิ่มของตอนนี้
_hat_old = hat_svg
def hat_svg(h):
    return {"hood": '<path d="M-98,14 Q-104,-112 0,-114 Q104,-112 98,14 Q88,-58 0,-70 Q-88,-58 -98,14Z" fill="#f1c40f" stroke="#14202e" stroke-width="6"/>',
            "qing": '<path d="M-104,-46 L0,-128 L104,-46 Q0,-30 -104,-46Z" fill="#2c2c2c" stroke="#14202e" stroke-width="6"/><circle cy="-128" r="14" fill="#c0392b" stroke="#14202e" stroke-width="4"/>'}.get(h) or _hat_old(h)
_kid_old = kid
def kid(p, x, y, s, era, face="o", extra="", left=""):
    if era == "modern": return chibi(p, x, y, s, top="#4cc3ff", pants="#2c3e66", style="long", hat="", face=face, extra=extra, left=left, belt="#d9534f")
    if era == "rain": return chibi(p, x, y, s, top="#f1c40f", pants="#2c3e66", style="long", hat="hood", face=face, extra=extra, left=left, belt="#d4a017")
    return _kid_old(p, x, y, s, era, face, extra, left)

def prang(x, y, s=1.0, col="#c98a4a", op=1):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><path d="M-70,0 V-60 H70 V0Z M-55,-60 V-110 H55 V-60Z" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-45,-110 Q-50,-260 0,-330 Q50,-260 45,-110Z" fill="{col}" stroke="{INK}" stroke-width="5"/><path d="M-36,-160 H36 M-30,-210 H30 M-22,-260 H22" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M0,-330 V-380" stroke="{INK}" stroke-width="8"/></g>')
def sign(txt, col, ang=-8):
    return (f'<g transform="translate(150,-60) rotate({ang})"><path d="M0,0 V-150" stroke="#5a3a1a" stroke-width="10"/><rect x="-120" y="-280" width="240" height="130" rx="14" fill="{PAPER}" stroke="#14202e" stroke-width="6"/>'
            f'<text y="-196" text-anchor="middle" font-size="54" font-weight="800" fill="{col}">{txt}</text></g>')
def lsign(txt, col):
    return (f'<g transform="translate(-150,-60) rotate(-8)"><path d="M0,0 V-150" stroke="#5a3a1a" stroke-width="10"/><rect x="-120" y="-280" width="240" height="130" rx="14" fill="{PAPER}" stroke="#14202e" stroke-width="6"/>'
            f'<text y="-196" text-anchor="middle" font-size="54" font-weight="800" fill="{col}">{txt}</text></g>')
LEAVES = '<g transform="translate(70,-110)"><rect x="-10" y="-30" width="120" height="40" rx="8" fill="#d9b779" stroke="#5a2a10" stroke-width="5"/><rect x="-6" y="-46" width="120" height="40" rx="8" fill="#e8c98a" stroke="#5a2a10" stroke-width="5"/><path d="M0,-26 H100 M4,-10 H96" stroke="#8a5a2a" stroke-width="3"/></g>'
BOOK = '<g transform="translate(0,-40)"><path d="M-130,0 Q-60,-30 0,0 Q60,-30 130,0 L130,90 Q60,60 0,90 Q-60,60 -130,90Z" fill="#fbf3dc" stroke="#14202e" stroke-width="6"/><path d="M0,0 V90" stroke="#14202e" stroke-width="5"/><path d="M-110,20 Q-60,4 -20,20 M-110,44 Q-60,28 -20,44 M20,20 Q60,4 110,20 M20,44 Q60,28 110,44" stroke="#8a5a2a" stroke-width="4" fill="none"/></g>'
HORSE = ('<g fill="#1a0e06"><ellipse cx="0" cy="-170" rx="150" ry="62"/><path d="M110,-200 L190,-320 L250,-300 L235,-270 L180,-250 L150,-160Z"/><path d="M-140,-190 Q-230,-170 -220,-90 Q-190,-150 -140,-160Z"/>'
         '<rect x="-120" y="-130" width="26" height="130" rx="10"/><rect x="-70" y="-130" width="26" height="130" rx="10"/><rect x="60" y="-130" width="26" height="130" rx="10"/><rect x="100" y="-130" width="26" height="130" rx="10"/>'
         '<circle cx="10" cy="-330" r="44"/><path d="M-30,-300 L50,-300 L60,-210 L-40,-210Z"/><path d="M40,-290 L130,-430" stroke="#1a0e06" stroke-width="14" stroke-linecap="round"/>'
         '<path d="M-14,-372 L10,-420 L34,-372Z"/></g>')

S = {}
# 0 ฮุก: น้องกกชุดไพร่อยุธยาบนกำแพงเมืองที่ยังสวยงาม ชี้ลงไปทางใต้ "?"
S[0] = (sky(0, "#f7d27a", "#f3b45a", "#f5dca0")
        + prang(820, 760, 1.0, "#d9a441") + prang(640, 760, .7, "#d9a441") + prang(980, 770, .6, "#d9a441") + stupa(470, 770, .7, "#e3b35a")
        + wall("#c98a4a", 800) + '<path d="M0,1000 H1080 V1100 H0Z" fill="#7a4a2a"/>'
        + '<g id="k0j">' + kid("k0", 300, 800, 1.15, "ayu", "o") + '</g>'
        + bubble("s0-q", 520, 470, "?", 170))
# 1 ล้อมกรุง: ทหารพม่าพังกำแพง ไฟลุก น้องกกหอบใบลานวิ่งหนี ใบลานปลิวไหม้
S[1] = (sky(1, "#3a1206", "#c2410c", "#ff9a3c")
        + prang(820, 780, 1.0, "#3a1a0c", .85) + prang(600, 780, .7, "#3a1a0c", .85)
        + wall("#b8673a", 780) + f'<path id="s1-crack" d="M560,780 l30,60 l-24,40 l36,70" pathLength="1" stroke="{INK}" stroke-width="8" fill="none"/>'
        + '<g id="s1-fire" style="opacity:0">' + "".join(flame("", x, 760, s) for x, s in [(140, 1.3), (420, 1.6), (700, 1.2), (960, 1.7)]) + '</g>'
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#6b3a1c"/>'
        + '<g id="s1-bm">' + "".join(soldier(f"b1{j}", 640 + j * 150, 1010, .66, BURM, "helm", "mad", "long", "#3a1a1a", SPEAR) for j in range(3)) + '</g>'
        + '<g id="s1-kid">' + kid("k1", 260, 1010, .95, "ayu", "o", LEAVES) + '</g>'
        + '<g id="s1-lv">' + "".join(f'<rect class="lf" x="{300 + j * 40}" y="{740 - j * 10}" width="70" height="22" rx="6" fill="#e8c98a" stroke="#5a2a10" stroke-width="4"/>' for j in range(5)) + '</g>'
        + cal("s1-cal", 860, 380, "เดือน ถูกล้อม"))
# 2 กู้เอกราช: เงาพระเจ้าตากบนหลังม้า น้องกกชุดทหารธนบุรีวิ่งตาม
S[2] = (sky(2, "#f9c06a", "#f08a3a", "#f7d89a") + '<circle cx="840" cy="420" r="120" fill="#ffe08a" opacity=".8"/>'
        + '<path d="M0,900 Q300,860 540,900 T1080,890 V1100 H0Z" fill="#9c6a3a"/><path d="M0,1000 H1080 V1100 H0Z" fill="#7a4a2a"/>'
        + '<g id="s2-tak"><g transform="translate(720,1000) scale(.95)">' + HORSE + '</g></g>'
        + '<g id="s2-kid">' + kid("k2", 260, 1010, 1.0, "ayus", "smile", SWORD) + '</g>'
        + bubble("s2-go", 330, 460, "สู้!!", 100, "#fff7e6"))
# 3 จีนบุกพม่า: ทหารพม่าได้ยินฆ้องแล้ววิ่งกลับ ทหารจีนชิงทางขวา น้องกกแอบหลังเจดีย์
GONG = '<g id="s3-gong" style="opacity:0"><g transform="translate(880,420)"><circle r="90" fill="#d4a017" stroke="#14202e" stroke-width="8"/><circle r="40" fill="#f1c40f" stroke="#8a6a10" stroke-width="5"/><path d="M-120,-110 H120" stroke="#5a3a1a" stroke-width="12"/></g></g>'
S[3] = (sky(3, "#7fb3d5", "#d6c7a1", "#e8d7b0") + '<path d="M0,1000 H1080 V1100 H0Z" fill="#9c7a4a"/>'
        + stupa(170, 1000, 1.0, "#c98a4a") + GONG
        + '<g id="s3-bm">' + "".join(soldier(f"b3{j}", 340 + j * 150, 1010, .66, BURM, "helm", "o", "long", "#3a1a1a", SPEAR) for j in range(3)) + '</g>'
        + '<g id="s3-qg">' + "".join(soldier(f"q3{j}", 860 + j * 130, 1010, .62, QING, "qing", "mad", "long", "#1a1a2a", SPEAR) for j in range(2)) + '</g>'
        + '<g id="s3-kid">' + kid("k3", 90, 1010, .85, "ayu", "smile") + '</g>'
        + bubble("s3-back", 520, 520, "ถอย!!", 90, "#fff7e6"))
# 4 WHAT IF: น้องกกยุคใหม่หน้าวัดไชยวัฒนารามที่สมบูรณ์ รถไฟฟ้าวิ่งผ่าน
SKY = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1000 - y}" fill="#b9a68a" stroke="#8a7a5a" stroke-width="3"/>' for x, y, w in [(30, 420, 110), (160, 360, 90), (880, 380, 120), (960, 300, 100), (780, 470, 90)])
S[4] = (sky(4, "#ffe7a8", "#f7c66a", "#f3dcaa") + '<g opacity=".7">' + SKY + '</g>'
        + '<path d="M0,620 H1080" stroke="#8a7a5a" stroke-width="18"/>' + "".join(f'<rect x="{x}" y="620" width="18" height="380" fill="#8a7a5a"/>' for x in (120, 520, 920))
        + '<g id="s4-train"><g transform="translate(0,560)"><rect x="0" y="0" width="420" height="56" rx="20" fill="#f4f1e6" stroke="#14202e" stroke-width="5"/><rect x="0" y="22" width="420" height="10" fill="#d4a017"/>'
          + "".join(f'<rect x="{30 + k * 70}" y="8" width="44" height="18" rx="4" fill="#4c7aa8"/>' for k in range(5)) + '</g></g>'
        + prang(700, 1000, 1.05, "#e0a84a") + prang(520, 1000, .6, "#e0a84a") + prang(880, 1000, .6, "#e0a84a")
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#7a5a3a"/>'
        + '<g id="s4-kid">' + kid("k4", 230, 1010, 1.05, "modern", "smile") + '</g>'
        + '<g transform="translate(540,300)"><g id="s4-wif" style="opacity:0"><rect x="-230" y="-70" width="460" height="120" rx="16" fill="#2a1606" stroke="#ffcf4a" stroke-width="8"/>'
          '<text y="28" text-anchor="middle" font-size="84" font-weight="800" fill="#ffcf4a">WHAT IF</text></g></g>')
# 5 หอหลวง: น้องกกอ่านพงศาวดารเล่มหนา
SHELF = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="70" fill="{c}" stroke="#14202e" stroke-width="3"/>'
                for row, y in enumerate((300, 420, 540, 660)) for k, (x, w, c) in enumerate([(60 + j * 52 + (row % 2) * 10, 44, ["#b3261e", "#2c5fb3", "#2e8b57", "#d4a017", "#7b3fa8"][(j + row) % 5]) for j in range(18)]))
S[5] = (sky(5, "#4a2a14", "#5a3418", "#6b3f1e") + SHELF + "".join(f'<path d="M40,{y + 70} H1040" stroke="#2a1606" stroke-width="12"/>' for y in (300, 420, 540, 660))
        + '<path d="M0,900 H1080 V1100 H0Z" fill="#3a2010"/>'
        + '<g id="s5-kid">' + kid("k5", 540, 1010, 1.1, "modern", "o") + '<g transform="translate(540,1010) scale(1.1)"><g id="s5-book">' + BOOK + '</g></g></g>'
        + bubble("s5-wow", 800, 360, "ฉบับเต็ม!", 72, "#ffcf4a"))
# 6 น้ำท่วม: น้องกกเสื้อกันฝนยืนในน้ำ ตึกสูงจมครึ่ง
RAIN = "".join(f'<path class="rn" d="M{x},{y} l-30,90" stroke="#cfe3ee" stroke-width="4" opacity=".7"/>' for x, y in [((k * 137) % 1080 + 30, 150 + (k * 233) % 760) for k in range(40)])
S[6] = (sky(6, "#2c3440", "#4a5664", "#6a7684")
        + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1000 - y}" fill="#5a6470" stroke="#2a323c" stroke-width="4"/>' for x, y, w in [(40, 380, 160), (240, 300, 130), (720, 340, 150), (900, 260, 140)])
        + prang(560, 960, .7, "#7a6a5a")
        + '<g id="s6-kid">' + kid("k6", 400, 1010, 1.05, "rain", "sad") + '</g>'
        + '<g id="s6-water"><path d="M0,890 Q90,870 180,890 T360,890 T540,890 T720,890 T900,890 T1080,890 V1100 H0Z" fill="#5d7f96" opacity=".88"/>'
          + "".join(f'<path d="M{x},{y} q30,-12 60,0" stroke="#cfe3ee" stroke-width="5" fill="none"/>' for x, y in [(80, 860), (300, 900), (620, 870), (860, 940)]) + '</g>'
        + '<g id="s6-rain">' + RAIN + '</g>')
# 7 ปิด: น้องกกถือป้าย อยุธยา / กรุงเทพฯ + ปุ่มคอมเมนต์
S[7] = (sky(7, "#3a1a0a", "#8a4a1a", "#e0a050") + prang(140, 1000, .7, "#5a3418", .6) + prang(940, 1000, .7, "#5a3418", .6)
        + '<path d="M0,990 H1080 V1100 H0Z" fill="#5a3a1a"/>'
        + '<g id="s7-kid">' + kid("k7", 540, 1005, 1.1, "ayu", "smile", '<g id="s7-r">' + sign("กรุงเทพฯ", "#2c5fb3", 8) + '</g>', '<g id="s7-l">' + lsign("อยุธยา", "#b3261e") + '</g>') + '</g>'
        + '<g transform="translate(540,300)"><g id="s7-cmt" style="opacity:0"><rect x="-260" y="-70" width="520" height="130" rx="65" fill="#ffcf4a" stroke="#2a1606" stroke-width="8"/>'
          '<path d="M-236,-30 h70 a14,14 0 0 1 14,14 v40 a14,14 0 0 1 -14,14 h-40 l-20,20 v-20 h-10 a14,14 0 0 1 -14,-14 v-40 a14,14 0 0 1 14,-14Z" fill="#2a1606"/>'
          '<text x="60" y="22" text-anchor="middle" font-size="56" font-weight="800" fill="#2a1606">คอมเมนต์เลย!</text></g></g>')

exec(open(HERE / "_helpers_map.py", encoding="utf-8").read())
AYU, BKK, THON, CHAN, AVA = (100.57, 14.35), (100.52, 13.75), (100.47, 13.72), (102.10, 12.61), (95.99, 21.86)
DAWEI, CMAI = (98.20, 14.08), (98.99, 18.79)
CHAO = [(100.12, 15.70), (100.3, 15.2), (100.45, 14.8), AYU, (100.55, 14.0), BKK, (100.58, 13.5)]
IRRA = [(97.4, 25.38), (97.24, 24.27), (96.33, 24.18), (96.0, 22.9), (96.08, 21.97), (95.95, 21.85), (95.08, 21.33), (94.86, 21.17), (94.93, 20.15), (95.22, 18.82), (95.46, 17.65), (95.3, 16.6)]
GRID = "".join(ink(f"g{k}", [(lon, 6), (lon, 29)], INK, 1.5, .35, "0.004 0.006") for k, lon in enumerate(range(92, 107, 2))) + \
       "".join(ink(f"h{k}", [(92, lat), (106.5, lat)], INK, 1.5, .35, "0.004 0.006") for k, lat in enumerate(range(6, 30, 2)))
RIVERS = ink("rv0", CHAO, "#3b2a8a", 5, .6) + ink("rv1", IRRA, "#3b2a8a", 4, .45)
CITIES = pin("cAyu", *AYU, city("กรุงศรีอยุธยา", 0, -38, 36)) + pin("cAva", *AVA, city("อังวะ (พม่า)", -90, 10, 32))
FLOOD = [(99.9, 16.3), (100.5, 16.1), (100.95, 15.3), (100.95, 14.4), (100.85, 13.9), (100.62, 13.62), (100.3, 13.7), (100.15, 14.3), (100.0, 15.0), (99.75, 15.7)]

OV = {}
# 0 ฮุก: ลูกศรทัพพม่าล้อมกรุงศรี -> โล่ทอง "ไม่แตก" -> ป้ายกรุงเทพฯ ถูกขีดฆ่า "?"
OV[0] = (pin("burn", *AYU, '<circle r="90" fill="url(#burnG)"/>')
         + arrow("h0a", [(100.0, 15.6), (100.3, 14.9), (100.45, 14.5)], BURM, 0.0, 0.9, 9)
         + arrow("h0b", [(99.7, 14.0), (100.2, 14.2), (100.45, 14.3)], BURM, 0.2, 0.9, 9)
         + pin("shield", *AYU, f'<circle style="opacity:0" data-t="{K["notfall"] + 0.3}" data-k="pop" r="70" fill="rgba(255,207,74,.25)" stroke="#ffcf4a" stroke-width="8"/>')
         + pin("cBkk0", *BKK, f'<g transform="translate(70,30)"><text text-anchor="middle" font-size="40" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="8" paint-order="stroke">กรุงเทพฯ</text>'
                               f'<path d="M-90,-14 L90,-14" pathLength="1" stroke="{SEAL}" stroke-width="10" data-t="{K["bkk0"] + 0.5}" data-k="draw" data-d="0.3"/>'
                               f'<text style="opacity:0" data-t="{K["bkk0"] + 0.8}" data-k="pop" x="120" y="10" font-size="90" font-weight="800" fill="{SEAL}" stroke="{PAPER}" stroke-width="8" paint-order="stroke">?</text></g>'))
# 1 ล้อมกรุง: ทัพเหนือ (เชียงใหม่) + ทัพตะวันตก (ทวาย) -> ตราแตก -> เมืองไหม้
OV[1] = (pin("cCm", *CMAI, city("เชียงใหม่", 0, -34, 30)) + pin("cDw", *DAWEI, city("ทวาย", -70, 10, 30))
         + arrow("a1n", [CMAI, (99.6, 17.4), (100.1, 15.8), (100.45, 14.6)], BURM, K["siege"], 1.3, 10)
         + arrow("a1w", [DAWEI, (99.0, 13.85), (99.8, 14.05), (100.4, 14.3)], BURM, K["siege"] + 0.3, 1.2, 10)
         + label("l1t", 100.2, 15.4, "ล้อม ~14 เดือน", K["siege"] + 1.0, "#fff7e6", BURM, 30, -150, 0)
         + glow("g1", AYU, K["burn"], 90)
         + mseal("ms1", AYU, (210, -60), "แตก", "7 เม.ย. 2310", K["wall"], SEAL, 74))
# 2 กู้เอกราช: กรุงศรี -> จันทบุรี -> ธนบุรี -> กรุงเทพฯ
OV[2] = (pin("cCh", *CHAN, city("จันทบุรี", 0, 50, 30))
         + arrow("a2a", [AYU, (101.2, 13.95), (101.8, 13.1), (102.05, 12.75)], GOLD, K["taksin"] - 0.6, 1.0, 9)
         + arrow("a2b", [CHAN, (101.4, 12.75), (100.95, 13.25), (100.55, 13.65)], GOLD, K["taksin"] + 0.6, 1.1, 9)
         + pin("cTh", *THON, f'<g style="opacity:0" data-t="{K["thon"] + 0.3}" data-k="pop">{city("ธนบุรี 2310", -110, 10, 30)}</g>')
         + pin("cBk", *BKK, f'<g style="opacity:0" data-t="{K["bkk"] + 0.5}" data-k="pop"><text x="120" y="-24" text-anchor="middle" font-size="32" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="7" paint-order="stroke">กรุงเทพฯ 2325</text></g>')
         + label("l2t", *CHAN, "กู้เอกราช", K["taksin"] + 0.3, "#2a1606", GOLD, 32, 0, -60))
# 3 จีนบุกพม่า -> ทัพพม่าหันกลับ
OV[3] = (arrow("a3c", [(100.6, 25.0), (99.6, 24.0), (97.6, 22.8), (96.3, 22.0)], QING, K["china"] + 0.2, 1.4, 12)
         + label("l3c", 100.4, 24.8, "ทัพจีน (ชิง)", K["china"] + 0.4, "#fff7e6", QING, 32, 60, 70)
         + arrow("a3r", [(100.4, 14.6), (99.6, 16.8), (98.2, 19.0), (96.5, 21.2)], BURM, K["retreat"], 1.4, 10)
         + label("l3r", 98.9, 17.9, "รีบถอยกลับ?", K["retreat"] + 0.6, "#fff7e6", BURM, 30, 130, 0)
         + glow("g3", AVA, K["faster"], 80))
# 4 WHAT IF: อยุธยาเป็นเมืองหลวงเรืองทอง บางกอกเหลือแค่ท่าเรือ
BLD = "".join(f'<rect class="bd" style="opacity:0" data-t="{K["capital"] + 0.3 + j * 0.12:.2f}" data-k="pop" x="{dx}" y="{-h}" width="22" height="{h}" fill="#5a3a1a" stroke="{GOLD}" stroke-width="2"/>'
              for j, (dx, h) in enumerate([(-110, 70), (-80, 100), (-50, 60), (60, 90), (90, 120), (120, 70), (-140, 50), (150, 55)]))
OV[4] = (pin("wGlow", *AYU, f'<circle style="opacity:0" data-t="{K["wif"] + 0.4}" data-k="glow" r="110" fill="url(#goldG)"/>')
         + pin("wBld", *AYU, f'<g transform="translate(0,-20)">{BLD}</g>')
         + label("l4c", *AYU, "เมืองหลวง", K["capital"] + 0.2, "#2a1606", GOLD, 36, 0, 70)
         + pin("wBkk", *BKK, f'<g style="opacity:0" data-t="{K["port"]}" data-k="pop"><circle r="10" fill="{INK}"/><text x="100" y="12" text-anchor="middle" font-size="32" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="7" paint-order="stroke">⚓ ท่าเรือบางกอก</text></g>')
         + label("l4m", *BKK, "ไม่ใช่มหานคร 10 ล้าน", K["mega"], "#fff7e6", SEAL, 28, 40, 80))
# 5 มรดกไม่ถูกเผา: ไอคอนวัด วัง หอหลวง + เกียวโต
def icon(i, dx, dy, txt, t):
    return f'<g transform="translate({dx},{dy})"><g style="opacity:0" data-t="{t}" data-k="pop"><circle r="48" fill="{PAPER}" stroke="{GOLD}" stroke-width="6"/><text y="16" text-anchor="middle" font-size="44">{txt}</text></g></g>'
OV[5] = (pin("icons", *AYU, icon("i1", -150, -40, "🛕", K["wat"]) + icon("i2", 0, -150, "🏯", K["wat"] + 0.25) + icon("i3", 150, -40, "📜", K["read"]))
         + label("l5k", *AYU, "เมืองเก่าที่ยังมีชีวิต แบบเกียวโต", K["live"], "#2a1606", GOLD, 30, 0, 110))
# 6 น้ำท่วม 2554 ไหลจากเหนือท่วมที่ราบภาคกลาง
OV[6] = (f'<path id="fl6" d="{pth(FLOOD)} Z" fill="#5d7f96" fill-opacity=".72" stroke="#cfe3ee" stroke-width="3"/>'
         + label("l6f", 100.4, 15.3, "น้ำท่วมใหญ่ 2554", K["flood"], "#fff7e6", "#2c4a60", 32, 0, 0)
         + label("l6x", *AYU, "มหานคร = เสียหายหลายเท่า", K["worse"], "#fff7e6", SEAL, 28, 0, 90))
# 7 อยุธยา vs กรุงเทพฯ
OV[7] = (pin("v1", *AYU, f'<g transform="translate(0,-40)">{seal("vs1", "?", 60, "อยุธยา", SEAL, f"style=\"opacity:0\" data-t=\"{K["ayu8"]}\" data-k=\"stamp\"")}</g>')
         + pin("v2", *BKK, f'<g transform="translate(120,40)">{seal("vs2", "?", 60, "กรุงเทพฯ", MON, f"style=\"opacity:0\" data-t=\"{K["bkk8"]}\" data-k=\"stamp\"")}</g>'))
OVHTML = "".join(f'<g id="ov{i}" style="opacity:{1 if i == 0 else 0}">{OV[i]}</g>' for i in range(N))
DEFS = ('<defs><radialGradient id="burnG"><stop offset="0" stop-color="#1a0a02" stop-opacity=".85"/><stop offset=".55" stop-color="#3a1a06" stop-opacity=".6"/><stop offset="1" stop-color="#3a1a06" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="glowG"><stop offset="0" stop-color="#ff3b1a" stop-opacity=".95"/><stop offset=".5" stop-color="#ff6a1a" stop-opacity=".5"/><stop offset="1" stop-color="#ff6a1a" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="goldG"><stop offset="0" stop-color="#ffe08a" stop-opacity=".95"/><stop offset=".5" stop-color="#ffcf4a" stop-opacity=".5"/><stop offset="1" stop-color="#ffcf4a" stop-opacity="0"/></radialGradient></defs>')
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/thai-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">'
           f'{DEFS}{GRID}{RIVERS}{CITIES}{OVHTML}</svg></div>')

FOC = [(100.55, 14.25, 2.5), (100.0, 15.6, 1.25), (101.25, 13.45, 2.0), (98.3, 19.9, 0.66), (100.55, 14.15, 2.8), (100.57, 14.35, 3.0), (100.4, 14.85, 1.9), (100.55, 14.05, 2.8)]
CAM = [[*P(a, b), c] for a, b, c in FOC]
EMBERS = "".join(f'<div class="em" style="left:{(k * 137) % 1060}px;top:{1900 - (k * 53) % 300}px;width:{6 + k % 3 * 3}px;height:{6 + k % 3 * 3}px"></div>' for k in range(26))
HTAGS = ["ถ้า<y>กรุงศรี</y>ไม่แตก…", 'ไม่มี<r>กรุงเทพฯ</r>?']
TAGS = [None, ("<r>เสียกรุงครั้งที่ 2</r>", "7 เม.ย. 2310 · ล้อม ~14 เดือน"), ("<y>กู้เอกราช</y> · ธนบุรี", "2310 ธนบุรี → 2325 กรุงเทพฯ"),
        ("<r>จีน</r>บุกพม่า", "สงครามจีน–พม่า 2308–2312"), ('<span class="wif">WHAT IF</span> เมืองหลวงอยุธยา', "(เรื่องสมมติ)"),
        ('<span class="wif">WHAT IF</span> มรดกไม่ถูกเผา', "(เรื่องสมมติ)"), ("<r>แต่!</r> น้ำท่วม", "น้ำท่วมใหญ่ 2554"),
        ("อยุธยา <y>vs</y> กรุงเทพฯ", "เมืองหลวงควรอยู่ที่ไหน?")]
tags_html = ("\n".join(f'<div id="h{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(HTAGS))
             + "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{a}<div class="yr">{b}</div></div>' for i, (a, b) in list(enumerate(TAGS))[1:]))
SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515" style="opacity:{1 if i == 0 else 0}">{S[i]}</svg>' for i in range(N))

exec(open(HERE / "js_part.py", encoding="utf-8").read())
TPL = (HERE / "template.html").read_text(encoding="utf-8")
TPL = TPL.replace('<div class="n">5</div><div class="s">ครั้งที่พม่าเสียกรุง</div>', '<div class="n">?</div><div class="s">เมืองหลวงไทยจะอยู่ที่ไหน</div>')
TPL = TPL.replace("รู้หรือไม่ · แผนที่ย้อนยุค", "WHAT IF · แผนที่ย้อนยุค")
TPL = TPL.replace("      .tag r, .cap r", "      .wif { color: #2a1606; background: #ffcf4a; -webkit-text-stroke: 0; padding: 0 16px; border-radius: 10px; margin-right: 10px; }\n      .tag r, .cap r")
DATA = dict(CAPS=CAPS, TOTAL=TOTAL, SC=SC, SCE=SCE, CAM=CAM, K=K)
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAPHTML, "%%SCENES%%": SCENES, "%%EMBERS%%": EMBERS, "%%TAGS%%": tags_html, "%%PROG%%": "", "%%JS%%": JS,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    TPL = TPL.replace(k, v)
(V / "index.html").write_text(TPL, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
