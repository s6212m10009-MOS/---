"""ตอน 073 What if สยามไม่ยอมเสียดินแดน ร.ศ. 112 — แผนที่ย้อนยุค + น้องกกชุดตามยุคในกรอบ (ฟอร์แมต ep.071/072)
python build.py -> video/index.html  (ต้องมี video/timing_gm.json, video/audio_gm/NN.json จาก make_voice_el.py)
แผนที่ใช้ภาพ ep.070 (ครอบคลุมลาว/เวียดนาม) ย้อมซีเปียด้วย CSS ใน template"""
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
FR = "#1f4fa8"
CHS = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]
def W(i, word):
    t = L[i]["text"]; k = t.find(word); assert k >= 0, (i, word)
    return round(L[i]["start"] + CHS[i][k]["t"] / TEMPO, 2)
END0 = round(L[0]["start"] + (CHS[0][-1]["t"] + CHS[0][-1]["d"]) / TEMPO, 2)
K = dict(left0=W(0, "ฝั่งซ้าย"), map0=W(0, "แผนที่"), big0=W(0, "จะใหญ่"), pct=W(0, "สามสิบ"), end=END0,
         yr=W(1, "ปีสอง"), ships=W(1, "เรือรบ"), fort=W(1, "ป้อม"), mouth=W(1, "ที่ปากน้ำ"), aim=W(1, "เข้ามาจอด"),
         ult=W(2, "แล้วยื่น"), cede=W(2, "ให้สยาม"), area=W(2, "ราวแสน"), h48=W(2, "ภายใน"),
         yes=W(3, "สยามยอม"), colony=W(3, "และลาว"),
         wif=W(4, "แต่ถ้า"), lpb=W(4, "หลวงพระบาง"), vte=W(4, "เวียงจันทน์"), stay=W(4, "จะยังอยู่"), mekong=W(4, "แม่น้ำโขงจะ"), mid=W(4, "แต่ไหล"), viet=W(4, "และไทยจะ"),
         fr=W(5, "ไทยจะใหญ่"), dam=W(5, "และเขื่อน"), ours=W(5, "ก็จะเป็น"),
         wait=W(6, "แต่เดี๋ยว"), ship2=W(6, "เรือรบ"), lose=W(6, "ถ้าสู้"), all=W(6, "สยามอาจ"), burma=W(6, "เหมือนพม่า"), brit=W(6, "ที่เพิ่ง"),
         land=W(7, "ยอมเสีย"), indep=W(7, "เพื่อรักษา"), worth=W(7, "คุณว่า"), cmt=W(7, "คอมเมนต์"))

# ---------- ซับ ----------
SHOW = [("สองพันสี่ร้อยสามสิบหก", "2436"), ("สามสิบเปอร์เซ็นต์", "30%"), ("แสนสี่หมื่นตารางกิโลเมตร", "140,000 ตร.กม."), ("สี่สิบแปดชั่วโมง", "48 ชั่วโมง"), ("แปดปี", "8 ปี")]
HI = (r"(ฝั่งซ้ายแม่น้ำโขง|ฝรั่งเศส|30%!?|2436|ป้อมพระจุลฯ|จ่อปืน\S*|140,000 ตร.กม.|48 ชั่วโมง|ลาว|อาณานิคม\S*|หลวงพระบาง|เวียงจันทน์|กลางประเทศ|เวียดนาม\S*|"
      r"ใหญ่กว่าฝรั่งเศส\S*|เขื่อน\S*|เดี๋ยวก่อน!?|เสียทั้งประเทศ|พม่า|อังกฤษ\S*|เอกราช|คุ้มไหม\??|คอมเมนต์\S*)")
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
_hat_old = hat_svg
def hat_svg(h):
    return {"matelot": '<path d="M-84,-58 Q0,-112 84,-58 Q0,-40 -84,-58Z" fill="#fff" stroke="#14202e" stroke-width="6"/><path d="M-84,-58 Q0,-40 84,-58" stroke="#1f4fa8" stroke-width="8" fill="none"/><circle cy="-104" r="15" fill="#c0392b" stroke="#14202e" stroke-width="4"/>',
            "kepi": '<path d="M-64,-60 L-56,-140 H56 L64,-60Z" fill="#1f3a7a" stroke="#14202e" stroke-width="6"/><path d="M-64,-62 H64" stroke="#c0392b" stroke-width="10"/><path d="M-70,-56 Q0,-30 90,-50" stroke="#14202e" stroke-width="10" fill="none"/><path d="M-50,-120 H50" stroke="#f1c40f" stroke-width="5"/>'}.get(h) or _hat_old(h)
_kid_old = kid
def kid(p, x, y, s, era, face="o", extra="", left=""):
    if era == "r5": return chibi(p, x, y, s, top="#fbf6ea", pants="#2a3a6a", style="jong", hat="", face=face, extra=extra, left=left, belt="#d4a017", coat="#d4a017")
    if era == "mohom": return chibi(p, x, y, s, top="#2c3e66", pants="#2c3e66", style="long", hat="", face=face, extra=extra, left=left, belt="#d9534f")
    return _kid_old(p, x, y, s, era, face, extra, left)
def sailor(p, x, y, s, face="mad", extra=""):
    return chibi(p, x, y, s, top=FR, pants="#f4f1e6", style="long", hat="matelot", face=face, extra=extra, belt="#14202e")
def officer(p, x, y, s, face="mad", extra=""):
    return chibi(p, x, y, s, top="#1f3a7a", pants="#c0392b", style="long", hat="kepi", face=face, extra=extra, belt="#f1c40f", coat="#f1c40f")
def laovil(p, x, y, s, face="smile", extra=""):
    return chibi(p, x, y, s, top=SKIN, sash="#7b3fa8", pants="#a0522d", style="sarong", hat="", face=face, extra=extra, belt="#f1c40f")
TRI = '<rect width="30" height="54" fill="#1f4fa8"/><rect x="30" width="30" height="54" fill="#fff"/><rect x="60" width="30" height="54" fill="#d62828"/>'
def gunboat(i, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{i}"><path d="M-240,0 L220,0 L180,64 L-200,64Z" fill="#3a3f48" stroke="#14202e" stroke-width="6"/>'
            f'<rect x="-140" y="-62" width="250" height="62" fill="#d8d2c0" stroke="#14202e" stroke-width="6"/><rect x="-30" y="-150" width="46" height="96" fill="#2a2a2a" stroke="#14202e" stroke-width="6"/>'
            f'<path d="M110,-30 L230,-58" stroke="#14202e" stroke-width="18" stroke-linecap="round"/><path d="M150,-62 V-170" stroke="#14202e" stroke-width="6"/><g transform="translate(150,-170)">{TRI}</g>'
            f'<g class="mz" style="opacity:0"><circle cx="250" cy="-62" r="40" fill="#ffd23f"/><circle cx="270" cy="-66" r="24" fill="#fff"/></g></g></g>')
FORT = ('<path d="M0,760 H420 V1010 H0Z" fill="#a9744a" stroke="#2a1606" stroke-width="6"/>' + "".join(f'<path d="M{x},760 v-50 h50 v50Z" fill="#a9744a" stroke="#2a1606" stroke-width="5"/>' for x in range(0, 420, 80))
        + '<g id="s1-cannon"><path d="M300,730 L420,700" stroke="#2a2a2a" stroke-width="30" stroke-linecap="round"/><circle cx="300" cy="740" r="30" fill="#5a3a1a" stroke="#14202e" stroke-width="5"/></g>'
        + '<g id="s1-cfl" style="opacity:0"><circle cx="440" cy="694" r="34" fill="#ffd23f"/><circle cx="452" cy="690" r="18" fill="#fff"/></g>')
TABLE = '<path d="M80,800 H1000 L1040,860 H40Z" fill="#8a5a2a" stroke="#14202e" stroke-width="6"/><rect x="100" y="860" width="30" height="150" fill="#6b3a1c"/><rect x="950" y="860" width="30" height="150" fill="#6b3a1c"/>'
PAPERDOC = ('<g transform="translate(560,780)"><g id="s2-doc"><rect x="-120" y="-30" width="240" height="70" fill="#fbf3dc" stroke="#14202e" stroke-width="5" transform="skewX(-20)"/>'
            '<text x="-10" y="16" text-anchor="middle" font-size="36" font-weight="800" fill="#b3261e" transform="skewX(-20)">คำขาด</text></g></g>')
CLOCK = ('<g transform="translate(860,380)"><g id="s2-clock" style="opacity:0"><circle r="90" fill="#fbf3dc" stroke="#14202e" stroke-width="8"/>'
         '<g id="s2-hand"><path d="M0,0 V-66" stroke="#b3261e" stroke-width="10" stroke-linecap="round"/></g><path d="M0,0 H44" stroke="#14202e" stroke-width="10" stroke-linecap="round"/>'
         '<text y="140" text-anchor="middle" font-size="54" font-weight="800" fill="#fff7e6" stroke="#2a1606" stroke-width="8" paint-order="stroke">48 ชม.</text></g></g>')
DROPS = '<g id="s2-sweat" style="opacity:0"><path d="M120,-300 q14,24 0,36 q-14,-12 0,-36Z" fill="#7fc8f8" stroke="#14202e" stroke-width="3"/><path d="M-110,-280 q12,20 0,30 q-12,-10 0,-30Z" fill="#7fc8f8" stroke="#14202e" stroke-width="3"/></g>'
PEN = '<g transform="translate(70,-84)"><path d="M0,0 L50,-60" stroke="#14202e" stroke-width="10" stroke-linecap="round"/></g>'
BULB = ('<g transform="translate(820,360)"><path d="M0,-200 V-90" stroke="#14202e" stroke-width="6"/><g id="s5-bulb"><circle r="70" fill="#fff3c4" stroke="#14202e" stroke-width="6"/><rect x="-28" y="60" width="56" height="40" fill="#8a8a8a" stroke="#14202e" stroke-width="5"/></g>'
        '<circle id="s5-glow" r="160" fill="#ffe66a" opacity="0"/></g>')
DAMV = ('<g transform="translate(40,700) scale(.85)"><path d="M0,0 L80,-200 H260 L340,0Z" fill="#b8b2a4" stroke="#14202e" stroke-width="6"/>' + "".join(f'<rect x="{110 + k * 40}" y="-150" width="22" height="130" fill="#7fb3d5"/>' for k in range(3))
        + '</g><path d="M300,540 Q560,440 760,400" stroke="#14202e" stroke-width="6" fill="none" stroke-dasharray="14 10"/>')
SCALE = ('<g transform="translate(540,470)"><g id="s7-beam"><path d="M-300,0 H300" stroke="#8a5a2a" stroke-width="14" stroke-linecap="round"/>'
         '<g transform="translate(-280,0)"><path d="M0,0 L-70,140 M0,0 L70,140" stroke="#8a5a2a" stroke-width="5"/><path d="M-100,140 Q0,190 100,140Z" fill="#d4a017" stroke="#14202e" stroke-width="5"/>'
         '<path d="M-60,130 l20,-60 l40,10 l30,-30 l20,60Z" fill="#e8c98a" stroke="#14202e" stroke-width="4"/><text y="200" text-anchor="middle" font-size="44" font-weight="800" fill="#fff7e6" stroke="#2a1606" stroke-width="7" paint-order="stroke">ดินแดน</text></g>'
         '<g transform="translate(280,0)"><path d="M0,0 L-70,140 M0,0 L70,140" stroke="#8a5a2a" stroke-width="5"/><path d="M-100,140 Q0,190 100,140Z" fill="#d4a017" stroke="#14202e" stroke-width="5"/>'
         '<path d="M-50,130 L-40,70 L-15,95 L0,50 L15,95 L40,70 L50,130Z" fill="#f1c40f" stroke="#14202e" stroke-width="5"/><text y="200" text-anchor="middle" font-size="44" font-weight="800" fill="#fff7e6" stroke="#2a1606" stroke-width="7" paint-order="stroke">เอกราช</text></g></g>'
         '<path d="M0,0 V420" stroke="#8a5a2a" stroke-width="16"/><path d="M-60,430 H60" stroke="#8a5a2a" stroke-width="16"/></g>')

S = {}
# 0 ฮุก: น้องกกชุดข้าราชการ ร.5 ริมโขง ชี้ไปฝั่งตรงข้าม
S[0] = (sky(0, "#f6c27a", "#f3a35a", "#f5dca0")
        + '<path d="M0,640 Q300,610 540,640 T1080,630 V700 H0Z" fill="#6f8a5a"/>' + "".join(stupa(x, 660, s, "#c98a4a") for x, s in [(700, .45), (880, .35)])
        + '<path d="M0,700 H1080 V860 H0Z" fill="#5d7f96"/>' + "".join(f'<path d="M{x},{y} q30,-12 60,0" stroke="#cfe3ee" stroke-width="5" fill="none"/>' for x, y in [(120, 760), (420, 800), (760, 750), (900, 820)])
        + '<path d="M0,860 H1080 V1100 H0Z" fill="#b98a5a"/>'
        + '<g id="k0j">' + kid("k0", 300, 1010, 1.15, "r5", "sad") + '</g>'
        + '<g transform="translate(760,560)"><g id="s0-pct" style="opacity:0"><text text-anchor="middle" font-size="120" font-weight="800" fill="#ffcf4a" stroke="#2a1606" stroke-width="12" paint-order="stroke">+30%</text></g></g>')
# 1 วิกฤตการณ์ปากน้ำ: เรือรบฝรั่งเศสยิงปืน ป้อมพระจุลฯ ยิงตอบ น้องกกหลบหลังป้อม
S[1] = (sky(1, "#7fa6c4", "#c9c3b0", "#e2d6b8") + '<path d="M0,820 H1080 V1100 H0Z" fill="#4f7a96"/>'
        + "".join(f'<path d="M{x},{y} q30,-12 60,0" stroke="#cfe3ee" stroke-width="5" fill="none"/>' for x, y in [(520, 900), (760, 950), (940, 880)])
        + '<g id="s1-boats">' + gunboat("gb1", 780, 860, .8) + gunboat("gb2", 1000, 900, .6) + '</g>'
        + FORT + '<g id="s1-kid">' + kid("k1", 200, 760, .85, "r5", "o") + '</g>'
        + '<g id="s1-splash" style="opacity:0"><path d="M560,860 q-30,-80 0,-120 q30,40 0,120Z M600,860 q10,-70 40,-90 q-10,50 -40,90Z" fill="#cfe3ee"/></g>')
# 2 คำขาด: นายทหารฝรั่งเศสฟาดกระดาษบนโต๊ะ น้องกกเหงื่อตก นาฬิกา 48 ชม.
S[2] = (sky(2, "#5a3a2a", "#7a5a40", "#9a7a5a") + '<rect x="80" y="260" width="200" height="300" fill="#4a2a14" stroke="#14202e" stroke-width="6"/><rect x="800" y="260" width="200" height="300" fill="#4a2a14" stroke="#14202e" stroke-width="6"/>'
        + '<g id="s2-off">' + officer("of2", 760, 820, 1.0, "mad") + '</g>'
        + '<g id="s2-kid">' + kid("k2", 300, 820, 1.0, "r5", "sad", "", DROPS) + '</g>'
        + TABLE + PAPERDOC + CLOCK)
# 3 สยามยอม: น้องกกเซ็นเอกสาร ก้มหน้า
S[3] = (sky(3, "#3a2a2a", "#5a4040", "#7a5a50") + TABLE
        + '<g transform="translate(540,790)"><rect x="-150" y="-20" width="300" height="60" fill="#fbf3dc" stroke="#14202e" stroke-width="5" transform="skewX(-20)"/>'
          '<path id="s3-sig" d="M-80,20 q30,-30 50,0 t50,0 t50,-10" pathLength="1" stroke="#1f3a7a" stroke-width="6" fill="none"/></g>'
        + '<g id="s3-kid">' + kid("k3", 540, 800, 1.0, "r5", "sad", PEN) + '</g>'
        + '<g transform="translate(820,400)"><g id="s3-stamp" style="opacity:0"><rect x="-150" y="-60" width="300" height="110" rx="14" fill="none" stroke="#b3261e" stroke-width="10" transform="rotate(-10)"/>'
          '<text y="18" text-anchor="middle" font-size="56" font-weight="800" fill="#b3261e" transform="rotate(-10)">เสียดินแดน</text></g></g>')
# 4 WHAT IF: น้องกกชุดม่อฮ่อมบนสะพานข้ามโขง โบกมือกับชาวบ้านหลวงพระบาง
S[4] = (sky(4, "#ffe7a8", "#f7c66a", "#f3dcaa") + '<path d="M0,620 Q300,590 540,620 T1080,610 V700 H0Z" fill="#7a9a5a"/>'
        + stupa(880, 640, .5, "#e0a84a") + '<path d="M0,700 H1080 V1100 H0Z" fill="#5d7f96"/>'
        + '<path d="M0,860 H1080" stroke="#8a5a2a" stroke-width="30"/>' + "".join(f'<path d="M{x},870 V1010" stroke="#6b3a1c" stroke-width="18"/>' for x in (120, 420, 720, 1000))
        + "".join(f'<path d="M{x},830 V790" stroke="#8a5a2a" stroke-width="8"/>' for x in range(40, 1080, 80)) + '<path d="M0,790 H1080" stroke="#8a5a2a" stroke-width="8"/>'
        + '<g id="s4-kid">' + kid("k4", 300, 850, .9, "mohom", "smile") + '</g>'
        + '<g id="s4-lao">' + laovil("lv4", 780, 850, .9, "smile") + '</g>'
        + '<g transform="translate(540,300)"><g id="s4-wif" style="opacity:0"><rect x="-230" y="-70" width="460" height="120" rx="16" fill="#2a1606" stroke="#ffcf4a" stroke-width="8"/>'
          '<text y="28" text-anchor="middle" font-size="84" font-weight="800" fill="#ffcf4a">WHAT IF</text></g></g>'
        + bubble("s4-noborder", 540, 520, "ไม่มีด่าน!", 70, "#fff7e6"))
# 5 ไฟจากเขื่อน: น้องกกเปิดสวิตช์ หลอดไฟสว่าง
S[5] = (sky(5, "#2a3a5a", "#4a5a7a", "#7a8aa0") + DAMV + '<path d="M0,1000 H1080 V1100 H0Z" fill="#5a4a3a"/>' + BULB
        + '<g id="s5-kid">' + kid("k5", 620, 1005, 1.0, "mohom", "o") + '</g>'
        + '<g transform="translate(790,800)"><rect x="-30" y="-50" width="60" height="100" rx="10" fill="#f4f1e6" stroke="#14202e" stroke-width="5"/><g id="s5-sw"><rect x="-12" y="-36" width="24" height="36" rx="4" fill="#b3261e"/></g></g>')
# 6 หักมุม: น้องกกชุด ร.5 "เดี๋ยวก่อน!" เรือรบมืดๆ ด้านหลัง
S[6] = (sky(6, "#1a1a2a", "#3a2a3a", "#5a3a3a") + '<path d="M0,820 H1080 V1100 H0Z" fill="#2c3a4a"/>'
        + '<g opacity=".8">' + gunboat("gb6", 760, 830, 1.0) + '</g>'
        + '<g id="s6-kid">' + kid("k6", 280, 1005, 1.15, "r5", "mad", "", '<path d="M-70,-92 L-80,-150" stroke="#14202e" stroke-width="10" stroke-linecap="round"/>') + '</g>'
        + bubble("s6-wait", 330, 330, "เดี๋ยวก่อน!", 84, "#fff7e6")
        + '<g transform="translate(780,420)"><g id="s6-burma" style="opacity:0"><circle r="80" fill="#9b1c1c" stroke="#3a0a06" stroke-width="6"/><text y="-6" text-anchor="middle" font-size="36" font-weight="800" fill="#fff3e0">พม่า</text>'
          '<text y="34" text-anchor="middle" font-size="26" font-weight="600" fill="#fff3e0">อังกฤษยึด 2428</text></g></g>')
# 7 ปิด: ตาชั่ง ดินแดน vs เอกราช + ปุ่มคอมเมนต์
S[7] = (sky(7, "#3a1a0a", "#8a4a1a", "#e0a050") + '<path d="M0,990 H1080 V1100 H0Z" fill="#5a3a1a"/>' + SCALE
        + '<g id="s7-kid">' + kid("k7", 160, 1005, .95, "r5", "smile") + '</g>'
        + '<g transform="translate(540,240)"><g id="s7-cmt" style="opacity:0"><rect x="-260" y="-70" width="520" height="130" rx="65" fill="#ffcf4a" stroke="#2a1606" stroke-width="8"/>'
          '<path d="M-236,-30 h70 a14,14 0 0 1 14,14 v40 a14,14 0 0 1 -14,14 h-40 l-20,20 v-20 h-10 a14,14 0 0 1 -14,-14 v-40 a14,14 0 0 1 14,-14Z" fill="#2a1606"/>'
          '<text x="60" y="22" text-anchor="middle" font-size="56" font-weight="800" fill="#2a1606">คอมเมนต์เลย!</text></g></g>')

exec(open(HERE / "_helpers_map.py", encoding="utf-8").read())
BKK, PAKNAM, LPB, VTE, MDY = (100.50, 13.75), (100.58, 13.54), (102.13, 19.89), (102.60, 17.97), (96.08, 21.97)
MEKONG = [(100.08, 20.35), (100.43, 20.27), (101.13, 19.9), (101.6, 19.95), (102.13, 19.89), (101.95, 19.2), (101.75, 18.4), (101.65, 17.9), (102.1, 17.95), (102.6, 17.97),
          (103.2, 18.3), (103.66, 18.4), (104.3, 17.9), (104.78, 17.4), (104.75, 16.55), (105.2, 16.0), (105.6, 15.4), (105.8, 15.12), (105.85, 14.1), (105.9, 13.95)]
LAOS_E = [(106.4, 14.2), (107.2, 14.4), (107.6, 14.65), (107.5, 15.5), (106.6, 16.5), (105.6, 17.9), (104.6, 18.8), (104.0, 19.6), (104.6, 20.4), (103.6, 20.7), (103.2, 20.8),
          (102.6, 21.6), (102.2, 22.4), (101.7, 22.5), (101.2, 21.6), (101.0, 21.2), (100.6, 20.9), (100.1, 20.4)]
LEFTBANK = MEKONG + LAOS_E
GRID = "".join(ink(f"g{k}", [(lon, 4), (lon, 30)], INK, 1.5, .35, "0.004 0.006") for k, lon in enumerate(range(92, 112, 2))) + \
       "".join(ink(f"h{k}", [(92, lat), (112, lat)], INK, 1.5, .35, "0.004 0.006") for k, lat in enumerate(range(4, 30, 2)))
RIVERS = ink("rv0", MEKONG, "#3b2a8a", 5, .55) + ink("rv1", [(100.12, 15.7), (100.45, 14.8), (100.57, 14.35), BKK, (100.58, 13.5)], "#3b2a8a", 4, .5)
CITIES = pin("cBkk", *BKK, city("กรุงเทพฯ", 0, 50, 34)) + pin("cLpb", *LPB, city("หลวงพระบาง", 0, -34, 30)) + pin("cVte", *VTE, city("เวียงจันทน์", 30, 44, 30))
LB = pth(LEFTBANK) + " Z"

OV = {}
# 0 ฮุก: ฝั่งซ้ายโขงเทสีทองไหลรวม + "+30%"
OV[0] = (f'<path id="lb0" d="{LB}" fill="#ffcf4a" fill-opacity=".55" stroke="#ffcf4a" stroke-width="4" style="opacity:0"/>'
         + ink("mk0", MEKONG, SEAL, 9, 1, "", f'data-t="{K["left0"] + 0.3}" data-k="draw" data-d="1.4"')
         + label("l0p", 104.2, 18.6, "+30%", K["pct"] + 0.2, "#2a1606", GOLD, 60, 0, 0))
# 1 ปากน้ำ: เรือรบฝรั่งเศสฝ่าป้อมพระจุลฯ เข้ากรุงเทพฯ
OV[1] = (pin("cPk", *PAKNAM, city("ป้อมพระจุลฯ", 110, 10, 30))
         + arrow("a1", [(100.65, 13.05), (100.62, 13.35), PAKNAM, (100.55, 13.62), (100.51, 13.72)], FR, K["ships"], 1.8, 9)
         + label("l1f", 100.65, 13.15, "เรือรบฝรั่งเศส", K["ships"] + 0.3, "#fff7e6", FR, 30, -150, 0)
         + mseal("ms1", BKK, (-180, -80), "จ่อปืน", "กรุงเทพฯ", K["aim"] + 0.3, FR, 66))
# 2 คำขาด: ฝั่งซ้ายโขงขีดแดง + พื้นที่ + 48 ชม.
OV[2] = (f'<path id="lb2" d="{LB}" fill="#b3261e" fill-opacity=".35" stroke="#b3261e" stroke-width="6" stroke-dasharray="14 10" style="opacity:0"/>'
         + label("l2a", 104.0, 18.4, "~140,000 ตร.กม.", K["area"], "#fff7e6", SEAL, 40, 0, 0)
         + label("l2h", 104.0, 18.4, "ภายใน 48 ชม.", K["h48"], "#2a1606", GOLD, 34, 0, 80))
# 3 สยามยอม: ลายธงฝรั่งเศสคลุมฝั่งซ้ายโขง + ตรา
OV[3] = (f'<path id="lb3" d="{LB}" fill="url(#triP)" fill-opacity=".5" stroke="{FR}" stroke-width="5"/>'
         + mseal("ms3", (104.0, 18.4), (0, 0), "เสีย", "ดินแดน ร.ศ.112", K["yes"] + 0.3, SEAL, 80)
         + label("l3c", 105.2, 16.4, "อาณานิคมฝรั่งเศส", K["colony"] + 0.5, "#fff7e6", FR, 32, 0, 0))
# 4 WHAT IF: เส้นทองรอบสยามใหม่ + หมุดเมือง + โขงกลางประเทศ + จุดติดเวียดนาม
OV[4] = (f'<path id="lb4" d="{LB}" fill="#ffcf4a" fill-opacity=".4" stroke="none" style="opacity:0"/>'
         + ink("gb4", LAOS_E, GOLD, 9, 1, "", f'data-t="{K["wif"] + 0.3}" data-k="draw" data-d="1.2"')
         + glow("g4a", LPB, K["lpb"], 60) + glow("g4b", VTE, K["vte"], 60)
         + ink("mk4", MEKONG, "#4cc3ff", 10, 1, "", f'data-t="{K["mekong"]}" data-k="draw" data-d="1.4"')
         + label("l4m", 103.5, 17.2, "โขง = กลางประเทศ", K["mid"], "#fff7e6", "#1f5f8a", 30, 0, 60)
         + pin("vn4", 106.6, 16.5, f'<circle style="opacity:0" data-t="{K["viet"]}" data-k="glow" r="50" fill="url(#goldG)"/>')
         + label("l4v", 106.6, 16.5, "ติดเวียดนาม", K["viet"] + 0.3, "#2a1606", GOLD, 30, 0, -60))
# 5 ใหญ่กว่าฝรั่งเศส (แท่งเทียบ) + เขื่อน
def bars(t):
    return ('<g transform="translate(0,0)">'
            f'<g style="opacity:0" data-t="{t}" data-k="grow"><rect x="-150" y="-300" width="120" height="300" fill="#ffcf4a" stroke="#2a1606" stroke-width="5"/></g>'
            f'<g style="opacity:0" data-t="{t + 0.3}" data-k="grow"><rect x="30" y="-252" width="120" height="252" fill="{FR}" stroke="#2a1606" stroke-width="5"/></g>'
            f'<text x="-90" y="-320" text-anchor="middle" font-size="30" font-weight="800" fill="#2a1606" stroke="{PAPER}" stroke-width="7" paint-order="stroke">~656k</text>'
            f'<text x="90" y="-272" text-anchor="middle" font-size="30" font-weight="800" fill="#2a1606" stroke="{PAPER}" stroke-width="7" paint-order="stroke">~551k</text>'
            f'<text x="-90" y="44" text-anchor="middle" font-size="30" font-weight="800" fill="#2a1606" stroke="{PAPER}" stroke-width="7" paint-order="stroke">ไทย What if</text>'
            f'<text x="90" y="44" text-anchor="middle" font-size="30" font-weight="800" fill="#2a1606" stroke="{PAPER}" stroke-width="7" paint-order="stroke">ฝรั่งเศส</text></g>')
DAMS = [(101.82, 19.25), (102.55, 18.53), (104.95, 17.99)]
OV[5] = (f'<path d="{LB}" fill="#ffcf4a" fill-opacity=".4" stroke="{GOLD}" stroke-width="6"/>'
         + pin("bars5", 105.4, 13.4, f'<g style="opacity:0" data-t="{K["fr"]}" data-k="fade" data-d="0.2">{bars(K["fr"] + 0.2)}</g>')
         + "".join(pin(f"dm{j}", lo, la, f'<g style="opacity:0" data-t="{K["dam"] + 0.6 + j * 0.3:.2f}" data-k="pop"><circle r="34" fill="#ffcf4a" stroke="#2a1606" stroke-width="5"/><text y="14" text-anchor="middle" font-size="40">⚡</text></g>') for j, (lo, la) in enumerate(DAMS)))
# 6 หักมุม: เรือรบชี้กรุงเทพฯ -> เงาฝรั่งเศสคลุมสยาม, พม่าอังกฤษยึด 2428
SIAM = [(97.8, 20.3), (99.0, 20.4), (100.1, 20.4), (101.2, 19.6), (101.3, 18.0), (102.6, 17.97), (104.78, 17.4), (105.6, 15.4), (105.4, 14.3), (103.0, 14.3), (102.4, 12.2), (100.9, 12.6),
        (100.0, 13.3), (99.2, 10.5), (99.8, 8.0), (101.0, 6.3), (100.2, 6.4), (98.3, 8.0), (98.6, 10.5), (99.1, 13.0), (98.2, 15.2), (97.6, 18.0)]
OV[6] = (arrow("a6", [(100.7, 12.4), (100.6, 13.2), (100.52, 13.7)], FR, K["ship2"], 0.8, 10)
         + f'<path id="siam6" d="{pth(SIAM)} Z" fill="{FR}" fill-opacity=".45" stroke="{FR}" stroke-width="6" style="opacity:0"/>'
         + label("l6a", 101.0, 16.0, "เสียทั้งประเทศ?", K["all"] + 0.3, "#fff7e6", FR, 36, 0, 0)
         + mseal("ms6", MDY, (0, 0), "พม่า", "อังกฤษยึด 2428", K["burma"], BRIT, 70))
# 7 เทียบ: เส้นพรมแดนจริง (แดง) vs What if (ทอง)
OV[7] = (ink("mk7", MEKONG, SEAL, 8, 1) + ink("gb7", LAOS_E, GOLD, 8, 1, "0.02 0.015")
         + label("l7r", 102.2, 16.6, "พรมแดนจริง", K["land"], "#fff7e6", SEAL, 30, -40, 40)
         + label("l7g", 105.3, 18.5, "What if", K["land"] + 0.3, "#2a1606", GOLD, 30, 0, 0))
OVHTML = "".join(f'<g id="ov{i}" style="opacity:{1 if i == 0 else 0}">{OV[i]}</g>' for i in range(N))
DEFS = ('<defs><radialGradient id="burnG"><stop offset="0" stop-color="#1a0a02" stop-opacity=".85"/><stop offset="1" stop-color="#3a1a06" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="glowG"><stop offset="0" stop-color="#ff3b1a" stop-opacity=".95"/><stop offset=".5" stop-color="#ff6a1a" stop-opacity=".5"/><stop offset="1" stop-color="#ff6a1a" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="goldG"><stop offset="0" stop-color="#ffe08a" stop-opacity=".95"/><stop offset=".5" stop-color="#ffcf4a" stop-opacity=".5"/><stop offset="1" stop-color="#ffcf4a" stop-opacity="0"/></radialGradient>'
        '<pattern id="triP" width="90" height="90" patternUnits="userSpaceOnUse" patternTransform="rotate(-20)"><rect width="30" height="90" fill="#1f4fa8"/><rect x="30" width="30" height="90" fill="#fff"/><rect x="60" width="30" height="90" fill="#d62828"/></pattern></defs>')
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/thai-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">'
           f'{DEFS}{GRID}{RIVERS}{CITIES}{OVHTML}</svg></div>')

FOC = [(103.0, 17.6, 0.95), (100.58, 13.4, 3.0), (103.3, 17.6, 0.9), (103.3, 17.6, 0.95), (103.4, 17.8, 0.95), (103.4, 16.6, 0.8), (99.8, 17.8, 0.6), (103.2, 17.4, 0.9)]
CAM = [[*P(a, b), c] for a, b, c in FOC]
EMBERS = ""
HTAGS = ["ถ้าสยาม<y>ไม่ยอม</y>เสียดินแดน…", "ไทยใหญ่ขึ้น <r>30%</r>?"]
TAGS = [None, ("<r>วิกฤต ร.ศ. 112</r>", "13 ก.ค. 2436 · เรือรบฝรั่งเศสฝ่าปากน้ำ"), ("<r>คำขาด</r> 48 ชั่วโมง", "ยกฝั่งซ้ายแม่น้ำโขง"),
        ("สยาม<r>ยอม</r>", "สนธิสัญญา 3 ต.ค. 2436"), ('<span class="wif">WHAT IF</span> สยามไม่ยอม', "(เรื่องสมมติ)"),
        ('<span class="wif">WHAT IF</span> ใหญ่กว่าฝรั่งเศส', "(เรื่องสมมติ)"), ("<r>แต่!</r> ราคาที่ต้องจ่าย", "พม่าเพิ่งเสียเมืองให้อังกฤษ 2428"),
        ("ดินแดน <y>vs</y> เอกราช", "คุณว่าคุ้มไหม?")]
tags_html = ("\n".join(f'<div id="h{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(HTAGS))
             + "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{a}<div class="yr">{b}</div></div>' for i, (a, b) in list(enumerate(TAGS))[1:]))
SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515" style="opacity:{1 if i == 0 else 0}">{S[i]}</svg>' for i in range(N))

exec(open(HERE / "js_part.py", encoding="utf-8").read())
TPL = (HERE / "template.html").read_text(encoding="utf-8")
TPL = TPL.replace('<div class="n">5</div><div class="s">ครั้งที่พม่าเสียกรุง</div>', '<div class="n">+30%</div><div class="s">ถ้าไม่เสียฝั่งซ้ายแม่น้ำโขง</div>')
TPL = TPL.replace("#big .n { font-size: 380px;", "#big .n { font-size: 260px;")
TPL = TPL.replace("รู้หรือไม่ · แผนที่ย้อนยุค", "WHAT IF · แผนที่ย้อนยุค")
TPL = TPL.replace("      .tag r, .cap r", "      .wif { color: #2a1606; background: #ffcf4a; -webkit-text-stroke: 0; padding: 0 16px; border-radius: 10px; margin-right: 10px; }\n      .tag r, .cap r")
DATA = dict(CAPS=CAPS, TOTAL=TOTAL, SC=SC, SCE=SCE, CAM=CAM, K=K)
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAPHTML, "%%SCENES%%": SCENES, "%%EMBERS%%": EMBERS, "%%TAGS%%": tags_html, "%%PROG%%": "", "%%JS%%": JS,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    TPL = TPL.replace(k, v)
(V / "index.html").write_text(TPL, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
