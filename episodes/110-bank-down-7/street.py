"""ep.110 v2: ฉากข้างนอก หน้าร้านค้ากลางแจ้ง + ตัวละครวัย 30 ยืนจ่ายเงินหลังเคาน์เตอร์
ใช้แทน room()/sofa_*() ของ scenes.py — viewBox เวทีเดิม 0 0 1080 760 (มือถือจอใหญ่อยู่ขวา x 700–1040)"""
import scenes as sc
from scenes import INK, tx


def street():
    houses = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{420 - y}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
        + "".join(f'<rect x="{x + 16 + k * 44}" y="{y + 24}" width="30" height="40" rx="4" fill="#bfe3ff" stroke="{INK}" stroke-width="2"/>' for k in range(max(1, (w - 20) // 44)))
        for x, y, w, c in [(-10, 90, 200, "#e8b07a"), (190, 60, 180, "#d98f8f"), (370, 110, 170, "#9cc7a4"), (540, 70, 200, "#e6d28a"), (740, 100, 200, "#a9b8e0"), (940, 80, 160, "#e8b07a")])
    awning = "".join(f'<path d="M{x},150 h60 l-6,70 q-24,22 -48,0Z" fill="{"#e0243a" if k % 2 == 0 else "#fff6e8"}" stroke="{INK}" stroke-width="3"/>' for k, x in enumerate(range(20, 700, 60)))
    shelf = "".join(f'<rect x="{x}" y="{y}" width="34" height="44" rx="6" fill="{c}" stroke="{INK}" stroke-width="2"/>'
                    for y, row in [(250, ["#ff8a1c", "#2f7fd0", "#ffd23f", "#1f9d55", "#e0243a", "#ff8a1c", "#9b59b6", "#2f7fd0", "#ffd23f", "#1f9d55", "#e0243a", "#ff8a1c", "#2f7fd0", "#ffd23f", "#1f9d55"]),
                                   (320, ["#1f9d55", "#e0243a", "#ff8a1c", "#2f7fd0", "#ffd23f", "#9b59b6", "#1f9d55", "#e0243a", "#ff8a1c", "#2f7fd0", "#ffd23f", "#1f9d55", "#e0243a", "#ff8a1c", "#2f7fd0"])]
                    for x, c in zip(range(40, 700, 44), row))
    return (
        '<defs><linearGradient id="skyo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4f2"/><stop offset="1" stop-color="#d8f0ff"/></linearGradient>'
        '<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>'
        '<linearGradient id="cnt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98a5a"/><stop offset="1" stop-color="#9a6238"/></linearGradient>'
        '<clipPath id="stclip"><rect width="1080" height="1920"/></clipPath></defs>'
        '<rect width="1080" height="760" fill="url(#skyo)"/>'
        '<circle cx="980" cy="60" r="60" fill="#fff3b0" opacity=".9"/>'
        f'<ellipse cx="160" cy="50" rx="90" ry="26" fill="#fff" opacity=".85"/><ellipse cx="620" cy="34" rx="70" ry="20" fill="#fff" opacity=".8"/>'
        + houses
        + '<rect y="420" width="1080" height="340" fill="#b9b2a6"/><path d="M0,420 H1080" stroke="#8e877c" stroke-width="5"/>'
        + "".join(f'<path d="M{x},420 l-40,340" stroke="#a39c90" stroke-width="3"/>' for x in range(60, 1100, 120))
        # ร้านค้า: หลังคาผ้าใบ + ชั้นของ
        + f'<rect x="10" y="140" width="690" height="300" fill="#6b4a33" stroke="{INK}" stroke-width="4"/>'
        + f'<rect x="24" y="236" width="662" height="190" fill="#f6ead2"/>{shelf}'
        + f'<path d="M24,300 H686 M24,370 H686" stroke="#8a5f3b" stroke-width="6"/>'
        + f'<rect x="0" y="120" width="710" height="34" fill="#e0243a" stroke="{INK}" stroke-width="4"/>{awning}'
        + f'<rect x="230" y="96" width="250" height="48" rx="10" fill="#ffd23f" stroke="{INK}" stroke-width="4"/>' + tx(355, 132, "ร้านค้า", 32, INK)
    )


def counter():
    """เคาน์เตอร์หน้าร้าน (วาดทับตัวละคร ปิดครึ่งล่าง) + ป้ายสแกนจ่าย + ของในตะกร้า"""
    goods = (f'<rect x="440" y="456" width="60" height="44" rx="6" fill="#ff8a1c" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="506" y="440" width="36" height="60" rx="8" fill="#2f7fd0" stroke="{INK}" stroke-width="3"/>'
             f'<circle cx="580" cy="480" r="22" fill="#e0243a" stroke="{INK}" stroke-width="3"/><circle cx="612" cy="486" r="18" fill="#ffd23f" stroke="{INK}" stroke-width="3"/>')
    qr = "".join(f'<rect x="{88 + (k % 6) * 12}" y="{426 + (k // 6) * 12}" width="10" height="10" fill="{INK}"/>' for k in range(36) if (k * 7 + k // 6) % 3 != 0)
    return (f'<rect x="0" y="500" width="1080" height="1300" fill="url(#cnt)" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-10" y="488" width="1100" height="22" rx="6" fill="#e8c79a" stroke="{INK}" stroke-width="4"/>'
            + "".join(f'<path d="M{x},520 V1300" stroke="#8a5530" stroke-width="4" opacity=".6"/>' for x in range(80, 1080, 110))
            + goods
            + f'<g><rect x="70" y="370" width="110" height="140" rx="12" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            + f'<rect x="70" y="370" width="110" height="34" rx="12" fill="#1c2a6b"/>' + tx(125, 396, "สแกนจ่าย", 20, "#fff") + qr + '</g>')


def _young_face(orig):
    def f(p, brows_col, glasses=True):
        return orig(p, brows_col, False)
    return f


def woman30(p, x, y, s=1.0):
    """ผู้หญิงวัย 30: ไม่มีผมหงอก ไม่ใส่แว่น เสื้อยืดสีมิ้นต์ ผมหางม้า"""
    orig = sc.face
    sc.face = _young_face(orig)
    try:
        g = sc.woman(p, x, y, s)
    finally:
        sc.face = orig
    g = g.replace('stroke="#a8a29c"', 'stroke="none" opacity="0"')
    g = g.replace("#c94f7c", "#2fb39a").replace("#f6c3d5", "#2fb39a")
    g = g.replace('fill="#f0c43c"', 'fill="none" stroke="none"')
    pony = f'<path d="M60,-390 Q120,-380 112,-300 Q104,-250 86,-240 Q96,-300 70,-350Z" fill="#2b2120" stroke="{INK}" stroke-width="3"/>'
    return g.replace(f'<g id="{p}-head">', f'<g id="{p}-head">{pony}', 1)


def man30(p, x, y, s=1.0):
    """ผู้ชายวัย 30: ผมดำล้วน ไม่มีหนวด เสื้อยืดสีส้ม"""
    g = sc.man(p, x, y, s)
    g = g.replace('fill="#c9c3bc"', 'fill="#3b3330"').replace('stroke="#7a716a"', 'stroke="none"')
    g = g.replace('Q14,-290 0,-294 Q-14,-290 -30,-296Z" fill="#4a403a"', 'Q14,-290 0,-294 Q-14,-290 -30,-296Z" fill="none"')
    g = g.replace("#3f6fb5", "#e8742c").replace("#2f568f", "#c95a1c").replace("#dfe8f5", "#e8742c")
    return g
