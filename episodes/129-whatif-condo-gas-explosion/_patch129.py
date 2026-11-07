"""แปลง build.py + template.html (สำเนาจาก ep.128) เป็นตอน 129 — รันครั้งเดียว"""
import re
from pathlib import Path


def patch(p, pairs):
    s = Path(p).read_text(encoding='utf-8')
    for a, b in pairs:
        if a.startswith('RE:'):
            s, n = re.subn(a[3:], b, s, flags=re.S)
            assert n >= 1, a[:70]
        else:
            assert a in s, a[:70]
            s = s.replace(a, b, 1)
    Path(p).write_text(s, encoding='utf-8')


CX, CY = 100.5735, 13.7700
patch('build.py', [
    ('ตอน 128 — WHAT IF ไฟดับทั้งกรุงเทพฯ 1 คืน', 'ตอน 129 — WHAT IF แก๊สระเบิดในคอนโด'),
    ('RE:TAGS = \\[.*?\\]\n', 'TAGS = ["สมมติ · <r>แก๊สระเบิด ชั้น 15</r>", "ทางที่ 1 · <r>ลิฟต์?</r>", "ทางที่ถูก · <r>บันไดหนีไฟ</r>", "ประตูเย็น · <r>ออกได้</r>", "ออกไม่ได้ · <r>อยู่ในห้อง</r>", "คอนโดคุณ <r>บันไดหนีไฟอยู่ไหน?</r>"]\n'),
    ('RE:PINS = \\[.*?\\]\nRING = \\{3: "#7fdcff"\\}',
     f'PINS = [("c0", {CX}, {CY}, "คอนโด ชั้น 15", 0, 1), ("c1", {CX}, {CY}, "ลิฟต์ ✕", 1, 1), ("c2", {CX}, {CY}, "บันไดหนีไฟ ✓", 2, 1),\n'
     f'        ("c3", {CX}, {CY}, "ก้มต่ำ · ลงล่าง", 3, 1), ("c4", {CX}, {CY}, "รอที่หน้าต่าง · 199", 4, 1), ("c5", {CX}, {CY}, "คอนโดคุณ", 5, 1)]\n'
     'RING = {0: "#ff7a1a", 1: "#ff7a1a", 2: "#4fe07a", 3: "#4fe07a", 4: "#ff7a1a", 5: "#ffd23f"}'),
    ('rc = RING.get(sc, "#ff4b3a")', 'rc = RING.get(sc, "#ff4b3a")'),
    ('RE:CAM = \\[\\(100\\.545.*?\\]\n', f'CAM = [({CX}, {CY}, 260, 650), ({CX}, {CY}, 560, 800), ({CX}, {CY}, 560, 800), ({CX}, {CY}, 640, 800), ({CX}, {CY}, 640, 800), ({CX}, {CY}, 320, 900)]\n'),
    ('LINE_D = "M" + " L".join(f"{mx(a)},{my(b)}" for a, b in BTS)', 'LINE_D = "M0,0"'),
    ('RE:VIG = \\{.*?\n\\}\n', '''VIG = {
    1: W("v1h", txt(480, 70, "ไฟไหม้ ห้ามใช้ลิฟต์", 60, "#ff7a1a"))
       + stat(20, "ลิฟต์ ✕", "ห้ามใช้", RED, "v1a", 64) + stat(335, "ค้าง", "กลางชั้น", ORG, "v1b") + stat(650, "ควัน", "ขึ้นตามปล่อง", GRY, "v1c")
       + bar("v1k", "ปล่องลิฟต์ = ปล่องไฟ", "#ffd23f"),
    2: W("v2h", txt(480, 70, "ทางที่ถูก = บันไดหนีไฟ", 58, "#4fe07a"))
       + W("v2a", stat(20, "หลังมือ", "แตะลูกบิด", BLUE, "", 66) + stat(335, "ร้อน", "อย่าเปิด!", RED, "") + stat(650, "เย็น", "ค่อยๆ เปิด", GRN, ""))
       + bar("v2b", "ร้อน = ไฟอยู่หลังประตู", "#fff", 48),
    3: W("v3h", txt(480, 70, "ออกจากห้องแล้ว", 60, "#fff"))
       + W("v3r", stat(20, "ก้มต่ำ", "คลานใต้ควัน", BLUE, "", 72) + stat(335, "ปิด", "ประตูตามหลัง", ORG, "") + stat(650, "ลง ↓", "อย่าหนีขึ้น", GRN, "", 80))
       + bar("v3k", "อากาศดีอยู่ใกล้พื้น", "#7fdcff"),
    4: W("v4h", txt(480, 70, "ถ้าออกไม่ได้ อยู่ในห้อง", 58, "#ffd23f"))
       + stat(20, "ผ้าเปียก", "อุดใต้ประตู", BLUE, "v4a", 64) + stat(335, "โบกผ้า", "ที่หน้าต่าง", ORG, "v4b", 66) + stat(650, "199", "แจ้งไฟไหม้", RED, "v4c")
       + W("v4k", txt(480, 470, "ส่งสัญญาณให้คนข้างนอกเห็น", 50, "#ffd23f")),
    5: W("v5r", txt(480, 160, "แค่ได้กลิ่นแก๊ส", 76, "#fff"))
       + W("v5q", txt(480, 330, "ทำ 3 อย่างนี้", 104, "#ffd23f")),
}
'''),
    ('ST = [kw(5, "น้ำดื่ม"), kw(5, "ไฟฉาย"), kw(5, "เงินสด"), kw(5, "ตื่นตัว")]', 'ST = [kw(5, "ห้ามกด"), kw(5, "ปิดวาล์ว"), kw(5, "ออกไปโทร"), kw(5, "บันไดหนีไฟ")]'),
    ('WATER=kw(4, "น้ำครับ")', 'WATER=kw(4, "อยู่ในห้อง")'),
    ('HOOK0 = [round(540 - mx(100.545) * 150, 1), round(990 - my(13.75) * 150, 1), 150]', f'HOOK0 = [round(540 - mx({CX}) * 170, 1), round(990 - my({CY}) * 170, 1), 170]'),
    ('BLACK=1.35, BOOMS=[])', 'BLACK=1.35, BOOMS=[], BOOMXY=[540, CAM[0][3] + 340])'),
])

patch('template.html', [
    ('<div id="brk"><b>สมมติ</b><span>ไฟดับทั้งกรุงเทพฯ 1 คืน · 20:00 น.</span></div>', '<div id="brk"><b>สมมติ</b><span>ตีสอง · แก๊สระเบิดในคอนโด ชั้น 15</span></div>'),
    ('<div class="h1">ไฟดับทั้งกรุงเทพฯ</div><div class="h2">1 คืน จะเกิดอะไร?</div>', '<div class="h1">แก๊สระเบิดในคอนโด</div><div class="h2">จะหนีทางไหน?</div>'),
    ('fillStamp("st1", "ok", "1", "น้ำดื่ม"); fillStamp("st2", "ok", "2", "ไฟฉาย"); fillStamp("st3", "ok", "3", "เงินสด");',
     'fillStamp("st1", "no", "1", "ห้ามกดสวิตช์ไฟ"); fillStamp("st2", "ok", "2", "ปิดวาล์วแก๊ส"); fillStamp("st3", "ok", "3", "ออกไปโทรข้างนอก");'),
    ('"<span>ตื่นตัว ไม่ตื่นตระหนก</span>"', '"<span>บันไดหนีไฟอยู่ไหน?</span>"'),
    ('fill="#ffffff" opacity="0"', 'fill="#ff3b1a" opacity="0"'),
    ('<stop offset=".35" stop-color="#bfeaff"/><stop offset=".7" stop-color="#3a9fe0"/><stop offset="1" stop-color="#3a9fe0" stop-opacity="0"/>',
     '<stop offset=".3" stop-color="#ffe08a"/><stop offset=".65" stop-color="#ff7a1a"/><stop offset="1" stop-color="#ff3b1a" stop-opacity="0"/>'),
    # ไฟเมืองไม่ดับ: ระเบิดแทน
    ('RE:      gsap.set\\("#lights", \\{ opacity: 1 \\}\\);.*?tl\\.fromTo\\("#vp", \\{ x: -16, y: 10 \\}, \\{ x: 0, y: 0, duration: 0\\.45, ease: "elastic\\.out\\(2, 0\\.25\\)", immediateRender: false \\}, BL\\);\n',
     '''      gsap.set("#night", { opacity: 0.3 });
      document.getElementById("boom").setAttribute("transform", "translate(" + D.BOOMXY[0] + "," + D.BOOMXY[1] + ")");
      gsap.set("#fireb,#ring1,#ring2", { svgOrigin: "0 0" });
      tl.fromTo("#fireb", { scale: 0.1, opacity: 1 }, { scale: 2.6, opacity: 0, duration: 1.6, ease: "power3.out", immediateRender: false }, BL);
      tl.fromTo("#ring1", { scale: 0.2, opacity: 1 }, { scale: 9, opacity: 0, duration: 1.2, ease: "power2.out", immediateRender: false }, BL);
      tl.fromTo("#ring2", { scale: 0.2, opacity: 1 }, { scale: 6, opacity: 0, duration: 1.5, ease: "power2.out", immediateRender: false }, BL + 0.15);
      tl.fromTo(".ck", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 0.35, ease: "power3.out", immediateRender: false }, BL + 0.05);
      tl.to(".ck", { opacity: 0, duration: 0.8 }, BL + 2.2);
      tl.fromTo("#dred", { opacity: 0 }, { opacity: 0.5, duration: 0.07, yoyo: true, repeat: 3, ease: "none", immediateRender: false }, BL);
      tl.fromTo("#flash", { opacity: 0.8 }, { opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }, BL);
      [0, 0.12, 0.24].forEach(function (d, k) { tl.fromTo("#vp", { x: -24 + k * 6, y: 14 }, { x: 0, y: 0, duration: 0.45, ease: "elastic.out(2, 0.25)", immediateRender: false }, BL + d); });
'''),
])
print('ok')
