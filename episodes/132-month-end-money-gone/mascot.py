"""มาสคอตช่อง "เล่าไม่รู้บ้าง...รู้บ้าง" — น้อง "รู้บ้าง" นกฮูกจิบิ (เดินได้ ขยับได้)
ไฟล์นี้สร้าง SVG; โมชันอยู่ที่ mascot.js (id: {p}-root {p}-bob {p}-ll {p}-lr {p}-wl {p}-wr {p}-eyes {p}-pup {p}-jaw {p}-tuft)
เท้าอยู่ที่ y=0 กึ่งกลาง x=0 ความสูงรวม ~330 หันหน้าตรง (พลิกซ้าย/ขวาด้วย scaleX ที่ {p}-root)"""
import os

INK = "#3a2a22"
BODY, BODY2, BELLY, BEAK, SCARF = "#c8843c", "#a8672a", "#fff0cf", "#ffb21f", "#1fa58a"
SW = 6  # เส้นหนาแบบสารไทย


def _leg(p, side, x):
    return (f'<g id="{p}-l{side}"><path d="M{x},-70 V-14" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M{x},-70 V-14" stroke="{BEAK}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{x - 26},0 Q{x},-30 {x + 26},0 Z" fill="{BEAK}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/></g>')


def _wing(p, side, x, rot):
    sx = -1 if side == "l" else 1
    return (f'<g id="{p}-w{side}" transform="translate({x},-175)"><g transform="rotate({rot * sx})">'
            f'<path d="M0,0 Q{sx * 52},4 {sx * 46},64 Q{sx * 18},80 {sx * 6},40Z" fill="{BODY2}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M{sx * 14},40 q{sx * 12},12 {sx * 22},4 M{sx * 10},22 q{sx * 14},8 {sx * 26},0" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>')


def mascot(p, x, y, s=1.0):
    body = (f'<path d="M-98,-120 Q-110,-250 0,-262 Q110,-250 98,-120 Q90,-60 0,-58 Q-90,-60 -98,-120Z" fill="{BODY}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-118" rx="58" ry="52" fill="{BELLY}" stroke="{INK}" stroke-width="4"/>'
            + "".join(f'<path d="M{dx},{dy} q10,10 20,0" stroke="{BODY2}" stroke-width="4" fill="none" stroke-linecap="round"/>' for dx, dy in [(-30, -140), (6, -150), (-12, -118), (22, -122), (-34, -96), (8, -92)]))
    scarf = (f'<path d="M-90,-232 Q0,-196 90,-232 L84,-200 Q0,-168 -84,-200Z" fill="{SCARF}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
             f'<path d="M50,-196 L74,-150 L48,-146 L36,-188Z" fill="{SCARF}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    tufts = (f'<g id="{p}-tuft"><path d="M-62,-308 Q-84,-362 -40,-346 Q-52,-326 -34,-312Z" fill="{BODY2}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
             f'<path d="M62,-308 Q84,-362 40,-346 Q52,-326 34,-312Z" fill="{BODY2}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/></g>')
    face = (f'<path d="M-104,-300 Q-110,-352 0,-352 Q110,-352 104,-300 Q100,-242 0,-238 Q-100,-242 -104,-300Z" fill="{BODY}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<ellipse cx="-44" cy="-298" rx="46" ry="48" fill="{BELLY}" stroke="{INK}" stroke-width="5"/><ellipse cx="44" cy="-298" rx="46" ry="48" fill="{BELLY}" stroke="{INK}" stroke-width="5"/>'
            f'<g id="{p}-eyes"><circle cx="-44" cy="-298" r="26" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="44" cy="-298" r="26" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            f'<g id="{p}-pup"><circle cx="-40" cy="-296" r="15" fill="#2a1c14"/><circle cx="48" cy="-296" r="15" fill="#2a1c14"/>'
            f'<circle cx="-35" cy="-303" r="5.5" fill="#fff"/><circle cx="53" cy="-303" r="5.5" fill="#fff"/></g></g>'
            f'<ellipse cx="-86" cy="-262" rx="14" ry="9" fill="#ef7a68" opacity=".55"/><ellipse cx="86" cy="-262" rx="14" ry="9" fill="#ef7a68" opacity=".55"/>'
            f'<path d="M-12,-278 L12,-278 L0,-252Z" fill="{BEAK}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<g id="{p}-jaw"><path d="M-10,-254 Q0,-240 10,-254Z" fill="#ff9a1f" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>')
    inner = (_leg(p, "l", -34) + _leg(p, "r", 34) + _wing(p, "l", -90, 8) + f'<g id="{p}-bob">{body}{scarf}{tufts}{face}</g>' + _wing(p, "r", 90, 8))
    return f'<g id="{p}" transform="translate({x},{y}) scale({s})"><g id="{p}-root" stroke-linejoin="round">{inner}</g></g>'


if __name__ == "__main__":
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-160 -400 320 440"><rect x="-160" y="-400" width="320" height="440" fill="#e9f3ff"/>'
           + mascot("k", 0, 0, 1) + "</svg>")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mascot-preview.svg"), "w", encoding="utf-8").write(svg)
    print("ok")
