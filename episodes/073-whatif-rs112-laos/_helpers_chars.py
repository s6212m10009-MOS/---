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

