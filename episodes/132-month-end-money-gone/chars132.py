"""ep.132: ตัวละครวัย 20 ชุดใหม่ (API เดียวกับ woman()/man() ใน scenes.py: id, x, y, scale)
ผู้หญิง: บ็อบสั้นย้อมน้ำตาลทอง + หน้าม้า, ฮู้ดดี้ม่วงลาเวนเดอร์, หูฟังคล้องคอ, กระเป๋าผ้า
ผู้ชาย: ผมทรงเกาหลีสีดำ, เสื้อฮู้ดโอเวอร์ไซส์สีเหลือง, หูฟังไร้สาย, ไม่มีหนวด"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "110-bank-down-7"))
import scenes as sc
from scenes import INK, SKIN, SKIN2


def _face20(p, brows):
    # ใบหน้าเดิม (id ตา/ปาก/คิ้วเดิม ใช้ timeline ต่อได้) แต่ไม่มีแว่น และตาโตขึ้น
    g = sc.face(p, brows, False)
    return g.replace('rx="13" ry="10"', 'rx="15" ry="13"').replace('r="7" fill="#2b1d14"', 'r="9" fill="#2b1d14"')


BODY_K, HEAD_K, HEAD_DY = 0.74, 1.65, 225  # จิบิ: ตัวเล็กลง หัวใหญ่ขึ้น (คางวางบนไหล่)


def _chibi(p, x, y, s, legs, torso, arm_l, head, arm_r):
    """จิบิ: หัวโต ~1.65 เท่า ลำตัวหด ~0.74 เท่า — id ตา/ปาก/คิ้ว/แขนเดิมยังอยู่ ใช้ timeline เดิมได้"""
    thick = lambda g: g.replace('stroke-width="4"', 'stroke-width="6.5"').replace('stroke-width="3"', 'stroke-width="5"')  # เส้นหนาแบบสารไทย
    legs, torso, arm_l, arm_r = thick(legs), thick(torso), thick(arm_l), thick(arm_r)
    return (f'<g id="{p}" transform="translate({x},{y}) scale({s})" stroke-linejoin="round"><g id="{p}-flip">'
            f'<g transform="scale({BODY_K})">{legs}<g id="{p}-body">{torso}</g><g id="{p}-al">{arm_l}</g></g>'
            f'<g id="{p}-neck" transform="translate(0,{HEAD_DY}) scale({HEAD_K})">{head}</g>'
            f'<g transform="scale({BODY_K})">{arm_r}</g></g></g>')


def _stand_legs(p, pants, shoe, lace, hw=30):
    """ขายืน 2 ข้าง แยก id ({p}-ll/{p}-lr) ให้เดินได้ — ก้นที่ y≈-60 เท้า y≈146"""
    def leg(side, cx):
        return (f'<g id="{p}-l{side}"><rect x="{cx - hw}" y="-60" width="{2 * hw}" height="196" rx="14" fill="{pants}" stroke="{INK}" stroke-width="4"/>'
                f'<path d="M{cx - hw - 8},132 h{2 * hw + 26} q12,0 12,14 h-{2 * hw + 46}Z" fill="{shoe}" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M{cx - hw - 8},142 h{2 * hw + 38}" stroke="{lace}" stroke-width="4"/></g>')
    return leg("l", -42) + leg("r", 42)


def woman20(p, x, y, s=1.0, stand=False):
    HOOD, HOOD2 = "#9b8cf0", "#7a69d6"
    torso = (f'<path d="M-112,-10 L-104,-182 Q-98,-228 -40,-238 L40,-238 Q98,-228 104,-182 L112,-10Z" fill="{HOOD}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-52,-236 Q0,-196 52,-236 Q40,-262 0,-262 Q-40,-262 -52,-236Z" fill="{HOOD2}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-14,-214 V-150 M14,-214 V-150" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
             f'<rect x="-52" y="-118" width="104" height="48" rx="14" fill="{HOOD2}" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M-52,-262 Q0,-232 52,-262" stroke="#ffd23f" stroke-width="12" fill="none" stroke-linecap="round"/>'
             f'<rect x="-66" y="-262" width="22" height="36" rx="10" fill="#2b2b36" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="44" y="-262" width="22" height="36" rx="10" fill="#2b2b36" stroke="{INK}" stroke-width="3"/>')
    bag = (f'<path d="M-96,-210 Q-60,-140 40,-60" stroke="#c9a46a" stroke-width="8" fill="none"/>'
           f'<rect x="-30" y="-98" width="78" height="82" rx="10" fill="#f3e3c3" stroke="{INK}" stroke-width="4" transform="rotate(8 10 -58)"/>'
           f'<circle cx="10" cy="-58" r="14" fill="#ff7a59" stroke="{INK}" stroke-width="3"/>')
    arm_l = (f'<path d="M-100,-206 Q-128,-140 -118,-80 L-84,-78 Q-84,-140 -70,-190Z" fill="{HOOD}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-104,-84 Q-90,-40 -30,-34" stroke="{SKIN}" stroke-width="26" fill="none" stroke-linecap="round"/>')
    arm_r = (f'<g id="{p}-ar"><path d="M100,-206 Q130,-150 118,-104 L86,-112 Q96,-150 72,-192Z" fill="{HOOD}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M104,-110 Q96,-138 60,-152" stroke="{SKIN}" stroke-width="26" fill="none" stroke-linecap="round"/>{sc.hand_phone(p)}</g>')
    legs = (f'<path d="M-112,-36 H108 Q132,-36 132,4 V44 H-132 V4 Q-132,-36 -112,-36Z" fill="#35507a" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-104" y="40" width="58" height="96" fill="#35507a" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="46" y="40" width="58" height="96" fill="#35507a" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-112,132 h80 q12,0 12,14 h-92Z M32,132 h80 q12,0 12,14 h-92Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-112,142 h92 M32,142 h92" stroke="#ff7a59" stroke-width="4"/>')
    head = (f'<g id="{p}-head">'
            f'<path d="M-86,-330 Q-98,-436 0,-438 Q98,-436 86,-330 L90,-262 Q66,-250 50,-274 L-50,-274 Q-66,-250 -90,-262Z" fill="#b5682f" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="-22" y="-266" width="44" height="40" fill="{SKIN2}"/>'
            f'<ellipse cx="-70" cy="-322" rx="12" ry="17" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="70" cy="-322" rx="12" ry="17" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-324" rx="68" ry="80" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-76,-330 Q-80,-418 0,-420 Q80,-418 76,-330 Q58,-352 36,-366 Q0,-346 -36,-366 Q-58,-352 -76,-330Z" fill="#b5682f"/>'
            f'<path d="M-30,-404 Q-52,-384 -64,-350" stroke="#e2a45e" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<circle cx="62" cy="-398" r="9" fill="#ffd23f" stroke="{INK}" stroke-width="2"/>'
            + _face20(p, "#5a3a1c") + '</g>')
    if stand:
        legs = _stand_legs(p, "#35507a", "#fff", "#ff7a59")
    return _chibi(p, x, y, s, legs, torso + bag, arm_l, head, arm_r)


def man20(p, x, y, s=1.0, stand=False, hood=("#f2c43a", "#d9a21a"), deco="", legc="#2f3a4c"):
    HOOD, HOOD2 = hood
    torso = (f'<path d="M-124,-10 L-114,-186 Q-108,-232 -44,-242 L44,-242 Q108,-232 114,-186 L124,-10Z" fill="{HOOD}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-50,-240 Q0,-200 50,-240 Q38,-266 0,-266 Q-38,-266 -50,-240Z" fill="{HOOD2}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-12,-218 V-160 M12,-218 V-160" stroke="#3a2a22" stroke-width="5" stroke-linecap="round"/>'
             f'<rect x="-58" y="-112" width="116" height="46" rx="14" fill="{HOOD2}" stroke="{INK}" stroke-width="3"/>')
    arm_l = (f'<path d="M-112,-212 Q-142,-140 -130,-80 L-90,-78 Q-92,-140 -78,-196Z" fill="{HOOD}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-112,-84 Q-96,-40 -30,-34" stroke="{SKIN}" stroke-width="28" fill="none" stroke-linecap="round"/>')
    arm_r = (f'<g id="{p}-ar"><path d="M112,-212 Q142,-150 126,-104 L90,-112 Q100,-150 78,-198Z" fill="{HOOD}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M110,-110 Q100,-138 60,-152" stroke="{SKIN}" stroke-width="28" fill="none" stroke-linecap="round"/>{sc.hand_phone(p)}</g>')
    legs = (f'<path d="M-120,-36 H116 Q140,-36 140,4 V44 H-140 V4 Q-140,-36 -120,-36Z" fill="#2f3a4c" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-112" y="40" width="64" height="96" fill="#2f3a4c" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="48" y="40" width="64" height="96" fill="#2f3a4c" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-120,132 h84 q12,0 12,14 h-96Z M36,132 h84 q12,0 12,14 h-96Z" fill="#e8f0ff" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-120,142 h96 M36,142 h96" stroke="#2f7fd0" stroke-width="4"/>')
    head = (f'<g id="{p}-head">'
            f'<rect x="-24" y="-268" width="48" height="40" fill="{SKIN2}"/>'
            f'<ellipse cx="-70" cy="-322" rx="12" ry="17" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="70" cy="-322" rx="12" ry="17" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-68,-330 Q-70,-250 0,-242 Q70,-250 68,-330 Q70,-410 0,-410 Q-70,-410 -68,-330Z" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-76,-332 Q-86,-432 0,-432 Q86,-432 76,-332 Q64,-374 34,-388 Q10,-358 -16,-384 Q-52,-374 -76,-332Z" fill="#241c1a" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-76,-332 Q-80,-306 -68,-296 L-66,-340Z M76,-332 Q80,-306 68,-296 L66,-340Z" fill="#241c1a"/>'
            f'<rect x="64" y="-334" width="14" height="22" rx="7" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            + _face20(p, "#241c1a") + deco + '</g>')
    if stand:
        legs = _stand_legs(p, legc, "#e8f0ff", "#2f7fd0", 32)
    return _chibi(p, x, y, s, legs, torso, arm_l, head, arm_r)


if __name__ == "__main__":
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 700">'
           f'<rect fill="#e9f3ff"/>{woman20("w", 260, 600, 0.95)}{man20("m", 650, 600, 0.95)}</svg>')
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars132-preview.svg")
    open(out, "w", encoding="utf-8").write(svg)
    print("ok")


def host(p, x, y, s=1.0, stand=True):
    """มาสคอตช่อง (คน): "น้องรู้บ้าง" พิธีกรเล่าเรื่อง ผมดำมีขนชี้เป็นเครื่องหมายคำถาม แว่นกลม แจ็กเก็ตเขียวมิ้นต์ผ้าพันคอส้ม"""
    glasses = ('<circle cx="-30" cy="-334" r="24" fill="#fff" fill-opacity=".18" stroke="#3a2a22" stroke-width="5"/>'
               '<circle cx="30" cy="-334" r="24" fill="#fff" fill-opacity=".18" stroke="#3a2a22" stroke-width="5"/>'
               '<path d="M-6,-336 H6 M-54,-338 L-68,-344 M54,-338 L68,-344" stroke="#3a2a22" stroke-width="5" fill="none"/>')
    ahoge = '<path d="M0,-428 Q-6,-470 26,-466 Q50,-458 34,-436 Q22,-424 26,-410" stroke="#241c1a" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="26" cy="-398" r="6" fill="#241c1a"/>'
    scarf = '<path d="M-44,-258 Q0,-226 44,-258 L40,-238 Q0,-206 -40,-238Z" fill="#ff8a1c" stroke="#3a2a22" stroke-width="5" stroke-linejoin="round"/>'
    return man20(p, x, y, s, stand, hood=("#1fa58a", "#15826c"), deco=glasses + ahoge + scarf, legc="#3a4a63")
