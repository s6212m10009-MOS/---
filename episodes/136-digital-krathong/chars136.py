"""ep.136: ตัวละครลอยกระทง (จิบิหัวโต rig เดียวกับ chars132/134 ใช้ motion134.js ได้)
aunt ป้าแม่ค้ากระทงใบตอง ผมดอกเลามวย เสื้อลายดอกชมพู ผ้ากันเปื้อน
dad/mom/kid ครอบครัว (พ่อแม่ถือมือถือ) · boatman คนเรือเก็บขยะ เสื้อส้มแถบสะท้อนแสง หมวกแก๊ป ถุงมือ
krathong() กระทงใบตอง · dkrathong() กระทงดิจิทัล (เส้นแสงนีออน)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "134-moken-laboon"))
from chars134 import _body, _head, _stand_legs, _chibi, woman20, man20, host, INK  # noqa: F401
import scenes as sc

SKIN, SKIN2 = sc.SKIN, sc.SKIN2


def krathong(x, y, s=1.0, gid="", flame=True):
    """กระทงใบตอง (ฐานกลม กลีบพับเขียว ดอกดาวเรือง ธูป เทียน) จุดอ้างอิง = ฐานกลางบนผิวน้ำ"""
    petals = "".join(f'<path d="M{dx},-30 L{dx + 16},-74 L{dx + 32},-30Z" fill="#5fae4a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                     for dx in range(-80, 64, 24))
    flowers = "".join(f'<circle cx="{cx}" cy="{cy}" r="15" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                      for cx, cy, c in [(-34, -80, "#ffb31a"), (0, -92, "#ff8a1c"), (34, -80, "#ffb31a"), (-14, -70, "#fff4d6"), (16, -70, "#e0243a")])
    fl = ('<path d="M0,-170 q14,18 0,32 q-14,-14 0,-32Z" fill="#ffd23f" stroke="#ff8a1c" stroke-width="3"/>'
          '<circle cx="0" cy="-150" r="24" fill="#ffd23f" opacity=".35"/>') if flame else ""
    return (f'<g {gid} transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="96" ry="22" fill="#000" opacity=".18"/>'
            f'<path d="M-96,-30 Q-96,6 0,8 Q96,6 96,-30Z" fill="#3f8a3a" stroke="{INK}" stroke-width="5"/>{petals}'
            f'<path d="M-90,-30 H90" stroke="#2f6a2a" stroke-width="6"/>{flowers}'
            f'<path d="M-22,-86 L-30,-150 M22,-86 L30,-150" stroke="#b8402a" stroke-width="4"/>'
            f'<rect x="-7" y="-138" width="14" height="50" rx="3" fill="#fff8e6" stroke="{INK}" stroke-width="3"/>{fl}</g>')


def dkrathong(x, y, s=1.0, col="#4cf0ff", gid=""):
    """กระทงดิจิทัล: เส้นแสงนีออนลายเส้นเดียว (ไม่มีวัตถุจริง)"""
    petals = "".join(f'<path d="M{dx},-30 L{dx + 16},-74 L{dx + 32},-30" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
                     for dx in range(-80, 64, 24))
    return (f'<g {gid} transform="translate({x},{y}) scale({s})" filter="url(#neon)">'
            f'<path d="M-96,-30 Q-96,6 0,8 Q96,6 96,-30Z" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="7"/>{petals}'
            f'<circle cx="0" cy="-86" r="20" fill="none" stroke="#fff" stroke-width="5"/>'
            f'<path d="M0,-150 q12,16 0,28 q-12,-12 0,-28Z" fill="#fff"/></g>')


def _add_to_hand(arm_r, prop):
    """ใส่ของในมือขวา (ก่อนปิด </g> ของ {p}-ar)"""
    return arm_r[:-4] + prop + "</g>"


def aunt(p, x, y, s=1.0, stand=True):
    skin, skin2 = "#d9a37a", "#bf8a62"
    torso, arm_l, arm_r = _body(p, skin, "#e85d8a", "#c9406e")
    torso += "".join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#ffd6e4" stroke="{INK}" stroke-width="2"/>' for cx, cy in [(-70, -190), (-20, -150), (40, -200), (76, -130), (-60, -90), (10, -100)])
    torso += f'<path d="M-70,-150 H70 L80,-6 H-80Z" fill="#f4ead2" stroke="{INK}" stroke-width="4"/><path d="M-70,-150 Q0,-176 70,-150" stroke="#f4ead2" stroke-width="6" fill="none"/>'
    hair_b = '<circle cx="0" cy="-430" r="34" fill="#8a837c" stroke="#3a2a22" stroke-width="3"/>'
    hair_f = ('<path d="M-76,-332 Q-84,-424 0,-426 Q84,-424 76,-332 Q70,-372 40,-388 Q0,-370 -40,-388 Q-70,-372 -76,-332Z" fill="#8a837c" stroke="#3a2a22" stroke-width="3"/>'
              '<path d="M-30,-410 Q-50,-392 -62,-356 M24,-412 Q46,-396 58,-366" stroke="#d8d2ca" stroke-width="7" fill="none" stroke-linecap="round"/>'
              '<path d="M-76,-332 Q-82,-300 -70,-286 L-66,-344Z M76,-332 Q82,-300 70,-286 L66,-344Z" fill="#8a837c"/>')
    lines = '<path d="M-58,-312 q8,6 16,0 M42,-312 q8,6 16,0" stroke="#a8714a" stroke-width="3" fill="none"/>'
    head = _head(p, skin, skin2, hair_b, hair_f, "#6a625c", lines)
    legs = _stand_legs(p, "#3a5a8a", "#6b3b2a", "#a86a4a", 30)
    skirt = '<path d="M-122,-40 H122 L128,120 H-128Z" fill="#3a5a8a" stroke="#3a2a22" stroke-width="4"/><path d="M-124,40 H124 M-126,80 H126" stroke="#f2c43a" stroke-width="6"/>'
    return _chibi(p, x, y, s, legs + skirt, torso, arm_l, head, arm_r)


def kid(p, x, y, s=1.0, stand=True, hold=False):
    skin, skin2 = SKIN, SKIN2
    torso, arm_l, arm_r = _body(p, skin, "#ffd23f", "#e0b020")
    torso += f'<circle cx="0" cy="-140" r="24" fill="#ff7a59" stroke="{INK}" stroke-width="3"/>'  # ลายดาวบนเสื้อ
    hair_f = ('<path d="M-76,-332 Q-86,-428 0,-430 Q86,-428 76,-332 Q66,-370 40,-380 Q0,-362 -40,-380 Q-66,-370 -76,-332Z" fill="#241c1a" stroke="#3a2a22" stroke-width="3"/>'
              '<circle cx="-76" cy="-380" r="26" fill="#241c1a" stroke="#3a2a22" stroke-width="3"/><circle cx="76" cy="-380" r="26" fill="#241c1a" stroke="#3a2a22" stroke-width="3"/>'
              '<circle cx="-62" cy="-394" r="8" fill="#ff4f8a"/><circle cx="62" cy="-394" r="8" fill="#ff4f8a"/>')
    head = _head(p, skin, skin2, "", hair_f, "#241c1a")
    legs = _stand_legs(p, skin, "#ff4f8a", "#fff", 28)
    skirt = '<path d="M-118,-40 H118 L126,50 H-126Z" fill="#ff7aa8" stroke="#3a2a22" stroke-width="4"/>'
    if hold:
        arm_r = _add_to_hand(arm_r, krathong(96, -60, 0.8, flame=True))
    return _chibi(p, x, y, s, legs + skirt, torso, arm_l, head, arm_r)


def dad(p, x, y, s=1.0, stand=True):
    return man20(p, x, y, s, stand, hood=("#4a8fd8", "#336fb2"), legc="#3a3a46")


def mom(p, x, y, s=1.0, stand=True):
    return woman20(p, x, y, s, stand)


def boatman(p, x, y, s=1.0, stand=True):
    skin, skin2 = "#b27a52", "#94603c"
    torso, arm_l, arm_r = _body(p, skin, "#ff7a1c", "#d95a0a")
    torso += f'<path d="M-116,-120 H116 M-116,-80 H116" stroke="#e8f04a" stroke-width="14"/><path d="M-116,-120 H116 M-116,-80 H116" stroke="#c0c0c0" stroke-width="4" opacity=".6"/>'
    arm_l = arm_l.replace(f'fill="{skin}" stroke="{INK}" stroke-width="3"/>', f'fill="#2f7a4a" stroke="{INK}" stroke-width="3"/>')  # ถุงมือ
    hair_f = ('<path d="M-76,-340 Q-80,-430 0,-432 Q80,-430 76,-340 L94,-334 Q100,-316 70,-326 L-76,-326Z" fill="#2f5a8a" stroke="#3a2a22" stroke-width="4"/>'
              '<path d="M-60,-372 Q0,-396 60,-372" stroke="#ffffff" stroke-width="5" fill="none" opacity=".5"/>')
    head = _head(p, skin, skin2, "", hair_f, "#241c1a", '<path d="M-24,-292 Q0,-298 24,-292" stroke="#3a2a22" stroke-width="5" fill="none" stroke-linecap="round" opacity=".5"/>')
    legs = _stand_legs(p, "#2f3a4c", "#2f2f2f", "#555", 32)
    return _chibi(p, x, y, s, legs, torso, arm_l, head, arm_r)


if __name__ == "__main__":
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 760"><rect width="1500" height="760" fill="#e9f3ff"/>'
           f'{aunt("a", 160, 650, 0.8)}{dad("d", 420, 650, 0.8)}{mom("m", 660, 650, 0.8)}{kid("k", 860, 650, 0.62, hold=True)}'
           f'{boatman("b", 1080, 650, 0.8)}{krathong(1300, 600, 1.0)}'
           '<rect x="1220" y="620" width="260" height="140" fill="#0b1630"/><defs><filter id="neon"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
           f'{dkrathong(1350, 740, .9)}</svg>')
    open(os.path.join(HERE, "chars136-preview.svg"), "w", encoding="utf-8").write(svg)
    print("ok")
