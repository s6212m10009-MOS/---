# ตัวช่วยตัวละคร/ฉาก/แผนที่ ยกมาจาก ep.077 build.py
exec((HERE / "_helpers_chars.py").read_text(encoding="utf-8"))

# ---------- ตัวละคร ----------
def lanna(p, x, y, s, face="o", extra="", left=""):
    return chibi(p, x, y, s, top="#1f2a44", pants="#1f2a44", style="long", hat="turban", belt="#c0392b", face=face, extra=extra, left=left)
def villager(p, x, y, s, top, face="o", extra="", pants="#3a2a1a", style="long"):
    return chibi(p, x, y, s, top=top, pants=pants, style=style, hat="", belt="#8a5a2a", face=face, extra=extra)
def prince(p, x, y, s, face="smile"):
    return chibi(p, x, y, s, top="#f1c40f", sash="#c0392b", pants="#8e2a2a", style="sarong", hat="crown", belt="#c0392b", face=face)
BASKET = '<g transform="translate(70,-70)"><path d="M-40,-50 H40 L30,10 H-30Z" fill="#c9a24a" stroke="#14202e" stroke-width="5"/><path d="M-36,-30 H36 M-32,-10 H32" stroke="#8a6a2a" stroke-width="4"/><circle cx="-14" cy="-58" r="14" fill="#e74c3c"/><circle cx="12" cy="-60" r="14" fill="#f39c12"/></g>'
HOE = '<path d="M70,-82 L110,-250" stroke="#7a4a1a" stroke-width="10" stroke-linecap="round"/><path d="M96,-250 L150,-232 L140,-210 L104,-226Z" fill="#9aa4ac" stroke="#14202e" stroke-width="4"/>'
SPEAR = '<path d="M74,-200 L64,40" stroke="#5a3a1a" stroke-width="8"/><path d="M74,-200 l-12,30 l24,0Z" fill="#cfd6dc" stroke="#14202e" stroke-width="3"/>'
POINT_UP = '<path d="M70,-82 L90,-170" stroke="#14202e" stroke-width="12" stroke-linecap="round"/>'
def horse(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g class="hz"><ellipse cx="0" cy="-150" rx="140" ry="56" fill="#8a5a2a" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M100,-180 L170,-290 L230,-276 L222,-246 L170,-228 L140,-150Z" fill="#8a5a2a" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M170,-290 Q150,-250 120,-200" stroke="#3a2010" stroke-width="16" fill="none"/><circle cx="200" cy="-268" r="6" fill="{INK}"/>'
            f'<path d="M-130,-170 Q-210,-150 -200,-80" stroke="#3a2010" stroke-width="18" fill="none" stroke-linecap="round"/>'
            + "".join(f'<rect x="{lx}" y="-112" width="24" height="112" rx="9" fill="#7a4a1a" stroke="{INK}" stroke-width="5"/>' for lx in (-110, -64, 56, 96))
            + f'<path d="M-60,-200 Q0,-216 60,-200 L50,-140 H-50Z" fill="#c0392b" stroke="{INK}" stroke-width="5"/></g></g>')
def tree(x, y, s=1.0, col="#1e5a32"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-12,0 V-120 H12 V0Z" fill="#5a3a1a" stroke="{INK}" stroke-width="4"/>'
            f'<circle cy="-170" r="90" fill="{col}" stroke="{INK}" stroke-width="5"/><circle cx="-60" cy="-120" r="60" fill="{col}" stroke="{INK}" stroke-width="5"/><circle cx="60" cy="-120" r="60" fill="{col}" stroke="{INK}" stroke-width="5"/></g>')
def palm(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-10,0 Q-20,-200 0,-420 L16,-420 Q0,-200 12,0Z" fill="#8a6a3a" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M8,-420 Q{dx * .6:.0f},{-470 - abs(dx) * .1:.0f} {dx},{-400 + abs(dx) * .3:.0f}" stroke="#2e7a3a" stroke-width="22" fill="none" stroke-linecap="round"/>' for dx in (-150, -90, 90, 150, -30, 40))
            + '</g>')
def lroof(x, y, s=1.0, col="#7a3a1a"):  # หลังคาล้านนา
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-120" width="240" height="120" fill="#d9b779" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-160,-110 L-80,-200 L80,-200 L160,-110Z" fill="{col}" stroke="{INK}" stroke-width="6"/><path d="M-110,-190 L0,-270 L110,-190Z" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M0,-270 q-6,-40 10,-62" stroke="{GOLD}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M-160,-110 q-26,-24 -14,-54 M160,-110 q26,-24 14,-54" stroke="{GOLD}" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
def chedi(x, y, s=1.0, col="#e0b048"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,0 V-50 H80 V0Z M-60,-50 V-90 H60 V-50Z" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-50,-90 Q-56,-190 0,-230 Q56,-190 50,-90Z" fill="{col}" stroke="{INK}" stroke-width="5"/><path d="M0,-230 L-10,-330 L10,-330Z M0,-330 V-370" fill="{col}" stroke="{INK}" stroke-width="5"/></g>')
def flame(i, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g {f"id=\"{i}\"" if i else ""} class="fl">'
            f'<path d="M0,0 C-60,-10 -70,-90 -20,-150 C-24,-100 0,-90 4,-120 C20,-80 70,-70 40,-10 Z" fill="#ff7a1a" stroke="#7a2a06" stroke-width="4"/>'
            f'<path d="M0,-6 C-30,-14 -34,-60 -8,-92 C-6,-64 14,-60 16,-80 C30,-50 36,-30 18,-8 Z" fill="#ffd23f"/></g></g>')
def sky(i, a, b, c):
    return (f'<defs><linearGradient id="sky{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>'
            f'<rect y="100" width="1080" height="1000" fill="url(#sky{i})"/>')
def bubble(i, x, y, txt, fs=110, col="#ffd23f"):
    return f'<g transform="translate({x},{y})"><g id="{i}" style="opacity:0"><text text-anchor="middle" font-size="{fs}" font-weight="800" fill="{col}" stroke="#08201a" stroke-width="10" paint-order="stroke">{txt}</text></g></g>'
def stars(n=26, seed=0):
    return "".join(f'<circle class="tw" cx="{(k * 151 + seed) % 1080}" cy="{160 + (k * 67 + seed) % 360}" r="{2 + k % 3}" fill="#fff8d8"/>' for k in range(n))
MOON = '<circle cx="220" cy="300" r="140" fill="url(#moonG)"/><circle cx="220" cy="300" r="56" fill="#fff6d0"/>'
MOONDEF = '<defs><radialGradient id="moonG"><stop offset="0" stop-color="#fff8d8"/><stop offset=".6" stop-color="#fff2b0" stop-opacity=".5"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></radialGradient></defs>'
def naga_head_svg(i, x, y, s=1.0, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx},{s})"><g id="{i}">'
            f'<path d="M-60,260 C-80,140 -20,40 50,0 C110,-30 170,0 180,60 L200,260Z" fill="{NAGA}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-30,260 C-40,160 0,80 50,40" stroke="{NAGA_B}" stroke-width="22" fill="none" opacity=".8"/>'
            f'<path d="M0,20 q-30,-90 20,-150 q0,60 30,70 q10,-70 60,-90 q-16,60 10,90 q40,-50 90,-40 q-50,40 -50,90" fill="{GOLD}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M20,40 Q-10,0 -40,10 Q-80,30 -50,60 Q-20,70 20,60Z" fill="{NAGA}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-38,52 l8,22 l8,-20 M-14,58 l6,18 l8,-18" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<g class="neye"><ellipse cx="50" cy="30" rx="20" ry="14" fill="#ffe066" stroke="{INK}" stroke-width="5"/><ellipse cx="52" cy="30" rx="5" ry="12" fill="#14202e"/></g>'
            + "".join(f'<path d="M{80 + (k % 3) * 30},{100 + (k // 3) * 46} q14,-18 28,0" stroke="{NAGA_D}" stroke-width="5" fill="none"/>' for k in range(9))
            + '</g></g>')

# ---------- แผนที่ ----------
TX0, TY0, TZ, TW, TH = map(int, (V / "assets" / "north-map-origin.txt").read_text().split())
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
    return (f'<circle r="8" fill="{INK}"/><circle r="14" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<text x="{dx}" y="{dy}" text-anchor="middle" font-size="{fs}" font-weight="600" fill="{INK}" stroke="{PAPER}" stroke-width="7" paint-order="stroke">{txt}</text>')
def seal(i, txt, r=70, sub="", col=SEAL, extra=""):
    return (f'<g id="{i}" {extra}><circle r="{r}" fill="{col}" stroke="#3a0a06" stroke-width="6"/>'
            f'<circle r="{r-12}" fill="none" stroke="#f3c9a8" stroke-width="3" stroke-dasharray="6 5"/>'
            f'<text y="{-6 if sub else 14}" text-anchor="middle" font-size="{r*0.5:.0f}" font-weight="800" fill="#fff3e0">{txt}</text>'
            + (f'<text y="{r*0.42:.0f}" text-anchor="middle" font-size="{r*0.3:.0f}" font-weight="600" fill="#fff3e0">{sub}</text>' if sub else "") + '</g>')
def arrow(i, pts, col, t, d=1.0, w=10, dash=""):
    (x1, y1), (x2, y2) = P(*pts[-2]), P(*pts[-1]); ang = _m.degrees(_m.atan2(y2 - y1, x2 - x1))
    return (ink(i, pts, col, w, 1, "", f'data-t="{t}" data-k="draw" data-d="{d}"')
            + pin(i + "h", *pts[-1], f'<g transform="rotate({ang:.1f})"><path style="opacity:0" data-t="{t + d - 0.05}" data-k="fade" data-d="0.1" d="M10,0 L-26,-20 L-18,0 L-26,20Z" fill="{col}" stroke="#10140a" stroke-width="3"/></g>'))
def label(i, lon, lat, txt, t, col="#f6fff2", bg=INK, fs=36, dx=0, dy=0):
    w = len(txt) * fs * 0.6 + 36
    return pin(i, lon, lat, f'<g transform="translate({dx},{dy})"><g style="opacity:0" data-t="{t}" data-k="pop"><rect x="{-w/2}" y="{-fs*0.85}" width="{w}" height="{fs*1.45}" rx="10" fill="{bg}" stroke="{GOLD}" stroke-width="3"/>'
                          f'<text y="{fs*0.3:.0f}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{col}">{txt}</text></g></g>')

YONOK = (99.97, 20.20)
MEKONG = [(99.95, 20.62), (100.03, 20.45), (100.08, 20.36), (100.10, 20.27), (100.18, 20.20), (100.30, 20.21), (100.41, 20.27), (100.55, 20.20), (100.70, 20.05)]
KOK = [(99.45, 19.98), (99.65, 19.95), (99.83, 19.92), (99.97, 19.98), (100.08, 20.06), (100.18, 20.17)]
GRID = "".join(ink(f"g{k}", [(lon / 2, 18.0), (lon / 2, 22.6)], INK, 1.5, .35, "0.004 0.006") for k, lon in enumerate(range(196, 204))) + \
       "".join(ink(f"h{k}", [(97.7, lat / 2), (102.0, lat / 2)], INK, 1.5, .35, "0.004 0.006") for k, lat in enumerate(range(36, 46)))
RIVERS = ink("rvM", MEKONG, "#1d4a6a", 7, .7) + ink("rvK", KOK, "#1d4a6a", 5, .6)
CITIES = pin("cCR", 99.83, 19.91, city("เชียงราย", -130, 12, 32)) + pin("lblM", 100.62, 20.36, f'<text text-anchor="middle" font-size="30" font-weight="600" fill="#123a5a" font-style="italic" stroke="{PAPER}" stroke-width="6" paint-order="stroke" transform="rotate(-18)">แม่น้ำโขง</text>')
def stup(x, y, s=1):
    return f'<path transform="translate({x},{y}) scale({s})" d="M-16,0 L-16,-18 Q-16,-30 -6,-34 L0,-64 L6,-34 Q16,-30 16,-18 L16,0Z" fill="#c9a24a" stroke="{INK}" stroke-width="3"/>'
def city_in(i, extra=""):
    return (f'<g id="{i}" {extra}><circle r="150" fill="#d9c08a" stroke="{INK}" stroke-width="6"/>'
            f'<circle r="168" fill="none" stroke="#1d4a6a" stroke-width="10" opacity=".8"/>'
            f'<circle r="132" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"/>'
            + "".join(f'<rect x="{(k % 5) * 44 - 100}" y="{(k // 5) * 40 - 70}" width="24" height="18" fill="#8a5a2a" stroke="{INK}" stroke-width="2"/>' for k in range(20) if k not in (7, 12))
            + stup(-10, 40, 1.3) + stup(50, -10, .9) + stup(-70, 10, .9) + '</g>')
def spiral(r0=330, r1=250, turns=1.8, start=-_m.pi / 2):
    pts = []
    for k in range(121):
        a = start + k / 120 * turns * 2 * _m.pi
        r = r0 - k / 120 * (r0 - r1)
        pts.append((r * _m.cos(a), r * _m.sin(a) * 0.86))
    return pts
def naga_map(p, pts):
    d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    hx, hy = pts[-1]; ang = _m.degrees(_m.atan2(pts[-1][1] - pts[-3][1], pts[-1][0] - pts[-3][0]))
    return (f'<g id="{p}G"><path id="{p}bO" class="nbody" d="{d}" pathLength="1" fill="none" stroke="{INK}" stroke-width="54" stroke-linecap="round"/>'
            f'<path id="{p}b" class="nbody" d="{d}" pathLength="1" fill="none" stroke="{NAGA}" stroke-width="42" stroke-linecap="round"/>'
            f'<path id="{p}bS" d="{d}" pathLength="1" fill="none" stroke="#e8b23a" stroke-width="10" stroke-linecap="round" stroke-dasharray="0.006 0.01" opacity="0"/>'
            f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({ang:.0f})"><g id="{p}h" style="opacity:0">'
            f'<path d="M-20,-34 Q60,-60 104,-14 Q118,0 104,14 Q60,60 -20,34Z" fill="{NAGA}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-10,-30 q-10,-60 34,-84 q-4,40 20,50 q10,-44 50,-52 q-14,40 6,60" fill="#e8b23a" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="52" cy="-14" r="11" fill="#ffe066" stroke="{INK}" stroke-width="4"/><ellipse cx="54" cy="-14" rx="3" ry="8" fill="#14202e"/>'
            f'<circle class="eyeglow" cx="52" cy="-14" r="34" fill="url(#eyeG)" opacity="0"/>'
            f'<path d="M100,-4 l18,-8 M100,4 l18,8" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/></g></g></g>')
LAKE = ('<g id="lakeG" opacity="0"><path d="M-190,-20 C-200,-120 -60,-170 40,-150 C160,-130 210,-40 190,40 C170,140 40,180 -60,160 C-160,140 -180,70 -190,-20Z" fill="url(#lakeF)" stroke="#0f3a4a" stroke-width="6"/>'
        + "".join(f'<ellipse class="mrp" rx="{60 + k * 45}" ry="{30 + k * 22}" fill="none" stroke="#d8fff0" stroke-width="5" opacity="0"/>' for k in range(4))
        + f'<text y="230" text-anchor="middle" font-size="40" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="9" paint-order="stroke">หนองน้ำ</text></g>')
CITY0 = city_in("cityG") .replace('</g>', f'<text y="-188" text-anchor="middle" font-size="44" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="9" paint-order="stroke">เวียงโยนก</text></g>', 0)
CITY0 = city_in("cityG")[:-4] + f'<text y="-188" text-anchor="middle" font-size="44" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="9" paint-order="stroke">เวียงโยนก</text></g>'

