"""แปลง build.py + template.html (สำเนาจาก ep.129) เป็นตอน 131 — รันครั้งเดียว"""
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


CX, CY = 100.548, 13.722    # คอนโดสมมติ สาทร/คลองเตย
EX, EY = 96.0, 21.9         # ใกล้มัณฑะเลย์
patch('build.py', [
    ('ตอน 129 — WHAT IF แก๊สระเบิดในคอนโด', 'ตอน 131 — WHAT IF แผ่นดินไหวตอนนอนชั้น 20'),
    ('RE:TAGS = \\[.*?\\]\n', 'TAGS = ["สมมติ · <r>ตีสาม ชั้น 20</r>", "เกิดขึ้นจริง · <r>28 มี.ค. 68</r>", "ระหว่างสั่น · <r>อยู่บนเตียง</r>", "ระหว่างสั่น · <r>ห้ามวิ่ง</r>", "หยุดสั่นแล้ว · <r>ค่อยออก</r>", "ข้างเตียงคุณ <r>มีอะไรบ้าง?</r>"]\n'),
    ('RE:PINS = \\[.*?\\]\nRING = \\{.*?\\}',
     f'PINS = [("c0", {CX}, {CY}, "คอนโด ชั้น 20", 0, 1), ("ep", {EX}, {EY}, "จุดศูนย์กลาง 7.7", 1), ("bk", 100.54, 13.75, "กรุงเทพฯ ตึกโยก", 1, 1),\n'
     f'        ("c2", {CX}, {CY}, "อยู่บนเตียง", 2, 1), ("c3", {CX}, {CY}, "ห้ามลิฟต์ · ห่างหน้าต่าง", 3, 1), ("c4", {CX}, {CY}, "รองเท้า → บันได", 4, 1), ("c5", {CX}, {CY}, "ข้างเตียงคุณ", 5, 1)]\n'
     'RING = {0: "#ff7a1a", 1: "#ff7a1a", 2: "#4fe07a", 3: "#ff4b3a", 4: "#4fe07a", 5: "#ffd23f"}'),
    ('RE:CAM = \\[\\(100\\.5735.*?\\]\n', f'CAM = [({CX}, {CY}, 260, 650), (98.3, 17.8, 13, 840), ({CX}, {CY}, 560, 800), ({CX}, {CY}, 640, 800), ({CX}, {CY}, 560, 800), ({CX}, {CY}, 320, 900)]\n'),
    ('LINE_D = "M0,0"', f'LINE_D = f"M{{mx({EX})}},{{my({EY})}} L{{mx(100.54)}},{{my(13.75)}}"'),
    ('RE:VIG = \\{.*?\n\\}\n', '''VIG = {
    1: W("v1h", txt(480, 70, "เกิดขึ้นจริง · 28 มี.ค. 68", 56, "#ffd23f"))
       + stat(20, "7.7", "แมกนิจูด", RED, "v1a") + stat(335, "1,000+", "กม. ถึงกรุงเทพฯ", ORG, "v1b", 72) + stat(650, "ล้น", "น้ำในสระบนตึก", BLUE, "v1c")
       + bar("v1k", "ไกลกว่าพัน กม. ตึกกรุงเทพฯ ยังโยก", "#ffd23f", 44),
    2: W("v2h", txt(480, 70, "ระหว่างตึกยังโยก", 60, "#fff"))
       + W("v2a", stat(20, "✕", "กระโดดลงเตียง", RED, "", 110) + stat(335, "✓", "อยู่บนเตียง", GRN, "", 110) + stat(650, "หมอน", "ปิดหัวและคอ", BLUE, "", 80))
       + bar("v2b", "อย่าวิ่งตอนพื้นยังโยก", "#fff", 48),
    3: W("v3h", txt(480, 70, "ระหว่างสั่น ห้าม!", 62, "#ff4b3a"))
       + W("v3r", stat(20, "ลิฟต์", "ห้ามใช้", RED, "") + stat(335, "บันได", "ยังไม่ลง", ORG, "", 80) + stat(650, "กระจก", "อยู่ห่าง", BLUE, "", 76))
       + bar("v3k", "ห่างหน้าต่าง · กระจก · ตู้สูง", "#7fdcff", 46),
    4: W("v4h", txt(480, 70, "หยุดสั่นแล้ว ค่อยออก", 60, "#4fe07a"))
       + stat(20, "รองเท้า", "ใส่ก่อน", BLUE, "v4a", 72) + stat(335, "แก๊ส", "ปิดวาล์ว", ORG, "v4b") + stat(650, "บันได", "หนีไฟ", GRN, "v4c", 80)
       + W("v4k", txt(480, 470, "เศษกระจกอาจเต็มพื้น", 56, "#ffd23f")),
    5: W("v5r", txt(480, 160, "ข้างเตียงคุณ ควรมี", 72, "#fff"))
       + W("v5q", txt(480, 330, "แค่ 3 อย่าง", 110, "#ffd23f")),
}
'''),
    ('ST = [kw(5, "ห้ามกด"), kw(5, "ปิดวาล์ว"), kw(5, "ออกไปโทร"), kw(5, "บันไดหนีไฟ")]', 'ST = [kw(5, "รองเท้า"), kw(5, "ไฟฉาย"), kw(5, "มือถือ"), kw(5, "คืนนี้")]'),
    ('WATER=kw(4, "อยู่ในห้อง")', 'WATER=kw(4, "พอหยุด")'),
    ('HOOK0 = [round(540 - mx(100.5735) * 170, 1), round(990 - my(13.77) * 170, 1), 170]', f'HOOK0 = [round(540 - mx({CX}) * 170, 1), round(990 - my({CY}) * 170, 1), 170]'),
])

patch('template.html', [
    ('<div id="brk"><b>สมมติ</b><span>ตีสอง · แก๊สระเบิดในคอนโด ชั้น 15</span></div>', '<div id="brk"><b>สมมติ</b><span>ตีสาม · แผ่นดินไหว · คอนโดชั้น 20</span></div>'),
    ('<div class="h1">แก๊สระเบิดในคอนโด</div><div class="h2">จะหนีทางไหน?</div>', '<div class="h1">แผ่นดินไหวตอนนอนชั้น 20</div><div class="h2">ทำอะไรก่อน?</div>'),
    ('#hook .h1 { font-size: 112px;', '#hook .h1 { font-size: 96px;'),
    ('fillStamp("st1", "no", "1", "ห้ามกดสวิตช์ไฟ"); fillStamp("st2", "ok", "2", "ปิดวาล์วแก๊ส"); fillStamp("st3", "ok", "3", "ออกไปโทรข้างนอก");',
     'fillStamp("st1", "ok", "1", "รองเท้า"); fillStamp("st2", "ok", "2", "ไฟฉาย"); fillStamp("st3", "ok", "3", "มือถือ");'),
    ('"<span>บันไดหนีไฟอยู่ไหน?</span>"', '"<span>ข้างเตียงคุณมีครบไหม?</span>"'),
    ('stroke="#3ecf4a" stroke-opacity="0.45" stroke-width="40"', 'stroke="#ff7a1a" stroke-opacity="0.45" stroke-width="40"'),
    ('stroke="#b8ffb0" stroke-width="13"', 'stroke="#ffd08a" stroke-width="13"'),
    # เส้นไม่กลายเป็นเทา ค้างทั้งฉาก 1
    ('tl.to("#mekong", { stroke: "#7a7f8a", duration: 0.15 }, at(1, 0.55)); tl.to("#mkglow", { strokeOpacity: 0, duration: 0.15 }, at(1, 0.55));', ''),
    ('tl.to("#mekong", { opacity: 0, duration: 0.4 }, SC[2]);', 'tl.to("#mekong,#mkglow", { opacity: 0, duration: 0.4 }, SC[2]);'),
    ('{ strokeDashoffset: 0, duration: 1.4, ease: "power1.inOut", immediateRender: false }, at(1, 0.02));', '{ strokeDashoffset: 0, duration: 1.6, ease: "power1.inOut", immediateRender: false }, at(1, 0.12));'),
    ('RE:      document\\.getElementById\\("boom"\\).*?BL \\+ d\\); \\}\\);\n',
     '''      document.getElementById("boom").setAttribute("transform", "translate(" + D.BOOMXY[0] + "," + D.BOOMXY[1] + ")");
      var QN = 40;
      tl.fromTo("#vp", { x: -16, y: 6, rotation: -0.6 }, { x: 16, y: -6, rotation: 0.6, duration: 0.07, yoyo: true, repeat: QN, ease: "sine.inOut", immediateRender: false }, BL);
      tl.to("#vp", { x: 0, y: 0, rotation: 0, duration: 0.3 }, BL + 0.07 * (QN + 1));
      tl.fromTo("#hook", { x: -10 }, { x: 10, duration: 0.07, yoyo: true, repeat: 23, ease: "sine.inOut", immediateRender: false }, BL);
      tl.fromTo(".ck", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 0.5, ease: "power3.out", immediateRender: false }, BL + 0.4);
      tl.to(".ck", { opacity: 0, duration: 0.8 }, BL + 3.2);
      tl.fromTo("#flash", { opacity: 0.35 }, { opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, BL);
'''),
])
print('ok')
