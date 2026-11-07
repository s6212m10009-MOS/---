"""แปลง build.py + template.html (สำเนาจาก ep.129) เป็นตอน 130 — รันครั้งเดียว"""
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


CX, CY = 100.5655, 13.7575  # คอนโดสมมติ พระราม 9
PX, PY = 129.365, 36.019    # โพฮัง
patch('build.py', [
    ('ตอน 129 — WHAT IF แก๊สระเบิดในคอนโด', 'ตอน 130 — WHAT IF น้ำท่วมลิฟต์ชั้นใต้ดิน'),
    ('RE:TAGS = \\[.*?\\]\n', 'TAGS = ["สมมติ · <r>น้ำลงลานจอดใต้ดิน</r>", "เกิดขึ้นจริง · <r>เกาหลีใต้ 2565</r>", "ห้ามที่ 1 · <r>ลิฟต์</r>", "ห้ามที่ 2 · <r>ย้ายรถ</r>", "ห้ามที่ 3 · <r>แตะไฟ</r>", "ตึกคุณ <r>มีลานจอดใต้ดินไหม?</r>"]\n'),
    ('RE:PINS = \\[.*?\\]\nRING = \\{.*?\\}',
     f'PINS = [("c0", {CX}, {CY}, "ลานจอดใต้ดิน", 0, 1), ("ph", {PX}, {PY}, "โพฮัง เกาหลีใต้", 1, 1), ("c2", {CX}, {CY}, "ลิฟต์ ✕", 2, 1),\n'
     f'        ("c3", {CX}, {CY}, "ย้ายรถ ✕", 3, 1), ("c4", {CX}, {CY}, "ตู้ไฟ ✕ · 199", 4, 1), ("c5", {CX}, {CY}, "ตึกคุณ", 5, 1)]\n'
     'RING = {0: "#4fc3ff", 1: "#ff4b3a", 2: "#4fc3ff", 3: "#4fc3ff", 4: "#ffd23f", 5: "#4fc3ff"}'),
    ('RE:CAM = \\[\\(100\\.5735.*?\\]\n', f'CAM = [({CX}, {CY}, 260, 650), ({PX}, {PY}, 26, 800), ({CX}, {CY}, 560, 800), ({CX}, {CY}, 640, 800), ({CX}, {CY}, 560, 800), ({CX}, {CY}, 320, 900)]\n'),
    ('RE:VIG = \\{.*?\n\\}\n', '''VIG = {
    1: W("v1h", txt(480, 70, "เกิดขึ้นจริง · โพฮัง เกาหลีใต้", 54, "#ffd23f"))
       + stat(20, "6 ก.ย. 65", "ไต้ฝุ่นเข้า", BLUE, "v1a", 60) + stat(335, "7", "เสียชีวิต", RED, "v1b") + stat(650, "2", "รอดชีวิต", GRN, "v1c")
       + bar("v1k", "ลงไปย้ายรถในลานจอดใต้ดิน", "#ffd23f", 46),
    2: W("v2h", txt(480, 70, "ห้ามใช้ลิฟต์ลงชั้นใต้ดิน", 56, "#ff4b3a"))
       + W("v2a", stat(20, "ช็อต", "น้ำเข้าบ่อลิฟต์", BLUE, "") + stat(335, "ค้าง", "ลิฟต์หยุด", ORG, "") + stat(650, "ไม่เปิด", "ประตู", RED, "", 74))
       + bar("v2b", "ขณะที่น้ำขึ้นเรื่อยๆ", "#fff", 48),
    3: W("v3h", txt(480, 70, "ห้ามลงไปย้ายรถ", 60, "#ff4b3a"))
       + W("v3r", stat(20, "เข่า", "น้ำแค่นี้", BLUE, "") + stat(335, "ผลัก", "ประตูไม่ออก", ORG, "") + stat(650, "ชีวิต", "สำคัญกว่ารถ", GRN, "", 80))
       + bar("v3k", "รถเปลี่ยนได้ ชีวิตเปลี่ยนไม่ได้", "#ffd23f", 46),
    4: W("v4h", txt(480, 70, "ห้ามแตะไฟที่แช่น้ำ", 60, "#ffd23f"))
       + stat(20, "สวิตช์", "ห้ามแตะ", RED, "v4a", 76) + stat(335, "ปลั๊ก", "ห้ามแตะ", RED, "v4b") + stat(650, "199", "ติดลิฟต์ โทรเลย", BLUE, "v4c")
       + W("v4k", txt(480, 470, "ติดลิฟต์ + น้ำเข้า = กดปุ่มฉุกเฉิน", 46, "#ffd23f")),
    5: W("v5r", txt(480, 160, "จำไว้", 80, "#fff"))
       + W("v5q", txt(480, 330, "3 ห้าม", 130, "#ff4b3a")),
}
'''),
    ('ST = [kw(5, "ห้ามกด"), kw(5, "ปิดวาล์ว"), kw(5, "ออกไปโทร"), kw(5, "บันไดหนีไฟ")]', 'ST = [kw(5, "ห้ามใช้ลิฟต์"), kw(5, "ห้ามย้ายรถ"), kw(5, "ห้ามแตะไฟ"), kw(5, "มีลานจอด")]'),
    ('WATER=kw(4, "อยู่ในห้อง")', 'WATER=kw(4, "ห้ามที่สาม")'),
    ('"%%ROBOTS%%": ""', '"%%ROBOTS%%": RAIN + WATERFX'),
    ('HOOK0 = [round(540 - mx(100.5735) * 170, 1), round(990 - my(13.77) * 170, 1), 170]',
     f'''HOOK0 = [round(540 - mx({CX}) * 170, 1), round(990 - my({CY}) * 170, 1), 170]
LINES_R = "".join(f'<path d="M{{random.randint(-100, 1180)}},{{random.randint(-300, 1920)}} l-26,90" />' for _ in range(160))
RAIN = f'<g id="rain" opacity="0" stroke="#cfefff" stroke-width="4" stroke-linecap="round" stroke-opacity=".7">{{LINES_R}}</g>'
WATERFX = ('<g id="water" opacity="0"><path d="M-200,40 Q-50,0 100,40 T400,40 T700,40 T1000,40 T1300,40 V2200 H-200Z" fill="#2a7fb8" fill-opacity=".62"/>'
           '<path d="M-200,40 Q-50,0 100,40 T400,40 T700,40 T1000,40 T1300,40" fill="none" stroke="#dff6ff" stroke-width="10" stroke-opacity=".8"/></g>')'''),
])

patch('template.html', [
    ('<div id="brk"><b>สมมติ</b><span>ตีสอง · แก๊สระเบิดในคอนโด ชั้น 15</span></div>', '<div id="brk"><b>สมมติ</b><span>ฝนตกหนัก · น้ำไหลลงลานจอดใต้ดิน</span></div>'),
    ('<div class="h1">แก๊สระเบิดในคอนโด</div><div class="h2">จะหนีทางไหน?</div>', '<div class="h1">น้ำท่วมลิฟต์ชั้นใต้ดิน</div><div class="h2">ห้ามทำอะไร?</div>'),
    ('#hook .h1 { font-size: 112px;', '#hook .h1 { font-size: 100px;'),
    ('fillStamp("st1", "no", "1", "ห้ามกดสวิตช์ไฟ"); fillStamp("st2", "ok", "2", "ปิดวาล์วแก๊ส"); fillStamp("st3", "ok", "3", "ออกไปโทรข้างนอก");',
     'fillStamp("st1", "no", "1", "ห้ามใช้ลิฟต์"); fillStamp("st2", "no", "2", "ห้ามย้ายรถ"); fillStamp("st3", "no", "3", "ห้ามแตะไฟ");'),
    ('"<span>บันไดหนีไฟอยู่ไหน?</span>"', '"<span>รถเปลี่ยนได้ ชีวิตไม่ได้</span>"'),
    ('RE:      document\\.getElementById\\("boom"\\).*?BL \\+ d\\); \\}\\);\n',
     '''      tl.set("#rain", { opacity: 1 }, 0);
      tl.fromTo("#rain", { x: 0, y: -300 }, { x: -87, y: 0, duration: 0.3, repeat: Math.floor(HE / 0.3), ease: "none", immediateRender: false }, 0);
      tl.to("#rain", { opacity: 0, duration: 0.4 }, HE);
      gsap.set("#water", { y: 1980, opacity: 1 });
      tl.fromTo("#water", { y: 1980 }, { y: 1080, duration: 1.1, ease: "power2.out", immediateRender: false }, BL);
      var WN = Math.max(1, 2 * Math.floor((HE - BL - 1.2) / 1.8) - 1);
      tl.fromTo("#water", { y: 1080 }, { y: 1010, duration: 0.9, yoyo: true, repeat: WN, ease: "sine.inOut", immediateRender: false }, BL + 1.1);
      tl.fromTo("#water", { y: 1010 }, { y: 1980, duration: 0.5, ease: "power2.in", immediateRender: false }, HE);
      tl.fromTo("#flash", { opacity: 0.6 }, { opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }, BL);
      tl.fromTo("#vp", { x: -18, y: 12 }, { x: 0, y: 0, duration: 0.45, ease: "elastic.out(2, 0.25)", immediateRender: false }, BL);
'''),
])
print('ok')
