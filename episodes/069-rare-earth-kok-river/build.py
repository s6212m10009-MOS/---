"""ตอน 069 แรร์เอิร์ธ จากเหมืองในพม่าสู่แม่น้ำกก — ฉาก 2D + ตัวละคร chibi หัวกลม ผมสามเส้น (เงา 3D)
python build.py -> video/index.html  (ต้องมี video/timing_gm.json, video/audio_gm/NN.json จาก make_voice_el.py)"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L, TEMPO = T["total"], T["lines"], T.get("tempo", 1.0)
NL = len(L)  # 9 บรรทัดพากย์ -> 10 ฉาก (ฉาก 1 ถูกตัด ซ่อนด้วย CSS ยาว 0 วิ)
SCL = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, NL)]
SCEL = SCL[1:] + [TOTAL]
LI = [0, None] + list(range(1, NL))
N = len(LI)
SC = [SCL[1] if k is None else SCL[k] for k in LI]
SCE = [SCL[1] if k is None else SCEL[k] for k in LI]
INK, SKIN = "#14202e", "#ffd9b0"

# ---------- ซับ ----------
SHOW = [("วอทอิฟ", "What if")]
HI = r"(สารหนู|สารพิษ|แรร์เอิร์ธ|รัฐประหาร|สงครามกลางเมือง|แม่น้ำกก|แม่น้ำสาย|แม่น้ำรวก|เชียงราย|แม่น้ำโขง|ประปา|บ่อสีฟ้า|จีน|พม่า|แชร์\S*)"
CAPS = []
for i, ln in enumerate(L):
    chars = json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8"))
    text = ln["text"]; assert len(chars) == len(text), (i, len(chars), len(text))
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
        t0 = ln["start"] + chars[a]["t"] / TEMPO
        t1 = ln["start"] + (chars[chunks[k + 1][1]]["t"] if k + 1 < len(chunks) else chars[b]["t"] + chars[b]["d"] + 0.2) / TEMPO
        for x, y in SHOW: s = s.replace(x, y)
        out.append([re.sub(HI, r"<y>\1</y>", s), round(t0, 2), round(min(t1, ln["end"] + 0.3), 2)])
    CAPS.append(out)

# ---------- ตัวละคร chibi ----------
def kid(p, x, y, s=1.0, shirt="#4cc3ff", face="smile", hat="", extra=""):
    """หัวกลมใหญ่ ผมสามเส้น ตัวเล็ก เท้าอยู่ที่ (x,y); id: p p-head p-al p-ar p-mouth"""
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
            f'<g id="{p}-ar"><path d="M44,-132 L68,-86" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="70" cy="-82" r="12" fill="{SKIN}" stroke="{INK}" stroke-width="4"/></g>'
            f'<g id="{p}-head" transform="translate(0,-226)"><defs><radialGradient id="{p}-g" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff0dc"/><stop offset=".6" stop-color="{SKIN}"/><stop offset="1" stop-color="#e8a878"/></radialGradient></defs>'
            f'{hair}<circle r="86" fill="url(#{p}-g)" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="-52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/><ellipse cx="52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/>'
            f'<g id="{p}-eyes">{eye}</g><path id="{p}-mouth" d="{mouth}" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>{hat}{extra}</g></g>')

HELMET = '<path d="M-86,-14 Q-90,-96 0,-98 Q90,-96 86,-14 Z" fill="#f2c200" stroke="#14202e" stroke-width="7"/><rect x="-96" y="-18" width="192" height="16" rx="8" fill="#f2c200" stroke="#14202e" stroke-width="6"/>'
CAP_G = '<path d="M-86,-20 Q-86,-96 0,-96 Q86,-96 86,-20 Z" fill="#4a5d3a" stroke="#14202e" stroke-width="7"/><rect x="-92" y="-24" width="184" height="14" rx="7" fill="#3a4a2e" stroke="#14202e" stroke-width="5"/>'

def mtn(x, y, w, h, c="#5a7a5a"):
    return f'<path d="M{x},{y} L{x+w/2},{y-h} L{x+w},{y} Z" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M{x+w/2-w*.12},{y-h*.76} L{x+w/2},{y-h} L{x+w/2+w*.12},{y-h*.76} Q{x+w/2},{y-h*.68} {x+w/2-w*.12},{y-h*.76}Z" fill="#fff" opacity=".85"/>'

def label(x, y, txt, col="#fff", bg="#14202e", size=44, w=None, i=""):
    w = w or (len(txt) * size * 0.62 + 40)
    return (f'<g transform="translate({x},{y})"><g {f"id=\"{i}\"" if i else ""}><rect x="{-w/2}" y="{-size*0.8}" width="{w}" height="{size*1.35}" rx="16" fill="{bg}" stroke="{col}" stroke-width="4"/>'
            f'<text x="0" y="{size*0.28}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{txt}</text></g></g>')

def pin(i, x, y, col="#ff4d4d"):
    return f'<g id="{i}" transform="translate({x},{y})"><path d="M0,0 C-30,-34 -26,-70 0,-70 C26,-70 30,-34 0,0Z" fill="{col}" stroke="#fff" stroke-width="5"/><circle cy="-48" r="9" fill="#fff"/></g>'

SKYC = ("#9fd8ff", "#e6f6ff")
def bg(top, bot): return f'<defs><linearGradient id="bg{top[1:]}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="1080" height="1100" fill="url(#bg{top[1:]})"/>'

# ---------- ฉาก 1100 สูง (วางที่ y=250) ----------
S = {}
# 0 ฮุก: แม่น้ำฟ้าใส->เขียวพิษ เด็กยืนริมน้ำ
S[0] = (bg("#7cc6ff", "#dff3ff") + mtn(-60, 520, 520, 330, "#4f8a5a") + mtn(300, 520, 600, 420, "#5b9566") + mtn(700, 520, 500, 300, "#4a7f55")
        + '<path d="M300,520 C520,600 380,720 560,820 C720,910 520,1000 600,1100 L1000,1100 C900,1000 1060,900 880,800 C760,720 880,620 640,520Z" id="s0-river" fill="#3aa8ff" stroke="#14202e" stroke-width="6"/>'
        + '<path d="M300,520 C520,600 380,720 560,820 C720,910 520,1000 600,1100 L1000,1100 C900,1000 1060,900 880,800 C760,720 880,620 640,520Z" id="s0-poison" fill="#5d7a1a" opacity="0" stroke="#14202e" stroke-width="6"/>'
        + '<g id="s0-skull" opacity="0" transform="translate(760,760)"><circle r="62" fill="#14202e" stroke="#c6ff3a" stroke-width="7"/><circle cx="-22" cy="-6" r="14" fill="#c6ff3a"/><circle cx="22" cy="-6" r="14" fill="#c6ff3a"/><path d="M-22,32 H22 M-10,22 V42 M10,22 V42" stroke="#c6ff3a" stroke-width="6"/></g>'
        + '<rect x="0" y="960" width="420" height="140" fill="#7a5a3a" stroke="#14202e" stroke-width="6"/>'
        + kid("k0", 190, 1010, 1.55, "#ff7a45", "o"))
# 1 ไอคอนหมุน
icons = [
    '<rect x="-26" y="-44" width="52" height="88" rx="10" fill="#4cc3ff" stroke="#14202e" stroke-width="6"/><circle cy="30" r="5" fill="#14202e"/>',
    '<path d="M-50,10 L-38,-20 H38 L50,10 V30 H-50Z" fill="#ff8a4c" stroke="#14202e" stroke-width="6"/><circle cx="-26" cy="32" r="12" fill="#14202e"/><circle cx="26" cy="32" r="12" fill="#14202e"/>',
    '<rect x="-34" y="-34" width="68" height="68" rx="8" fill="#2b3a52" stroke="#4cff9a" stroke-width="6"/>' + "".join(f'<path d="M{a},-48 V-34 M{a},34 V48 M-48,{a} H-34 M34,{a} H48" stroke="#4cff9a" stroke-width="6"/>' for a in (-18, 0, 18)) + '<rect x="-14" y="-14" width="28" height="28" fill="#4cff9a"/>',
    '<path d="M0,-56 Q20,-30 16,30 L0,50 L-16,30 Q-20,-30 0,-56Z" fill="#d7dde6" stroke="#14202e" stroke-width="6"/><path d="M-16,20 L-34,44 L-16,38Z M16,20 L34,44 L16,38Z" fill="#ff4d4d" stroke="#14202e" stroke-width="5"/><circle cy="-16" r="8" fill="#4cc3ff"/>'
]
THAI = "M440,120 L520,150 L590,225 L660,300 L735,345 L790,430 L865,520 L800,640 L700,665 L635,705 L600,765 L585,860 L610,905 L535,880 L480,835 L440,790 L405,765 L385,825 L410,900 L370,980 L395,1060 L335,1085 L312,1000 L318,900 L300,820 L285,760 L305,700 L270,600 L240,480 L270,380 L232,300 L300,200 L380,160Z"
ICONPOS = [(420, 760), (560, 800), (640, 520), (400, 360)]
ICP = [(210, 330), (870, 330), (210, 620), (870, 620)]
orb = "".join(f'<g id="s1-o{k}" transform="translate({x},{y})"><g class="pp"><circle r="86" fill="#fff" stroke="#14202e" stroke-width="7"/><g transform="scale(1.1)">{ic}</g></g></g>' for k, ((x, y), ic) in enumerate(zip(ICP, icons)))
S[1] = (bg("#ffd87a", "#fff3d0") + orb + kid("k1", 540, 1000, 1.9, "#ff7a45", "smile")
        + label(540, 215, "แร่แรร์เอิร์ธ", "#14202e", "#ffe34c", 70, 560, "s1-lab"))
# 2 ลุงแร่ + สารเคมี
S[2] = (bg("#9aa7b4", "#dfe5ea")
        + "".join(f'<g transform="translate({x},{y})"><path d="M0,0 V-120" stroke="#6b4a2a" stroke-width="16"/><path d="M0,-90 L-40,-150 M0,-70 L40,-130" stroke="#6b4a2a" stroke-width="10"/></g>' for x, y in [(80, 780), (200, 820), (300, 760)])
        + '<path d="M600,0 V1100" stroke="#14202e" stroke-width="6" stroke-dasharray="26 18"/>'
        + '<g transform="translate(150,0)">' + kid("k2", 330, 900, 2.0, "#2c3e57", "flat", extra='<rect x="-44" y="52" width="88" height="14" rx="4" fill="#fff"/><path d="M0,56 L-8,86 L0,100 L8,86Z" fill="#d81f3c"/>') + '</g>'
        + '<g id="s2-flask" transform="translate(850,850)"><path d="M-30,-130 H30 V-60 L96,60 Q104,96 70,96 H-70 Q-104,96 -96,60 L-30,-60Z" fill="#c6ff3a" stroke="#14202e" stroke-width="7"/><rect x="-36" y="-146" width="72" height="22" rx="8" fill="#e7edf3" stroke="#14202e" stroke-width="6"/>'
        + '<circle id="s2-b0" cx="-20" cy="40" r="14" fill="#fff" opacity=".7"/><circle id="s2-b1" cx="20" cy="20" r="10" fill="#fff" opacity=".7"/><circle id="s2-b2" cx="0" cy="60" r="12" fill="#fff" opacity=".7"/></g>'
        + label(540, 225, "มลพิษหนัก", "#ff4d4d", "#14202e", 64, 560, "s2-lab"))
# 3 แผนที่จีน -> พม่า
S[3] = (bg("#7fc3e8", "#d7efff")
        + '<path d="M80,120 L520,80 L860,160 L1000,380 L820,520 L560,500 L300,560 L120,420Z" fill="#e8564a" stroke="#14202e" stroke-width="7" stroke-linejoin="round"/>'
        + '<path d="M300,560 L560,500 L700,640 L660,860 L600,1020 L460,1040 L420,860 L360,740Z" fill="#f2c200" stroke="#14202e" stroke-width="7" stroke-linejoin="round"/>'
        + '<path d="M240,400 C300,560 420,650 480,740" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="24 22" id="s3-arrow"/>'
        + '<path d="M470,700 L500,760 L440,740Z" fill="#fff" id="s3-head"/>'
        + '<rect id="s3-stamp" x="170" y="300" width="240" height="90" rx="18" fill="#14202e" stroke="#fff" stroke-width="5" opacity="0" transform="rotate(-8 290 345)"/><text id="s3-stamp-t" x="290" y="362" text-anchor="middle" font-size="46" font-weight="800" fill="#ff4d4d" opacity="0" transform="rotate(-8 290 345)">ปิดเหมือง</text>'
        + pin("s3-pin", 440, 640)
        + label(300, 280, "จีน", "#fff", "#8a2a22", 54, 150) + label(700, 930, "พม่า", "#14202e", "#fff3a8", 54, 180)
        + label(450, 560, "คะฉิ่น", "#fff", "#14202e", 40, 190, "s3-kachin"))
# 4 รัฐประหาร/สงคราม
mines = "".join(f'<g id="s4-m{j}" transform="translate({x},{y})" opacity="0"><path d="M-22,0 L0,-34 L22,0Z" fill="#6b4a2a" stroke="#14202e" stroke-width="5"/><circle cy="-44" r="9" fill="#ff4d4d"/></g>'
                 for j, (x, y) in enumerate([(380, 640), (500, 700), (440, 790), (560, 820), (360, 880), (520, 930), (620, 760), (420, 560)]))
S[4] = (bg("#3b2a3a", "#7a3a3a")
        + '<path d="M300,420 L560,360 L720,500 L680,860 L620,1020 L460,1040 L420,860 L340,700Z" fill="#c9a227" stroke="#14202e" stroke-width="7" stroke-linejoin="round"/>'
        + mines + '<rect id="s4-red" width="1080" height="1100" fill="#ff1f3a" opacity="0"/>'
        + kid("k4a", 160, 1020, 1.5, "#4a5d3a", "flat", CAP_G) + kid("k4b", 920, 1020, 1.5, "#4a5d3a", "flat", CAP_G)
        + label(540, 225, "สงครามกลางเมือง", "#ffe34c", "#14202e", 64, 700, "s4-lab"))
# 5 ภูเขาตัดครึ่ง + ท่อ + บ่อสีฟ้า
S[5] = (bg("#b6d7a8", "#e8f5d8")
        + '<path d="M0,420 Q300,260 540,380 Q800,260 1080,420 V1100 H0Z" fill="#8a5a3a" stroke="#14202e" stroke-width="7"/><path d="M0,420 Q300,260 540,380 Q800,260 1080,420 V470 Q800,310 540,430 Q300,310 0,470Z" fill="#5b9566"/>'
        + '<path id="s5-pipe" d="M300,300 V620 H520" fill="none" stroke="#9aa7b4" stroke-width="22" stroke-linecap="round"/><path id="s5-flow" d="M300,300 V620 H520" fill="none" stroke="#4cc3ff" stroke-width="10" stroke-linecap="round" stroke-dasharray="22 20"/>'
        + '<rect x="440" y="560" width="200" height="120" rx="16" fill="#3a2a22"/>'
        + '<ellipse id="s5-pond" cx="300" cy="900" rx="250" ry="90" fill="#19e0ff" stroke="#14202e" stroke-width="7"/><ellipse cx="300" cy="900" rx="250" ry="90" fill="none" stroke="#fff" stroke-width="4" opacity=".6"/>'
        + '<g id="s5-sacks">' + "".join(f'<g transform="translate({x},{y})"><path d="M-30,0 Q-40,-44 -16,-60 H16 Q40,-44 30,0Z" fill="#d9c28a" stroke="#14202e" stroke-width="5"/></g>' for x, y in [(800, 740), (870, 740), (835, 690)]) + '</g>'
        + '<g id="s5-truck" transform="translate(760,830)"><rect x="-90" y="-80" width="150" height="80" rx="8" fill="#e8564a" stroke="#14202e" stroke-width="6"/><path d="M60,-60 H100 L124,-30 V0 H60Z" fill="#c9433a" stroke="#14202e" stroke-width="6"/><circle cx="-50" cy="6" r="18" fill="#14202e"/><circle cx="90" cy="6" r="18" fill="#14202e"/></g>'
        + kid("k5", 800, 1040, 1.3, "#ffb52e", "flat", HELMET)
        + label(540, 225, "แร่ไปจีน · กากอยู่ที่เดิม", "#fff", "#14202e", 54, 840, "s5-lab"))
# 6 แม่น้ำสามสายไหลเข้าไทย
riv = lambda i, d, c="#3aa8ff": f'<path id="{i}" d="{d}" fill="none" stroke="{c}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
S[6] = (bg("#6fb7e8", "#cfe9fb")
        + '<path d="M60,160 L520,100 L1020,200 L1000,520 L720,640 L720,1060 L60,1060Z" fill="#d9c28a" stroke="#14202e" stroke-width="7" stroke-linejoin="round" opacity=".0"/>'
        + '<path d="M0,120 H1080 V380 L900,460 L700,480 L420,460 L0,440Z" fill="#c9a227" stroke="#14202e" stroke-width="7"/>'
        + '<path d="M0,440 L420,460 L700,480 L900,460 L1080,380 V1100 H0Z" fill="#7bbf6a" stroke="#14202e" stroke-width="7"/>'
        + riv("s6-r0", "M240,200 C260,300 300,380 360,520 C400,620 330,700 400,820") + riv("s6-r1", "M520,200 C520,320 560,420 540,560 C520,680 560,740 560,820") + riv("s6-r2", "M800,200 C760,320 720,380 700,500 C690,640 640,700 600,820")
        + riv("s6-mk", "M400,820 C440,900 640,900 600,1000 C560,1060 760,1080 840,1100", "#3aa8ff")
        + "".join(riv(f"s6-p{k}", d, "#c6ff3a") for k, d in enumerate(["M240,200 C260,300 300,380 360,520 C400,620 330,700 400,820", "M520,200 C520,320 560,420 540,560 C520,680 560,740 560,820", "M800,200 C760,320 720,380 700,500 C690,640 640,700 600,820", "M400,820 C440,900 640,900 600,1000 C560,1060 760,1080 840,1100"]))
        + label(240, 205, "สาย", "#14202e", "#fff", 40, 120) + label(520, 205, "รวก", "#14202e", "#fff", 40, 120) + label(800, 205, "กก", "#14202e", "#fff", 40, 100)
        + label(180, 330, "รัฐฉาน", "#14202e", "#ffe28a", 40, 180) + label(250, 690, "เชียงราย", "#fff", "#14202e", 44, 220)
        + label(800, 930, "แม่น้ำโขง → อีสาน", "#fff", "#14202e", 40, 360, "s6-mk-l") + pin("s6-pin", 560, 840))
# 7 ผลกระทบ 4 การ์ด
def card(i, x, y, ic, txt):
    return (f'<g id="{i}" transform="translate({x},{y})" opacity="0"><rect x="-230" y="-190" width="460" height="380" rx="36" fill="#fff" stroke="#14202e" stroke-width="7"/>'
            f'<g transform="translate(0,-40) scale(1.5)">{ic}</g><text y="150" text-anchor="middle" font-size="46" font-weight="800" fill="#14202e">{txt}</text></g>')
tap = '<path d="M-40,-40 H20 Q50,-40 50,-10 V0 H30 V-10 Q30,-20 20,-20 H-40Z" fill="#9aa7b4" stroke="#14202e" stroke-width="5"/><path d="M-40,-20 V-60 H-10 V-40" fill="none" stroke="#14202e" stroke-width="8"/><path d="M-20,20 L-14,50" stroke="#c6ff3a" stroke-width="8" stroke-linecap="round"/>'
fish = '<path d="M-50,0 Q-10,-40 30,0 Q-10,40 -50,0Z" fill="#7aa7c7" stroke="#14202e" stroke-width="5"/><path d="M30,0 L56,-24 V24Z" fill="#7aa7c7" stroke="#14202e" stroke-width="5"/><circle cx="-30" cy="-6" r="5" fill="#14202e"/><circle cx="-8" cy="6" r="6" fill="#c6ff3a"/>'
veg = '<path d="M-50,10 H50 L40,50 H-40Z" fill="#c8924a" stroke="#14202e" stroke-width="5"/><circle cx="-20" cy="-10" r="20" fill="#5bbf5a" stroke="#14202e" stroke-width="5"/><circle cx="14" cy="-18" r="22" fill="#e8564a" stroke="#14202e" stroke-width="5"/><path d="M-60,-50 L60,60" stroke="#d81f3c" stroke-width="8"/>'
boat = '<path d="M-56,10 H56 L40,44 H-40Z" fill="#c8924a" stroke="#14202e" stroke-width="5"/><path d="M0,10 V-50 L36,-6Z" fill="#fff" stroke="#14202e" stroke-width="5"/><path d="M-60,56 Q-30,40 0,56 T60,56" fill="none" stroke="#3aa8ff" stroke-width="6"/>'
S[7] = (bg("#9aa7b4", "#e3e8ed") + card("s7-c0", 290, 330, tap, "ประปาไม่ได้") + card("s7-c1", 790, 330, fish, "ปลามีแผล") + card("s7-c2", 290, 760, veg, "ขายผักข้าวไม่ออก") + card("s7-c3", 790, 760, boat, "ท่องเที่ยวเงียบ")
        + kid("k7", 540, 1000, 0.95, "#ff7a45", "sad"))
# 8 ประชุมโต๊ะกลม
S[8] = (bg("#ffe9b8", "#fff8e6") + '<ellipse cx="540" cy="760" rx="380" ry="130" fill="#b57a45" stroke="#14202e" stroke-width="7"/>'
        + kid("k8a", 200, 700, 1.25, "#ff7a45", "flat") + kid("k8b", 880, 700, 1.25, "#f2c200", "flat") + kid("k8c", 340, 960, 1.25, "#4a5d3a", "flat", CAP_G) + kid("k8d", 740, 960, 1.25, "#2c3e57", "flat")
        + "".join(f'<g id="s8-l{j}" opacity="0">{label(x, y, t, "#fff", "#14202e", 40, w)}</g>' for j, (x, y, t, w) in enumerate([(200, 250, "ไทย", 150), (880, 250, "พม่า", 150), (340, 520, "กลุ่มติดอาวุธ", 270), (740, 520, "ทุนเหมือง", 220)]))
        + '<g id="s8-hs" opacity="0" transform="translate(540,690)"><circle r="46" fill="#4cff9a" stroke="#14202e" stroke-width="6"/><path d="M-20,4 L-6,18 L22,-14" fill="none" stroke="#14202e" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>')
# 9 น้ำใส ปิด
S[9] = (bg("#7cc6ff", "#e8f7ff") + mtn(-60, 560, 520, 330, "#4f8a5a") + mtn(380, 560, 600, 420, "#5b9566")
        + '<path d="M300,560 C520,640 380,760 560,860 C720,950 520,1030 600,1100 L1000,1100 C900,1040 1060,940 880,840 C760,760 880,660 640,560Z" fill="#3aa8ff" stroke="#14202e" stroke-width="6"/>'
        + '<rect x="0" y="960" width="420" height="140" fill="#7a5a3a" stroke="#14202e" stroke-width="6"/>' + kid("k9", 190, 1010, 1.55, "#ff7a45", "smile")
        + '<g id="s9-share" transform="translate(760,940)"><rect x="-190" y="-60" width="380" height="120" rx="60" fill="#16a34a" stroke="#fff" stroke-width="7"/><text y="20" text-anchor="middle" font-size="62" font-weight="800" fill="#fff">แชร์ให้คนรู้</text></g>'
        + "".join(f'<g id="s9-b{j}"><path d="M0,0 Q-12,-14 -24,0 M0,0 Q12,-14 24,0" fill="none" stroke="#14202e" stroke-width="5" stroke-linecap="round"/></g>' for j in range(3)))


LOWHTML = ""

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
FOC = [(99.95, 20.1, 2.0), (100.2, 14.4, 0.86), (99.0, 19.0, 0.9), (99.4, 24.0, 0.95), (98.6, 22.4, 1.1), (99.2, 21.2, 1.3), (101.0, 18.0, 0.88), (101.2, 17.6, 0.9), (100.2, 14.4, 0.86), (100.2, 15.4, 0.86)]
CAM = [[*P(a, b), c] for a, b, c in FOC]

SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515">{S[i]}</svg>' for i in range(N))
TAGS = ["ต้นน้ำ · <r>สารหนู</r>", "<r>แรร์เอิร์ธ</r> คืออะไร", "ทำไม · <r>ไม่ขุดบ้านตัวเอง</r>", "ทุนย้ายไป · <r>พม่า</r>", "<r>รัฐประหาร</r> · เหมืองผุด", "วิธีขุด · <r>บ่อสีฟ้า</r>",
        "3 แม่น้ำ · <r>เข้าไทย</r>", "คนปลายน้ำ · <r>ซวย</r>", "แก้คนเดียว · <r>ไม่ได้</r>", "ปลายน้ำ · <r>ต้องรู้</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{t}</div>' for i, t in enumerate(TAGS))

JS = r'''
      for (var i = 0; i < N; i++) {
        var s = SC[i], e = SCE[i];
        tl.set("#sc" + i + ", #low" + i, { opacity: 1 }, s); tl.set("#sc" + i + ", #low" + i, { opacity: 0 }, e);
        if (i > 0) tl.fromTo("#sc" + i + ", #low" + i, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.45, ease: "power2.out", immediateRender: false }, s);
        tl.to("#sc" + i, { scale: 1.07, duration: Math.max(0.5, e - s), ease: "none", transformOrigin: "50% 60%" }, s + 0.4);
        tl.fromTo("#t" + i, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, s + 0.05);
        if (i < N - 1) tl.set("#t" + i, { opacity: 0 }, e - 0.05);
        // เด็กขยับ (bob) ตลอดฉาก
        var kk = document.querySelectorAll("#sc" + i + " g[id^=\"k\"], #low" + i + " g[id^=\"v\"]");
        for (var q = 0; q < kk.length; q++) if (/^[kv]\d+[a-d]?$/.test(kk[q].id)) tl.fromTo("#" + kk[q].id + "-head", { rotation: -4, transformOrigin: "50% 100%" }, { rotation: 4, duration: 0.7, yoyo: true, repeat: Math.ceil((e - s) / 0.7), ease: "sine.inOut", immediateRender: false }, s);
      }
      var a = SC, at = function (i, f) { return SC[i] + f * (SCE[i] - SC[i]); };

      // ---- แผนที่จริงด้านบน (กล้องซูมต่อฉาก) ----
      var plane = document.getElementById("mapplane"), CY = 660, cam = { fx: D.CAM[0][0], fy: D.CAM[0][1], s: D.CAM[0][2] };
      function applyCam() {
        var MW = D.MAPW, MH = D.MAPH; cam.fx = Math.min(Math.max(cam.fx, 540 / cam.s), MW - 540 / cam.s); cam.fy = Math.min(Math.max(cam.fy, CY / cam.s), MH - (1920 - CY) / cam.s);
        plane.style.transform = "translate(" + (540 - cam.fx * cam.s) + "px," + (CY - cam.fy * cam.s) + "px) scale(" + cam.s + ")";
        var pins = document.querySelectorAll(".pin"); for (var q = 0; q < pins.length; q++) { var e = pins[q]; e.setAttribute("transform", "translate(" + e.dataset.x + "," + e.dataset.y + ") scale(" + (1 / cam.s).toFixed(4) + ")"); }
        var lns = document.querySelectorAll(".ln"); for (var q2 = 0; q2 < lns.length; q2++) lns[q2].setAttribute("stroke-width", (lns[q2].dataset.w / cam.s).toFixed(2));
      }
      applyCam();
      for (var i = 0; i < N; i++) {
        if (i === 1) continue;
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
      for (var k4 = 0; k4 < 0; k4++) tl.fromTo("#m1-" + k4, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, SC[1] + 0.5 + k4 * 0.9);
      // 0 ฮุก: น้ำเปลี่ยนสี + หัวกะโหลก
      tl.to("#s0-poison", { opacity: 0.92, duration: 2.4, ease: "power1.in" }, 1.0);
      tl.to("#s0-skull", { opacity: 1, duration: 0.3 }, 2.8); tl.fromTo("#s0-skull", { scale: 0.2 }, { scale: 1, duration: 0.5, ease: "back.out(2.5)", immediateRender: false }, 2.8);
      tl.fromTo("#k0-ar", { rotation: 0, transformOrigin: "-44px -132px" }, { rotation: -50, duration: 0.5, ease: "power2.out", immediateRender: false }, 1.2);
      // 1 ไอคอนเด้งขึ้นบนแผนที่ไทย
      for (var k = 0; k < 4; k++) tl.fromTo("#s1-o" + k + " .pp", { scale: 0, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2.5)", immediateRender: false }, SC[1] + 0.5 + k * 0.9);
      tl.fromTo("#s1-lab", { scale: 0.5, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, SC[1] + 0.2);
      // 2 ฟองสารเคมี
      for (var b = 0; b < 3; b++) tl.fromTo("#s2-b" + b, { y: 20 }, { y: -90, duration: 0.8, repeat: Math.ceil((SCE[2] - SC[2]) / 0.8), ease: "none", immediateRender: false }, SC[2] + b * 0.25);
      tl.fromTo("#s2-lab", { scale: 0.5, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, SC[2] + 0.5);
      tl.fromTo("#k2-ar", { rotation: 0, transformOrigin: "44px -132px" }, { rotation: 60, duration: 0.6, yoyo: true, repeat: 3, immediateRender: false }, at(2, 0.55));
      // 3 ปิดเหมือง -> ลูกศรย้ายไปพม่า
      tl.set("#s3-arrow", { strokeDasharray: "1000", strokeDashoffset: 1000 }, 0);
      tl.fromTo("#s3-stamp", { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: 0.2, immediateRender: false, transformOrigin: "50% 50%" }, SC[3] + 0.8);
      tl.to("#s3-stamp-t", { opacity: 1, duration: 0.1 }, SC[3] + 0.9); tl.to("#s3-stamp, #s3-stamp-t", { opacity: 0, duration: 0.3 }, SC[3] + 2.6);
      tl.to("#s3-arrow", { strokeDashoffset: 0, duration: 1.8, ease: "power1.inOut" }, SC[3] + 3.0);
      tl.fromTo("#s3-head", { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, SC[3] + 4.7);
      tl.fromTo("#s3-pin", { y: -200, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "bounce.out", immediateRender: false }, SC[3] + 5.2);
      // 4 สงคราม: ไฟแดงแวบ + เหมืองผุดทีละจุด
      for (var f = 0; f < 3; f++) tl.fromTo("#s4-red", { opacity: 0.45 }, { opacity: 0, duration: 0.35, immediateRender: false }, SC[4] + 0.2 + f * 0.7);
      for (var m = 0; m < 8; m++) tl.fromTo("#s4-m" + m, { opacity: 0, scale: 0.2, transformOrigin: "0px 0px" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }, at(4, 0.3) + m * 0.45);
      tl.fromTo("#s4-lab", { scale: 0.5, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, SC[4] + 0.4);
      // 5 ท่อฉีด -> บ่อสีฟ้าเรือง -> รถออก
      tl.set("#s5-flow", { strokeDashoffset: 0 }, 0);
      tl.to("#s5-flow", { strokeDashoffset: -400, duration: SCE[5] - SC[5], ease: "none" }, SC[5]);
      tl.fromTo("#s5-pond", { scale: 0.9, transformOrigin: "300px 900px" }, { scale: 1.08, duration: 0.5, yoyo: true, repeat: 15, ease: "sine.inOut", immediateRender: false }, SC[5] + 1.5);
      tl.to("#s5-truck", { x: 500, duration: 3.5, ease: "power2.in" }, at(5, 0.5)); tl.to("#s5-sacks", { x: 500, duration: 3.5, ease: "power2.in" }, at(5, 0.5));
      tl.fromTo("#s5-lab", { scale: 0.5, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, at(5, 0.45));
      // 6 แม่น้ำเรืองเขียวไหลเข้าไทย
      var rv = ["s6-p0", "s6-p1", "s6-p2", "s6-p3"];
      rv.forEach(function (id, k) {
        tl.set("#" + id, { strokeDasharray: "2000", strokeDashoffset: 2000 }, 0);
        tl.to("#" + id, { strokeDashoffset: 0, duration: k < 3 ? 2.4 : 3.0, ease: "power1.inOut" }, k < 3 ? SC[6] + 1.2 + k * 0.5 : SC[6] + 4.6);
      });
      tl.fromTo("#s6-pin", { y: -200, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "bounce.out", immediateRender: false }, SC[6] + 3.6);
      tl.fromTo("#s6-mk-l", { opacity: 0 }, { opacity: 1, duration: 0.4, immediateRender: false }, SC[6] + 7.0);
      // 7 การ์ดทีละใบ
      for (var c = 0; c < 4; c++) tl.fromTo("#s7-c" + c, { opacity: 0, scale: 0.4, transformOrigin: "0px 0px" }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)", immediateRender: false }, at(7, 0.1) + c * ((SCE[7] - SC[7]) * 0.2));
      // 8 ตัวละครมาที่โต๊ะ
      for (var j = 0; j < 4; j++) tl.fromTo("#s8-l" + j, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, immediateRender: false }, at(8, 0.15) + j * 0.55);
      tl.fromTo("#s8-hs", { opacity: 0, scale: 0.2, transformOrigin: "0px 0px" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(3)", immediateRender: false }, SCE[8] - 1.0);
      // 9 ปุ่มแชร์ + นก
      tl.fromTo("#s9-share", { scale: 0.3, opacity: 0, transformOrigin: "0px 0px" }, { scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2.5)", immediateRender: false }, SC[9] + 1.8);
      tl.fromTo("#s9-share", { scale: 1 }, { scale: 1.08, duration: 0.4, yoyo: true, repeat: 5, immediateRender: false, transformOrigin: "0px 0px" }, SC[9] + 2.4);
      for (var bd = 0; bd < 3; bd++) tl.fromTo("#s9-b" + bd, { x: -100, y: 200 + bd * 60, opacity: 0 }, { x: 1180, y: 80 + bd * 80, opacity: 1, duration: 5, ease: "none", immediateRender: false }, SC[9] + bd * 0.8);
'''
DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, TOTAL=TOTAL, CAM=CAM, MAPW=MAPW, MAPH=MAPH)
tpl = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%SCENES%%": SCENES, "%%LOW%%": LOWHTML, "%%MAP%%": MAPHTML, "%%TAGS%%": tags_html, "%%SCENEJS%%": JS, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    tpl = tpl.replace(k, v)
(V / "index.html").write_text(tpl, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
