"""ตอน 071 รู้หรือไม่ พม่าเสียกรุง 5 ครั้ง — ทั้งคลิป
แผนที่ดาวเทียม ep.069 ย้อมเป็นแผนที่โบราณ + ฉากการเล่าในกรอบเล็ก (น้องกกแต่งชุดย้อนยุคตามยุค อยู่ในฉาก)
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
INK, SKIN, SEAL, GOLD, PAPER = "#2a1606", "#ffd9b0", "#b3261e", "#e8b23a", "#f3e2bd"
SHAN, MON, ARAK, BURM, BRIT = "#2e8b57", "#2c5fb3", "#7b3fa8", "#c0392b", "#9b1c1c"
CHS = [json.loads((V / "audio_gm" / f"{i:02}.json").read_text(encoding="utf-8")) for i in range(N)]

def W(i, word):
    t = L[i]["text"]; k = t.find(word); assert k >= 0, (i, word)
    return round(L[i]["start"] + CHS[i][k]["t"] / TEMPO, 2)
END0 = round(L[0]["start"] + (CHS[0][-1]["t"] + CHS[0][-1]["d"]) / TEMPO, 2)
K = dict(two=W(0, "สองครั้ง"), but=W(0, "แต่รู้"), self=W(0, "พม่าเอง"), more=W(0, "มากกว่า"), five=W(0, "ห้าครั้ง"), end=END0,
         mongol=W(1, "มองโกล"), bro=W(1, "แล้วสาม"), grab=W(1, "ก็ฉวย"), up=W(1, "ขึ้นมา"),
         army=W(2, "ทัพไทใหญ่"), ava=W(2, "บุกถึง"), smash=W(2, "ตีแตก"), years=W(2, "แล้วนั่ง"), bnn=W(2, "กว่าบุเรง"),
         pegu=W(3, "คือหงสา"), nanda=W(3, "พอถึง"), siege=W(3, "โดนตองอู"), surr=W(3, "กษัตริย์"), burn=W(3, "ยะไข่เผา"), nare=W(3, "สมเด็จ"), ash=W(3, "เจอแต่"),
         mon=W(4, "มอญที่"), y12=W(4, "สู้กัน"), avab=W(4, "จนบุก"), dyn=W(4, "ราชวงศ์"), two2=W(4, "แต่แค่"), alp=W(4, "อลอง"),
         brit=W(5, "อังกฤษ"), mdy=W(5, "ยึดมัณ"), exile=W(5, "จับพระ"), close=W(5, "ปิดฉาก"),
         wait=W(6, "เดี๋ยว"), mon6=W(6, "ถ้านับ"), tab=W(6, "หลังพระ"), six=W(6, "ก็จะ"),
         n1=W(7, "ไทใหญ่"), n2=W(7, "มอญ"), n3=W(7, "ยะไข่"), n4=W(7, "อังกฤษ"), who=W(7, "ใครคือ"), cmt=W(7, "คอมเมนต์"))

# ---------- ซับ ----------
SHOW = [("สองครั้ง", "2 ครั้ง"), ("ห้าครั้ง", "5 ครั้ง"), ("หกครั้ง", "6 ครั้ง"), ("สามสิบปี", "30 ปี"), ("สิบสองปี", "12 ปี"), ("สองปี", "2 ปี")]
HI = (r"(อยุธยา|รู้หรือไม่|มากกว่าเรา\S*|\d+ ครั้ง!?|\d+ ปี|มองโกล|ไทใหญ่|อังวะ|หงสาวดี|บุเรงนอง\S*|นันทบุเรง|ตองอู|ยะไข่|สมเด็จพระนเรศวร|เถ้าถ่าน|มอญ|อลองพญา|อังกฤษ|"
      r"มัณฑะเลย์|ธีบอ|อินเดีย|ตะเบ็งชะเวตี้|จบเห่!?|ตีแตกยับ!?|คอมเมนต์\S*|ฉวยจังหวะ|ตลอดกาล|เดี๋ยวก่อน!?)")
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

# ---------- ตัวละคร chibi (ชุดตามยุค) ----------
FACES = {"o": ('<ellipse cx="-26" cy="4" rx="9" ry="13" fill="#14202e"/><ellipse cx="26" cy="4" rx="9" ry="13" fill="#14202e"/><circle cx="-23" cy="-1" r="4" fill="#fff"/><circle cx="29" cy="-1" r="4" fill="#fff"/>',
                '<path d="M-10,32 a10,12 0 1,0 20,0 a10,12 0 1,0 -20,0" stroke="#14202e" stroke-width="6" fill="#7a2a1a"/>'),
         "smile": ('<ellipse cx="-26" cy="4" rx="8" ry="11" fill="#14202e"/><ellipse cx="26" cy="4" rx="8" ry="11" fill="#14202e"/><circle cx="-23" cy="0" r="3" fill="#fff"/><circle cx="29" cy="0" r="3" fill="#fff"/>',
                   '<path d="M-22,26 Q0,46 22,26" stroke="#14202e" stroke-width="6" fill="none" stroke-linecap="round"/>'),
         "smug": ('<path d="M-36,6 Q-26,-4 -16,6" stroke="#14202e" stroke-width="6" fill="none"/><ellipse cx="26" cy="4" rx="8" ry="11" fill="#14202e"/><path d="M12,-22 L40,-30" stroke="#14202e" stroke-width="6" stroke-linecap="round"/>',
                  '<path d="M-18,28 Q4,40 22,24" stroke="#14202e" stroke-width="6" fill="none" stroke-linecap="round"/>'),
         "sad": ('<ellipse cx="-26" cy="8" rx="8" ry="10" fill="#14202e"/><ellipse cx="26" cy="8" rx="8" ry="10" fill="#14202e"/><path d="M-40,-14 L-14,-6 M40,-14 L14,-6" stroke="#14202e" stroke-width="5" stroke-linecap="round"/>',
                 '<path d="M-22,40 Q0,22 22,40" stroke="#14202e" stroke-width="6" fill="none" stroke-linecap="round"/>'),
         "mad": ('<ellipse cx="-26" cy="8" rx="8" ry="10" fill="#14202e"/><ellipse cx="26" cy="8" rx="8" ry="10" fill="#14202e"/><path d="M-42,-16 L-12,-2 M42,-16 L12,-2" stroke="#14202e" stroke-width="6" stroke-linecap="round"/>',
                 '<path d="M-18,36 H18" stroke="#14202e" stroke-width="6" stroke-linecap="round"/>')}
def hat_svg(h):
    return {
        "turban": '<path d="M-86,-14 Q-94,-96 0,-102 Q94,-96 86,-14 Q0,-44 -86,-14Z" fill="#f4ead2" stroke="#14202e" stroke-width="6"/><path d="M-84,-30 Q0,-58 84,-30" stroke="#c0392b" stroke-width="9" fill="none"/><path d="M78,-40 q34,-6 40,22 q-22,-4 -36,6Z" fill="#f4ead2" stroke="#14202e" stroke-width="5"/>',
        "pagri": '<path d="M-84,-30 Q0,-70 84,-30 L86,-50 Q0,-96 -86,-50Z" fill="#f2d7a6" stroke="#14202e" stroke-width="6"/><path d="M60,-62 q40,-30 54,-4 q-26,4 -40,20Z" fill="#f2d7a6" stroke="#14202e" stroke-width="5"/>',
        "gaung": '<path d="M-84,-30 Q0,-70 84,-30 L86,-54 Q0,-98 -86,-54Z" fill="#fff" stroke="#14202e" stroke-width="6"/><path d="M50,-70 q50,-36 70,-6 q-30,0 -50,22Z" fill="#f7a8c4" stroke="#14202e" stroke-width="5"/>',
        "kub": '<path d="M-150,-46 L0,-150 L150,-46 Q0,-20 -150,-46Z" fill="#d9b25c" stroke="#14202e" stroke-width="6"/><path d="M-90,-80 L90,-80" stroke="#8a6a2a" stroke-width="5"/>',
        "prapas": '<path d="M-78,-48 Q-60,-120 0,-176 Q60,-120 78,-48 Q0,-30 -78,-48Z" fill="#c0392b" stroke="#14202e" stroke-width="6"/><path d="M-80,-50 Q0,-30 80,-50" stroke="#f1c40f" stroke-width="8" fill="none"/><circle cy="-176" r="10" fill="#f1c40f" stroke="#14202e" stroke-width="4"/>',
        "fur": '<path d="M-96,-36 Q-100,-80 -70,-86 Q0,-150 70,-86 Q100,-80 96,-36 Q0,-62 -96,-36Z" fill="#7a5230" stroke="#14202e" stroke-width="6"/><path d="M-60,-100 Q0,-170 60,-100" fill="#c0392b" stroke="#14202e" stroke-width="5"/>',
        "pith": '<path d="M-74,-44 Q-70,-140 0,-142 Q70,-140 74,-44Z" fill="#f4f1e6" stroke="#14202e" stroke-width="6"/><path d="M-110,-40 Q0,-60 110,-40 Q0,-20 -110,-40Z" fill="#e9e3cf" stroke="#14202e" stroke-width="6"/><circle cy="-140" r="9" fill="#c9b98a" stroke="#14202e" stroke-width="3"/>',
        "crown": '<path d="M-70,-56 L-60,-120 L-30,-96 L0,-190 L30,-96 L60,-120 L70,-56 Q0,-36 -70,-56Z" fill="#f1c40f" stroke="#14202e" stroke-width="6"/><circle cy="-120" r="10" fill="#c0392b"/><path d="M-66,-62 Q0,-44 66,-62" stroke="#c0392b" stroke-width="6" fill="none"/>',
        "helm": '<path d="M-80,-40 Q-84,-130 0,-128 Q84,-130 80,-40 Q0,-60 -80,-40Z" fill="#8a2a1a" stroke="#14202e" stroke-width="6"/><path d="M0,-128 L0,-168" stroke="#14202e" stroke-width="8"/><circle cy="-172" r="10" fill="#f1c40f" stroke="#14202e" stroke-width="3"/>',
    }.get(h, "")
HAIR_OK = {"", "turban", "pagri", "gaung"}
def chibi(p, x, y, s=1.0, top=SKIN, sash=None, pants="#2b3f8c", style="jong", hat="", face="o", extra="", left="", coat=None, belt="#c0392b"):
    eye, mouth = FACES[face]
    hair = ('<g fill="none" stroke="#14202e" stroke-width="7" stroke-linecap="round"><path d="M-14,-90 Q-24,-112 -30,-124"/><path d="M0,-92 Q0,-118 4,-132"/><path d="M14,-90 Q26,-110 36,-120"/></g>'
            if hat in HAIR_OK else "")
    legs = '<path d="M-18,-70 L-20,-6 M18,-70 L20,-6" stroke="#14202e" stroke-width="12" stroke-linecap="round"/><ellipse cx="-22" cy="-4" rx="18" ry="9" fill="#14202e"/><ellipse cx="22" cy="-4" rx="18" ry="9" fill="#14202e"/>'
    low = {"jong": f'<path d="M-52,-78 L-58,-28 Q-30,-18 -4,-30 L0,-48 L4,-30 Q30,-18 58,-28 L52,-78 Z" fill="{pants}" stroke="#14202e" stroke-width="6" stroke-linejoin="round"/>',
           "sarong": f'<path d="M-50,-80 L-58,-12 L58,-12 L50,-80Z" fill="{pants}" stroke="#14202e" stroke-width="6"/><path d="M-54,-46 H54 M-56,-28 H56 M-20,-80 L-24,-12 M20,-80 L24,-12" stroke="rgba(0,0,0,.25)" stroke-width="5"/>',
           "long": f'<path d="M-46,-80 L-40,-8 L-6,-8 L0,-50 L6,-8 L40,-8 L46,-80Z" fill="{pants}" stroke="#14202e" stroke-width="6" stroke-linejoin="round"/>'}[style]
    sash_svg = (f'<path d="M-36,-146 L40,-74" stroke="{sash}" stroke-width="18" stroke-linecap="round"/><path d="M-36,-146 L40,-74" stroke="#f1c40f" stroke-width="4" stroke-dasharray="8 10"/>' if sash else "")
    coat_svg = (f'<path d="M-6,-150 L-6,-62 M-30,-140 h0 M6,-150 L6,-62" stroke="{coat}" stroke-width="6"/>' if coat else "")
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{p}">'
            f'<ellipse cx="0" cy="4" rx="70" ry="16" fill="rgba(0,0,0,.3)"/>{legs}'
            f'<g id="{p}-al"><path d="M-44,-132 L-68,-86" stroke="#14202e" stroke-width="12" stroke-linecap="round"/><circle cx="-70" cy="-82" r="12" fill="{SKIN}" stroke="#14202e" stroke-width="4"/>{left}</g>'
            f'<rect x="-48" y="-152" width="96" height="94" rx="38" fill="{top}" stroke="#14202e" stroke-width="6"/>{sash_svg}{coat_svg}{low}'
            f'<rect x="-52" y="-84" width="104" height="14" rx="6" fill="{belt}" stroke="#14202e" stroke-width="4"/>'
            f'<g id="{p}-ar"><path d="M44,-132 L68,-86" stroke="#14202e" stroke-width="12" stroke-linecap="round"/><circle cx="70" cy="-82" r="12" fill="{SKIN}" stroke="#14202e" stroke-width="4"/>{extra}</g>'
            f'<g transform="translate(0,-226)"><g id="{p}-head" class="hd"><defs><radialGradient id="{p}-g" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff0dc"/><stop offset=".6" stop-color="{SKIN}"/><stop offset="1" stop-color="#e8a878"/></radialGradient></defs>'
            f'{hair}<circle r="86" fill="url(#{p}-g)" stroke="#14202e" stroke-width="7"/>'
            f'<ellipse cx="-52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/><ellipse cx="52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/>'
            f'{eye}{mouth}{hat_svg(hat)}</g></g></g></g>')
# ชุดตามยุค
def kid(p, x, y, s, era, face="o", extra="", left=""):
    c = {"ayu": dict(top=SKIN, sash="#c0392b", pants="#2b3f8c", style="jong", hat="turban"),
         "bagan": dict(top="#e8d5ae", pants="#7a4a2a", style="sarong", hat="pagri", belt="#8a5a2a"),
         "shan": dict(top=SHAN, pants="#2a2a2a", style="long", hat="kub", belt="#f1c40f"),
         "ayus": dict(top="#c0392b", sash="#f1c40f", pants="#1f3a7a", style="jong", hat="prapas"),
         "mon": dict(top=SKIN, sash="#d9534f", pants=MON, style="sarong", hat="", belt="#f1c40f"),
         "court": dict(top="#fbf6ea", pants="#8e44ad", style="sarong", hat="gaung", belt="#f1c40f")}[era]
    return chibi(p, x, y, s, face=face, extra=extra, left=left, **c)
def soldier(p, x, y, s, col, hat="helm", face="mad", style="long", pants="#2a2a2a", extra=""):
    return chibi(p, x, y, s, top=col, pants=pants, style=style, hat=hat, face=face, extra=extra, belt="#f1c40f")
SPEAR = '<path d="M74,-200 L64,40" stroke="#5a3a1a" stroke-width="8"/><path d="M74,-200 l-12,30 l24,0Z" fill="#cfd6dc" stroke="#14202e" stroke-width="3"/>'
SWORD = '<path d="M70,-82 L120,-210" stroke="#cfd6dc" stroke-width="12" stroke-linecap="round"/><path d="M58,-100 L86,-88" stroke="#f1c40f" stroke-width="10"/>'
def flag(col, sym=""):
    return f'<path d="M72,-82 L72,-300" stroke="#5a3a1a" stroke-width="8"/><path d="M72,-300 L180,-280 L150,-250 L180,-220 L72,-230Z" fill="{col}" stroke="#14202e" stroke-width="5"/>{sym}'
HONGSA = '<path d="M100,-262 q14,-16 26,-4 q6,8 -6,14 q20,4 28,18 l-30,-4 q-14,8 -22,-4Z" fill="#f1c40f"/>'
WFLAG = '<path d="M72,-82 L72,-290" stroke="#5a3a1a" stroke-width="8"/><path d="M72,-290 Q130,-300 180,-282 Q140,-260 180,-230 Q130,-226 72,-226Z" fill="#fff" stroke="#14202e" stroke-width="5"/>'
SCROLL = ('<g transform="translate(80,-84)"><g id="s0-scroll"><rect x="-6" y="-46" width="150" height="84" fill="' + PAPER + '" stroke="#5a2a10" stroke-width="5"/>'
          '<path d="M14,-20 q30,-16 50,4 t56,-6 M18,8 q40,10 92,-4" stroke="#8a5a2a" stroke-width="4" fill="none"/><circle cx="96" cy="-6" r="9" fill="' + SEAL + '"/></g>'
          '<rect x="-16" y="-54" width="22" height="100" rx="10" fill="#d9b779" stroke="#5a2a10" stroke-width="5"/></g>')

def flame(i, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g {f"id=\"{i}\"" if i else ""} class="fl">'
            f'<path d="M0,0 C-60,-10 -70,-90 -20,-150 C-24,-100 0,-90 4,-120 C20,-80 70,-70 40,-10 Z" fill="#ff7a1a" stroke="#7a2a06" stroke-width="4"/>'
            f'<path d="M0,-6 C-30,-14 -34,-60 -8,-92 C-6,-64 14,-60 16,-80 C30,-50 36,-30 18,-8 Z" fill="#ffd23f"/></g></g>')
def sky(i, a, b, c):
    return (f'<defs><linearGradient id="sky{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>'
            f'<rect y="100" width="1080" height="1000" fill="url(#sky{i})"/>')
def wall(col="#b8673a", y0=800, gate=False, pid=""):
    bricks = "".join(f'<rect x="{x}" y="{y}" width="58" height="28" fill="none" stroke="rgba(60,25,8,.6)" stroke-width="3"/>'
                     for r_, y in enumerate(range(y0, 1010, 30)) for x in range(-30 + (r_ % 2) * 30, 1100, 60))
    merl = "".join(f'<path d="M{x},{y0} v-60 q30,-34 60,0 v60Z" fill="{col}" stroke="{INK}" stroke-width="5"/>' for x in range(0, 1080, 110))
    g = ""
    if gate:
        g = (f'<path d="M400,1010 V{y0+10} Q540,{y0-150} 680,{y0+10} V1010Z" fill="#2a1206" stroke="{INK}" stroke-width="6"/>'
             f'<g id="{pid}dl"><rect x="404" y="{y0+20}" width="134" height="190" fill="#8a5a2a" stroke="{INK}" stroke-width="6"/><path d="M420,{y0+60} H520 M420,{y0+120} H520" stroke="{INK}" stroke-width="5"/></g>'
             f'<g id="{pid}dr"><rect x="542" y="{y0+20}" width="134" height="190" fill="#8a5a2a" stroke="{INK}" stroke-width="6"/><path d="M560,{y0+60} H660 M560,{y0+120} H660" stroke="{INK}" stroke-width="5"/></g>')
    return merl + f'<rect x="0" y="{y0}" width="1080" height="220" fill="{col}" stroke="{INK}" stroke-width="5"/>' + bricks + g
def stupa(x, y, s=1.0, col="#c98a4a", i=""):
    return (f'<g transform="translate({x},{y}) scale({s})" {f"id=\"{i}\"" if i else ""}><path d="M-90,0 V-40 H90 V0Z M-70,-40 V-80 H70 V-40Z" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-60,-80 Q-60,-170 0,-190 Q60,-170 60,-80Z" fill="{col}" stroke="{INK}" stroke-width="5"/><path d="M0,-190 L0,-260" stroke="{INK}" stroke-width="10"/><path d="M-10,-230 h20 M-14,-210 h28" stroke="{INK}" stroke-width="5"/></g>')
def cal(i, x, y, txt):
    return (f'<g transform="translate({x},{y})"><g id="{i}" style="opacity:0"><rect x="-110" y="-120" width="220" height="200" rx="14" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-110" y="-120" width="220" height="50" rx="14" fill="{SEAL}"/><circle cx="-60" cy="-120" r="10" fill="{INK}"/><circle cx="60" cy="-120" r="10" fill="{INK}"/>'
            f'<text id="{i}-n" y="30" text-anchor="middle" font-size="96" font-weight="800" fill="{INK}">0</text><text y="70" text-anchor="middle" font-size="34" font-weight="800" fill="{INK}">{txt}</text></g></g>')
def bubble(i, x, y, txt, fs=110, col="#ffd23f"):
    return f'<g transform="translate({x},{y})"><g id="{i}" style="opacity:0"><text text-anchor="middle" font-size="{fs}" font-weight="800" fill="{col}" stroke="#2a1606" stroke-width="10" paint-order="stroke">{txt}</text></g></g>'

S = {}
# 0 ฮุก: น้องกกชุดไพร่อยุธยาหน้ากำแพงกรุงที่ไหม้
S[0] = (sky(0, "#3a1206", "#c2410c", "#ff9a3c")
        + '<g fill="#3a1a0c" opacity=".85"><path d="M760,800 L760,520 Q760,460 800,440 L812,300 Q820,230 830,170 Q840,230 848,300 L860,440 Q900,460 900,520 L900,800Z"/>'
          '<path d="M600,800 L600,640 Q630,600 660,590 L668,520 L676,590 Q706,600 736,640 L736,800Z"/><path d="M930,800 L930,660 L960,620 L990,660 L990,800Z"/></g>'
        + '<g opacity=".7">' + "".join(f'<circle class="sm" cx="{x}" cy="{y}" r="{r}" fill="#4a3a30"/>' for x, y, r in [(820, 420, 90), (700, 360, 70), (920, 330, 80), (620, 260, 60), (860, 230, 70)]) + '</g>'
        + wall() + f'<path d="M640,800 l30,60 l-24,40 l36,70" stroke="{INK}" stroke-width="7" fill="none"/>'
        + flame("", 690, 770, 1.3) + flame("", 900, 760, 1.0) + flame("", 1020, 775, 1.4) + flame("", 560, 780, 0.8)
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#6b3a1c"/>'
        + '<g id="k0j">' + kid("k0", 330, 1000, 1.35, "ayu", "o", SCROLL) + '</g>'
        + bubble("s0-ex", 640, 420, "!?", 150))
# 1 พุกาม: มองโกลวิ่งผ่าน เจดีย์ร้าว สามพี่น้องไทใหญ่เดินเข้า น้องกกชุดชาวบ้านพุกามโผล่หลังเจดีย์
S[1] = (sky(1, "#f6c27a", "#f3a35a", "#e9c58a")
        + "".join(stupa(x, 900, s, "#b9763c") for x, s in [(120, .6), (300, .45), (980, .55), (840, .4)])
        + '<path d="M0,900 H1080 V1100 H0Z" fill="#d9a25a"/>'
        + stupa(560, 1000, 1.25, "#c98a4a", "s1-stupa") + f'<path id="s1-crack" d="M540,760 l-14,40 l20,30 l-18,50" pathLength="1" stroke="{INK}" stroke-width="7" fill="none"/>'
        + '<g id="s1-kid">' + kid("k1", 700, 1010, 1.1, "bagan", "smug") + '</g>'
        + '<g id="s1-mg">' + "".join(soldier(f"m1{j}", -150 + j * 190, 1000, .75, "#6b4a2a", "fur", "mad", "long", "#3a2a1a", SPEAR) for j in range(4)) + '</g>'
        + '<g id="s1-br">' + "".join(chibi(f"b1{j}", 140 + j * 150, 1000 - (j == 1) * 10, .78, top=SHAN, pants="#1d4d33", style="long", hat="kub", face="smile", belt="#f1c40f") for j in range(3)) + '</g>'
        + bubble("s1-up", 250, 520, "↑ พม่าตอนบน", 70, "#fff7e6"))
# 2 อังวะ: ประตูเมืองพัง ทัพไทใหญ่บุก ปฏิทิน 28 ปี บุเรงนองมาทวงคืน
S[2] = (sky(2, "#7fb3d5", "#d6c7a1", "#e8d7b0") + wall("#a9744a", 760, True, "s2-")
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#7a4a2a"/>'
        + '<g id="s2-army">' + "".join(soldier(f"a2{j}", 120 + j * 170, 1010, .72, SHAN, "kub", "mad", "long", "#2a2a2a", SPEAR) for j in range(3))
        + kid("k2", 640, 1010, .82, "shan", "smile") + '</g>'
        + cal("s2-cal", 840, 400, "ปี ไทใหญ่ครอง")
        + '<g id="s2-bnn">' + chibi("bn2", 880, 1010, 1.0, top=BURM, pants="#4a1a1a", style="long", hat="crown", face="mad", extra=SWORD, belt="#f1c40f") + '</g>'
        + bubble("s2-run", 300, 520, "หนี!!", 90, "#fff7e6"))
# 3 หงสาวดี: ตองอู+ยะไข่ล้อม นันทบุเรงยอมแพ้ ไฟไหม้ -> เถ้า ทัพอยุธยามาถึง
S[3] = (sky(3, "#5a2a14", "#b5541c", "#e99a4a")
        + '<g fill="#5a2a14"><path d="M520,760 V560 Q520,500 560,480 L572,330 Q580,280 590,230 Q600,280 608,330 L620,480 Q660,500 660,560 V760Z"/></g>'
        + wall("#b8673a", 760)
        + '<g id="s3-nd">' + chibi("nd3", 590, 760, .7, top="#f1c40f", pants="#7a1a1a", style="long", hat="crown", face="sad", extra=WFLAG) + '</g>'
        + '<g id="s3-fire" style="opacity:0">' + "".join(flame("", x, 740, s) for x, s in [(120, 1.3), (330, 1.6), (520, 1.2), (800, 1.7), (980, 1.3)]) + '</g>'
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#6b3a1c"/>'
        + '<g id="s3-tg">' + "".join(soldier(f"t3{j}", 640 + j * 160, 1010, .66, BURM, "helm", "mad", "long", "#3a1a1a", SPEAR) for j in range(3)) + '</g>'
        + '<g id="s3-ar">' + "".join(soldier(f"r3{j}", 100 + j * 160, 1010, .66, ARAK, "helm", "mad", "long", "#2a1a3a", SPEAR) for j in range(2)) + '</g>'
        + '<g id="s3-ash" style="opacity:0"><rect y="100" width="1080" height="1000" fill="#5c5650"/>'
        + "".join(f'<path d="M{x},1010 q40,-{h} 80,0Z" fill="#3a3632"/>' for x, h in [(60, 60), (260, 90), (480, 50), (700, 110), (900, 70)])
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8a847c" opacity=".7"/>' for x, y, r in [(200, 500, 70), (520, 420, 90), (820, 480, 80), (380, 300, 60), (700, 280, 70)]) + '</g>'
        + '<g id="s3-ay">' + kid("k3", 300, 1010, 1.0, "ayus", "o", SPEAR)
        + "".join(chibi(f"y3{j}", 80 - j * 0, 1010, .6, top="#c0392b", sash="#f1c40f", pants="#1f3a7a", style="jong", hat="prapas", face="o", extra=SPEAR) for j in range(1)) + '</g>'
        + bubble("s3-q", 520, 560, "???", 110))
# 4 มอญลุกฮือ: ทัพมอญถือธงหงส์ ปฏิทิน 12 ปี อังวะไฟไหม้ อลองพญาพุ่งกลับ
S[4] = (sky(4, "#2c3e70", "#7a5a8a", "#d9a06a") + wall("#9c6a44", 780)
        + '<g id="s4-fire" style="opacity:0">' + "".join(flame("", x, 760, s) for x, s in [(150, 1.4), (420, 1.7), (700, 1.3), (950, 1.6)]) + '</g>'
        + '<path d="M0,1000 H1080 V1100 H0Z" fill="#5a3a2a"/>'
        + '<g id="s4-mon">' + soldier("m4a", 130, 1010, .7, MON, "helm", "mad", "sarong", MON, flag(MON, HONGSA)) + soldier("m4b", 300, 1010, .7, MON, "helm", "mad", "sarong", MON, SPEAR)
        + kid("k4", 500, 1010, .9, "mon", "smile", flag("#f1c40f", '<path d="M100,-262 q14,-16 26,-4 q6,8 -6,14 q20,4 28,18 l-30,-4 q-14,8 -22,-4Z" fill="' + MON + '"/>')) + '</g>'
        + cal("s4-cal", 820, 380, "ปี สงคราม")
        + '<g id="s4-alp">' + chibi("al4", 880, 1010, 1.0, top=BURM, pants="#4a1a1a", style="long", hat="crown", face="mad", extra=SWORD, belt="#f1c40f") + '</g>'
        + bubble("s4-two", 520, 520, "แค่ 2 ปี!", 90, "#fff7e6"))
# 5 อังกฤษ: เรือกลไฟขึ้นอิรวดี ทหารเสื้อแดง ธีบอขึ้นเรือจากไป น้องกกชุดข้าราชสำนักก้มหน้า
S[5] = (sky(5, "#9fb4c4", "#d8cdb4", "#e9dcc0")
        + '<g fill="#b98a5a" opacity=".8"><path d="M640,700 L640,520 Q660,470 700,450 L720,300 L740,450 Q780,470 800,520 L800,700Z"/></g>'
        + '<path d="M0,700 H1080 V820 H0Z" fill="#c9a77a"/><path d="M0,800 H1080 V1100 H0Z" fill="#4f7a96"/>'
        + "".join(f'<path d="M{x},{y} q30,-12 60,0" stroke="#cfe3ee" stroke-width="5" fill="none"/>' for x, y in [(80, 860), (300, 900), (560, 870), (800, 930), (200, 980), (680, 990)])
        + '<g id="s5-ship"><g transform="translate(620,850)"><path d="M-260,0 L240,0 L200,70 L-220,70Z" fill="#3a3a3a" stroke="#14202e" stroke-width="6"/>'
          '<rect x="-160" y="-70" width="300" height="70" fill="#e8e1cf" stroke="#14202e" stroke-width="6"/><rect x="-20" y="-170" width="50" height="110" fill="#2a2a2a" stroke="#14202e" stroke-width="6"/>'
          '<g id="s5-smoke">' + "".join(f'<circle cx="{5 + k * 30}" cy="{-200 - k * 40}" r="{28 + k * 8}" fill="#555" opacity=".7"/>' for k in range(4)) + '</g>'
          '<path d="M180,-60 L180,-170" stroke="#14202e" stroke-width="6"/><g transform="translate(180,-170)"><rect width="80" height="50" fill="#1f3a7a" stroke="#14202e" stroke-width="4"/>'
          '<path d="M0,0 L80,50 M80,0 L0,50" stroke="#fff" stroke-width="8"/><path d="M0,0 L80,50 M80,0 L0,50" stroke="#c0392b" stroke-width="4"/><path d="M40,0 V50 M0,25 H80" stroke="#fff" stroke-width="14"/><path d="M40,0 V50 M0,25 H80" stroke="#c0392b" stroke-width="8"/></g></g></g>'
        + '<g id="s5-br">' + "".join(chibi(f"e5{j}", 760 + j * 140, 790, .55, top="#b71c1c", pants="#1a1a2a", style="long", hat="pith", face="mad", extra=SPEAR) for j in range(2)) + '</g>'
        + '<g id="s5-tb"><g transform="translate(330,880)"><path d="M-140,0 Q0,60 140,0 L120,40 Q0,80 -120,40Z" fill="#7a4a2a" stroke="#14202e" stroke-width="5"/></g>'
        + chibi("tb5", 330, 880, .62, top="#f1c40f", pants="#7a1a1a", style="sarong", hat="crown", face="sad") + '</g>'
        + '<g id="s5-kid">' + kid("k5", 110, 800, .78, "court", "sad") + '</g>'
        + bubble("s5-end", 540, 470, "จบราชวงศ์", 80, "#fff7e6"))
# 6 ครั้งที่ 6?: น้องกก (ชุดข้าราชสำนัก) ยกนิ้ว ชูป้าย 6? ทัพมอญจางๆ
SIGN = ('<g transform="translate(76,-92)"><path d="M0,0 L0,-300" stroke="#5a3a1a" stroke-width="10"/><g id="s6-sign" style="opacity:0"><rect x="-20" y="-440" width="200" height="150" rx="12" fill="' + PAPER + '" stroke="#14202e" stroke-width="6"/>'
        '<text x="80" y="-330" text-anchor="middle" font-size="110" font-weight="800" fill="' + SEAL + '">6?</text></g></g>')
S[6] = (sky(6, "#3a2a4a", "#6a5070", "#a08070")
        + '<g id="s6-ghost" style="opacity:0">' + stupa(800, 900, 1.0, "#6a5a6a") + "".join(soldier(f"g6{j}", 600 + j * 150, 990, .6, MON, "helm", "mad", "sarong", MON, flag(MON, HONGSA) if j == 1 else SPEAR) for j in range(3)) + '</g>'
        + '<path d="M0,990 H1080 V1100 H0Z" fill="#4a3a3a"/>'
        + '<g id="s6-kid">' + kid("k6", 300, 1005, 1.2, "court", "smug", SIGN, '<path d="M-70,-92 L-80,-150" stroke="#14202e" stroke-width="10" stroke-linecap="round"/>') + '</g>'
        + bubble("s6-wait", 330, 330, "เดี๋ยวก่อน!", 84, "#fff7e6"))
# 7 ปิด: น้องกกชุดอยุธยากลาง 4 ชนชาติ + ปุ่มคอมเมนต์
REPS = [("r70", 150, SHAN, "kub", "long", "#1d4d33", "ไทใหญ่"), ("r71", 330, MON, "", "sarong", MON, "มอญ"), ("r72", 750, ARAK, "helm", "long", "#2a1a3a", "ยะไข่"), ("r73", 930, "#b71c1c", "pith", "long", "#1a1a2a", "อังกฤษ")]
S[7] = (sky(7, "#3a1a0a", "#8a4a1a", "#e0a050") + '<path d="M0,990 H1080 V1100 H0Z" fill="#5a3a1a"/>'
        + "".join(f'<g id="{i}" style="opacity:0">' + chibi(i + "c", x, 1000, .7, top=c, pants=pc, style=st, hat=h, face="mad", belt="#f1c40f")
                  + f'<text x="{x}" y="660" text-anchor="middle" font-size="44" font-weight="800" fill="#fff7e6" stroke="#2a1606" stroke-width="8" paint-order="stroke">{nm}</text></g>'
                  for i, x, c, h, st, pc, nm in REPS)
        + '<g id="s7-kid">' + kid("k7", 540, 1005, 1.15, "ayu", "smile") + '</g>'
        + '<g transform="translate(540,330)"><g id="s7-cmt" style="opacity:0"><rect x="-260" y="-70" width="520" height="130" rx="65" fill="#ffcf4a" stroke="#2a1606" stroke-width="8"/>'
          '<path d="M-236,-30 h70 a14,14 0 0 1 14,14 v40 a14,14 0 0 1 -14,14 h-40 l-20,20 v-20 h-10 a14,14 0 0 1 -14,-14 v-40 a14,14 0 0 1 14,-14Z" fill="#2a1606"/>'
          '<text x="60" y="22" text-anchor="middle" font-size="56" font-weight="800" fill="#2a1606">คอมเมนต์เลย!</text></g></g>')

# ---------- แผนที่ ----------
TX0, TY0, TZ, TW, TH = map(int, (V / "assets" / "thai-map-origin.txt").read_text().split())
MAPW, MAPH = TW * 256, TH * 256
def P(lon, lat):
    n = 2 ** TZ
    tx = (lon + 180) / 360 * n; ty = (1 - _m.asinh(_m.tan(_m.radians(lat))) / _m.pi) / 2 * n
    return round((tx - TX0) * 256), round((ty - TY0) * 256)
def pth(pts): return "M" + " L".join(f"{x},{y}" for x, y in (P(*q) for q in pts))
def ink(i, pts, col, w, op=1, dash="", extra=""):
    return f'<path class="ln" id="{i}" data-w="{w}" d="{pth(pts)}" pathLength="1" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round" {f"stroke-dasharray=\"{dash}\"" if dash else ""} {extra}/>'
def pin(i, lon, lat, inner):
    x, y = P(lon, lat)
    return f'<g class="pin" id="{i}" data-x="{x}" data-y="{y}">{inner}</g>'
def city(txt, dx=0, dy=-34, fs=34):
    return (f'<circle r="9" fill="{INK}"/><circle r="15" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<text x="{dx}" y="{dy}" text-anchor="middle" font-size="{fs}" font-weight="600" fill="{INK}" stroke="{PAPER}" stroke-width="7" paint-order="stroke">{txt}</text>')
def seal(i, txt, r=70, sub="", col=SEAL, extra=""):
    return (f'<g id="{i}" {extra}><circle r="{r}" fill="{col}" stroke="#3a0a06" stroke-width="6"/>'
            f'<circle r="{r-12}" fill="none" stroke="#f3c9a8" stroke-width="3" stroke-dasharray="6 5"/>'
            f'<text y="{-6 if sub else 14}" text-anchor="middle" font-size="{r*0.5:.0f}" font-weight="800" fill="#fff3e0">{txt}</text>'
            + (f'<text y="{r*0.42:.0f}" text-anchor="middle" font-size="{r*0.3:.0f}" font-weight="600" fill="#fff3e0">{sub}</text>' if sub else "") + '</g>')
def mseal(i, c, off, txt, sub, t, col=SEAL, r=66):  # ตราบนแผนที่ กระแทกลงเวลา t
    dx, dy = off
    return pin(i + "p", *c, f'<g style="opacity:0" data-t="{t}" data-k="fade" data-d="0.05"><path d="M0,0 L{dx},{dy}" stroke="{col}" stroke-width="4" stroke-dasharray="10 8"/></g>'
                            f'<g transform="translate({dx},{dy})">{seal(i, txt, r, sub, col, f"style=\"opacity:0\" data-t=\"{t}\" data-k=\"stamp\"")}</g>')
def arrow(i, pts, col, t, d=1.0, w=10, dash=""):
    (x1, y1), (x2, y2) = P(*pts[-2]), P(*pts[-1]); ang = _m.degrees(_m.atan2(y2 - y1, x2 - x1))
    return (ink(i, pts, col, w, 1, "", f'data-t="{t}" data-k="draw" data-d="{d}"')
            + pin(i + "h", *pts[-1], f'<g transform="rotate({ang:.1f})"><path style="opacity:0" data-t="{t + d - 0.05}" data-k="fade" data-d="0.1" d="M10,0 L-26,-20 L-18,0 L-26,20Z" fill="{col}" stroke="#2a1606" stroke-width="3"/></g>'))
def label(i, lon, lat, txt, t, col="#fff7e6", bg=INK, fs=36, dx=0, dy=0):
    w = len(txt) * fs * 0.6 + 36
    return pin(i, lon, lat, f'<g transform="translate({dx},{dy})"><g style="opacity:0" data-t="{t}" data-k="pop"><rect x="{-w/2}" y="{-fs*0.85}" width="{w}" height="{fs*1.45}" rx="10" fill="{bg}" stroke="{GOLD}" stroke-width="3"/>'
                          f'<text y="{fs*0.3:.0f}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{col}">{txt}</text></g></g>')
def glow(i, c, t, r=70):
    return pin(i, *c, f'<circle style="opacity:0" data-t="{t}" data-k="glow" r="{r}" fill="url(#glowG)"/>')

AYU, PEGU, AVA, MDY = (100.57, 14.35), (96.48, 17.34), (95.99, 21.86), (96.08, 21.97)
BAGAN, PINYA, SAGA, MOHN = (94.86, 21.17), (96.0, 21.75), (95.98, 21.88), (96.37, 24.78)
TOUN, MRAU, SHWE, RANG = (96.43, 18.94), (93.19, 20.59), (95.7, 22.57), (96.16, 16.80)
IRRA = [(97.4, 25.38), (97.24, 24.27), (96.33, 24.18), (96.0, 22.9), (96.08, 21.97), (95.95, 21.85), (95.08, 21.33), (94.86, 21.17),
        (94.93, 20.15), (95.22, 18.82), (95.46, 17.65), (95.3, 16.6), (95.2, 15.9)]
SALW = [(98.6, 25.0), (98.75, 23.2), (98.3, 21.6), (97.75, 19.8), (97.55, 18.2), (97.7, 17.0), (97.63, 16.45)]
CHAO = [(100.1, 15.7), (100.45, 15.0), (100.57, 14.35), (100.5, 13.6)]
GRID = "".join(ink(f"g{k}", [(lon, 6), (lon, 29)], INK, 1.5, .35, "0.004 0.006") for k, lon in enumerate(range(92, 107, 2))) + \
       "".join(ink(f"h{k}", [(92, lat), (106.5, lat)], INK, 1.5, .35, "0.004 0.006") for k, lat in enumerate(range(6, 30, 2)))
RIVERS = ink("rv0", IRRA, "#3b2a8a", 5, .55) + ink("rv1", SALW, "#3b2a8a", 4, .45) + ink("rv2", CHAO, "#3b2a8a", 4, .5)
CITIES = (pin("cAyu", *AYU, city("อยุธยา", 0, 58, 40)) + pin("cAva", *AVA, city("อังวะ", -70, 10))
          + pin("cPegu", *PEGU, city("หงสาวดี", -95, 12)) + pin("cMdy", *MDY, city("มัณฑะเลย์", 70, -24, 30)))

OV = {}
# 0 ฮุก
HSTAMPS = [("st1", AVA, (-330, -40), "1", "ปินยา·สะกาย"), ("st2", AVA, (-190, -235), "2", "อังวะ"), ("st3", PEGU, (250, -30), "3", "หงสาวดี"),
           ("st4", AVA, (190, -235), "4", "อังวะ"), ("st5", AVA, (330, -40), "5", "มัณฑะเลย์")]
OV[0] = (pin("burn", *AYU, '<circle r="120" fill="url(#burnG)"/>')
         + ink("arr", [PEGU, (97.6, 16.6), (98.6, 15.6), (99.6, 14.9), (100.35, 14.45)], "#c0170f", 10)
         + pin("glA", *AVA, '<circle class="gl" r="60" fill="url(#glowG)"/>') + pin("glP", *PEGU, '<circle class="gl" r="60" fill="url(#glowG)"/>')
         + pin("sAyu", *AYU, f'<g transform="translate(150,-90)"><g id="sAyuS">{seal("sAyuIn", "แตก", 74, "× 2 ครั้ง")}</g></g>')
         + "".join(pin(f"{i}p", *c, f'<g id="{i}w" opacity="0"><path d="M0,0 L{dx},{dy}" stroke="{SEAL}" stroke-width="4" stroke-dasharray="10 8"/>'
                                    f'<g transform="translate({dx},{dy})">{seal(i, n, 64, nm)}</g></g>') for i, c, (dx, dy), n, nm in HSTAMPS))
# 1 มองโกล -> พุกาม, สามพี่น้องตั้งปินยา/สะกาย
OV[1] = (pin("cBag", *BAGAN, city("พุกาม", -20, 50, 32)) + glow("g1", BAGAN, K["mongol"] + 0.9)
         + arrow("a1", [(97.6, 25.6), (96.6, 24.0), (95.6, 22.4), BAGAN], "#4a3a2a", K["mongol"], 1.0)
         + label("l1m", 97.0, 24.6, "มองโกล", K["mongol"] + 0.2, "#fff7e6", "#4a3a2a", 34, 80, 0)
         + label("l1b", *BAGAN, "พุกามล่ม", K["mongol"] + 1.0, "#fff7e6", SEAL, 32, -40, 90)
         + pin("cPin", *PINYA, f'<g style="opacity:0" data-t="{K["bro"] + 0.3}" data-k="pop">{city("ปินยา", 70, 44, 30)}</g>')
         + pin("cSag", *SAGA, f'<g style="opacity:0" data-t="{K["bro"] + 0.6}" data-k="pop">{city("สะกาย", -80, -20, 30)}</g>')
         + mseal("ms1", PINYA, (250, 60), "1", "ไทใหญ่ครอง", K["grab"], SHAN))
# 2 เมืองยาง -> อังวะ, บุเรงนองยึดคืน
OV[2] = (pin("cMoh", *MOHN, city("เมืองยาง", 0, -34, 32))
         + arrow("a2", [MOHN, (96.2, 23.6), (96.05, 22.4), AVA], SHAN, K["army"] + 0.2, 1.4, 11)
         + glow("g2", AVA, K["smash"])
         + mseal("ms2", AVA, (-260, -60), "2", "ไทใหญ่ ~28 ปี", K["smash"], SHAN)
         + pin("cTou", *TOUN, city("ตองอู", 70, 10, 30))
         + arrow("a2b", [TOUN, (96.2, 20.4), (96.05, 21.5)], BURM, K["bnn"], 1.0, 9)
         + label("l2b", *TOUN, "บุเรงนอง", K["bnn"] + 0.2, "#fff7e6", BURM, 32, 0, 70))
# 3 หงสาวดี: ตองอู + ยะไข่ล้อม, เผา, ทัพอยุธยามาถึง
OV[3] = (pin("cTou3", *TOUN, city("ตองอู", 70, 10, 30)) + pin("cMra", *MRAU, city("ยะไข่ (มรัคอู)", 0, -34, 30))
         + arrow("a3a", [TOUN, (96.5, 18.2), PEGU], BURM, K["siege"], 0.8, 10)
         + arrow("a3b", [MRAU, (94.4, 19.2), (95.6, 17.9), PEGU], ARAK, K["siege"] + 0.3, 1.1, 10)
         + pin("f3", *PEGU, f'<circle style="opacity:0" data-t="{K["burn"]}" data-k="glow" r="110" fill="url(#glowG)"/>')
         + mseal("ms3", PEGU, (240, -120), "3", "ยะไข่เผาเมือง", K["burn"] + 0.4, ARAK)
         + arrow("a3c", [AYU, (99.5, 14.1), (98.4, 15.3), (97.4, 16.6), (96.8, 17.2)], GOLD, K["nare"], 1.4, 9)
         + label("l3a", 98.4, 15.3, "ทัพพระนเรศวร", K["nare"] + 0.3, "#2a1606", GOLD, 32, 0, 60)
         + label("l3x", *PEGU, "เหลือแต่เถ้า", K["ash"], "#fff7e6", "#4a4440", 34, -40, 80))
# 4 มอญ -> อังวะ, อลองพญาจากชเวโบ
OV[4] = (arrow("a4", [PEGU, (96.3, 18.6), (96.1, 20.2), AVA], MON, K["mon"] + 0.2, 1.4, 11)
         + label("l4m", 96.3, 19.4, "มอญ · 12 ปี", K["y12"], "#fff7e6", MON, 32, 120, 0)
         + glow("g4", AVA, K["avab"])
         + mseal("ms4", AVA, (-260, -60), "4", "มอญยึด", K["avab"] + 0.3, MON)
         + pin("cShw", *SHWE, city("ชเวโบ", -80, 10, 30))
         + arrow("a4b", [SHWE, (95.9, 22.2), AVA], BURM, K["alp"], 0.8, 9)
         + label("l4a", *SHWE, "อลองพญา", K["alp"] + 0.2, "#fff7e6", BURM, 32, -170, 120))
# 5 อังกฤษ: ย่างกุ้ง -> มัณฑะเลย์ตามอิรวดี, เนรเทศไปอินเดีย
OV[5] = (pin("cRan", *RANG, city("ย่างกุ้ง", 70, 40, 30))
         + arrow("a5", [RANG, (95.4, 17.6), (95.22, 18.82), (94.93, 20.15), (94.86, 21.17), (95.6, 21.7), MDY], BRIT, K["brit"] + 0.2, 2.0, 11)
         + label("l5b", 95.0, 19.5, "เรือรบอังกฤษ", K["brit"] + 0.5, "#fff7e6", BRIT, 32, -150, 0)
         + mseal("ms5", MDY, (250, -40), "5", "อังกฤษยึด", K["mdy"] + 0.4, BRIT)
         + arrow("a5b", [MDY, (94.6, 22.6), (93.0, 22.9), (92.2, 22.7)], "#2a1606", K["exile"] + 0.2, 1.2, 8)
         + label("l5i", 93.6, 22.9, "← เนรเทศไปอินเดีย", K["exile"] + 0.8, "#fff7e6", INK, 32, 20, 140))
# 6 ครั้งที่ 6?
OV[6] = (pin("g6", *PEGU, f'<circle style="opacity:0" data-t="{K["mon6"]}" data-k="glow" r="80" fill="url(#glowG)"/>')
         + label("l6t", *PEGU, "ตะเบ็งชะเวตี้ถูกปลงพระชนม์", K["tab"], "#fff7e6", INK, 30, 0, 100)
         + pin("ms6p", *PEGU, f'<g transform="translate(230,-120)">{seal("ms6", "6?", 74, "มอญ ~2 ปี", MON, f"style=\"opacity:0\" data-t=\"{K["six"]}\" data-k=\"stamp\"")}</g>'))
# 7 ปิด: 5 ตราสีตามชนชาติ
FST = [("fs1", AVA, (-330, -40), "1", "ไทใหญ่", SHAN), ("fs2", AVA, (-190, -235), "2", "ไทใหญ่", SHAN), ("fs3", PEGU, (250, -30), "3", "ยะไข่", ARAK),
       ("fs4", AVA, (190, -235), "4", "มอญ", MON), ("fs5", AVA, (330, -40), "5", "อังกฤษ", BRIT)]
OV[7] = "".join(pin(f"{i}p", *c, f'<g style="opacity:0" data-t="{SC[7] + 0.3 + k * 0.15}" data-k="fade" data-d="0.05"><path d="M0,0 L{dx},{dy}" stroke="{col}" stroke-width="4" stroke-dasharray="10 8"/></g>'
                                 f'<g transform="translate({dx},{dy})">{seal(i, n, 64, nm, col, f"style=\"opacity:0\" data-t=\"{SC[7] + 0.3 + k * 0.15}\" data-k=\"stamp\"")}</g>')
                for k, (i, c, (dx, dy), n, nm, col) in enumerate(FST))
OVHTML = "".join(f'<g id="ov{i}" style="opacity:{1 if i == 0 else 0}">{OV[i]}</g>' for i in range(N))
DEFS = ('<defs><radialGradient id="burnG"><stop offset="0" stop-color="#1a0a02" stop-opacity=".85"/><stop offset=".55" stop-color="#3a1a06" stop-opacity=".6"/><stop offset="1" stop-color="#3a1a06" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="glowG"><stop offset="0" stop-color="#ff3b1a" stop-opacity=".95"/><stop offset=".5" stop-color="#ff6a1a" stop-opacity=".5"/><stop offset="1" stop-color="#ff6a1a" stop-opacity="0"/></radialGradient></defs>')
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/thai-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">'
           f'{DEFS}{GRID}{RIVERS}{CITIES}{OVHTML}</svg></div>')

# กล้องต่อฉาก (lon, lat, scale); ฉาก 0 มีการเคลื่อนเฉพาะ (CAM0 -> CAM1)
CAM0 = [*P(98.9, 15.2), 1.45]
CAM1 = [*P(96.55, 20.75), 1.0]
FOC = [None, (95.9, 22.7, 1.2), (96.2, 23.25, 1.1), (96.0, 17.6, 1.05), (96.15, 20.6, 0.95), (95.7, 20.3, 0.9), (96.5, 17.6, 1.3), (96.55, 21.2, 0.85)]
CAM = [CAM1] + [[*P(a, b), c] for a, b, c in FOC[1:]]
EMBERS = "".join(f'<div class="em" style="left:{(k * 137) % 1060}px;top:{1900 - (k * 53) % 300}px;width:{6 + k % 3 * 3}px;height:{6 + k % 3 * 3}px"></div>' for k in range(26))
HTAGS = ["พม่าตี<y>อยุธยา</y>แตก <r>2 ครั้ง</r>", '<span class="band">รู้หรือไม่?</span>', "พม่าเสียกรุง <r>5 ครั้ง!</r>"]
TAGS = [None, ("<r>ครั้งที่ 1</r> · ปินยา–สะกาย", "พ.ศ. 1841–1907"), ("<r>ครั้งที่ 2</r> · อังวะ", "พ.ศ. 2070–2098 · ~28 ปี"),
        ("<r>ครั้งที่ 3</r> · หงสาวดี", "พ.ศ. 2142"), ("<r>ครั้งที่ 4</r> · อังวะ", "พ.ศ. 2283–2297"),
        ("<r>ครั้งที่ 5</r> · มัณฑะเลย์", "พ.ศ. 2428 · อาณานิคมถึง 2491"), ("<y>ครั้งที่ 6?</y> · หงสาวดี", "พ.ศ. 2093–2095"),
        ("ใครคือ<r>คู่ปรับตัวจริง?</r>", "ไทใหญ่ · มอญ · ยะไข่ · อังกฤษ")]
tags_html = ("\n".join(f'<div id="h{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(HTAGS))
             + "\n".join(f'<div id="t{i}" class="tag" style="opacity:0">{a}<div class="yr">{b}</div></div>' for i, (a, b) in list(enumerate(TAGS))[1:]))
PROG = "".join(f'<div class="pg" id="pg{k}">{k + 1 if k < 5 else "?"}</div>' for k in range(6))
SCENES = "".join(f'<svg class="sc" id="sc{i}" viewBox="0 140 1080 869" width="640" height="515" style="opacity:{1 if i == 0 else 0}">{S[i]}</svg>' for i in range(N))

exec(open(HERE / "js_part.py", encoding="utf-8").read())
TPL = (HERE / "template.html").read_text(encoding="utf-8")
DATA = dict(CAPS=CAPS, TOTAL=TOTAL, SC=SC, SCE=SCE, CAM0=CAM0, CAM=CAM, K=K)
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAPHTML, "%%SCENES%%": SCENES, "%%EMBERS%%": EMBERS, "%%TAGS%%": tags_html, "%%PROG%%": PROG, "%%JS%%": JS,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    TPL = TPL.replace(k, v)
(V / "index.html").write_text(TPL, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที")
