"""ฉากการ์ตูนสมจริง ep.097: ห้องนั่งเล่น + ตัวละครวัย 40+ (หญิง/ชาย) + มือถือจอใหญ่ + ฝั่งมิจฉาชีพ
พิกัดเวที (stage) = viewBox 0 0 1080 760 วางที่ top 320 ของจอ 1080x1920"""

INK = "#3a2a22"
SKIN, SKIN2 = "#f2c9a2", "#dfa57f"
NS = 'style="stroke:none"'


def tx(x, y, s, size, col="#fff", w=800, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{col}" {NS} {extra}>{s}</text>'


# ---------------- ห้องนั่งเล่น ----------------
def room():
    planks = "".join(f'<path d="M0,{620 + k * 36} H1080" stroke="#8a5f3b" stroke-width="3" opacity=".5"/>' for k in range(5))
    seams = "".join(f'<path d="M{(k * 173 + (j % 2) * 90) % 1080},{590 + j * 36} v36" stroke="#8a5f3b" stroke-width="3" opacity=".45"/>' for j in range(5) for k in range(7))
    city = "".join(f'<rect x="{430 + k * 26}" y="{250 - h}" width="22" height="{h + 60}" fill="#3b3f6b" opacity=".85"/>' for k, h in enumerate([40, 80, 55, 110, 70, 95, 45, 60, 85]))
    lights = "".join(f'<rect x="{436 + (k * 37) % 220}" y="{200 + (k * 23) % 70}" width="5" height="7" fill="#ffd77a"/>' for k in range(14))
    return (
        '<defs><linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4e2c2"/><stop offset="1" stop-color="#e2c79c"/></linearGradient>'
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b78c9"/><stop offset=".6" stop-color="#e98f6f"/><stop offset="1" stop-color="#ffc27a"/></linearGradient>'
        '<radialGradient id="lampg"><stop offset="0" stop-color="#fff2c4" stop-opacity=".9"/><stop offset="1" stop-color="#fff2c4" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>'
        '<linearGradient id="sofa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f95a4"/><stop offset="1" stop-color="#4c7181"/></linearGradient>'
        '<clipPath id="stclip"><rect width="1080" height="760"/></clipPath></defs>'
        '<rect width="1080" height="600" fill="url(#wall)"/>'
        '<rect y="520" width="1080" height="80" fill="#d2b183"/><path d="M0,520 H1080" stroke="#b8935f" stroke-width="5"/>'
        # หน้าต่าง + ผ้าม่าน
        f'<rect x="420" y="60" width="250" height="260" fill="url(#sky)"/>{city}{lights}'
        f'<rect x="420" y="60" width="250" height="260" fill="none" stroke="#fffaf0" stroke-width="12"/><path d="M545,60 V320 M420,190 H670" stroke="#fffaf0" stroke-width="8"/>'
        f'<path d="M398,40 Q430,180 404,340 L450,340 Q440,190 462,46Z" fill="#b8475a" stroke="{INK}" stroke-width="3"/>'
        f'<path d="M692,40 Q660,180 686,340 L640,340 Q650,190 628,46Z" fill="#b8475a" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="384" y="30" width="322" height="14" rx="7" fill="#7a5236"/>'
        # รูปครอบครัวบนผนัง
        f'<rect x="70" y="70" width="150" height="120" rx="6" fill="#8a5a3a" stroke="{INK}" stroke-width="3"/><rect x="82" y="82" width="126" height="96" fill="#bfe0ef"/>'
        f'<circle cx="118" cy="130" r="14" fill="{SKIN}"/><rect x="104" y="144" width="28" height="34" rx="10" fill="#c94f7c"/>'
        f'<circle cx="150" cy="126" r="15" fill="{SKIN}"/><rect x="135" y="141" width="30" height="37" rx="10" fill="#3f6fb5"/>'
        f'<circle cx="180" cy="142" r="10" fill="{SKIN}"/><rect x="170" y="152" width="20" height="26" rx="8" fill="#ffd23f"/>'
        # ไฟผนัง
        '<circle cx="300" cy="70" r="150" fill="url(#lampg)"/>'
        f'<path d="M286,40 h28 l14,40 h-56Z" fill="#fff4d6" stroke="{INK}" stroke-width="3"/>'
        # พื้น
        f'<rect y="590" width="1080" height="170" fill="#b07f52"/>{planks}{seams}'
        '<ellipse cx="340" cy="680" rx="330" ry="50" fill="#9c3d4a" opacity=".85"/><ellipse cx="340" cy="680" rx="290" ry="38" fill="none" stroke="#e8c78f" stroke-width="5" opacity=".7"/>'
        # ต้นไม้
        f'<path d="M700,600 l14,-80 h52 l14,80Z" fill="#c26b3c" stroke="{INK}" stroke-width="3"/>'
        + "".join(f'<path d="M740,520 Q{690 + k * 22},{420 - (k % 3) * 30} {700 + k * 20},{380 - (k % 2) * 40}" fill="none" stroke="#3d8a4f" stroke-width="16" stroke-linecap="round"/>' for k in range(5))
    )


def sofa_back():
    return (f'<path d="M40,500 V300 Q40,250 100,250 H580 Q640,250 640,300 V500Z" fill="url(#sofa)" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M340,262 V470" stroke="#3f6372" stroke-width="4" opacity=".6"/>')


def sofa_front():
    return (f'<rect x="60" y="458" width="560" height="56" rx="20" fill="#6f95a4" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="60" y="506" width="560" height="74" rx="8" fill="#4c7181" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="20" y="360" width="80" height="220" rx="30" fill="#5f8696" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="580" y="360" width="80" height="220" rx="30" fill="#5f8696" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="60" y="578" width="18" height="20" fill="#5a3a24"/><rect x="600" y="578" width="18" height="20" fill="#5a3a24"/>')


# ---------------- ตัวละคร (นั่งบนโซฟา) ----------------
def face(p, brows_col, glasses=True):
    eyes = (f'<g id="{p}-eyes"><ellipse cx="-26" cy="-335" rx="13" ry="10" fill="#fff"/><ellipse cx="26" cy="-335" rx="13" ry="10" fill="#fff"/>'
            f'<g id="{p}-pup"><circle cx="-24" cy="-334" r="7" fill="#2b1d14"/><circle cx="28" cy="-334" r="7" fill="#2b1d14"/>'
            f'<circle cx="-22" cy="-337" r="2.4" fill="#fff"/><circle cx="30" cy="-337" r="2.4" fill="#fff"/></g></g>')
    gl = (f'<rect x="-50" y="-352" width="44" height="34" rx="11" fill="#ffffff" fill-opacity=".14" stroke="#6b4530" stroke-width="4"/>'
          f'<rect x="6" y="-352" width="44" height="34" rx="11" fill="#ffffff" fill-opacity=".14" stroke="#6b4530" stroke-width="4"/>'
          f'<path d="M-6,-338 Q0,-344 6,-338 M-50,-340 L-68,-344 M50,-340 L68,-344" stroke="#6b4530" stroke-width="4" fill="none"/>') if glasses else ""
    brows = (f'<g id="{p}-bn"><path d="M-46,-364 Q-28,-374 -10,-366 M10,-366 Q28,-374 46,-364" stroke="{brows_col}" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
             f'<g id="{p}-bw" opacity="0"><path d="M-46,-362 Q-28,-364 -10,-378 M10,-378 Q28,-364 46,-362" stroke="{brows_col}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    mouths = (f'<g id="{p}-mn"><path d="M-18,-283 Q0,-275 18,-283" stroke="#8a3a32" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
              f'<g id="{p}-mw" opacity="0"><path d="M-18,-278 Q0,-290 18,-278" stroke="#8a3a32" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
              f'<g id="{p}-mo" opacity="0"><ellipse cx="0" cy="-281" rx="12" ry="16" fill="#6b2a2a" stroke="#8a3a32" stroke-width="3"/><ellipse cx="0" cy="-272" rx="7" ry="5" fill="#d86a6a"/></g>'
              f'<g id="{p}-md" opacity="0"><path d="M-20,-284 Q-6,-279 8,-282 Q18,-280 22,-266" stroke="#8a3a32" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    return (eyes + gl + brows + mouths
            + f'<path d="M0,-326 Q-7,-306 5,-302" stroke="{SKIN2}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="-42" cy="-302" rx="14" ry="8" fill="#ef8f80" opacity=".45"/><ellipse cx="42" cy="-302" rx="14" ry="8" fill="#ef8f80" opacity=".45"/>'
            + f'<path id="{p}-sweat" opacity="0" d="M62,-372 q10,16 0,24 q-10,-8 0,-24Z" fill="#9fdcff" stroke="#3c8fc2" stroke-width="2"/>')


def hand_phone(p):
    return (f'<g id="{p}-ph"><rect x="22" y="-238" width="50" height="88" rx="9" fill="#1b1d24" stroke="{INK}" stroke-width="3" transform="rotate(-8 47 -194)"/>'
            f'<rect x="28" y="-230" width="38" height="70" rx="5" fill="#4cc3ff" opacity=".85" transform="rotate(-8 47 -194)"/></g>'
            f'<ellipse cx="54" cy="-150" rx="22" ry="17" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>')


def woman(p, x, y, s=1.0):
    torso = (f'<path d="M-112,-10 L-102,-182 Q-98,-228 -40,-238 L40,-238 Q98,-228 102,-182 L112,-10Z" fill="#c94f7c" stroke="{INK}" stroke-width="4"/>'
             + "".join(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#f6c3d5"/>' for cx, cy in [(-70, -180), (-30, -150), (20, -190), (60, -140), (-60, -100), (0, -110), (70, -70), (-20, -60), (40, -40), (-80, -40)])
             + f'<path d="M-36,-238 L0,-196 L36,-238Z" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>')
    arm_l = (f'<path d="M-100,-206 Q-128,-140 -118,-80 L-84,-78 Q-84,-140 -70,-190Z" fill="#c94f7c" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-104,-84 Q-90,-40 -30,-34" stroke="{SKIN}" stroke-width="28" fill="none" stroke-linecap="round"/>'
             f'<path d="M-104,-84 Q-90,-40 -30,-34" stroke="{INK}" stroke-width="3" fill="none" opacity=".25"/>')
    arm_r = (f'<g id="{p}-ar"><path d="M100,-206 Q130,-150 118,-104 L86,-112 Q96,-150 72,-192Z" fill="#c94f7c" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M104,-110 Q96,-138 60,-152" stroke="{SKIN}" stroke-width="28" fill="none" stroke-linecap="round"/>{hand_phone(p)}</g>')
    legs = (f'<path d="M-112,-36 H108 Q132,-36 132,4 V44 H-132 V4 Q-132,-36 -112,-36Z" fill="#3c4a63" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-104" y="40" width="58" height="96" fill="#3c4a63" stroke="{INK}" stroke-width="4"/><rect x="46" y="40" width="58" height="96" fill="#3c4a63" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-112,134 h76 q10,0 10,12 h-86Z M38,134 h76 q10,0 10,12 h-86Z" fill="#6b3b2a" stroke="{INK}" stroke-width="3"/>')
    head = (f'<g id="{p}-head">'
            f'<path d="M-82,-330 Q-94,-428 0,-430 Q94,-428 82,-330 L88,-258 Q62,-246 52,-268 L-52,-268 Q-62,-246 -88,-258Z" fill="#2b2120" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="-22" y="-266" width="44" height="40" fill="{SKIN2}"/>'
            f'<ellipse cx="-70" cy="-322" rx="13" ry="18" fill="{SKIN}" stroke="{INK}" stroke-width="3"/><ellipse cx="70" cy="-322" rx="13" ry="18" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="-71" cy="-300" r="6" fill="#f0c43c" stroke="{INK}" stroke-width="2"/><circle cx="71" cy="-300" r="6" fill="#f0c43c" stroke="{INK}" stroke-width="2"/>'
            f'<ellipse cx="0" cy="-326" rx="70" ry="82" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-74,-336 Q-72,-418 0,-418 Q72,-418 76,-336 Q60,-372 30,-382 Q4,-362 -30,-380 Q-58,-370 -74,-336Z" fill="#2b2120"/>'
            f'<path d="M-18,-412 Q-42,-388 -58,-350" stroke="#a8a29c" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M26,-414 Q50,-396 62,-366" stroke="#a8a29c" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>'
            + face(p, "#2b2120") + '</g>')
    return f'<g id="{p}" transform="translate({x},{y}) scale({s})">{legs}{torso}{arm_l}{head}{arm_r}</g>'


def man(p, x, y, s=1.0):
    torso = (f'<path d="M-118,-10 L-108,-186 Q-104,-230 -44,-240 L44,-240 Q104,-230 108,-186 L118,-10Z" fill="#3f6fb5" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-40,-240 L-6,-200 L-28,-186 L-50,-232Z M40,-240 L6,-200 L28,-186 L50,-232Z" fill="#dfe8f5" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M-6,-200 H6 V-140 H-6Z" fill="#2f568f"/><circle cx="0" cy="-180" r="3" fill="#fff"/><circle cx="0" cy="-158" r="3" fill="#fff"/>'
             f'<rect x="-84" y="-178" width="36" height="6" rx="3" fill="#2f568f"/>')
    arm_l = (f'<path d="M-106,-210 Q-134,-140 -124,-80 L-88,-78 Q-88,-140 -74,-194Z" fill="#3f6fb5" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-108,-84 Q-94,-40 -30,-34" stroke="{SKIN2}" stroke-width="30" fill="none" stroke-linecap="round"/>')
    arm_r = (f'<g id="{p}-ar"><path d="M106,-210 Q136,-150 122,-104 L88,-112 Q98,-150 76,-196Z" fill="#3f6fb5" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M106,-110 Q98,-138 60,-152" stroke="{SKIN2}" stroke-width="30" fill="none" stroke-linecap="round"/>{hand_phone(p)}</g>')
    legs = (f'<path d="M-116,-36 H112 Q136,-36 136,4 V44 H-136 V4 Q-136,-36 -116,-36Z" fill="#5b5148" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-108" y="40" width="62" height="96" fill="#5b5148" stroke="{INK}" stroke-width="4"/><rect x="46" y="40" width="62" height="96" fill="#5b5148" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-116,134 h80 q12,0 12,12 h-92Z M38,134 h80 q12,0 12,12 h-92Z" fill="#2a2a2e" stroke="{INK}" stroke-width="3"/>')
    head = (f'<g id="{p}-head">'
            f'<rect x="-24" y="-268" width="48" height="40" fill="{SKIN2}"/>'
            f'<ellipse cx="-70" cy="-322" rx="13" ry="18" fill="#e9bc93" stroke="{INK}" stroke-width="3"/><ellipse cx="70" cy="-322" rx="13" ry="18" fill="#e9bc93" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-70,-330 Q-72,-250 0,-242 Q72,-250 70,-330 Q72,-412 0,-412 Q-72,-412 -70,-330Z" fill="#e9bc93" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-72,-338 Q-74,-424 0,-424 Q74,-424 72,-338 Q66,-372 40,-390 Q0,-372 -40,-390 Q-66,-372 -72,-338Z" fill="#3b3330"/>'
            f'<path d="M-72,-340 Q-74,-372 -60,-388 L-56,-350Z M72,-340 Q74,-372 60,-388 L56,-350Z" fill="#c9c3bc"/>'
            f'<path d="M-30,-404 Q0,-414 30,-404" stroke="#7a716a" stroke-width="6" fill="none"/>'
            f'<path d="M-30,-296 Q-14,-306 0,-298 Q14,-306 30,-296 Q14,-290 0,-294 Q-14,-290 -30,-296Z" fill="#4a403a"/>'
            + face(p, "#2a2422", glasses=False).replace('cy="-283"', 'cy="-280"').replace("M-18,-283 Q0,-275 18,-283", "M-16,-280 Q0,-274 16,-280")
            + '</g>')
    return f'<g id="{p}" transform="translate({x},{y}) scale({s})">{legs}{torso}{arm_l}{head}{arm_r}</g>'


# ---------------- ฝั่งมิจฉาชีพ ----------------
def crook():
    mon = "".join(f'<rect x="{-118 + k * 84}" y="-96" width="72" height="50" rx="4" fill="#163a5c" stroke="#4cc3ff" stroke-width="2"/>'
                  f'<path d="M{-110 + k * 84},-80 h40 M{-110 + k * 84},-68 h54 M{-110 + k * 84},-56 h30" stroke="#4cc3ff" stroke-width="3" opacity=".7"/>' for k in range(3))
    return (f'<g id="crook" transform="translate(150,190)" opacity="0"><g id="crookin">'
            f'<clipPath id="cclip"><circle r="128"/></clipPath>'
            f'<circle r="134" fill="#e0243a"/><g clip-path="url(#cclip)"><rect x="-140" y="-140" width="280" height="280" fill="#0b111d"/>{mon}'
            f'<path d="M-90,140 Q-90,40 0,34 Q90,40 90,140Z" fill="#23262e" stroke="#000" stroke-width="3"/>'
            f'<path d="M-62,10 Q-66,-74 0,-80 Q66,-74 62,10 Q40,40 0,44 Q-40,40 -62,10Z" fill="#2c3038"/>'
            f'<ellipse cx="0" cy="-10" rx="40" ry="46" fill="#c99a76"/><ellipse cx="0" cy="-10" rx="40" ry="46" fill="#4cc3ff" opacity=".22"/>'
            f'<path d="M-24,-22 l14,4 M24,-22 l-14,4" stroke="#1a1010" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="-16" cy="-12" r="4" fill="#1a1010"/><circle cx="16" cy="-12" r="4" fill="#1a1010"/>'
            f'<path d="M-18,12 Q4,26 22,8" stroke="#1a1010" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<path d="M-46,-14 Q-46,-70 0,-70 Q46,-70 46,-14" stroke="#111" stroke-width="7" fill="none"/>'
            f'<rect x="-54" y="-24" width="16" height="26" rx="6" fill="#111"/><rect x="38" y="-24" width="16" height="26" rx="6" fill="#111"/>'
            f'<path d="M-46,0 Q-40,26 -14,26" stroke="#111" stroke-width="4" fill="none"/><circle cx="-12" cy="26" r="5" fill="#111"/></g>'
            f'<circle r="128" fill="none" stroke="#fff" stroke-width="6"/>'
            f'<g transform="translate(0,138)"><rect x="-92" y="-26" width="184" height="52" rx="26" fill="#e0243a" stroke="#fff" stroke-width="5"/>{tx(0, 14, "มิจฉาชีพ", 34)}</g>'
            f'</g></g>')


# ---------------- มือถือจอใหญ่ ----------------
PX, PY, PW, PH = 700, 30, 340, 700
SW, SH = PW - 28, PH - 28  # จอ


def phone_frame():
    return (f'<g id="bigphone" transform="translate({PX},{PY})">'
            f'<rect x="8" y="14" width="{PW}" height="{PH}" rx="52" fill="#000" opacity=".35"/>'
            f'<rect width="{PW}" height="{PH}" rx="52" fill="#16181e" stroke="#4a4d57" stroke-width="5"/>'
            f'<rect x="-4" y="160" width="6" height="70" rx="3" fill="#4a4d57"/><rect x="{PW - 2}" y="200" width="6" height="110" rx="3" fill="#4a4d57"/>'
            f'<g transform="translate(14,14)"><clipPath id="scrclip"><rect width="{SW}" height="{SH}" rx="40"/></clipPath>'
            f'<g clip-path="url(#scrclip)"><rect width="{SW}" height="{SH}" fill="#0d1018"/>%%SCREENS%%'
            f'<rect x="{SW / 2 - 56}" y="12" width="112" height="30" rx="15" fill="#000"/>'
            + tx(36, 34, "14:32", 20, "#fff", 600, "start")
            + f'<path d="M{SW - 92},34 v-6 M{SW - 86},34 v-10 M{SW - 80},34 v-14 M{SW - 74},34 v-18" stroke="#fff" stroke-width="4"/>'
            + f'<rect x="{SW - 62}" y="18" width="36" height="17" rx="4" fill="none" stroke="#fff" stroke-width="2"/><rect x="{SW - 59}" y="21" width="24" height="11" rx="2" fill="#fff"/>'
            + '</g></g></g>')


def bg(col1, col2):
    return (f'<defs><linearGradient id="g{col1[1:]}{col2[1:]}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col1}"/><stop offset="1" stop-color="{col2}"/></linearGradient></defs>'
            f'<rect width="{SW}" height="{SH}" fill="url(#g{col1[1:]}{col2[1:]})"/>')


def call_screen(name, sub, avatar, col="#3a4a6b", status="สายเรียกเข้า..."):
    cx = SW / 2
    return (bg("#26324d", "#0e1220") + tx(cx, 110, status, 22, "#b9c4dc", 600)
            + f'<g id="%%ID%%-av"><circle cx="{cx}" cy="215" r="68" fill="{col}" stroke="#fff" stroke-opacity=".5" stroke-width="3"/>'
            + f'<g transform="translate({cx},215)">{avatar}</g></g>'
            + tx(cx, 330, name, 32, "#fff") + tx(cx, 368, sub, 20, "#b9c4dc", 600)
            + f'<g transform="translate({cx - 82},{SH - 110})"><circle r="38" fill="#e0243a"/><path d="M-18,4 q18,-14 36,0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" transform="rotate(180)"/></g>'
            + f'<g transform="translate({cx + 82},{SH - 110})"><circle r="38" fill="#1fbf5f"/><path d="M-16,-12 q-2,20 16,28 l8,-8 l-8,-10 l-6,4 q-6,-4 -8,-12 l4,-6 l-8,-8Z" fill="#fff"/></g>'
            + tx(cx - 82, SH - 50, "ปฏิเสธ", 18, "#fff", 600) + tx(cx + 82, SH - 50, "รับสาย", 18, "#fff", 600))


def card(y, h, inner, col="#ffffff", stroke="#e0243a"):
    return (f'<rect x="16" y="{y}" width="{SW - 32}" height="{h}" rx="20" fill="{col}" stroke="{stroke}" stroke-width="4"/>'
            f'<rect x="20" y="{y + h - 2}" width="{SW - 40}" height="6" rx="3" fill="#000" opacity=".15"/>' + inner)


SHIELD = '<path d="M0,-40 L34,-26 Q34,22 0,42 Q-34,22 -34,-26Z" fill="#ffd23f" stroke="#fff" stroke-width="3"/><path d="M0,-18 l6,12 h13 l-10,8 4,13 -13,-8 -13,8 4,-13 -10,-8 h13Z" fill="#1d3a7a"/>'
BOX = '<path d="M-36,-14 L0,-30 L36,-14 V26 L0,42 L-36,26Z" fill="#c8915a" stroke="#fff" stroke-width="3"/><path d="M-36,-14 L0,2 L36,-14 M0,2 V42" stroke="#7a5230" stroke-width="3" fill="none"/>'
HEART = '<path d="M0,26 C-40,-2 -30,-38 0,-18 C30,-38 40,-2 0,26Z" fill="#ff5a7a" stroke="#fff" stroke-width="3"/>'
SHOP = '<path d="M-34,-10 h68 l-6,40 h-56Z" fill="#ff8a1c" stroke="#fff" stroke-width="3"/><path d="M-18,-10 q0,-26 18,-26 q18,0 18,26" stroke="#fff" stroke-width="5" fill="none"/>'
QMARK = '<text x="0" y="22" text-anchor="middle" font-size="64" font-weight="800" fill="#fff" style="stroke:none">?</text>'
BOLT = '<path d="M8,-40 L-22,6 H0 L-8,40 L24,-8 H2Z" fill="#ffd23f" stroke="#fff" stroke-width="3"/>'


def cop_video():
    return (bg("#294a7a", "#152a4a")
            + f'<rect y="0" width="{SW}" height="430" fill="#3a5f96"/><rect x="40" y="70" width="80" height="120" fill="#c9a94a" opacity=".5"/>'
            + f'<path d="M50,430 Q50,300 156,290 Q262,300 262,430Z" fill="#1d2f57" stroke="#0b1428" stroke-width="3"/>'
            + f'<path d="M126,292 L156,330 L186,292" fill="#e9eef5"/><rect x="200" y="330" width="34" height="40" rx="4" fill="#d9b24a"/>'
            + f'<ellipse cx="156" cy="225" rx="54" ry="64" fill="#d8a682" stroke="#0b1428" stroke-width="3"/>'
            + f'<path d="M96,180 Q100,130 156,128 Q212,130 216,180 Z" fill="#1d2f57"/><rect x="88" y="172" width="136" height="18" rx="6" fill="#0d1a35"/>'
            + f'<circle cx="156" cy="150" r="12" fill="#d9b24a"/>'
            + f'<path d="M132,220 h14 M166,220 h14" stroke="#1a1010" stroke-width="5" stroke-linecap="round"/><path d="M140,262 h32" stroke="#6b2a2a" stroke-width="5" stroke-linecap="round"/>'
            + f'<rect x="{SW - 92}" y="60" width="72" height="100" rx="12" fill="#c49a7a" stroke="#fff" stroke-width="3"/>'
            + f'<rect x="0" y="430" width="{SW}" height="{SH - 430}" fill="#0d1018"/>'
            + tx(SW / 2, 470, "วิดีโอคอล · 02:17", 20, "#b9c4dc", 600)
            + f'<g transform="translate({SW / 2},{SH - 110})"><circle r="38" fill="#e0243a"/></g>')


def chat(sender, verified=True):
    return (bg("#e9edf2", "#dfe5ec") + f'<rect width="{SW}" height="104" fill="#2f7d4f"/>'
            + f'<circle cx="54" cy="74" r="22" fill="#ffd23f"/><g transform="translate(54,74) scale(.5)">{BOLT}</g>'
            + tx(90, 82, sender + (" ✔" if verified else ""), 22, "#fff", 800, "start")
            + f'<rect x="16" y="130" width="{SW - 70}" height="100" rx="18" fill="#fff"/>'
            + tx(32, 168, "เรียนลูกค้า การไฟฟ้า", 19, "#222", 600, "start") + tx(32, 202, "คืนเงินประกันมิเตอร์", 19, "#222", 600, "start")
            )


def bank(amount):
    return (bg("#1c2a6b", "#0b1235") + tx(SW / 2, 110, "แอปธนาคาร", 22, "#b9c4dc", 600)
            + f'<rect x="20" y="150" width="{SW - 40}" height="200" rx="22" fill="#2a3b8f" stroke="#6b82ff" stroke-width="2"/>'
            + tx(40, 196, "ยอดเงินคงเหลือ", 20, "#cdd6ff", 600, "start")
            + f'<text id="balance" x="40" y="270" font-size="46" font-weight="800" fill="#fff" style="stroke:none">฿{amount}</text>'
            + tx(40, 320, "xxx-x-x4821-x", 18, "#9fb0ff", 600, "start")
            + "".join(f'<g id="tx{k}" opacity="0"><rect x="20" y="{380 + k * 62}" width="{SW - 40}" height="52" rx="12" fill="#fff" opacity=".08"/>'
                      + tx(36, 413 + k * 62, "โอนออก", 18, "#cdd6ff", 600, "start") + tx(SW - 36, 413 + k * 62, f"-{a}", 20, "#ff6b7a", 800, "end") + '</g>'
                      for k, a in enumerate(["150,000", "200,000", "35,240"])))


def keypad():
    keys = "123456789*0#"
    out = bg("#141826", "#0b0e17") + tx(SW / 2, 100, "ระบบอัตโนมัติ · 00:41", 20, "#b9c4dc", 600)
    for k, c in enumerate(keys):
        x, y = 66 + (k % 3) * 90, 200 + (k // 3) * 96
        hi = c == "9"
        out += (f'<g {"id=k9" if hi else ""} transform="translate({x},{y})"><circle r="38" fill="{"#ffd23f" if hi else "#2a2f40"}"/>'
                + tx(0, 14, c, 38, "#111" if hi else "#fff") + '</g>')
    return out + f'<g transform="translate({SW / 2},{SH - 80})"><circle r="36" fill="#e0243a"/></g>'


def sms():
    return (bg("#f3f4f7", "#e9ebf0") + f'<rect width="{SW}" height="104" fill="#fafafa"/><path d="M0,104 H{SW}" stroke="#ddd" stroke-width="2"/>'
            + f'<circle cx="{SW / 2}" cy="64" r="20" fill="#9aa4b4"/>' + tx(SW / 2, 98, "แจ้งเตือน", 16, "#333", 600)
            + f'<rect x="16" y="130" width="{SW - 60}" height="150" rx="20" fill="#e3e5ea"/>'
            + tx(32, 170, "คุณมีเงินคืนภาษี", 21, "#222", 800, "start") + tx(32, 204, "4,850 บาท", 30, "#1f9d55", 800, "start")
            + tx(32, 240, "รับเงินภายในวันนี้", 19, "#444", 600, "start") + tx(32, 268, "กดลิงก์ด้านล่าง 👇", 19, "#444", 600, "start"))


def form():
    return (bg("#ffffff", "#f1f4f8") + f'<rect width="{SW}" height="104" fill="#1d4e8f"/>' + tx(SW / 2, 82, "รับเงินคืนภาษี", 22, "#fff")
            + tx(24, 150, "เลขบัตรประชาชน", 19, "#333", 600, "start")
            + f'<rect x="20" y="164" width="{SW - 40}" height="56" rx="10" fill="#fff" stroke="#9aa4b4" stroke-width="2"/>'
            + f'<text id="fid" x="34" y="202" font-size="22" font-weight="600" fill="#222" style="stroke:none"></text>'
            + tx(24, 262, "รหัส ATM / รหัสแอปธนาคาร", 19, "#333", 600, "start")
            + f'<rect x="20" y="276" width="{SW - 40}" height="56" rx="10" fill="#fff" stroke="#9aa4b4" stroke-width="2"/>'
            + f'<text id="fpin" x="34" y="316" font-size="30" font-weight="800" fill="#222" style="stroke:none"></text>'
            + f'<rect x="20" y="370" width="{SW - 40}" height="60" rx="30" fill="#1f9d55"/>' + tx(SW / 2, 409, "ยืนยันรับเงิน", 24, "#fff"))


def dialer():
    return (bg("#103a2a", "#07170f") + tx(SW / 2, 110, "กำลังโทร...", 22, "#b9f0cf", 600)
            + f'<circle cx="{SW / 2}" cy="230" r="72" fill="#1f9d55" stroke="#fff" stroke-width="4"/>' + tx(SW / 2, 250, "☎", 60, "#fff")
            + tx(SW / 2, 370, "1441", 72, "#fff") + tx(SW / 2, 410, "สายด่วนแจ้งภัยออนไลน์", 20, "#b9f0cf", 600)
            + f'<g transform="translate({SW / 2},{SH - 100})"><circle r="38" fill="#e0243a"/></g>')


def screens():
    """คืน {(ฉาก, ขั้น): svg} ขั้น a=ตั้งต้น b,c=ป๊อปทับ"""
    S = {}
    # 0 ฮุก: ตำรวจโทรมา -> ฟอกเงิน -> โอนภายในวันนี้
    S[0, "a"] = call_screen("สถานีตำรวจ", "02-xxx-xxxx", SHIELD, "#1d3a7a")
    S[0, "b"] = card(150, 150, tx(SW / 2, 205, "⚠ บัญชีของคุณ", 24, "#e0243a") + tx(SW / 2, 255, "พัวพันฟอกเงิน!", 34, "#111"))
    S[0, "c"] = card(300, 150, tx(SW / 2, 355, "โอนเงินไปตรวจสอบ", 22, "#333", 600)
                     + f'<text id="cd0" x="{SW / 2}" y="415" text-anchor="middle" font-size="40" font-weight="800" fill="#e0243a" style="stroke:none">23:59:59</text>')
    # 1 พัสดุ
    S[1, "a"] = call_screen("ขนส่งพัสดุ", "02-xxx-xxxx", BOX, "#8a5a2e")
    S[1, "b"] = card(120, 270, f'<g transform="translate({SW / 2},230) scale(1.5)">{BOX}<rect x="-14" y="-40" width="28" height="22" rx="4" fill="#fff" stroke="#999" stroke-width="2"/></g>'
                     + tx(SW / 2, 360, "พบยาเสพติด ในชื่อคุณ!", 24, "#e0243a"))
    S[1, "c"] = call_screen("สถานีตำรวจ", "กำลังโอนสาย...", SHIELD, "#1d3a7a", "โอนสายจากขนส่ง")
    # 2 วิดีโอคอลตำรวจ
    S[2, "a"] = cop_video()
    S[2, "b"] = (f'<g transform="translate(150,250) rotate(-6)"><rect x="-110" y="-120" width="220" height="250" rx="6" fill="#fffdf4" stroke="#999" stroke-width="2"/>'
                 + tx(0, -76, "หมายจับ", 34, "#111") + "".join(f'<path d="M-80,{-40 + k * 26} h{160 - (k % 2) * 50}" stroke="#aaa" stroke-width="5"/>' for k in range(5))
                 + f'<circle cx="54" cy="94" r="30" fill="none" stroke="#e0243a" stroke-width="5"/>' + tx(54, 102, "ตรา", 18, "#e0243a") + '</g>')
    S[2, "c"] = card(470, 150, tx(SW / 2, 512, "โอนเข้า บัญชีตรวจสอบ", 22, "#333", 600) + tx(SW / 2, 560, "xxx-x-x5678-x", 30, "#e0243a")
                     + tx(SW / 2, 598, "ภายใน 30 นาที", 20, "#555", 600))
    # 3 ลูกโดนจับ
    S[3, "a"] = call_screen("ลูกชาย", "มือถือ", HEART, "#a83a5a")
    S[3, "b"] = (card(110, 150, "".join(f'<rect class="wv" x="{40 + k * 22}" y="{150}" width="12" height="70" rx="6" fill="#ff5a7a"/>' for k in range(11)))
                 + card(280, 90, tx(SW / 2, 336, "“แม่… ช่วยผมด้วย” 😭", 24, "#111")))
    S[3, "c"] = card(400, 150, tx(SW / 2, 445, "ค่าประกันตัว ด่วน!", 24, "#333") + tx(SW / 2, 505, "50,000 บาท", 42, "#e0243a"))
    # 4 การไฟฟ้า
    S[4, "a"] = chat("การไฟฟ้า")
    S[4, "b"] = (f'<rect x="16" y="250" width="{SW - 70}" height="130" rx="18" fill="#fff"/>' + tx(32, 290, "กดลิงก์เพื่อรับเงิน 👇", 19, "#222", 600, "start")
                 + f'<rect x="32" y="306" width="{SW - 110}" height="56" rx="10" fill="#e8f1ff"/>' + tx(48, 342, "📎 refund-xxx.apk", 20, "#1d4e8f", 800, "start")
                 + f'<rect x="16" y="404" width="{SW - 32}" height="110" rx="18" fill="#222c3a"/>' + tx(SW / 2, 444, "กำลังติดตั้งแอป...", 20, "#fff", 600)
                 + f'<rect x="40" y="466" width="{SW - 80}" height="18" rx="9" fill="#3a465a"/><rect id="inst" x="40" y="466" width="{SW - 80}" height="18" rx="9" fill="#1fbf5f"/>')
    S[4, "c"] = bank("385,240")
    # 5 ร้านค้าออนไลน์
    S[5, "a"] = call_screen("ร้านค้าออนไลน์", "ฝ่ายบริการลูกค้า", SHOP, "#c4561a")
    S[5, "b"] = card(120, 170, tx(SW / 2, 168, "ขออภัย สินค้าชำรุด", 22, "#333", 600) + tx(SW / 2, 222, "คืนเงิน 1,290 ฿", 36, "#1f9d55")
                     + tx(SW / 2, 262, "ภายในวันนี้", 19, "#555", 600), stroke="#1f9d55")
    S[5, "c"] = card(310, 220, tx(SW / 2, 358, "ต้องโอนค่าธรรมเนียมก่อน", 21, "#333", 600) + tx(SW / 2, 418, "300 ฿", 46, "#e0243a")
                     + f'<rect x="60" y="448" width="{SW - 120}" height="56" rx="28" fill="#e0243a"/>' + tx(SW / 2, 486, "โอนเลย", 24, "#fff"))
    # 6 ค่ายมือถือ
    S[6, "a"] = call_screen("ไม่ทราบหมายเลข", "ระบบอัตโนมัติ", QMARK, "#55607a")
    S[6, "b"] = card(150, 170, tx(SW / 2, 200, "⚠ แจ้งจากค่ายมือถือ", 21, "#e0243a") + tx(SW / 2, 250, "เบอร์ของคุณ", 26, "#111")
                     + tx(SW / 2, 292, "จะถูกระงับใน 2 ชม.", 26, "#111"))
    S[6, "c"] = keypad()
    # 7 คืนภาษี
    S[7, "a"] = sms()
    S[7, "b"] = (f'<rect x="16" y="300" width="{SW - 60}" height="70" rx="20" fill="#e3e5ea"/>'
                 + tx(32, 344, "https://xxx-refund.xyz", 19, "#1a5fd0", 600, "start", 'text-decoration="underline"'))
    S[7, "c"] = form()
    # 8 CTA
    S[8, "a"] = dialer()
    return S
