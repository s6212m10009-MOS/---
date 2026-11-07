"""ep.134: ตัวละครชาวมอแกน (จิบิหัวโต โครงเดียวกับ chars132 ใช้ motion132.js ได้ทันที)
ผู้นำหมู่บ้าน (elder) ผมหงอก เสื้อคอกลมสีคราม ผ้าโสร่ง เท้าเปล่า
ผู้หญิง (woman) ผมดำมวย เสื้อส้มอิฐ ผ้าถุงเขียว · เด็ก (kid) ผมยุ่ง เสื้อกล้ามเหลือง กางเกงสั้น
ไม่ใส่มือถือ ไม่ล้อเลียนชาติพันธุ์ สีผิวแทนธรรมชาติ"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "132-month-end-money-gone"))
sys.path.insert(0, os.path.join(HERE, "..", "110-bank-down-7"))
import scenes as sc
from chars132 import _chibi, _stand_legs, _face20, woman20, man20, host  # noqa: F401  (re-export)

INK = sc.INK


def _face(p, brows, skin, skin2):
    return _face20(p, brows).replace(sc.SKIN2, skin2).replace(sc.SKIN, skin)


def _body(p, skin, shirt, shirt2, sleeve=True):
    """เสื้อคอกลมแขนสั้น (หรือเสื้อกล้ามถ้า sleeve=False) + แขน 2 ข้างไม่มีมือถือ"""
    torso = (f'<path d="M-118,-10 L-110,-184 Q-104,-230 -44,-240 L44,-240 Q104,-230 110,-184 L118,-10Z" fill="{shirt}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-40,-238 Q0,-206 40,-238" fill="{skin}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-118,-40 H118" stroke="{shirt2}" stroke-width="10"/>')
    if not sleeve:
        torso += f'<path d="M-110,-184 Q-96,-150 -70,-232 M110,-184 Q96,-150 70,-232" fill="{skin}" stroke="{INK}" stroke-width="4"/>'
    sl = shirt if sleeve else skin
    arm_l = (f'<path d="M-104,-208 Q-134,-150 -126,-118 L-90,-112 Q-88,-150 -74,-194Z" fill="{sl}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-108,-118 Q-110,-70 -96,-40" stroke="{skin}" stroke-width="27" fill="none" stroke-linecap="round"/>'
             f'<circle cx="-96" cy="-34" r="17" fill="{skin}" stroke="{INK}" stroke-width="3"/>')
    arm_r = (f'<g id="{p}-ar"><path d="M104,-208 Q134,-150 126,-118 L90,-112 Q88,-150 74,-194Z" fill="{sl}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M108,-118 Q110,-70 96,-40" stroke="{skin}" stroke-width="27" fill="none" stroke-linecap="round"/>'
             f'<circle cx="96" cy="-34" r="17" fill="{skin}" stroke="{INK}" stroke-width="3"/></g>')
    return torso, arm_l, arm_r


def _head(p, skin, skin2, hair_back, hair_front, brows, extra=""):
    return (f'<g id="{p}-head">{hair_back}'
            f'<rect x="-24" y="-268" width="48" height="40" fill="{skin2}"/>'
            f'<ellipse cx="-70" cy="-322" rx="12" ry="17" fill="{skin}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="70" cy="-322" rx="12" ry="17" fill="{skin}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-68,-330 Q-70,-250 0,-242 Q70,-250 68,-330 Q70,-410 0,-410 Q-70,-410 -68,-330Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>'
            f'{hair_front}' + _face(p, brows, skin, skin2) + extra + '</g>')


def elder(p, x, y, s=1.0, stand=True):
    skin, skin2 = "#a8714a", "#8c5a38"
    torso, arm_l, arm_r = _body(p, skin, "#3f6e8c", "#2f566e")
    hair_f = ('<path d="M-72,-336 Q-80,-410 0,-414 Q80,-410 72,-336 Q66,-372 44,-382 Q0,-372 -44,-382 Q-66,-372 -72,-336Z" fill="#dcd6cc" stroke="#3a2a22" stroke-width="3"/>'
              '<path d="M-72,-336 Q-78,-312 -66,-300 L-64,-344Z M72,-336 Q78,-312 66,-300 L64,-344Z" fill="#dcd6cc"/>')
    lines = ('<path d="M-30,-384 Q0,-390 30,-384 M-22,-374 Q0,-378 22,-374" stroke="#7a4a2c" stroke-width="3" fill="none" stroke-linecap="round"/>'
             '<path d="M-26,-292 Q0,-300 26,-292" stroke="#e8e2d8" stroke-width="7" fill="none" stroke-linecap="round"/>')  # ริ้วรอย + หนวดขาวบาง
    head = _head(p, skin, skin2, "", hair_f, "#e8e2d8", lines)
    legs = _stand_legs(p, "#7a4e3c", skin, skin2, 32)
    sarong = '<path d="M-124,-40 H124 L118,60 H-118Z" fill="#7a4e3c" stroke="#3a2a22" stroke-width="4"/><path d="M-120,0 H120 M-118,30 H118 M-60,-40 V60 M0,-40 V60 M60,-40 V60" stroke="#9b6a4e" stroke-width="5"/>'
    return _chibi(p, x, y, s, legs + sarong, torso, arm_l, head, arm_r)


def woman(p, x, y, s=1.0, stand=True):
    skin, skin2 = "#b27a52", "#94603c"
    torso, arm_l, arm_r = _body(p, skin, "#d9663a", "#b24e28")
    hair_b = '<circle cx="0" cy="-432" r="34" fill="#1d1614" stroke="#3a2a22" stroke-width="3"/>'  # มวยผม
    hair_f = ('<path d="M-76,-332 Q-84,-424 0,-426 Q84,-424 76,-332 Q70,-372 40,-388 Q0,-370 -40,-388 Q-70,-372 -76,-332Z" fill="#1d1614" stroke="#3a2a22" stroke-width="3"/>'
              '<path d="M-76,-332 Q-82,-300 -70,-286 L-66,-344Z M76,-332 Q82,-300 70,-286 L66,-344Z" fill="#1d1614"/>')
    head = _head(p, skin, skin2, hair_b, hair_f, "#1d1614", '<circle cx="-70" cy="-300" r="6" fill="#ffd23f" stroke="#3a2a22" stroke-width="2"/>')
    legs = _stand_legs(p, "#2f7a6a", skin, skin2, 30)
    skirt = '<path d="M-122,-40 H122 L128,120 H-128Z" fill="#2f7a6a" stroke="#3a2a22" stroke-width="4"/><path d="M-124,40 H124 M-126,80 H126" stroke="#f2c43a" stroke-width="6"/>'
    return _chibi(p, x, y, s, legs + skirt, torso, arm_l, head, arm_r)


def kid(p, x, y, s=1.0, stand=True):
    skin, skin2 = "#a8714a", "#8c5a38"
    torso, arm_l, arm_r = _body(p, skin, "#f2c43a", "#d9a21a", sleeve=False)
    hair_f = ('<path d="M-74,-334 Q-86,-426 0,-428 Q86,-426 74,-334 Q62,-366 40,-372 L30,-354 L14,-376 L-4,-352 L-20,-378 L-36,-356 Q-62,-366 -74,-334Z" fill="#1d1614" stroke="#3a2a22" stroke-width="3"/>')
    head = _head(p, skin, skin2, "", hair_f, "#1d1614")
    legs = _stand_legs(p, skin, skin, skin2, 28)
    shorts = '<path d="M-118,-40 H118 L114,40 H8 L0,10 L-8,40 H-114Z" fill="#3a5a8a" stroke="#3a2a22" stroke-width="4"/>'
    return _chibi(p, x, y, s, legs + shorts, torso, arm_l, head, arm_r)


if __name__ == "__main__":
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 760"><rect width="1200" height="760" fill="#e9f3ff"/>'
           f'{elder("e", 220, 650, 0.9)}{woman("w", 560, 650, 0.9)}{kid("k", 860, 650, 0.7)}{host("h", 1080, 650, 0.6)}</svg>')
    open(os.path.join(HERE, "chars134-preview.svg"), "w", encoding="utf-8").write(svg)
    print("ok")
