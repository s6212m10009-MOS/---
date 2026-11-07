"""ตอน 079 เมืองล่มในคืนเดียว EP3 (ตอนจบ) เวียงหนองล่ม — คลิปเต็ม (ฟอร์แมต ep.077–078)
ครึ่งแรกแผนที่โบราณ (ตำนาน) -> ครึ่งหลังเปลี่ยนเป็นภาพดาวเทียมสีจริง (ปัจจุบัน + ข้อสันนิษฐานรอยเลื่อนแม่จัน)
python build.py -> video/index.html"""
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
K = dict(left=W(0, "เหลือแค่"), there=W(0, "และที่นั่น"), real0=W(0, "ยังมีอยู่"), end=END0,
         thunder1=W(1, "ฟ้าก็ร้อง"),
         split=W(2, "แผ่นดิน"), gush=W(2, "น้ำพุ่ง"), wat=W(2, "วัด วัง"), sinkk=W(2, "ค่อยๆ"),
         dawn=W(3, "พอรุ่งเช้า"), lake=W(3, "ทั้งเมืองกลาย"), widow=W(3, "เหลือแค่"), island=W(3, "ตั้งอยู่"),
         nlom=W(4, "เวียงหนองล่ม"), andk=W(4, "และเรียก"), mmai=W(4, "เกาะแม่ม่าย"),
         today=W(5, "วันนี้"), amphoe=W(5, "ที่อำเภอ"), wet=W(5, "เป็นพื้นที่"), folk=W(5, "ชาวบ้าน"),
         some=W(6, "บางคน"), fault=W(6, "รอยเลื่อน"), ancient=W(6, "เมืองโบราณ"), told=W(6, "แล้วคนสมัย"),
         end7=W(7, "จบซีรีส์"), believe=W(7, "คุณเชื่อ"), eel=W(7, "ปลาไหลเผือก"), quake=W(7, "หรือแผ่นดินไหว"),
         cmt=W(7, "คอมเมนต์"), follow=W(7, "กดติดตาม"), nexts=W(7, "ตำนานไทย"))

SHOW = [("EP ที่แล้ว", "EP2")]
HI = (r"(จมหาย\S*|บ้านหลังเดียว…?|มีอยู่จริง\S*|ปลาไหลเผือก\S*|สามครั้ง|แยกออก|จมลง\S*|หนองน้ำ\S*|บ้านแม่ม่าย\S*|เกาะ\S*|เวียงหนองล่ม|"
      r"แม่ม่าย|เวียงหนองหล่ม|แม่จัน|เชียงราย|รอยเลื่อน\S*|แผ่นดินไหว\S*|EP2|กดติดตาม|คอมเมนต์\S*)")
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
_hat_old = hat_svg
def hat_svg(h):
    return {"bun": '<ellipse cy="-92" rx="34" ry="24" fill="#d8d8d8" stroke="#14202e" stroke-width="6"/><path d="M-84,-20 Q-90,-80 0,-84 Q90,-80 84,-20 Q40,-50 0,-50 Q-40,-50 -84,-20Z" fill="#d8d8d8" stroke="#14202e" stroke-width="6"/>',
            "cap": '<path d="M-82,-40 Q-80,-110 0,-112 Q80,-110 82,-40Z" fill="#e74c3c" stroke="#14202e" stroke-width="6"/><path d="M60,-44 L150,-36 L148,-24 L60,-28Z" fill="#c0392b" stroke="#14202e" stroke-width="5"/>'}.get(h) or _hat_old(h)
def widow(p, x, y, s, face="smile", extra="", left=""):
    return chibi(p, x, y, s, top="#d9cfc0", pants="#7a5a8a", style="sarong", hat="bun", belt="#8a6a4a", face=face, extra=extra, left=left)
def tourist(p, x, y, s, face="smile", extra="", left=""):
    return chibi(p, x, y, s, top="#4cc3ff", pants="#2c3e66", style="long", hat="cap", belt="#d9534f", face=face, extra=extra, left=left)
CAMERA = '<g transform="translate(78,-110)"><rect x="-30" y="-24" width="60" height="44" rx="8" fill="#2a2a2a" stroke="#14202e" stroke-width="4"/><circle r="13" fill="#6ab0de" stroke="#14202e" stroke-width="4"/></g>'
LENS = '<g transform="translate(96,-150)"><path d="M-20,30 L-60,80" stroke="#7a4a1a" stroke-width="12" stroke-linecap="round"/><circle r="40" fill="rgba(200,240,255,.5)" stroke="#14202e" stroke-width="8"/></g>'
def sign_l(txt, col):
    return (f'<g transform="translate(-215,-60) rotate(-8)"><path d="M0,0 V-150" stroke="#5a3a1a" stroke-width="10"/><rect x="-140" y="-280" width="280" height="130" rx="14" fill="{PAPER}" stroke="#14202e" stroke-width="6"/>'
            f'<text y="-196" text-anchor="middle" font-size="40" font-weight="800" fill="{col}">{txt}</text></g>')
def sign_r(txt, col):
    return (f'<g transform="translate(215,-60) rotate(8)"><path d="M0,0 V-150" stroke="#5a3a1a" stroke-width="10"/><rect x="-140" y="-280" width="280" height="130" rx="14" fill="{PAPER}" stroke="#14202e" stroke-width="6"/>'
            f'<text y="-196" text-anchor="middle" font-size="40" font-weight="800" fill="{col}">{txt}</text></g>')
def hut(x, y, s=1.0, win="#3a2a1a", i=""):
    return (f'<g transform="translate({x},{y}) scale({s})" {f"id=\"{i}\"" if i else ""}><rect x="-90" y="-110" width="180" height="110" fill="#b88a5a" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-120,-100 L0,-200 L120,-100Z" fill="#7a3a1a" stroke="{INK}" stroke-width="6"/><rect x="-30" y="-80" width="60" height="50" fill="{win}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-90,0 V40 M90,0 V40" stroke="#5a3a1a" stroke-width="12"/></g>')
WATERDEF = ('<defs><linearGradient id="watG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f8f8a"/><stop offset="1" stop-color="#123a4a"/></linearGradient>'
            '<radialGradient id="mistG"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>')
ISLAND = lambda i, x, y, s=1.0, win="#ffd23f": (f'<g transform="translate({x},{y}) scale({s})" id="{i}"><ellipse cx="0" cy="20" rx="200" ry="44" fill="#4a6a2a" stroke="{INK}" stroke-width="5"/>'
                                                 + hut(0, 10, .9, win) + tree(-150, 20, .45, "#2a6a3a") + tree(150, 20, .4, "#1e5a32") + '</g>')
REEDS = "".join(f'<path d="M{x},1010 q{(k % 3) * 6 - 6},-90 {(k % 3) * 10 - 10},-{120 + (k * 37) % 60}" stroke="#4a7a2a" stroke-width="7" fill="none"/>' for k, x in enumerate(range(10, 1080, 34)))
BIRDS = "".join(f'<path class="bd" d="M{x},{y} q18,-16 36,0 q18,-16 36,0" stroke="#14202e" stroke-width="6" fill="none"/>' for x, y in [(560, 330), (700, 260), (820, 360), (900, 280)])

S = {}
# 0 ฮุก: หนองน้ำยามเช้า เกาะกลางน้ำมีบ้านหลังเดียว นักท่องเที่ยวชี้
S[0] = (sky(0, "#7aa8b8", "#c8d8c0", "#e8e0b8") + WATERDEF + '<rect x="0" y="640" width="1080" height="460" fill="url(#watG)"/>'
        + '<path d="M0,660 L180,560 L360,640 L560,520 L760,630 L940,540 L1080,620 V660 H0Z" fill="#4a6a5a" opacity=".8"/>'
        + ISLAND("s0-is", 700, 760, 1.0) + '<ellipse cx="700" cy="700" rx="420" ry="80" fill="url(#mistG)"/>'
        + '<path d="M0,900 Q240,860 460,920 L460,1100 H0Z" fill="#5a7a3a" stroke="' + INK + '" stroke-width="5"/>' + REEDS
        + '<g id="k0j">' + tourist("k0", 220, 1000, 1.15, "o", CAMERA) + '</g>'
        + bubble("s0-real", 700, 470, "มีอยู่จริง!", 90, "#7dffb0"))
# 1 ทวน EP2: ฟ้าแลบผ่านหน้าต่าง หม้อสั่น
S[1] = (sky(1, "#04080e", "#0a1420", "#141e2a") + '<rect x="0" y="100" width="1080" height="1000" fill="#2a1e14"/>'
        + '<rect x="620" y="240" width="320" height="260" fill="#0a1420" stroke="' + INK + '" stroke-width="8"/><rect id="s1-win" x="620" y="240" width="320" height="260" fill="#e8f4ff" opacity="0"/>'
        + '<path d="M780,240 V500 M620,370 H940" stroke="' + INK + '" stroke-width="8"/>'
        + '<g transform="translate(260,960)"><path d="M-46,0 Q0,52 46,0Z" fill="#c0392b" stroke="' + INK + '" stroke-width="5"/><path d="M-36,-4 Q-12,-26 12,-8 Q28,-24 38,-4" fill="#f6f6f0" stroke="' + INK + '" stroke-width="3"/></g>'
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#1a1208"/>' + '<g id="s1-kid">' + lanna("k1", 450, 1010, 1.0, "o") + '</g>'
        + bubble("s1-ep", 300, 400, "EP2", 110, "#ffcf4a"))
# 2 เมืองจม: น้ำสูงขึ้น วัด บ้าน จมลง น้องกกเกาะขอนไม้
S[2] = (sky(2, "#04080e", "#0f2030", "#1f3040") + stars(18, 30)
        + '<g id="s2-city">' + chedi(540, 900, 1.0, "#c9a24a") + lroof(240, 910, .8) + lroof(840, 910, .8, "#8e4a20") + '</g>'
        + '<path d="M0,900 H1080 V1100 H0Z" fill="#4a3a2a"/>'
        + f'<path id="s2-crack" d="M0,940 L200,960 L320,920 L480,980 L620,930 L800,975 L1080,940" pathLength="1" stroke="#000" stroke-width="26" fill="none"/>'
        + '<g id="s2-water"><rect x="0" y="0" width="1080" height="800" fill="url(#watG)" opacity=".92"/><path d="M0,0 Q90,-20 180,0 T360,0 T540,0 T720,0 T900,0 T1080,0" stroke="#bff0ff" stroke-width="8" fill="none"/></g>'
        + WATERDEF
        + '<g id="s2-kid"><g transform="translate(0,0)"><rect x="120" y="880" width="300" height="40" rx="20" fill="#7a4a1a" stroke="' + INK + '" stroke-width="5"/>' + lanna("k2", 270, 900, .8, "o") + '</g></g>')
# 3 รุ่งเช้า: หนองน้ำกว้าง เกาะ บ้านแม่ม่าย แม่ม่ายพนมมือ
S[3] = (sky(3, "#f2c48a", "#f4d8a8", "#e8e4c8") + '<circle cx="840" cy="560" r="80" fill="#ffe9a8" opacity=".9"/>' + WATERDEF
        + '<rect x="0" y="620" width="1080" height="480" fill="url(#watG)"/>'
        + ISLAND("s3-is", 540, 880, 1.25, "#3a2a1a") + widow("w3", 700, 900, .6, "smile")
        + '<ellipse id="s3-mist" cx="540" cy="760" rx="600" ry="120" fill="url(#mistG)"/>'
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#2f6a6a"/>' + bubble("s3-is2", 540, 420, "เหมือนเกาะ", 90, "#fff7e6"))
# 4 ป้าย "เกาะแม่ม่าย" ริมหนอง
S[4] = (sky(4, "#bfe0d8", "#e8ecd0", "#f0e8c8") + WATERDEF + '<rect x="0" y="640" width="1080" height="460" fill="url(#watG)"/>'
        + ISLAND("s4-is", 760, 780, .8, "#3a2a1a")
        + '<path d="M0,900 Q300,860 560,920 L560,1100 H0Z" fill="#5a7a3a" stroke="' + INK + '" stroke-width="5"/>'
        + f'<g id="s4-sign"><path d="M300,1000 V760" stroke="#5a3a1a" stroke-width="16"/><rect x="120" y="560" width="360" height="200" rx="16" fill="#8a5a2a" stroke="{INK}" stroke-width="7"/>'
          f'<text x="300" y="640" text-anchor="middle" font-size="54" font-weight="800" fill="#fff3e0">เวียงหนองล่ม</text><g id="s4-mm" style="opacity:0"><text x="300" y="720" text-anchor="middle" font-size="46" font-weight="800" fill="#ffcf4a">· เกาะแม่ม่าย ·</text></g></g>')
# 5 ปัจจุบัน: นักท่องเที่ยวถ่ายรูปนกน้ำในพื้นที่ชุ่มน้ำ
S[5] = (sky(5, "#8ec8ea", "#c8e4f0", "#e8f2e8") + WATERDEF + '<rect x="0" y="660" width="1080" height="440" fill="#5fa0a8"/>'
        + '<path d="M0,680 L200,600 L420,660 L640,580 L860,650 L1080,600 V690 H0Z" fill="#6a9a6a"/>' + BIRDS
        + '<g id="s5-kid">' + tourist("k5", 300, 1000, 1.05, "smile", CAMERA) + '</g>' + REEDS
        + bubble("s5-now", 760, 470, "ปัจจุบัน", 90, "#fff7e6"))
# 6 รอยเลื่อน: น้องกกส่องรอยแยก กราฟคลื่นแผ่นดินไหว
SEIS = "M0,0 " + " ".join(f"L{k * 14},{(((k * 37) % 23) - 11) * (3 if 18 < k < 34 else .6):.0f}" for k in range(1, 52))
S[6] = (sky(6, "#d8c8a8", "#e8dcc0", "#f0e8d0") + '<path d="M0,780 H1080 V1100 H0Z" fill="#9a7a4a" stroke="' + INK + '" stroke-width="5"/>'
        + '<path id="s6-crack" d="M560,780 L600,840 L570,900 L640,960 L610,1010" pathLength="1" stroke="#2a1606" stroke-width="18" fill="none"/>'
        + f'<g transform="translate(560,380)"><rect x="-10" y="-130" width="740" height="260" rx="16" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
          f'<path id="s6-seis" d="{SEIS}" pathLength="1" stroke="#c0392b" stroke-width="6" fill="none" transform="translate(0,0) scale(.95,1)"/></g>'
        + '<g id="s6-kid">' + tourist("k6", 330, 1010, 1.0, "o", LENS) + '</g>'
        + bubble("s6-q", 760, 640, "สันนิษฐาน", 76, "#fff7e6"))
# 7 ปิดซีรีส์: น้องกกถือป้ายสองอัน
S[7] = (sky(7, "#1a3a3a", "#3a6a5a", "#a8c890") + WATERDEF + '<rect x="0" y="760" width="1080" height="340" fill="url(#watG)"/>'
        + ISLAND("s7-is", 860, 820, .55) + '<path d="M0,960 H1080 V1100 H0Z" fill="#5a7a3a"/>'
        + '<g id="s7-kid">' + lanna("k7", 470, 1000, 1.05, "smile", '<g id="s7-r">' + sign_r("แผ่นดินไหว", "#b3261e") + '</g>', '<g id="s7-l">' + sign_l("ปลาไหลเผือก", "#0b6a3e") + '</g>') + '</g>')

# ---------- แผนที่ ----------
HOUSES = [(x, y) for y in range(-100, 101, 34) for x in range(-110, 111, 34) if x * x + y * y < 120 * 120 and not (-40 < x < 40 and -30 < y < 60)]
WID = (122, 64)
def city_plan(i, red=True, cls="hs", scale=1.8):
    h = "".join(f'<g class="{cls}"><rect x="{x - 9}" y="{y - 7}" width="18" height="14" fill="#8a5a2a" stroke="{INK}" stroke-width="2"/>'
                + (f'<circle cx="{x}" cy="{y}" r="9" fill="#e0301e" stroke="#fff" stroke-width="2"/>' if red else "") + '</g>' for x, y in HOUSES)
    return (f'<g id="{i}" transform="scale({scale})"><g class="{cls}w"><circle r="150" fill="#d9c08a" stroke="{INK}" stroke-width="5"/><circle r="168" fill="none" stroke="#1d4a6a" stroke-width="10" opacity=".8"/>'
            f'<circle r="132" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="10 7"/></g>{h}<g class="{cls}t">{stup(0, 40, 1.2)}</g></g>')
def widow_dot(r=16):
    return f'<g transform="translate({WID[0] * 1.8:.0f},{WID[1] * 1.8:.0f})"><circle class="wglow" r="{r * 4}" fill="url(#widG)"/><circle r="{r}" fill="#5dff9e" stroke="#fff" stroke-width="3"/></g>'
LAKEP = "M-300,-40 C-320,-200 -100,-280 60,-250 C260,-220 330,-70 300,60 C270,220 70,290 -100,260 C-260,230 -290,110 -300,-40Z"
def lake(i, extra=""):
    return f'<path id="{i}" d="{LAKEP}" fill="url(#lakeF)" stroke="#0f3a4a" stroke-width="6" {extra}/>'
def tag(t, txt, bg, fg, dy, fs=40, dx=0):
    w = len(txt) * fs * 0.62 + 40
    return (f'<g transform="translate({dx},{dy})"><g style="opacity:0" data-t="{t}" data-k="pop"><rect x="{-w/2:.0f}" y="-{fs}" width="{w:.0f}" height="{fs * 1.6:.0f}" rx="12" fill="{bg}" stroke="{GOLD}" stroke-width="4"/>'
            f'<text y="{fs * .35:.0f}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{fg}">{txt}</text></g></g>')
CRACKS = ["M-280,-120 L-150,-60 L-60,-90 L40,-20 L160,-50 L290,10", "M-60,-90 L-90,40 L-20,130 L40,260", "M40,-20 L80,90 L200,140"]
OV = {}
OV[0] = pin("y0", *YONOK, city_plan("cp0", False, "h0") + "".join(f'<path class="crk0" d="{d}" pathLength="1" stroke="#000" stroke-width="14" fill="none"/>' for d in CRACKS)
                         + lake("lk0", 'opacity="0"') + widow_dot()
                         + tag(K["real0"], "มีอยู่จริง!", "#0b4a2e", "#5dff9e", 330, 54))
OV[1] = pin("y1", *YONOK, city_plan("cp1", True) + widow_dot()
                         + "".join(f'<g transform="translate({-180 + j * 180},-330)"><g style="opacity:0" data-t="{K["thunder1"] + j * 0.35:.2f}" data-k="pop"><text text-anchor="middle" font-size="90" font-weight="800" fill="#ffe066" stroke="{INK}" stroke-width="10" paint-order="stroke">⚡{j + 1}</text></g></g>' for j in range(3)))
OV[2] = pin("y2", *YONOK, city_plan("cp2", False, "h2") + "".join(f'<path class="crk2" d="{d}" pathLength="1" stroke="#000" stroke-width="14" fill="none"/>' for d in CRACKS)
                         + lake("lk2", 'opacity="0"') + widow_dot())
OV[3] = pin("y3", *YONOK, lake("lk3") + widow_dot(18) + tag(K["lake"], "หนองน้ำกว้าง", "#123a4a", "#d8fff0", 330, 40)
                         + tag(K["island"], "บ้านแม่ม่าย = เกาะ", "#0b4a2e", "#5dff9e", -330, 40))
OV[4] = pin("y4", *YONOK, lake("lk4") + widow_dot(18)
                         + f'<g transform="translate(-170,-190)">{seal("s4a", "หนองล่ม", 80, "เวียง", "#1d4a6a", f"style=\"opacity:0\" data-t=\"{K["nlom"]}\" data-k=\"stamp\"")}</g>'
                         + f'<g transform="translate(330,190)">{seal("s4b", "แม่ม่าย", 74, "เกาะ", "#0b6a3e", f"style=\"opacity:0\" data-t=\"{K["mmai"]}\" data-k=\"stamp\"")}</g>')
# 5 ปัจจุบัน (ภาพดาวเทียมสีจริง)
OV[5] = (pin("p5", *YONOK, f'<g style="opacity:0" data-t="{K["today"] + 0.3}" data-k="pop"><circle r="70" fill="none" stroke="#5dff9e" stroke-width="8"/><circle r="14" fill="#5dff9e" stroke="#fff" stroke-width="3"/></g>')
         + label("l5a", *YONOK, "เวียงหนองหล่ม", K["today"] + 0.5, "#04100a", "#5dff9e", 40, 0, -110)
         + label("l5b", *YONOK, "อ.แม่จัน จ.เชียงราย", K["amphoe"], "#f6fff2", "#123a4a", 34, 0, 110)
         + pin("cMC5", 99.85, 20.14, city("แม่จัน", -80, 10, 30))
         + label("l5c", *YONOK, "พื้นที่ชุ่มน้ำ", K["wet"], "#04100a", GOLD, 32, 0, 175))
FAULT = [(99.45, 19.98), (99.7, 20.08), (99.95, 20.18), (100.2, 20.3), (100.45, 20.42)]
OV[6] = (ink("flt", FAULT, "#ff3b2a", 12, 1, "0.02 0.012", f'data-t="{K["fault"]}" data-k="fade" data-d="0.4"')
         + label("l6f", 99.7, 20.08, "รอยเลื่อนแม่จัน (แนวโดยประมาณ)", K["fault"] + 0.4, "#fff3e0", SEAL, 32, 0, 70)
         + pin("p6", *YONOK, f'<circle class="qk" r="80" fill="none" stroke="#ff3b2a" stroke-width="6" style="opacity:0"/><circle class="qk" r="80" fill="none" stroke="#ff3b2a" stroke-width="6" style="opacity:0"/><circle r="14" fill="#5dff9e" stroke="#fff" stroke-width="3"/>')
         + label("l6s", *YONOK, "ข้อสันนิษฐาน", K["ancient"], "#04100a", GOLD, 34, 0, -120))
OV[7] = pin("y7", *YONOK, f'<circle r="14" fill="#5dff9e" stroke="#fff" stroke-width="3"/>'
                         + f'<g transform="translate(-200,-60)">{seal("s7a", "ปลาไหล", 84, "เผือก 🐍", "#0b6a3e", f"style=\"opacity:0\" data-t=\"{K["eel"]}\" data-k=\"stamp\"")}</g>'
                         + f'<g transform="translate(200,-60)">{seal("s7b", "แผ่นดิน", 84, "ไหว 〰", SEAL, f"style=\"opacity:0\" data-t=\"{K["quake"]}\" data-k=\"stamp\"")}</g>')
OVHTML = "".join(f'<g id="ov{i}" style="opacity:{1 if i == 0 else 0}">{OV[i]}</g>' for i in range(N))
DEFS = ('<defs><radialGradient id="lakeF" cx=".45" cy=".4"><stop offset="0" stop-color="#3f8f8a"/><stop offset=".7" stop-color="#1f5a6a"/><stop offset="1" stop-color="#123a4a"/></radialGradient>'
        '<radialGradient id="widG"><stop offset="0" stop-color="#7dffb0" stop-opacity=".9"/><stop offset="1" stop-color="#2fd07a" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="eyeG"><stop offset="0" stop-color="#fff6a0" stop-opacity="1"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient></defs>')
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/north-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">'
           f'{DEFS}<g id="oldmap">{GRID}{RIVERS}{CITIES}</g>{OVHTML}</svg></div>')

def camf(lon, lat, s):
    x, y = P(lon, lat); hw = 540 / s
    return [min(max(x, hw), MAPW - hw), y, s]
CAM0 = camf(YONOK[0], YONOK[1] - 0.07, 1.6)
FOC = [(YONOK[0], YONOK[1] - 0.06, 1.75), (YONOK[0], YONOK[1] - 0.06, 1.6), (YONOK[0], YONOK[1] - 0.06, 1.7), (YONOK[0], YONOK[1] - 0.06, 1.8),
       (YONOK[0], YONOK[1] - 0.06, 1.7), (99.98, 20.12, 2.0), (99.95, 20.1, 1.3), (YONOK[0], YONOK[1] - 0.06, 1.6)]
CAM = [camf(*f) for f in FOC]
MIST = "".join(f'<div class="mi" style="left:{-200 + (k * 233) % 1200}px;top:{300 + (k * 197) % 900}px;width:{520 + k % 3 * 160}px;height:{180 + k % 2 * 80}px"></div>' for k in range(8))
HTAGS = ["ทั้งเมือง<r>จมหาย</r>ในคืนเดียว", "เหลือ<g>บ้านหลังเดียว</g>…", "<g>มีอยู่จริง!</g>"]
TAGS = [None, ("<y>ทวน EP2</y>", "ทั้งเมืองกิน · แม่ม่ายไม่กิน"), ("แผ่นดิน<r>แยก!</r>", "น้ำพุ่งจากใต้ดิน เมืองจมทีละหลัง"),
        ("รุ่งเช้า… <g>หนองน้ำ</g>", "เหลือบ้านแม่ม่ายกลางน้ำ"), ("<y>เวียงหนองล่ม</y>", "เกาะแม่ม่าย"),
        ("<g>ปัจจุบัน</g> · ยังอยู่จริง", "เวียงหนองหล่ม อ.แม่จัน"), ("หรือเป็น<r>แผ่นดินไหว</r>?", "ข้อสันนิษฐาน · รอยเลื่อนแม่จัน"),
        ("คุณเชื่อแบบไหน?", "จบซีรีส์เมืองล่มในคืนเดียว")]
tags_html = ("\n".join(f'<div id="h{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(HTAGS))
             + "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{a}<div class="yr">{b}</div></div>' for i, (a, b) in list(enumerate(TAGS))[1:]))
SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515" style="opacity:{1 if i == 0 else 0}">{S[i]}</svg>' for i in range(N))

exec((HERE / "js_part.py").read_text(encoding="utf-8"))
TPL = (HERE / "template.html").read_text(encoding="utf-8")
for a, b in [('ตำนาน · เมืองล่ม EP1/3', 'ตำนาน · เมืองล่ม EP3/3'), ('<i class="on"></i><i></i><i></i>', '<i class="on"></i><i class="on"></i><i class="on"></i>'),
             ('<div class="ep">EP2 มาแน่</div><div class="tt">ปลาไหลเผือก</div>', '<div class="ep">จบซีรีส์</div><div class="tt" style="font-size:96px">ตำนานไทยเรื่องต่อไป</div>'),
             ('💬 จะกินไหม?', '💬 เชื่อแบบไหน?'),
             ('<div class="e">EP1</div><div class="n">พญานาค</div><div class="s">สร้างเมือง</div>',
              '<div class="e">EP3 ตอนจบ</div><div class="n" style="font-size:140px;color:#9fe8ff;text-shadow:0 0 40px #1f8aa8">เมืองล่ม</div><div class="s">เวียงหนองล่ม</div>')]:
    assert a in TPL, a; TPL = TPL.replace(a, b)
DATA = dict(CAPS=CAPS, TOTAL=TOTAL, SC=SC, SCE=SCE, CAM0=CAM0, CAM=CAM, K=K)
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAPHTML, "%%SCENES%%": SCENES, "%%MIST%%": MIST, "%%TAGS%%": tags_html, "%%JS%%": JS,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    TPL = TPL.replace(k, v)
(V / "index.html").write_text(TPL, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
