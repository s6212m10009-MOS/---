"""ตอน 085 What if โลกย้อนกลับไปยุคดึกดำบรรพ์ — แผนที่ดาวเทียมไทยเต็มจอ + น้องกกในกรอบเล็ก (ไปป์ไลน์ ep.072)
python build.py -> video/index.html  (ต้องมี video/timing_gm.json, video/audio_gm/NN.json จาก make_voice_el.py)"""
import json, re, math as _m
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L, TEMPO = T["total"], T["lines"], T.get("tempo", 1.0)
N = len(L)
SC = [0.0] + [round(L[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
INK, SKIN, SEAL, GOLD, PAPER = "#10200f", "#ffd9b0", "#c0392b", "#e8b23a", "#f3ecd6"
SHAN, MON, BURM = "#2e8b57", "#2c5fb3", "#c0392b"
CHS = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]
def W(i, word):
    t = L[i]["text"]; k = t.find(word); assert k >= 0, (i, word)
    return round(L[i]["start"] + CHS[i][k]["t"] / TEMPO, 2)
END0 = round(L[0]["start"] + (CHS[0][-1]["t"] + CHS[0][-1]["d"]) / TEMPO, 2)
K = dict(back=W(0, "โลกย้อน"), dino0=W(0, "ยุคไดโน"), days=W(0, "คุณจะ"), end=END0,
         isan=W(1, "อีสาน"), phu=W(1, "ที่ภูเวียง"), fossil=W(1, "เจอฟอสซิล"), named=W(1, "ที่ตั้งชื่อ"),
         wif=W(2, "แต่ในโลก"), hot=W(2, "อากาศ"), sea=W(2, "น้ำทะเล"), rice=W(2, "ไม่มีนา"), cow=W(2, "ไม่มีวัว"), pig=W(2, "ไม่มีหมู"), shop=W(2, "ไม่มีร้าน"),
         food=W(3, "อาหาร"), fruit=W(3, "ผลไม้"), hunt=W(3, "ล่าสัตว์"), fish=W(3, "หาปลา"), mush=W(3, "เก็บเห็ด"), anc=W(3, "เหมือนบรรพ"),
         pred=W(4, "ผู้ล่า"), big=W(4, "เจอตัว"), group=W(4, "ต้องอยู่"), fire=W(4, "ก่อไฟ"), tree=W(4, "และทำบ้าน"),
         wait=W(5, "แต่เดี๋ยว"), kill=W(5, "ตัวที่"), notdino=W(5, "อาจไม่ใช่"), bug=W(5, "แมลง"), germ=W(5, "เชื้อโรค"),
         good=W(6, "ข่าวดี"), smart=W(6, "มนุษย์ฉลาด"), chick=W(6, "ไก่"), rel=W(6, "ก็คือญาติ"),
         one=W(7, "แค่หนึ่ง"), cmt=W(7, "คอมเมนต์"))

# ---------- ซับ ----------
SHOW = [("กว่าร้อยล้านปี", "กว่า 100 ล้านปี"), ("ร้อยเมตร", "100 เมตร")]
HI = (r"(ยุคไดโนเสาร์|ไดโนเสาร์\S*|ย้อนกลับ\S*|กี่วัน\??|100 ล้านปี|ภูเวียง\S*|อีสาน\S*|ร้อนกว่านี้มาก|100 เมตร|ร้านสะดวกซื้อ|\"อาหาร\"|\"ผู้ล่า\"|"
      r"ล่าสัตว์|ทุ่งโล่ง|เป็นกลุ่ม|ก่อไฟ|เดี๋ยวก่อน!?|แมลง\S*|เชื้อโรค\S*|ฉลาดที่สุด\S*|ไก่\S*|ญาติ\S*|หนึ่งอย่าง\??|คอมเมนต์\S*)")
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
def kid(p, x, y, s, era, face="o", extra="", left=""):
    c = {"pj": dict(top="#8ec5ff", pants="#8ec5ff", style="long", hat="", belt="#5a9ad6"),
         "hike": dict(top="#a8954f", pants="#5a4a2a", style="long", hat="pith", belt="#5a3a1a"),
         "cave": dict(top="#b0743a", pants="#7a4a22", style="sarong", hat="", belt="#4a2a10")}[era]
    return chibi(p, x, y, s, face=face, extra=extra, left=left, **c)
OL = 'stroke="#14202e" stroke-width="6" stroke-linejoin="round"'
def sauro(x, y, s=1.0, col="#7cb342", op=1, i=""):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}" {f"id=\"{i}\"" if i else ""}>'
            f'<path d="M-150,-190 Q-300,-170 -420,-110 Q-300,-130 -150,-140Z" fill="{col}" {OL}/>'
            + "".join(f'<rect x="{lx}" y="-150" width="44" height="150" rx="16" fill="{col}" {OL}/>' for lx in (-120, -60, 40, 100))
            + f'<ellipse cy="-190" rx="175" ry="92" fill="{col}" {OL}/>'
            f'<path d="M120,-220 Q200,-300 240,-460" stroke="#14202e" stroke-width="62" fill="none" stroke-linecap="round"/>'
            f'<path d="M120,-220 Q200,-300 240,-460" stroke="{col}" stroke-width="50" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="270" cy="-470" rx="56" ry="32" fill="{col}" {OL}/><circle cx="284" cy="-480" r="8" fill="#14202e"/>'
            f'<path d="M-100,-230 Q0,-260 100,-230" stroke="rgba(0,0,0,.18)" stroke-width="14" fill="none"/></g>')
def trex(x, y, s=1.0, col="#d2691e", op=1, i="", face="mad"):
    eye = '<circle cx="230" cy="-420" r="10" fill="#14202e"/>' + ('<path d="M206,-446 L250,-432" stroke="#14202e" stroke-width="7" stroke-linecap="round"/>' if face == "mad" else
                                                                 '<path d="M210,-444 Q230,-454 250,-444" stroke="#14202e" stroke-width="5" fill="none"/><path d="M236,-404 q4,16 -2,26" stroke="#5ab0ff" stroke-width="7" fill="none" stroke-linecap="round"/>')
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}" {f"id=\"{i}\"" if i else ""}>'
            f'<path d="M-100,-280 Q-300,-260 -440,-180 Q-280,-200 -100,-210Z" fill="{col}" {OL}/>'
            f'<path d="M-40,-200 L-60,-10 L-10,-10 L10,-190Z M50,-200 L60,-10 L110,-10 L100,-190Z" fill="{col}" {OL}/>'
            f'<ellipse cx="20" cy="-270" rx="150" ry="100" transform="rotate(-18 20 -270)" fill="{col}" {OL}/>'
            f'<path d="M120,-330 L140,-300 L160,-320" stroke="#14202e" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M110,-380 Q140,-470 260,-460 Q320,-450 320,-400 L320,-370 L150,-360Z" fill="{col}" {OL}/>'
            f'<path d="M150,-360 L320,-370 Q320,-330 250,-322 L160,-330Z" fill="{col}" {OL}/>'
            + "".join(f'<path d="M{tx},-370 l8,16 l8,-16Z" fill="#fff"/>' for tx in (200, 225, 250, 275, 296))
            + eye + '</g>')
def fern(x, y, s=1.0, col="#2e7d32", i=""):
    fr = "".join(f'<g transform="rotate({a})"><path d="M0,0 Q-34,-130 0,-260 Q34,-130 0,0Z" fill="{col}" stroke="#14301a" stroke-width="5"/><path d="M0,-10 V-240" stroke="#14301a" stroke-width="4"/></g>' for a in (-64, -34, -8, 20, 50))
    return f'<g transform="translate({x},{y}) scale({s})"><g {f"id=\"{i}\"" if i else ""}>{fr}</g></g>'
def volcano(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-260,0 L-70,-300 L70,-300 L260,0Z" fill="#5a3a2a" stroke="#14202e" stroke-width="6"/>'
            f'<path d="M-70,-300 L-40,-240 L-10,-280 L20,-230 L70,-300Z" fill="#ff7a1a"/>'
            + "".join(f'<circle class="smk" cx="{dx}" cy="{-340 - k * 70}" r="{50 + k * 18}" fill="#7a7a7a" opacity="{.75 - k * .15}"/>' for k, dx in enumerate((0, -30, 20, -10))) + '</g>')
TORCH = '<path d="M70,-82 L92,-200" stroke="#6b3a14" stroke-width="12" stroke-linecap="round"/><g transform="translate(94,-196) scale(.45)">' + \
        '<g class="fl"><path d="M0,0 C-60,-10 -70,-90 -20,-150 C-24,-100 0,-90 4,-120 C20,-80 70,-70 40,-10 Z" fill="#ff7a1a" stroke="#7a2a06" stroke-width="4"/><path d="M0,-6 C-30,-14 -34,-60 -8,-92 C-6,-64 14,-60 16,-80 C30,-50 36,-30 18,-8 Z" fill="#ffd23f"/></g></g>'
BRUSH = '<g id="s1-br"><path d="M70,-82 L110,-40" stroke="#8a5a2a" stroke-width="10" stroke-linecap="round"/><rect x="100" y="-48" width="34" height="22" rx="6" fill="#f1c40f" stroke="#14202e" stroke-width="4" transform="rotate(45 117 -37)"/></g>'
FISH = '<g transform="translate(86,-110)"><g id="s3-fish"><path d="M-40,0 Q0,-34 40,0 Q0,34 -40,0Z M40,0 L70,-22 L70,22Z" fill="#5ab0ff" stroke="#14202e" stroke-width="5"/><circle cx="-20" cy="-4" r="5" fill="#14202e"/></g></g>'
LEG = '<path d="M74,-86 L120,-150" stroke="#c98a4a" stroke-width="26" stroke-linecap="round"/><circle cx="128" cy="-162" r="22" fill="#c98a4a" stroke="#14202e" stroke-width="5"/><path d="M110,-140 L124,-156" stroke="#f4ead2" stroke-width="8"/>'
def mush(x, y, s=1.0, col="#e74c3c"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-14" y="-60" width="28" height="60" rx="10" fill="#f4ead2" stroke="#14202e" stroke-width="5"/>'
            f'<path d="M-60,-56 Q0,-130 60,-56Z" fill="{col}" stroke="#14202e" stroke-width="5"/><circle cx="-22" cy="-78" r="9" fill="#fff"/><circle cx="18" cy="-92" r="7" fill="#fff"/></g>')
MQ = ('<g id="s5-mqw"><g id="s5-mq"><ellipse cx="0" cy="0" rx="60" ry="22" fill="#3a3a3a" stroke="#14202e" stroke-width="5"/><circle cx="68" cy="-6" r="22" fill="#3a3a3a" stroke="#14202e" stroke-width="5"/>'
      '<path d="M86,-4 L170,30" stroke="#14202e" stroke-width="6"/><circle cx="74" cy="-12" r="7" fill="#ff3b3b"/>'
      '<ellipse class="wg" cx="-10" cy="-40" rx="56" ry="20" fill="rgba(220,240,255,.7)" stroke="#14202e" stroke-width="4" transform="rotate(-25 -10 -40)"/>'
      + "".join(f'<path d="M{lx},14 L{lx - 20},70" stroke="#14202e" stroke-width="5"/>' for lx in (-30, 0, 30)) + '</g></g>')
def germ(i, x, y, s=1.0):
    spikes = "".join(f'<path d="M0,0 L{_m.cos(a) * 60:.0f},{_m.sin(a) * 60:.0f}" stroke="#2e8b57" stroke-width="8"/>' for a in [k * _m.pi / 4 for k in range(8)])
    return f'<g transform="translate({x},{y}) scale({s})"><g id="{i}" style="opacity:0">{spikes}<circle r="40" fill="#7cdb6a" stroke="#14301a" stroke-width="5"/><circle cx="-12" cy="-6" r="6" fill="#14301a"/><circle cx="12" cy="-6" r="6" fill="#14301a"/><path d="M-12,14 Q0,4 12,14" stroke="#14301a" stroke-width="4" fill="none"/></g></g>'
FIRE = '<g transform="translate(560,1000)"><path d="M-80,0 L80,-20 M-80,-20 L80,0" stroke="#6b3a14" stroke-width="22" stroke-linecap="round"/>' + flame("", 0, -10, 1.2) + '</g>'
DRUM = '<g id="s6-dr"><path d="M74,-86 L110,-150" stroke="#f4ead2" stroke-width="12" stroke-linecap="round"/><ellipse cx="124" cy="-176" rx="32" ry="42" fill="#c8732a" stroke="#14202e" stroke-width="5" transform="rotate(30 124 -176)"/></g>'

S = {}
# 0 ฮุก: น้องกกชุดนอนเปิดประตูเจอขาไดโนเสาร์
S[0] = (sky(0, "#7ec8e3", "#bfe6a0", "#9ccc65") + fern(980, 1000, 1.1) + fern(560, 1000, .8, "#388e3c")
        + '<rect x="0" y="300" width="380" height="700" fill="#f3e2bd" stroke="#14202e" stroke-width="6"/><path d="M-10,300 L190,180 L390,300Z" fill="#b5523b" stroke="#14202e" stroke-width="6"/>'
        + '<rect x="130" y="560" width="200" height="440" fill="#3a2a1a" stroke="#14202e" stroke-width="6"/><g id="s0-door"><rect x="130" y="560" width="200" height="440" fill="#a0612b" stroke="#14202e" stroke-width="6"/><circle cx="300" cy="790" r="12" fill="#f1c40f"/></g>'
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#6b8e23"/>'
        + '<g id="s0-leg"><path d="M640,100 Q620,500 650,960 L930,960 Q960,500 940,100Z" fill="#5e8c3a" stroke="#14202e" stroke-width="7"/>'
          '<path d="M690,300 q30,-20 60,0 M760,420 q30,-20 60,0 M700,560 q30,-20 60,0 M800,680 q30,-20 60,0" stroke="#3e6a24" stroke-width="8" fill="none"/>'
          '<path d="M600,1000 Q620,930 790,930 Q960,930 990,1000Z" fill="#5e8c3a" stroke="#14202e" stroke-width="7"/>'
          '<path d="M610,1000 l-30,10 l36,6Z M780,1000 l-10,16 l24,0Z M960,1000 l30,12 l-36,4Z" fill="#fff" stroke="#14202e" stroke-width="4"/></g>'
        + '<g id="k0j">' + kid("k0", 250, 1010, 1.0, "pj", "o") + '</g>'
        + bubble("s0-q", 420, 470, "!!", 170))
# 1 ภูเวียง: น้องกกชุดเดินป่าปัดฝุ่นกระดูกคอยาว
BONES = ('<g fill="#f4ead2" stroke="#14202e" stroke-width="5">' + "".join(f'<rect x="{bx}" y="{by}" width="58" height="34" rx="14" transform="rotate({ang} {bx + 29} {by + 17})"/>'
         for bx, by, ang in [(470, 930, -10), (540, 900, -18), (610, 860, -26), (676, 812, -34), (736, 756, -42), (790, 692, -50)]) +
         '<ellipse cx="850" cy="640" rx="62" ry="36" transform="rotate(-50 850 640)"/><path d="M380,960 Q300,940 230,960 Q300,990 380,980Z"/></g>')
S[1] = (sky(1, "#8fd3f4", "#d9eef5", "#f3e2bd") + '<path d="M0,760 Q300,700 600,760 T1080,740 V1100 H0Z" fill="#7a9a4a"/>'
        + '<g id="s1-ghost" style="opacity:0">' + sauro(640, 940, 1.05, "#7cb342") + '</g>'
        + '<path d="M0,900 Q540,860 1080,900 V1100 H0Z" fill="#b5835a"/>' + BONES
        + '<g id="s1-kid">' + kid("k1", 230, 1010, .95, "hike", "smile", BRUSH) + '</g>'
        + bubble("s1-wow", 760, 360, "ภูเวียง!", 90, "#ffd23f"))
# 2 WHAT IF: ร้านสะดวกซื้อกลายเป็นเฟิร์นยักษ์ ภูเขาไฟ ทะเลขึ้น
S[2] = (sky(2, "#ff9a3c", "#ffcf6a", "#d4e157") + '<circle cx="880" cy="300" r="110" fill="#fff3b0" opacity=".9"/>'
        + volcano(250, 820, .9) + '<path d="M0,1000 H1080 V1100 H0Z" fill="#5a7a2a"/>'
        + '<g id="s2-shop"><rect x="560" y="600" width="420" height="400" fill="#f7f7f7" stroke="#14202e" stroke-width="6"/><rect x="560" y="600" width="420" height="70" fill="#2e8b57"/><rect x="560" y="670" width="420" height="20" fill="#ff7a1a"/>'
          '<text x="770" y="652" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">ร้าน 24 ชม.</text><rect x="600" y="730" width="140" height="270" fill="#bfe3f5" stroke="#14202e" stroke-width="5"/><rect x="780" y="730" width="160" height="150" fill="#bfe3f5" stroke="#14202e" stroke-width="5"/></g>'
        + fern(770, 1000, 1.9, "#2e7d32", "s2-fern")
        + '<g id="s2-sea"><path d="M0,1030 Q90,1010 180,1030 T360,1030 T540,1030 T720,1030 T900,1030 T1080,1030 V1100 H0Z" fill="#2f86c8" opacity=".9"/></g>'
        + '<g id="s2-kid">' + kid("k2", 330, 1010, .95, "pj", "o") + '</g>'
        + '<g transform="translate(540,300)"><g id="s2-wif" style="opacity:0"><rect x="-230" y="-70" width="460" height="120" rx="16" fill="#10200f" stroke="#ffcf4a" stroke-width="8"/>'
          '<text y="28" text-anchor="middle" font-size="84" font-weight="800" fill="#ffcf4a">WHAT IF</text></g></g>')
# 3 อาหาร: จับปลาในลำธาร เห็ด ท้องร้อง
S[3] = (sky(3, "#6fbf73", "#a5d6a7", "#c5e1a5") + fern(80, 880, 1.2) + fern(1010, 880, 1.3, "#388e3c")
        + '<path d="M0,880 H1080 V1100 H0Z" fill="#5d4037"/>' + mush(820, 900, 1.0, "#e74c3c").replace("<g transform", '<g id="s3-m1"><g transform', 1) + '</g>'
        + mush(900, 905, .7, "#f39c12").replace("<g transform", '<g id="s3-m2"><g transform', 1) + '</g>'
        + '<g id="s3-kid">' + kid("k3", 420, 1010, 1.0, "cave", "o", FISH) + '</g>'
        + '<g id="s3-wat"><path d="M0,940 Q90,925 180,940 T360,940 T540,940 T720,940 T900,940 T1080,940 V1100 H0Z" fill="#4fa3d9" opacity=".85"/></g>'
        + bubble("s3-gr", 600, 520, "โครก~", 90, "#fff7e6"))
# 4 ผู้ล่า: บ้านต้นไม้ คบไฟ เพื่อน 3 คน ทีเร็กซ์เดินผ่านข้างล่าง
S[4] = (sky(4, "#1c2a4a", "#3a4a6a", "#56607a") + '<circle cx="200" cy="300" r="70" fill="#f4f1d0" opacity=".9"/>'
        + '<rect x="760" y="300" width="90" height="700" fill="#6b4a2a" stroke="#14202e" stroke-width="6"/><ellipse cx="800" cy="290" rx="300" ry="150" fill="#2e5a2e" stroke="#14202e" stroke-width="6"/>'
        + '<rect x="520" y="560" width="540" height="34" fill="#8a5a2a" stroke="#14202e" stroke-width="6"/>'
        + '<g id="s4-fr">' + "".join(chibi(f"f4{j}", fx, 560, .5, top=c, pants="#5a3a1a", style="sarong", face="o") for j, (fx, c) in enumerate([(600, "#b0743a"), (900, "#8a6a3a"), (990, "#a0522d")])) + '</g>'
        + '<g id="s4-kid">' + kid("k4", 760, 560, .62, "cave", "o", TORCH) + '</g>'
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#2a3a22"/>'
        + '<g id="s4-rexw">' + trex(0, 1000, .8, "#3a4a32", 1, "s4-rex") + '</g>'
        + bubble("s4-sh", 330, 470, "ชู่ว…", 80, "#fff7e6"))
# 5 แมลง/เชื้อโรค: กลางคืน ยุงยักษ์ น้องกกตบยุง จุดแดง
DOTS = "".join(f'<circle class="dot" cx="{dx}" cy="{dy}" r="10" fill="#ff4d4d" style="opacity:0"/>' for dx, dy in [(-30, -260), (34, -200), (-50, -120), (40, -110), (10, -300), (-60, -210)])
S[5] = (sky(5, "#0f1a14", "#1f3324", "#2e4a30") + fern(100, 1000, 1.3, "#1e4a22") + fern(990, 1000, 1.2, "#1e4a22")
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#1a2a16"/>'
        + '<g id="s5-kid">' + kid("k5", 420, 1010, 1.05, "cave", "sad") + f'<g transform="translate(420,1010) scale(1.05)">{DOTS}</g></g>'
        + '<g transform="translate(760,520)">' + MQ + '</g>'
        + germ("s5-g1", 860, 820, .9) + germ("s5-g2", 980, 640, .6) + germ("s5-g3", 640, 330, .7))
# 6 ไก่ = ญาติไดโนเสาร์: กองไฟ น้องกกกินไก่ ไดโนเสาร์ตัวเล็กมองตาละห้อย
S[6] = (sky(6, "#2a1a3a", "#7a3a3a", "#e08a4a") + fern(80, 1000, 1.0, "#2a5a2a")
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#4a3a22"/>' + FIRE
        + '<g id="s6-kid">' + kid("k6", 300, 1010, 1.0, "cave", "smile", DRUM) + '</g>'
        + '<g id="s6-dino">' + trex(800, 1000, .42, "#8bc34a", 1, "", "sad") + '</g>'
        + bubble("s6-hm", 900, 520, "…", 100, "#fff7e6"))
# 7 ปิด: น้องกกชุดเดินป่า ไอคอนของ 4 อย่าง + ปุ่มคอมเมนต์
def item(i, x, y, txt):
    return f'<g transform="translate({x},{y})"><g id="{i}" style="opacity:0"><circle r="70" fill="#fff7e6" stroke="#14202e" stroke-width="6"/><text y="24" text-anchor="middle" font-size="72">{txt}</text></g></g>'
S[7] = (sky(7, "#ff8a50", "#ffc46a", "#c5e1a5") + volcano(900, 900, .6) + fern(120, 1000, 1.0)
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#6b8e23"/>'
        + '<g id="s7-kid">' + kid("k7", 540, 1005, 1.05, "hike", "smile") + '</g>'
        + item("s7-i0", 220, 560, "🔪") + item("s7-i1", 400, 430, "🔥") + item("s7-i2", 680, 430, "💊") + item("s7-i3", 860, 560, "📱")
        + '<g transform="translate(540,300)"><g id="s7-cmt" style="opacity:0"><rect x="-260" y="-70" width="520" height="130" rx="65" fill="#ffcf4a" stroke="#10200f" stroke-width="8"/>'
          '<path d="M-236,-30 h70 a14,14 0 0 1 14,14 v40 a14,14 0 0 1 -14,14 h-40 l-20,20 v-20 h-10 a14,14 0 0 1 -14,-14 v-40 a14,14 0 0 1 14,-14Z" fill="#10200f"/>'
          '<text x="60" y="22" text-anchor="middle" font-size="56" font-weight="800" fill="#10200f">คอมเมนต์เลย!</text></g></g>')

exec(open(HERE / "_helpers_map.py", encoding="utf-8").read())
PW, BKK, KK = (102.35, 16.67), (100.52, 13.75), (102.83, 16.43)
def icon(dx, dy, txt, t, x=False, r=56):
    cross = (f'<path style="opacity:0" data-t="{t + 0.45}" data-k="pop" d="M-44,-44 L44,44 M44,-44 L-44,44" stroke="#e0301e" stroke-width="14" stroke-linecap="round"/>' if x else "")
    return (f'<g transform="translate({dx},{dy})"><g style="opacity:0" data-t="{t}" data-k="pop"><circle r="{r}" fill="#fff7e6" stroke="{GOLD}" stroke-width="6"/>'
            f'<text y="{r * .34:.0f}" text-anchor="middle" font-size="{r}">{txt}</text></g>{cross}</g>')
def foot(i, lon, lat, t, ang, s=1.0):
    return pin(i, lon, lat, f'<g transform="rotate({ang}) scale({s})"><g style="opacity:0" data-t="{t}" data-k="stamp"><path d="M0,30 Q-30,10 -26,-18 L-46,-60 L-14,-30 L0,-80 L14,-30 L46,-60 L26,-18 Q30,10 0,30Z" fill="#14202e" opacity=".8"/></g></g>')
TRAIL = [(104.2, 19.0), (103.5, 17.9), (102.7, 16.9), (101.9, 15.8), (101.1, 14.8), (100.3, 13.8), (99.5, 12.7)]
SEA = [(99.3, 16.9), (100.4, 17.3), (101.1, 16.2), (101.4, 15.0), (101.6, 14.0), (102.3, 13.0), (102.9, 12.2), (102.2, 11.0), (100.9, 11.2), (99.6, 12.0), (99.9, 13.0), (99.5, 13.9), (99.2, 15.0)]

OV = {}
OV[0] = "".join(foot(f"fp{j}", *c, round(0.25 + j * 0.62, 2), 210 if j % 2 else 230) for j, c in enumerate(TRAIL))
OV[1] = (pin("cKk", *KK, city("ขอนแก่น", 90, 12, 32)) + glow("g1", PW, K["phu"], 90)
         + pin("cPw", *PW, f'<g style="opacity:0" data-t="{K["phu"]}" data-k="pop">{city("ภูเวียง", 0, -40, 40)}</g>')
         + mseal("ms1", PW, (-190, -150), "🦴", "พบฟอสซิล", K["fossil"], "#8a5a2a", 76)
         + label("l1n", *PW, "Phuwiangosaurus sirindhornae", K["named"], "#fff7e6", "#2e5a2e", 28, 0, 120)
         + pin("dn1", *PW, f'<g transform="translate(200,-130)">{icon(0, 0, "🦕", K["named"] + 0.2, r=70)}</g>'))
OV[2] = (f'<path id="sea2" d="{pth(SEA)} Z" fill="#1f6fa0" fill-opacity=".55" stroke="#9fd8ff" stroke-width="2" stroke-opacity=".5" style="filter:blur(3px)"/>'
         + label("l2s", 100.4, 15.4, "น้ำทะเลสูง 100+ ม.", K["sea"] + 0.3, "#fff7e6", "#1f4a70", 32, 0, 0)
         + label("l2a", 100.4, 15.4, "*ภาพประกอบโดยประมาณ", K["sea"] + 0.6, "#fff7e6", "#10200f", 22, 0, 54)
         + label("l2h", 102.9, 16.6, "🌡️ ร้อนกว่านี้มาก", K["hot"], "#10200f", "#ffb347", 32, 0, 0)
         + pin("vol", 103.2, 15.3, icon(0, 0, "🌋", K["wif"] + 0.3) + icon(110, 150, "🌋", K["wif"] + 0.5))
         + pin("gone", 101.4, 14.6, icon(-200, 230, "🌾", K["rice"], True) + icon(-70, 230, "🐄", K["cow"], True) + icon(60, 230, "🐖", K["pig"], True) + icon(190, 230, "🏪", K["shop"], True)))
OV[3] = pin("food", 102.0, 16.0, icon(-200, -120, "🍌", K["fruit"], True) + icon(0, -170, "🥭", K["fruit"] + 0.2, True)
                                   + icon(200, -120, "🏹", K["hunt"]) + icon(-140, 80, "🐟", K["fish"]) + icon(140, 80, "🍄", K["mush"])) \
        + label("l3f", 102.0, 16.0, "ยังไม่เกิด!", K["fruit"] + 0.6, "#fff7e6", SEAL, 30, -100, -250) \
        + label("l3a", 102.0, 16.0, "ใช้ชีวิตแบบคนยุคหิน", K["anc"], "#10200f", GOLD, 32, 0, 220)
OV[4] = ("".join(foot(f"fq{j}", *c, round(K["big"] + j * 0.3, 2), 210 if j % 2 else 230, 1.4) for j, c in enumerate(TRAIL[1:6]))
         + label("l4b", 101.5, 15.5, "ห้ามวิ่งที่โล่ง!", K["big"] + 0.3, "#fff7e6", SEAL, 34, 0, -200)
         + pin("pred", 101.5, 15.5, icon(-200, 140, "👥", K["group"]) + icon(0, 200, "🔥", K["fire"]) + icon(200, 140, "🌳", K["tree"])))
OV[5] = (pin("bug", 100.8, 14.5, icon(-150, -60, "🦟", K["bug"], r=80) + icon(150, -60, "🦠", K["germ"], r=80))
         + label("l5n", 100.8, 14.5, "อาจไม่ใช่ไดโนเสาร์!", K["notdino"], "#fff7e6", SEAL, 34, 0, -220)
         + label("l5g", 100.8, 14.5, "ร่างกายไม่เคยรู้จัก", K["germ"] + 0.4, "#10200f", "#7cdb6a", 32, 0, 110))
ARR = lambda dx, t: f'<g transform="translate({dx},0)"><text style="opacity:0" data-t="{t}" data-k="pop" y="18" text-anchor="middle" font-size="64" font-weight="800" fill="#ffcf4a" stroke="#10200f" stroke-width="8" paint-order="stroke">→</text></g>'
OV[6] = (label("l6s", 101.0, 15.0, "🧠 มนุษย์ฉลาดที่สุด", K["smart"], "#10200f", GOLD, 34, 0, -200)
         + pin("tree6", 101.0, 15.0, icon(-240, 60, "🦖", K["chick"], r=66) + ARR(-120, K["chick"] + 0.3) + icon(0, 60, "🐦", K["chick"] + 0.5, r=66)
               + ARR(120, K["rel"]) + icon(240, 60, "🐔", K["rel"] + 0.2, r=66))
         + label("l6r", 101.0, 15.0, "ญาติห่างๆ ของไดโนเสาร์", K["rel"] + 0.5, "#fff7e6", "#2e5a2e", 30, 0, 190))
OV[7] = label("l7q", 101.0, 14.5, "เอาไปได้แค่ 1 อย่าง?", K["one"], "#10200f", GOLD, 40, 0, -150)
OVHTML = "".join(f'<g id="ov{i}" style="opacity:{1 if i == 0 else 0}">{OV[i]}</g>' for i in range(N))
DEFS = ('<defs><radialGradient id="glowG"><stop offset="0" stop-color="#ffe08a" stop-opacity=".95"/><stop offset=".5" stop-color="#ffcf4a" stop-opacity=".5"/><stop offset="1" stop-color="#ffcf4a" stop-opacity="0"/></radialGradient></defs>')
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/thai-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">'
           f'{DEFS}{OVHTML}</svg></div>')

FOC = [(101.0, 14.8, 1.15), (102.35, 16.67, 2.6), (101.0, 14.6, 1.2), (102.0, 16.0, 1.8), (101.5, 15.5, 1.5), (100.8, 14.5, 1.6), (101.0, 15.0, 1.4), (101.0, 14.5, 1.2)]
CAM = [[*P(a, b), c] for a, b, c in FOC]
SWARM = "".join(f'<div class="mq" style="left:{(k * 211) % 980}px;top:{380 + (k * 137) % 640}px;font-size:{54 + (k % 3) * 22}px">🦟</div>' for k in range(14))
DSH = ('<svg id="dsh" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0;z-index:12;pointer-events:none">'
       '<g id="dshg" opacity=".5">' + trex(420, 1180, 1.5, "#000", 1).replace('stroke="#14202e"', 'stroke="#000"') + '</g></svg>')
HTAGS = ["ถ้าพรุ่งนี้<y>โลกย้อนเวลา</y>…", 'กลับไป<r>ยุคไดโนเสาร์</r>?']
TAGS = [None, ("ย้อนไป <y>100+ ล้านปี</y>", "ไดโนเสาร์ภูเวียง ขอนแก่น"), ('<span class="wif">WHAT IF</span> โลกยุคไดโนเสาร์', "(เรื่องสมมติ)"),
        ("ด่าน 1: <y>อาหาร</y>", "ล่าสัตว์ · หาปลา · เก็บเห็ด"), ("ด่าน 2: <r>ผู้ล่า</r>", "อยู่เป็นกลุ่ม · ก่อไฟ · อยู่ที่สูง"),
        ("<r>ศัตรูตัวจริง?</r>", "แมลง + เชื้อโรค (คาดการณ์)"), ("ไก่ = <y>ญาติไดโนเสาร์</y>", "นกวิวัฒนาการมาจากไดโนเสาร์"),
        ("เอาไปได้ <y>1 อย่าง</y>", "คอมเมนต์บอกหน่อย")]
tags_html = ("\n".join(f'<div id="h{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(HTAGS))
             + "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{a}<div class="yr">{b}</div></div>' for i, (a, b) in list(enumerate(TAGS))[1:]))
SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515" style="opacity:{1 if i == 0 else 0}">{S[i]}</svg>' for i in range(N))

exec(open(HERE / "js_part.py", encoding="utf-8").read())
TPL = (HERE / "template.html").read_text(encoding="utf-8")
DATA = dict(CAPS=CAPS, TOTAL=TOTAL, SC=SC, SCE=SCE, CAM=CAM, K=K)
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAPHTML, "%%SCENES%%": SCENES, "%%EMBERS%%": SWARM, "%%DSH%%": DSH, "%%TAGS%%": tags_html, "%%PROG%%": "", "%%JS%%": JS,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    TPL = TPL.replace(k, v)
(V / "index.html").write_text(TPL, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
