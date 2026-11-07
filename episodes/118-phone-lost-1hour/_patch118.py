"""แก้ build.py / template.html (มาจาก ep.117) ให้เป็นตอน 118 มือถือหาย (รันครั้งเดียว)"""
import re
from pathlib import Path

H = Path(__file__).resolve().parent


def patch(name, pairs):
    p = H / name
    s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in s, (name, a[:80])
        s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")


# ---------------- build.py ----------------
p = H / "build.py"
s = p.read_text(encoding="utf-8")
s = re.sub(r'HK = \{k: round\(LINES\[0\]\["start"\] \+ v, 2\) for k, v in dict\(.*?\)\.items\(\)\}',
           'HK = {k: round(LINES[0]["start"] + v, 2) for k, v in dict(lost=0.03, money=1.26, first=3.40, callp=4.75, wrong=6.06, hour=6.83, one=7.9, stop=9.46, seven=11.09, save=12.0).items()}',
           s, flags=re.S)
s = re.sub(r'SPEC = \{.*?\n\}', '''SPEC = {
    1: ("w", 2, 3, None, "เบอร์ธนาคารอยู่หลังบัตร ATM"),
    2: ("m", 1, 2, None, "ยืมเครื่องคนข้างๆ โทรได้เลย"),
    3: ("w", 2, "b+", None, "จำอีเมลบัญชีมือถือไว้ล่วงหน้า"),
    4: ("m", 0, 2, None, "ใช้รหัสใหม่ ไม่ซ้ำของเดิม"),
    5: ("w", 2, "b+", None, "ตั้งคำลับไว้ถามกันในบ้าน"),
    6: ("m", 2, 3, None, "ขอเลขอ้างอิงจากธนาคาร"),
    7: ("w", 2, 3, None, "ห้ามใช้วันเกิดเป็นรหัส"),
}''', s, flags=re.S)
s = re.sub(r'STAMPS = \{.*?\}', 'STAMPS = {1: "ทำก่อน!", 2: "ระงับ!", 3: "ล็อก!", 4: "เปลี่ยน!", 5: "ห้ามโอน!", 6: "แจ้งเลย!", 7: "ตั้งรหัส!"}', s)
s = re.sub(r'TAGS = \[.*?\]', '''TAGS = ["<r>⚠ มือถือหาย!</r> 1 ชม.แรก", "ข้อ 1 · <r>โทรธนาคาร</r>", "ข้อ 2 · <r>ระงับซิม</r>", "ข้อ 3 · <r>ล็อกเครื่อง</r>",
        "ข้อ 4 · <r>เปลี่ยนรหัส</r>", "ข้อ 5 · <r>บอกที่บ้าน</r>", "ข้อ 6 · <r>โทร 1441</r>", "ข้อ 7 · <r>ตั้งรหัส</r>", "จำไว้ · <r>โทรธนาคารก่อน</r>"]''', s, flags=re.S)
s = re.sub(r'TR = \[.*?\]', 'TR = ["ธนาคาร", "ระงับซิม", "ล็อกเครื่อง", "รหัสผ่าน", "บอกที่บ้าน", "1441", "ตั้งรหัส"]', s)
for a, b in [
    ("import screens117 as s98\nimport lift", "import screens118 as s98"),
    ('STEPS = {0: {"who": "w", "b": HK["real"] + 0.6, "c": HK["pry"]}}', 'STEPS = {0: {"who": "w", "b": HK["first"], "c": HK["hour"]}}'),
    ('"sy": {1: 60, 7: 30, 2: -60, 6: -60}.get(i, 0)}', '"sy": {1: 140, 2: 60, 3: 120, 4: -150, 5: 80, 6: -150, 7: -150}.get(i, 0)}'),
    ("{lift.room()}{lift.sofa_front()}", "{sc.room()}{sc.sofa_back()}{sc.sofa_front()}"),
    ("{stamp_svg}{lift.shaft()}</g></svg>", "{stamp_svg}</g></svg>"),
    ('"""ตอน 117 ไฟดับ ติดลิฟต์ 7 ข้อ — ฉากในลิฟต์ + ฮุกลิฟต์ร่วงในปล่อง + มือถือจอใหญ่', '"""ตอน 118 มือถือหาย 1 ชั่วโมงแรก — ห้องนั่งเล่น 40+ + มือถือจอใหญ่ + ฮุกยอดเงินลดฮวบ'),
]:
    assert a in s, a[:60]
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8")

# ---------------- template.html ----------------
HOOK = r'''      // ----- ฮุก ep.118: ยอดเงินลดฮวบ (ผลก่อน) -> โทรหาเครื่อง -> ผิด! -> 1 ชม.แรก ทำอะไรก่อน? -> อย่าเพิ่ง! -----
      var HE = SCE[0];
      face("w", "o", 0);
      tl.set("#w-ph, #m-ph", { opacity: 0 }, 0); tl.set("#w-ph, #m-ph", { opacity: 1 }, SC[1]);
      tl.set("#hook .h1", { opacity: 1 }, 0); tl.set("#hook .h2", { opacity: 1 }, 0);
      tl.set("#hazw", { opacity: 1 }, 0); tl.set("#hazw", { opacity: 0 }, HE);
      loop(".haz", { opacity: 0.35 }, 0.3, HE - 0.2, 0.18);
      // ยอดเงินลด + รายการโอนออก
      var bal = { v: 248500 };
      function ub() { document.getElementById("balance").textContent = "฿" + Math.round(bal.v).toLocaleString("en-US"); }
      tl.fromTo(bal, { v: 248500 }, { v: 13260, duration: HK.first - 0.4, ease: "power2.in", immediateRender: false, onUpdate: ub }, 0.25);
      tl.fromTo(bal, { v: 248500 }, { v: 248500, duration: 0.01, immediateRender: false, onUpdate: ub }, 0);
      D.HOOKTX.forEach(function (t, k) {
        popIn("#tx" + k, t, 0.3);
        tl.fromTo("#redalert", { opacity: 0.9 }, { opacity: 0, duration: 0.45, ease: "power2.out", immediateRender: false }, t);
        tl.fromTo("#stagewrap", { x: -10, y: 6 }, { x: 0, y: 0, duration: 0.35, ease: "elastic.out(2, 0.25)", immediateRender: false }, t);
      });
      loop("#balance", { opacity: 0.45 }, 0.3, HK.first, 0.12);
      loop("#hook .h1", { color: "#ff3049" }, 0.3, HK.first, 0.15);
      // โทรหาเครื่อง
      ring(HK.first + 0.1, 1.4);
      // ผิด!
      tl.fromTo("#shout", { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.2, ease: "power3.out", immediateRender: false }, HK.wrong);
      tl.set("#shout", { opacity: 0 }, HK.hour + 0.4);
      tl.fromTo("#alarm", { opacity: 0.5 }, { opacity: 0, duration: 0.5, ease: "power2.out", immediateRender: false }, HK.wrong);
      tl.fromTo("#stagewrap", { x: -18, y: 10 }, { x: 0, y: 0, duration: 0.5, ease: "elastic.out(2, 0.25)", immediateRender: false }, HK.wrong);
      // 1 ชม.แรก ?
      loop("#q0", { scale: 1.12, svgOrigin: "0 0" }, HK.hour + 0.3, HE - 0.2, 0.25);
      tl.fromTo("#bigphone", { scale: 1 }, { scale: 1.08, svgOrigin: "870 380", duration: 0.14, yoyo: true, repeat: 1, immediateRender: false }, HK.one);
      // อย่าเพิ่ง!
      tl.fromTo("#shout2", { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.2, ease: "power3.out", immediateRender: false }, HK.stop);
      tl.set("#shout2", { opacity: 0 }, HK.seven - 0.1);
      tl.fromTo("#redalert", { opacity: 1 }, { opacity: 0, duration: 0.6, ease: "power2.out", immediateRender: false }, HK.stop);
      tl.fromTo("#stagewrap", { x: -16, y: 8 }, { x: 0, y: 0, duration: 0.45, ease: "elastic.out(2, 0.25)", immediateRender: false }, HK.stop);
      loop("#t0", { scale: 1.06 }, 0.3, HE - 0.2, 0.2);
      popIn("#hook .h3", HK.seven, 0.4);
      tl.fromTo("#hook .h2", { scale: 1 }, { scale: 1.12, duration: 0.12, yoyo: true, repeat: 1, immediateRender: false }, HK.seven);
      tl.fromTo("#hook .h3", { scale: 1 }, { scale: 1.2, duration: 0.14, yoyo: true, repeat: 1, immediateRender: false }, HK.save);
      tl.fromTo("#hook", { opacity: 1, y: 0 }, { opacity: 0, y: 60, duration: 0.3, ease: "power2.in", immediateRender: false }, SCE[0] - 0.3);

      // ----- รายละเอียดเฉพาะซีน -----
      loop("#s3a-pin", { y: -14 }, SC[3] + 0.2, SCE[3] - 0.1, 0.3);
      var pw = { n: 0 };
      tl.fromTo(pw, { n: 0 }, { n: 10, duration: 1.4, ease: "none", immediateRender: false,
        onUpdate: function () { document.getElementById("pw4").textContent = "••••••••••".slice(0, Math.round(pw.n)); } }, ST[4].b + 0.3);
      tl.fromTo(pw, { n: 0 }, { n: 0, duration: 0.01, immediateRender: false,
        onUpdate: function () { document.getElementById("pw4").textContent = ""; } }, 0);
      D.KNOCKS.slice(0, 6).forEach(function (kt, k) { tl.fromTo("#s7a-d" + k, { opacity: 0.25 }, { opacity: 1, duration: 0.05, immediateRender: false }, kt); });
      for (var r = 0; r < 3; r++) popIn("#r" + r, ST[8].rules[r], 0.45);
      popIn("#r3", ST[8].share, 0.45);
      face("w", "w", SC[8]); face("m", "w", SC[8]);
      tl.fromTo("#bigphone", { scale: 1 }, { scale: 1.06, svgOrigin: "870 380", duration: 0.2, yoyo: true, repeat: 1, immediateRender: false }, ST[8].dial);

'''
p = H / "template.html"
s = p.read_text(encoding="utf-8")
a, b = s.index("      // ----- ฮุก ep.117"), s.index("      capTimes.forEach")
p.write_text(s[:a] + HOOK + s[b:], encoding="utf-8")
patch("template.html", [
    ("ความปลอดภัย · ข้อมูลทั่วไป", "ภัยออนไลน์ · ข้อมูลทั่วไป"),
    ('<div class="h1">ลิฟต์ร่วง!?</div><div class="h2">ไฟดับ ติดลิฟต์ 7 ข้อ</div><div class="h3">คนอยู่คอนโด ต้องรู้ 📌</div>',
     '<div class="h1">มือถือหาย!</div><div class="h2">1 ชม.แรก ทำ 7 ข้อนี้</div><div class="h3">กดบันทึกไว้เลย 📌</div>'),
    ('<div class="rule no" id="r0">⚠ ไฟดับ · ไฟไหม้ · แผ่นดินไหว</div>', '<div class="rule ok" id="r0">① โทรธนาคารก่อน</div>'),
    ('<div class="rule no" id="r1">✕ ห้ามใช้ลิฟต์</div>', '<div class="rule ok" id="r1">② ระงับซิม</div>'),
    ('<div class="rule ok" id="r2">✓ ใช้บันได</div>', '<div class="rule ok" id="r2">③ ล็อกเครื่อง</div>'),
    ('<div class="rule sh" id="r3">แชร์ให้คนอยู่คอนโด · ออฟฟิศ</div>', '<div class="rule sh" id="r3">แชร์ให้พ่อแม่ · เพื่อนวัยเดียวกัน</div>'),
])
# รายการโอนออกในฮุก: ให้ build ส่งเวลาไปด้วย
patch("build.py", [("DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS, KNOCKS=KNOCKS)",
                    "HOOKTX = [round(HK['money'] + 0.1 + k * (HK['first'] - HK['money'] - 0.3) / 3, 2) for k in range(3)]\n"
                    "DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS, KNOCKS=KNOCKS, HOOKTX=HOOKTX)"),
                   ('"SCE": SCE, "KNOCKS": KNOCKS}', '"SCE": SCE, "KNOCKS": KNOCKS, "HOOKTX": HOOKTX}')])
print("patched")
