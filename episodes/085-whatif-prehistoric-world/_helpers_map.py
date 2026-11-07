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

