"""ตอน 078 เมืองล่มในคืนเดียว EP2 ปลาไหลเผือก — คลิปเต็ม (ฟอร์แมต ep.077)
python build.py -> video/index.html (ต้องมี video/timing_gm.json, video/audio_gm/NN.json จาก make_voice_el.py)"""
import json, re, math as _m
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L, TEMPO = T["total"], T["lines"], T.get("tempo", 1.0)
N = len(L)
SC = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
INK, SKIN, SEAL, GOLD, PAPER = "#1c1a0c", "#ffd9b0", "#b3261e", "#e8b23a", "#e9e2bd"
SHAN, MON = "#2e8b57", "#2c5fb3"
NAGA, NAGA_D, NAGA_B = "#1f9a63", "#0b4a2e", "#c8f0a8"
CHS = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]
def W(i, word):
    t = L[i]["text"]; k = t.find(word); assert k >= 0, (i, word)
    return round(L[i]["start"] + CHS[i][k]["t"] / TEMPO, 2)
END0 = round(L[0]["start"] + (CHS[0][-1]["t"] + CHS[0][-1]["d"]) / TEMPO, 2)
K = dict(only=W(0, "มีแค่"), that=W(0, "และคนนั้น"), surv=W(0, "คือคนเดียว"), end=END0,
         naga1=W(1, "พญานาค"), yonok=W(1, "เกิดเป็น"), long1=W(1, "รุ่งเรือง"),
         fish=W(2, "ชาวบ้าน"), heavy=W(2, "แล้วแห"), pull=W(2, "ลากกัน"), what=W(2, "สิ่งที่"), eel=W(2, "ปลาไหลเผือก"), palm=W(2, "ตัวโต"),
         never=W(3, "ไม่มีใคร"), elder=W(3, "ผู้เฒ่า"), notfish=W(3, "นี่อาจ"),
         nobody=W(4, "แต่ไม่มี"), cut=W(4, "ปลาไหลถูก"), share=W(4, "แจกกัน"), lord=W(4, "ทั้งเจ้าเมือง"), alleat=W(4, "กินกันทั้ง"),
         onehouse=W(5, "มีอยู่"), widow=W(5, "คือบ้าน"), refuse=W(5, "ที่ไม่ยอม"), sense=W(5, "จะด้วย"),
         dusk=W(6, "ตกค่ำ"), th1=W(6, "ครั้งที่หนึ่ง"), th2=W(6, "ครั้งที่สอง"), th3=W(6, "ครั้งที่สาม"),
         crack=W(7, "แล้วพื้นดิน"), ep3=W(7, "EP3"), follow=W(7, "กดติดตาม"), who=W(7, "คิดว่า"), cmt=W(7, "คอมเมนต์"))

# ---------- ซับ ----------
SHOW = [("EP ที่แล้ว", "EP1")]
HI = (r"(ปลาไหล\S*|คนเดียว\S*|รอด!?|พญานาค|เวียงโยนกนาคพันธุ์|ต้นตาล!?|ไม่ใช่ปลาธรรมดา|ทุกบ้าน|ทั้งเมือง|หญิงม่าย\S*|ไม่ยอมกิน|"
      r"ครั้งที่\S*|เริ่มแยก!?|EP3|EP1|กดติดตาม\S*|คอมเมนต์\S*)")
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
        last = k + 1 == len(chunks)
        for x, y in SHOW: s = s.replace(x, y)
        CAPS.append([re.sub(HI, r"<y>\1</y>", s), round(0 if (i == 0 and k == 0) else t0, 2),
                     round((SCE[i] - 0.05 if i < N - 1 else TOTAL) if last else t1, 2)])

exec((HERE / "_common77.py").read_text(encoding="utf-8"))

# ---------- ตัวละครเพิ่ม ----------
_hat_old = hat_svg
def hat_svg(h):
    return {"bun": '<ellipse cy="-92" rx="34" ry="24" fill="#d8d8d8" stroke="#14202e" stroke-width="6"/><path d="M-84,-20 Q-90,-80 0,-84 Q90,-80 84,-20 Q40,-50 0,-50 Q-40,-50 -84,-20Z" fill="#d8d8d8" stroke="#14202e" stroke-width="6"/>',
            "lord": '<path d="M-60,-60 L-50,-130 L0,-170 L50,-130 L60,-60 Q0,-40 -60,-60Z" fill="#f1c40f" stroke="#14202e" stroke-width="6"/>'}.get(h) or _hat_old(h)
HAIR_OK.discard("bun")
def widow(p, x, y, s, face="smile", extra="", left=""):
    return chibi(p, x, y, s, top="#d9cfc0", pants="#7a5a8a", style="sarong", hat="bun", belt="#8a6a4a", face=face, extra=extra, left=left)
def elder(p, x, y, s, face="sad", extra=""):
    return chibi(p, x, y, s, top="#cfcfc6", pants="#5a4a3a", style="long", hat="bun", belt="#8a6a4a", face=face, extra=extra)
CANE = '<path d="M70,-82 L84,10" stroke="#7a4a1a" stroke-width="10" stroke-linecap="round"/><path d="M70,-82 q-10,-20 6,-26" stroke="#7a4a1a" stroke-width="10" fill="none"/>'
BOWL = '<g transform="translate(76,-96)"><path d="M-40,0 Q0,46 40,0Z" fill="#c0392b" stroke="#14202e" stroke-width="5"/><path d="M-30,-4 Q-10,-24 10,-8 Q24,-22 32,-4" fill="#f6f6f0" stroke="#14202e" stroke-width="3"/></g>'
SPOON = '<path d="M70,-82 L96,-150" stroke="#cfd6dc" stroke-width="8" stroke-linecap="round"/><ellipse cx="98" cy="-160" rx="12" ry="16" fill="#cfd6dc" stroke="#14202e" stroke-width="3"/>'
def house(x, y, s=1.0, win="#3a2a1a", i=""):
    return (f'<g transform="translate({x},{y}) scale({s})" {f"id=\"{i}\"" if i else ""}><rect x="-90" y="-110" width="180" height="110" fill="#b88a5a" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-120,-100 L0,-200 L120,-100Z" fill="#7a3a1a" stroke="{INK}" stroke-width="6"/><rect class="win" x="-30" y="-80" width="60" height="50" fill="{win}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-90,0 V40 M90,0 V40" stroke="#5a3a1a" stroke-width="12"/></g>')
EELB = lambda i, d, w=80: (f'<g id="{i}"><path d="{d}" stroke="#14202e" stroke-width="{w + 16}" fill="none" stroke-linecap="round"/>'
                           f'<path d="{d}" stroke="#f6f6f0" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
                           f'<path d="{d}" stroke="#e0e6e2" stroke-width="{w * .4:.0f}" fill="none" stroke-dasharray="6 26" opacity=".9"/></g>')

S = {}
# 0 ฮุก: ชามแกงเรียงยาว น้องกกถือช้อนค้าง มองบ้านหลังเดียวที่ไฟสว่าง
BOWLS = "".join(f'<g transform="translate({120 + k * 120},{960 - (k % 2) * 10})"><path d="M-46,0 Q0,52 46,0Z" fill="#c0392b" stroke="{INK}" stroke-width="5"/><path d="M-36,-4 Q-12,-26 12,-8 Q28,-24 38,-4" fill="#f6f6f0" stroke="{INK}" stroke-width="3"/></g>' for k in range(8))
S[0] = (sky(0, "#081820", "#183a3a", "#3a5a40") + stars(20, 10)
        + house(860, 760, .9, "#ffd23f", "s0-wh") + '<circle id="s0-glow" cx="860" cy="700" r="150" fill="url(#winG)" opacity=".8"/>'
        + house(560, 780, .7) + house(300, 790, .6)
        + '<defs><radialGradient id="winG"><stop offset="0" stop-color="#ffe066" stop-opacity=".8"/><stop offset="1" stop-color="#ffe066" stop-opacity="0"/></radialGradient></defs>'
        + '<path d="M0,830 H1080 V1100 H0Z" fill="#5a3a1a"/><rect x="40" y="930" width="1000" height="40" fill="#8a5a2a" stroke="' + INK + '" stroke-width="4"/>' + BOWLS
        + '<g id="k0j">' + lanna("k0", 200, 1010, 1.0, "o", SPOON) + '</g>'
        + bubble("s0-ok", 860, 470, "รอด", 110, "#7dffb0"))
# 1 ทวน EP1: เมืองโยนกกับนาคพันรอบ
S[1] = (sky(1, "#0a2020", "#1f4a3a", "#7a9a6a") + chedi(540, 900, 1.0) + lroof(250, 900, .8) + lroof(840, 910, .8, "#8e4a20")
        + '<path d="M0,900 H1080 V1100 H0Z" fill="#6a4a2a"/>'
        + f'<g id="s1-nb"><path d="M-100,1000 C100,620 980,620 1180,1000" stroke="{INK}" stroke-width="110" fill="none" stroke-linecap="round"/>'
          f'<path d="M-100,1000 C100,620 980,620 1180,1000" stroke="{NAGA}" stroke-width="92" fill="none" stroke-linecap="round"/>'
          f'<path d="M-100,1000 C100,620 980,620 1180,1000" stroke="{GOLD}" stroke-width="14" fill="none" stroke-dasharray="20 30"/></g>'
        + bubble("s1-ep", 540, 360, "EP1", 110, "#ffcf4a"))
# 2 ลากแห ปลาไหลโผล่ เทียบต้นตาล
S[2] = (sky(2, "#bfe0e8", "#e8e8c8", "#f2e6c0") + '<rect x="0" y="720" width="1080" height="400" fill="#4f8a98"/>'
        + palm(920, 1000, 1.0) + EELB("s2-eel", "M560,1040 C520,860 660,800 640,660 C630,560 700,490 760,510")
        + '<circle id="s2-eye" cx="766" cy="506" r="12" fill="#e02020" stroke="#14202e" stroke-width="4"/>'
        + '<path d="M0,920 Q300,880 500,940 L500,1100 H0Z" fill="#7a6a3a" stroke="' + INK + '" stroke-width="5"/>'
        + '<path id="s2-rope" d="M100,820 L560,900" stroke="#c9a24a" stroke-width="10"/>'
        + '<g id="s2-pull">' + villager("v2a", 100, 1000, .6, "#7a5a3a", "mad") + villager("v2b", 220, 1000, .6, "#8e44ad", "mad") + villager("v2c", 340, 1000, .6, "#2e8b57", "mad") + '</g>'
        + '<g id="s2-kid">' + lanna("k2", 450, 1000, .75, "o") + '</g>'
        + bubble("s2-wow", 300, 470, "เท่าต้นตาล!", 84, "#fff7e6"))
# 3 ผู้เฒ่าเตือน ชาวบ้านเดินผ่าน ปลาไหลนอนบนแคร่
S[3] = (sky(3, "#c8a878", "#a88858", "#8a7050") + '<path d="M0,860 H1080 V1100 H0Z" fill="#7a5a3a"/>'
        + '<rect x="420" y="880" width="600" height="40" fill="#8a5a2a" stroke="' + INK + '" stroke-width="5"/>'
        + EELB("s3-eel", "M440,860 C560,820 680,900 800,850 S960,820 1010,860", 60)
        + '<circle id="s3-eye" cx="1012" cy="856" r="10" fill="#e02020" stroke="#14202e" stroke-width="3"/>'
        + f'<g id="s3-sc" opacity="0">' + "".join(f'<path d="M{500 + k * 70},{850 + (k % 2) * 16} q14,-16 28,0" stroke="{NAGA}" stroke-width="6" fill="none"/>' for k in range(7)) + '</g>'
        + '<g id="s3-old">' + elder("e3", 220, 1010, .95, "sad", CANE) + '</g>'
        + '<g id="s3-walk">' + villager("v3a", 640, 1010, .6, "#7a5a3a", "smile") + villager("v3b", 780, 1010, .6, "#c0392b", "smile") + '</g>'
        + bubble("s3-no", 230, 470, "อย่ากิน!", 90, "#fff7e6"))
# 4 แจกทุกบ้าน: น้องกกถือชามเดินแจก ท้องฟ้ามืดลง
S[4] = (sky(4, "#d8a060", "#a86040", "#5a3a3a") + '<rect id="s4-dark" y="100" width="1080" height="1000" fill="#0a1020" opacity="0"/>'
        + house(200, 900, .8) + house(480, 890, .7) + house(760, 900, .8) + house(1000, 895, .6)
        + '<path d="M0,900 H1080 V1100 H0Z" fill="#7a5a3a"/>'
        + '<g id="s4-ppl">' + chibi("lord4", 820, 1010, .62, top="#f1c40f", pants="#8e2a2a", style="sarong", hat="lord", face="smile", extra=BOWL)
          + villager("v4a", 960, 1010, .58, "#2c5fb3", "smile", BOWL) + villager("v4b", 680, 1010, .58, "#8e44ad", "smile", BOWL) + '</g>'
        + '<g id="s4-kid">' + lanna("k4", 300, 1010, .95, "smile", BOWL) + '</g>'
        + bubble("s4-all", 540, 360, "กินทั้งเมือง!", 88, "#fff7e6"))
# 5 บ้านแม่ม่าย: ปฏิเสธชามแกง ปิดประตู จุดเทียน
S[5] = (sky(5, "#2a1a10", "#3a2414", "#4a2e18") + '<rect x="0" y="100" width="1080" height="1000" fill="#5a3a20"/>'
        + "".join(f'<path d="M{x},140 V1000" stroke="#4a2e18" stroke-width="10"/>' for x in range(60, 1080, 120))
        + '<rect x="700" y="560" width="200" height="440" fill="#2a1a10" stroke="' + INK + '" stroke-width="6"/><rect id="s5-door" x="700" y="560" width="200" height="440" fill="#8a5a2a" stroke="' + INK + '" stroke-width="6" opacity="0"/>'
        + '<g transform="translate(980,900)"><path d="M-30,0 V-80 H30 V0Z" fill="#f4ead2" stroke="' + INK + '" stroke-width="4"/>' + flame("s5-c", 0, -80, .35) + '</g>'
        + '<circle cx="980" cy="800" r="140" fill="url(#candG)"/><defs><radialGradient id="candG"><stop offset="0" stop-color="#ffd23f" stop-opacity=".5"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient></defs>'
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#3a2414"/>'
        + '<g id="s5-wd">' + widow("w5", 520, 1010, 1.05, "smile") + '</g>'
        + '<g id="s5-kid">' + lanna("k5", 200, 1010, .9, "o", BOWL) + '</g>'
        + bubble("s5-no", 520, 420, "ไม่กินจ้ะ", 84, "#fff7e6"))
# 6 ฟ้าร้อง 3 ครั้ง: น้องกกในบ้าน หม้อบนชั้นสั่น
S[6] = (sky(6, "#04080e", "#0a1420", "#141e2a") + '<rect x="0" y="100" width="1080" height="1000" fill="#2a1e14"/>'
        + '<rect x="620" y="240" width="320" height="260" fill="#0a1420" stroke="' + INK + '" stroke-width="8"/><rect id="s6-win" x="620" y="240" width="320" height="260" fill="#e8f4ff" opacity="0"/>'
        + '<path d="M780,240 V500 M620,370 H940" stroke="' + INK + '" stroke-width="8"/>'
        + '<rect x="80" y="520" width="420" height="20" fill="#7a4a1a" stroke="' + INK + '" stroke-width="4"/>'
        + '<g id="s6-pots">' + "".join(f'<g transform="translate({140 + k * 120},520)"><path d="M-40,0 Q-50,-80 0,-90 Q50,-80 40,0Z" fill="#a0603a" stroke="{INK}" stroke-width="5"/></g>' for k in range(3)) + '</g>'
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#1a1208"/>'
        + '<g id="s6-kid">' + lanna("k6", 330, 1010, 1.0, "o") + '</g>'
        + "".join(bubble(f"s6-n{n}", 800, 700, str(n), 200, "#ffe066") for n in (1, 2, 3)))
# 7 ดินแยก: พื้นบ้านแตก น้องกกเกาะเสา
S[7] = (sky(7, "#04080e", "#0a1420", "#141e2a") + '<rect x="0" y="100" width="1080" height="1000" fill="#2a1e14"/>'
        + '<rect x="500" y="200" width="40" height="820" fill="#7a4a1a" stroke="' + INK + '" stroke-width="5"/>'
        + '<path d="M0,960 H1080 V1100 H0Z" fill="#1a1208"/>'
        + '<path id="s7-cr" d="M0,980 L180,1000 L260,960 L400,1010 L520,970 L660,1020 L780,960 L920,1000 L1080,970" pathLength="1" stroke="#000" stroke-width="30" fill="none"/>'
        + '<path id="s7-wt" d="M0,980 L180,1000 L260,960 L400,1010 L520,970 L660,1020 L780,960 L920,1000 L1080,970" pathLength="1" stroke="#4fb3c8" stroke-width="12" fill="none"/>'
        + '<g id="s7-kid">' + lanna("k7", 430, 1000, 1.0, "o") + '</g>')

# ---------- แผนที่: ผังเมืองขยาย + บ้านแต่ละหลัง ----------
HOUSES = [(x, y) for y in range(-100, 101, 34) for x in range(-110, 111, 34) if x * x + y * y < 120 * 120 and not (-40 < x < 40 and -30 < y < 60)]
WID = (122, 64)
def city_plan(i, red_t0=None, red_t1=None, green_t=None, scale=1.8, extra=""):
    h = ""
    for k, (x, y) in enumerate(HOUSES):
        h += f'<rect x="{x - 9}" y="{y - 7}" width="18" height="14" fill="#8a5a2a" stroke="{INK}" stroke-width="2"/>'
        if red_t0 is not None:
            t = red_t0 + (red_t1 - red_t0) * ((k * 7) % len(HOUSES)) / len(HOUSES)
            h += f'<circle cx="{x}" cy="{y}" r="9" fill="#e0301e" stroke="#fff" stroke-width="2" style="opacity:0" data-t="{t:.2f}" data-k="pop"/>'
    w = (f'<g transform="translate({WID[0]},{WID[1]})"><rect x="-11" y="-9" width="22" height="18" fill="#8a5a2a" stroke="{INK}" stroke-width="2"/>'
         + (f'<circle r="30" fill="url(#widG)" style="opacity:0" data-t="{green_t}" data-k="pop"/><circle r="9" fill="#5dff9e" stroke="#fff" stroke-width="2" style="opacity:0" data-t="{green_t}" data-k="pop"/>' if green_t else "") + '</g>')
    return (f'<g id="{i}" transform="scale({scale})" {extra}><circle r="150" fill="#d9c08a" stroke="{INK}" stroke-width="5"/><circle r="168" fill="none" stroke="#1d4a6a" stroke-width="10" opacity=".8"/>'
            f'<circle r="132" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="10 7"/>{h}{stup(0, 40, 1.2)}{w}</g>')
def tag(t, txt, bg, fg, dy, fs=40, dx=0):
    w = len(txt) * fs * 0.62 + 40
    return (f'<g transform="translate({dx},{dy})"><g style="opacity:0" data-t="{t}" data-k="pop"><rect x="{-w/2:.0f}" y="-{fs}" width="{w:.0f}" height="{fs * 1.6:.0f}" rx="12" fill="{bg}" stroke="{GOLD}" stroke-width="4"/>'
            f'<text y="{fs * .35:.0f}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{fg}">{txt}</text></g></g>')
EELP = [(99.84, 20.03), (99.89, 20.07), (99.93, 20.04), (99.97, 20.08), (100.01, 20.05), (100.05, 20.09)]
OV = {}
OV[0] = pin("y0", *YONOK, city_plan("cp0", 0.15, K["only"] - 0.25, K["only"] + 0.1)
                         + tag(K["surv"], "รอด!", "#0b4a2e", "#5dff9e", 240, 54, 220))
OV[1] = pin("y1", *YONOK, city_in("c1", 'transform="scale(1.1)"') + naga_map("n1", spiral(260, 210, 1.2))
                         + f'<g transform="translate(200,-200)">{seal("s1s", "โยนก", 74, "นาคพันธุ์", "#0b6a3e", f"style=\"opacity:0\" data-t=\"{K["yonok"]}\" data-k=\"stamp\"")}</g>'
                         + tag(K["long1"], "รุ่งเรืองหลายร้อยปี", INK, GOLD, 300, 40))
OV[2] = (pin("y2", *YONOK, city_in("c2"))
         + ink("eelO2", EELP, INK, 34, 1, "", f'data-t="{K["what"]}" data-k="draw" data-d="1.0"')
         + ink("eel2", EELP, "#f6f6f0", 26, 1, "", f'data-t="{K["what"]}" data-k="draw" data-d="1.0"')
         + pin("ee2", *EELP[-1], f'<circle r="9" fill="#e02020" stroke="{INK}" stroke-width="3" style="opacity:0" data-t="{K["eel"]}" data-k="pop"/>')
         + label("l2e", 99.95, 20.06, "ปลาไหลเผือก", K["eel"], "#10140a", "#f6f6f0", 38, 0, 80)
         + label("l2p", 99.95, 20.06, "🌴 ยาวเท่าต้นตาล", K["palm"], "#10140a", GOLD, 34, 0, 145))
OV[3] = (pin("y3", *YONOK, city_in("c3")) + ink("eel3", EELP, "#f6f6f0", 26, 1)
         + pin("eye3", *EELP[-1], f'<circle class="redglow" r="60" fill="url(#redG)"/><circle r="10" fill="#e02020" stroke="{INK}" stroke-width="3"/>')
         + pin("sc3", 99.95, 20.06, f'<g style="opacity:0" data-t="{K["notfish"]}" data-k="fade" data-d="0.6">' + "".join(f'<path d="M{-160 + k * 46},{-8 + (k % 2) * 14} q16,-18 32,0" stroke="{NAGA}" stroke-width="7" fill="none"/>' for k in range(8)) + '</g>')
         + label("l3n", 99.95, 20.06, "ไม่ใช่ปลาธรรมดา?", K["notfish"], "#7dffb0", "#0b2a1a", 36, 0, 90))
OV[4] = pin("y4", *YONOK, city_plan("cp4", K["share"], K["alleat"] + 0.6)
                         + tag(K["alleat"], "กินทั้งเมือง", INK, "#ff6a4a", 300, 44))
OV[5] = pin("y5", *YONOK, city_plan("cp5", None, None, K["widow"]) + f'<circle id="dark5" r="300" fill="#04100a" opacity="0"/>'
                         + f'<g transform="translate({WID[0] * 1.8:.0f},{WID[1] * 1.8:.0f})"><circle class="wglow" r="70" fill="url(#widG)"/><circle r="16" fill="#5dff9e" stroke="#fff" stroke-width="3"/></g>'
                         + tag(K["widow"] + 0.3, "บ้านแม่ม่าย", "#0b4a2e", "#5dff9e", 350, 40, 120))
OV[6] = pin("y6", *YONOK, city_plan("cp6") + f'<circle r="300" fill="#04100a" opacity=".5"/>'
                         + f'<g transform="translate({WID[0] * 1.8:.0f},{WID[1] * 1.8:.0f})"><circle r="16" fill="#5dff9e" stroke="#fff" stroke-width="3"/></g>')
CRACKS = ["M-280,-120 L-150,-60 L-60,-90 L40,-20 L160,-50 L290,10", "M-60,-90 L-90,40 L-20,130 L40,260", "M40,-20 L80,90 L200,140"]
OV[7] = pin("y7", *YONOK, city_plan("cp7") + "".join(f'<path class="crk" d="{d}" pathLength="1" stroke="#000" stroke-width="16" fill="none" stroke-linejoin="round"/>' for d in CRACKS)
                         + f'<g transform="translate({WID[0] * 1.8:.0f},{WID[1] * 1.8:.0f})"><circle r="16" fill="#5dff9e" stroke="#fff" stroke-width="3"/></g>')
OVHTML = "".join(f'<g id="ov{i}" style="opacity:{1 if i == 0 else 0}">{OV[i]}</g>' for i in range(N))
DEFS = ('<defs><radialGradient id="lakeF" cx=".45" cy=".4"><stop offset="0" stop-color="#3f8f8a"/><stop offset=".7" stop-color="#1f5a6a"/><stop offset="1" stop-color="#123a4a"/></radialGradient>'
        '<radialGradient id="eyeG"><stop offset="0" stop-color="#fff6a0" stop-opacity="1"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="redG"><stop offset="0" stop-color="#ff3020" stop-opacity=".9"/><stop offset="1" stop-color="#ff3020" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="widG"><stop offset="0" stop-color="#7dffb0" stop-opacity=".9"/><stop offset="1" stop-color="#2fd07a" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="auraG"><stop offset="0" stop-color="#7dffb0" stop-opacity=".55"/><stop offset=".6" stop-color="#2fd07a" stop-opacity=".2"/><stop offset="1" stop-color="#2fd07a" stop-opacity="0"/></radialGradient></defs>')
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/north-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">'
           f'{DEFS}{GRID}{RIVERS}{CITIES}{OVHTML}</svg></div>')

def camf(lon, lat, s):
    x, y = P(lon, lat); hw = 540 / s
    return [min(max(x, hw), MAPW - hw), y, s]
CAM0 = camf(YONOK[0], YONOK[1] - 0.07, 1.6)
FOC = [(YONOK[0], YONOK[1] - 0.06, 1.75), (99.98, 20.17, 1.5), (99.95, 20.1, 1.9), (99.98, 20.1, 2.2), (YONOK[0], YONOK[1] - 0.06, 1.7),
       (YONOK[0] + 0.03, YONOK[1] - 0.06, 1.9), (YONOK[0], YONOK[1] - 0.06, 1.6), (YONOK[0], YONOK[1] - 0.06, 1.8)]
CAM = [camf(*f) for f in FOC]
MIST = "".join(f'<div class="mi" style="left:{-200 + (k * 233) % 1200}px;top:{300 + (k * 197) % 900}px;width:{520 + k % 3 * 160}px;height:{180 + k % 2 * 80}px"></div>' for k in range(8))
HTAGS = ["ทั้งเมือง<r>กินปลาไหล</r>ตัวเดียวกัน", "มีแค่ <g>1 คน</g> ที่ไม่กิน…"]
TAGS = [None, ("<y>ทวน EP1</y>", "พญานาคสร้างเวียงโยนก"), ("ปลาไหลเผือก <r>เท่าต้นตาล!</r>", "ชาวบ้านลากแหกันหลายสิบคน"),
        ("<g>ผู้เฒ่า</g>เตือน…", "นี่อาจไม่ใช่ปลาธรรมดา"), ("<r>กินกันทั้งเมือง</r>", "เจ้าเมือง · ขุนนาง · ชาวบ้าน"),
        ("<g>บ้านเดียว</g>ที่ไม่กิน", "หญิงม่ายชราท้ายเมือง"), ("ฟ้าร้อง <r>3 ครั้ง</r>", "ตกค่ำคืนนั้น…"), ("พื้นดิน<r>เริ่มแยก!</r>", "ตำนานเวียงหนองล่ม")]
tags_html = ("\n".join(f'<div id="h{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(HTAGS))
             + "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{a}<div class="yr">{b}</div></div>' for i, (a, b) in list(enumerate(TAGS))[1:]))
SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515" style="opacity:{1 if i == 0 else 0}">{S[i]}</svg>' for i in range(N))

exec((HERE / "js_part.py").read_text(encoding="utf-8"))
TPL = (HERE / "template.html").read_text(encoding="utf-8")
for a, b in [('ตำนาน · เมืองล่ม EP1/3', 'ตำนาน · เมืองล่ม EP2/3'), ('<i class="on"></i><i></i><i></i>', '<i class="on"></i><i class="on"></i><i></i>'),
             ('<div class="ep">EP2 มาแน่</div><div class="tt">ปลาไหลเผือก</div>', '<div class="ep">EP3 ตอนจบ มาแน่</div><div class="tt">เมืองล่ม</div>'),
             ('💬 จะกินไหม?', '💬 ปลาไหลคือใคร?'),
             ('<div class="e">EP1</div><div class="n">พญานาค</div><div class="s">สร้างเมือง</div>', '<div class="e">EP2</div><div class="n" style="font-size:124px;color:#f6f6f0;text-shadow:0 0 40px #9fe8ff">ปลาไหลเผือก</div><div class="s">ใครกิน… ใครรอด</div>')]:
    assert a in TPL, a; TPL = TPL.replace(a, b)
DATA = dict(CAPS=CAPS, TOTAL=TOTAL, SC=SC, SCE=SCE, CAM0=CAM0, CAM=CAM, K=K)
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAPHTML, "%%SCENES%%": SCENES, "%%MIST%%": MIST, "%%TAGS%%": tags_html, "%%JS%%": JS,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    TPL = TPL.replace(k, v)
(V / "index.html").write_text(TPL, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
