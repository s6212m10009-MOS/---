"""ep.133: นักเตะจิบิ (ชุดแข่ง) + ผู้ตัดสิน + โค้ช — ใช้ id เดียวกับ chars132 (body al ar neck head ll lr eyes pup mn mw mo md bn bw sweat)
เรียก footballer(p, x, y, s, kit, hair, skin, ...) """
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "132-month-end-money-gone"))
from chars132 import _chibi, _face20, host  # noqa
from scenes import INK  # noqa

SKINS = {"l": ("#f6d3b0", "#e2ae88"), "m": ("#d9a577", "#c08a5c"), "d": ("#8a5a3c", "#6e452d")}
KITS = {  # (เสื้อ, เสื้อรอง/ขอบ, กางเกง, ถุงเท้า, รองเท้า)
    "LIV": ("#c8102e", "#f2c230", "#c8102e", "#c8102e", "#111"),
    "MUN": ("#e8472f", "#ffffff", "#ffffff", "#1b1b1b", "#111"),
    "GKL": ("#7fd23a", "#1b1b1b", "#1b1b1b", "#7fd23a", "#111"),   # ผู้รักษาประตูลิเวอร์พูล
    "GKM": ("#6a3fc4", "#f2c230", "#1b1b1b", "#6a3fc4", "#111"),   # ผู้รักษาประตูแมนยู
    "REF": ("#1b1b1b", "#f2c230", "#1b1b1b", "#1b1b1b", "#fff"),
    "SUIT": ("#2d3b57", "#ffffff", "#2d3b57", "#1b1b1b", "#111"),
}


def _legs(p, kit, hw=30):
    top, trim, shorts, socks, boot = KITS[kit]
    def leg(side, cx):
        return (f'<g id="{p}-l{side}">'
                f'<rect x="{cx - hw + 4}" y="20" width="{2 * hw - 8}" height="116" rx="12" fill="{socks}" stroke="{INK}" stroke-width="4"/>'
                f'<rect x="{cx - hw + 4}" y="62" width="{2 * hw - 8}" height="14" fill="{trim}" opacity=".9"/>'
                f'<rect x="{cx - hw - 6}" y="-62" width="{2 * hw + 12}" height="96" rx="16" fill="{shorts}" stroke="{INK}" stroke-width="4"/>'
                f'<path d="M{cx - hw - 6},126 h{2 * hw + 30} q14,0 14,16 h-{2 * hw + 52}Z" fill="{boot}" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M{cx - hw + 6},134 h{2 * hw + 18}" stroke="#fff" stroke-width="4"/></g>')
    return leg("l", -42) + leg("r", 42)


def _head(p, skin, hair, style):
    S, S2 = SKINS[skin]
    base = (f'<g id="{p}-head"><rect x="-24" y="-268" width="48" height="40" fill="{S2}"/>'
            f'<ellipse cx="-70" cy="-322" rx="12" ry="17" fill="{S}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="70" cy="-322" rx="12" ry="17" fill="{S}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-324" rx="68" ry="80" fill="{S}" stroke="{INK}" stroke-width="4"/>')
    if style == "short":
        h = f'<path d="M-76,-332 Q-86,-432 0,-432 Q86,-432 76,-332 Q62,-376 30,-390 Q0,-370 -30,-390 Q-60,-376 -76,-332Z" fill="{hair}" stroke="{INK}" stroke-width="3"/>'
    elif style == "curly":
        h = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{hair}" stroke="{INK}" stroke-width="3"/>' for x, y, r in
                    [(-60, -380, 30), (-24, -410, 34), (24, -412, 34), (60, -380, 30), (0, -392, 30), (-74, -340, 20), (74, -340, 20)])
    elif style == "bald":
        h = f'<path d="M-70,-350 Q-60,-372 -40,-380 M70,-350 Q60,-372 40,-380" stroke="{hair}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    elif style == "long":
        h = (f'<path d="M-80,-330 Q-92,-436 0,-436 Q92,-436 80,-330 L84,-262 Q60,-300 56,-336 Q40,-380 0,-376 Q-40,-380 -56,-336 Q-60,-300 -84,-262Z" fill="{hair}" stroke="{INK}" stroke-width="3"/>')
    elif style == "ref":
        h = f'<path d="M-72,-340 Q-80,-420 0,-424 Q80,-420 72,-340 Q50,-368 0,-366 Q-50,-368 -72,-340Z" fill="{hair}" stroke="{INK}" stroke-width="3"/>'
    else:
        h = ""
    return base + h + _face20(p, hair if style != "bald" else "#3a2a22") + "</g>"


def footballer(p, x, y, s, kit="LIV", hair="#2a1d16", skin="l", style="short", num="", gk=False, suit=False):
    top, trim, shorts, socks, boot = KITS[kit]
    S, S2 = SKINS[skin]
    sleeve = top if not suit else top
    torso = (f'<path d="M-118,-10 L-110,-182 Q-104,-228 -44,-238 L44,-238 Q104,-228 110,-182 L118,-10Z" fill="{top}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-46,-236 Q0,-206 46,-236" stroke="{trim}" stroke-width="12" fill="none" stroke-linecap="round"/>'
             f'<path d="M-118,-40 H118" stroke="{trim}" stroke-width="10" opacity=".8"/>')
    if suit:
        torso += (f'<path d="M-30,-236 L0,-120 L30,-236Z" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M-6,-226 L6,-226 L10,-150 L0,-130 L-10,-150Z" fill="#c8102e" stroke="{INK}" stroke-width="3"/>')
    if num:
        torso += f'<text x="0" y="-110" font-size="84" font-weight="800" text-anchor="middle" fill="{trim}" stroke="{INK}" stroke-width="4" paint-order="stroke" font-family="Kanit">{num}</text>'
    glove = (lambda cx, cy: f'<circle cx="{cx}" cy="{cy}" r="30" fill="#ffd23f" stroke="{INK}" stroke-width="4"/>') if gk else (lambda cx, cy: "")
    arm_l = (f'<path d="M-108,-210 Q-138,-150 -128,-96 L-86,-92 Q-88,-150 -76,-196Z" fill="{sleeve}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-112,-100 Q-100,-40 -40,-30" stroke="{S}" stroke-width="28" fill="none" stroke-linecap="round"/>' + glove(-40, -30))
    arm_r = (f'<g id="{p}-ar"><path d="M108,-210 Q138,-150 126,-96 L88,-100 Q96,-150 76,-196Z" fill="{sleeve}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M110,-100 Q100,-40 40,-30" stroke="{S}" stroke-width="28" fill="none" stroke-linecap="round"/>' + glove(40, -30) + '</g>')
    return _chibi(p, x, y, s, _legs(p, kit), torso, arm_l, _head(p, skin, hair, style), arm_r)


def referee(p, x, y, s):
    return footballer(p, x, y, s, "REF", "#2a1d16", "l", "ref")


def coach(p, x, y, s):
    return footballer(p, x, y, s, "SUIT", "#2a2420", "l", "short", suit=True).replace("#2d3b57", "#2d3b57")


if __name__ == "__main__":
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 700"><rect width="1500" height="700" fill="#2f9a45"/>'
           + footballer("a", 150, 600, 0.9, "LIV", "#2a1d16", "l", "short", "8") + footballer("b", 450, 600, 0.9, "MUN", "#6b3d1e", "m", "curly", "15")
           + footballer("c", 750, 600, 0.9, "GKM", "#2a1d16", "d", "bald", "1", True) + referee("d", 1050, 600, 0.9) + coach("e", 1350, 600, 0.9) + '</svg>')
    open(os.path.join(HERE, "chars133-preview.svg"), "w", encoding="utf-8").write(svg)
    print("ok")
