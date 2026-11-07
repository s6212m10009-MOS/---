"""แก้ template.html / build.py / lift.py จากของ ep.099 ให้เป็นตอน 117 (รันครั้งเดียว)"""
from pathlib import Path

H = Path(__file__).resolve().parent


def patch(name, pairs):
    p = H / name
    s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in s, (name, a[:70])
        s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")


HOOK = r'''      // ----- ฮุก ep.117: ลิฟต์ร่วงในปล่อง -> เบรกนิรภัยจับ "ผิดครับ" -> ในลิฟต์ มือกำลังงัดประตู ✕ -----
      var HE = SCE[0], SNAP = HK.fire + 0.25, DROP = 14 * 300, FALL = HK.wrong - SNAP;
      face("w", "o", 0);
      tl.set("#hook .h1", { opacity: 1 }, 0); tl.set("#hook .h2", { opacity: 1 }, 0);
      tl.set("#hazw", { opacity: 1 }, 0); tl.set("#hazw", { opacity: 0 }, HE);
      loop(".haz", { opacity: 0.35 }, HK.fall, HE - 0.2, 0.18);
      tl.fromTo("#carglow", { opacity: 0.05 }, { opacity: 0.55, duration: 0.06, yoyo: true, repeat: 5, immediateRender: false }, HK.fire);
      // สลิงขาด
      tl.set("#cab", { opacity: 1 }, 0); tl.set("#cab", { opacity: 0 }, SNAP); tl.set("#cabsnap", { opacity: 1 }, SNAP);
      tl.fromTo("#cabsnap", { y: 0, rotation: 0 }, { y: -300, rotation: 10, svgOrigin: "540 120", duration: 1.4, ease: "power2.out", immediateRender: false }, SNAP);
      tl.fromTo("#stagewrap", { x: -16, y: 10 }, { x: 0, y: 0, duration: 0.45, ease: "elastic.out(2, 0.25)", immediateRender: false }, SNAP);
      // ร่วง: โลกเลื่อนขึ้น + ตัวเลขชั้นวิ่งลง
      var fl = { v: 0 };
      function upd() { var n = 20 - Math.round(fl.v / 300); document.getElementById("bigfl").textContent = n; document.getElementById("lfl").textContent = n; }
      tl.fromTo("#floors", { y: 0 }, { y: -DROP, duration: FALL, ease: "power2.in", immediateRender: false }, SNAP);
      tl.fromTo("#floors", { y: -DROP }, { y: -(DROP + 180), duration: 0.5, ease: "power4.out", immediateRender: false }, HK.wrong);
      tl.fromTo(fl, { v: 0 }, { v: DROP, duration: FALL, ease: "power2.in", immediateRender: false, onUpdate: upd }, SNAP);
      tl.fromTo(fl, { v: DROP }, { v: DROP + 180, duration: 0.5, ease: "power4.out", immediateRender: false, onUpdate: upd }, HK.wrong);
      tl.fromTo(fl, { v: 0 }, { v: 0, duration: 0.01, immediateRender: false, onUpdate: upd }, HK.real);  // ภาพที่กลัว = ไม่จริง ลิฟต์ค้างชั้น 20
      tl.set("#flarrow", { opacity: 1 }, SNAP); tl.set("#flarrow", { opacity: 0 }, HK.wrong);
      tl.set("#streaks", { opacity: 0 }, 0); tl.set("#streaks", { opacity: 1 }, SNAP + 0.5); tl.set("#streaks", { opacity: 0 }, HK.wrong);
      tl.fromTo("#streaks", { y: 0 }, { y: -380, duration: 0.14, ease: "none", repeat: Math.floor((HK.wrong - SNAP - 0.5) / 0.14), immediateRender: false }, SNAP + 0.5);
      loop("#car", { x: 7 }, SNAP, HK.wrong, 0.04);
      loop("#hook .h1", { color: "#ff3049" }, HK.fall, HK.wrong, 0.15);
      // เบรกนิรภัยจับ: ประกายไฟ + กระแทก
      tl.set("#sparks", { opacity: 0 }, 0);
      tl.fromTo("#sparks", { opacity: 1 }, { opacity: 0.25, duration: 0.05, yoyo: true, repeat: 15, immediateRender: false }, HK.wrong - 0.05);
      tl.set("#sparks", { opacity: 0 }, HK.wrong + 0.9);
      tl.fromTo("#stagewrap", { x: 0, y: 34 }, { x: 0, y: 0, duration: 0.7, ease: "elastic.out(2.2, 0.2)", immediateRender: false }, HK.wrong + 0.05);
      tl.fromTo("#redalert", { opacity: 1 }, { opacity: 0, duration: 0.6, ease: "power2.out", immediateRender: false }, HK.wrong);
      tl.fromTo("#shout", { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.2, ease: "power3.out", immediateRender: false }, HK.wrong);
      tl.set("#shout", { opacity: 0 }, HK.real - 0.1);
      popIn("#brlbl", HK.brake, 0.45);
      loop("#brlbl", { scale: 1.06, svgOrigin: "945 410" }, HK.brake + 0.5, HK.real, 0.3);
      // ออกจากปล่อง -> ในลิฟต์จริง
      tl.fromTo("#shaft", { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, HK.real - 0.15);
      loop("#pry0", { x: 6 }, ST[0].b, HK.pry, 0.06);
      tl.fromTo("#shout2", { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.2, ease: "power3.out", immediateRender: false }, HK.pry);
      tl.set("#shout2", { opacity: 0 }, HK.seven - 0.1);
      tl.fromTo("#alarm", { opacity: 0.45 }, { opacity: 0, duration: 0.5, ease: "power2.out", immediateRender: false }, HK.pry);
      tl.fromTo("#stagewrap", { x: -16, y: 8 }, { x: 0, y: 0, duration: 0.45, ease: "elastic.out(2, 0.25)", immediateRender: false }, HK.pry);
      for (var tb = HK.real, per = 0.5; tb < HE - 0.4; tb += per) tl.fromTo("#redalert", { opacity: 0.6 }, { opacity: 0, duration: per * 0.85, ease: "power2.out", immediateRender: false }, tb);
      loop("#t0", { scale: 1.06 }, HK.fall, HE - 0.2, 0.2);
      popIn("#hook .h3", HK.seven, 0.4);
      tl.fromTo("#hook .h2", { scale: 1 }, { scale: 1.12, duration: 0.12, yoyo: true, repeat: 1, immediateRender: false }, HK.seven);
      tl.fromTo("#hook .h3", { scale: 1 }, { scale: 1.2, duration: 0.14, yoyo: true, repeat: 1, immediateRender: false }, HK.save);
      tl.fromTo("#hook", { opacity: 1, y: 0 }, { opacity: 0, y: 60, duration: 0.3, ease: "power2.in", immediateRender: false }, SCE[0] - 0.3);

      // ----- รายละเอียดเฉพาะซีน -----
      loop("#emlamp", { opacity: 0.75 }, SC[1], D.TOTAL - 0.2, 0.9);
      tl.fromTo("#emlamp", { opacity: 0.2 }, { opacity: 1, duration: 0.08, yoyo: true, repeat: 3, immediateRender: false }, ST[1].c);
      loop("#s2b-ring", { opacity: 0.15 }, ST[2].b, SCE[2] - 0.1, 0.1);
      loop("#bellbtn", { opacity: 0.4 }, ST[2].b, SCE[2] - 0.1, 0.1);
      tl.fromTo("#stagewrap", { y: -22 }, { y: 0, duration: 0.7, ease: "elastic.out(2, 0.2)", immediateRender: false }, ST[4].c);
      loop("#s4c-mv", { y: -6 }, ST[4].c, SCE[4] - 0.1, 0.18);
      tl.fromTo("#s5b-fan", { rotation: 0 }, { rotation: 900, svgOrigin: "0 0", duration: 2.4, ease: "power2.out", immediateRender: false }, ST[5].b);
      loop("#s6a-bat", { opacity: 0.2 }, SC[6] + 0.3, SCE[6] - 0.1, 0.3);
      D.KNOCKS.forEach(function (kt) {
        tl.fromTo("#s7a-fist", { x: 0 }, { x: -26, duration: 0.05, yoyo: true, repeat: 1, immediateRender: false }, kt - 0.05);
        tl.fromTo("#stagewrap", { x: -5 }, { x: 0, duration: 0.15, immediateRender: false }, kt);
      });
      for (var r = 0; r < 3; r++) popIn("#r" + r, ST[8].rules[r], 0.45);
      popIn("#r3", ST[8].share, 0.45);
      face("w", "w", SC[8]); face("m", "w", SC[8]);
      tl.fromTo("#bigphone", { scale: 1 }, { scale: 1.06, svgOrigin: "870 380", duration: 0.2, yoyo: true, repeat: 1, immediateRender: false }, ST[8].dial);

'''

p = H / "template.html"
s = p.read_text(encoding="utf-8")
a, b = s.index("      // ----- ฮุก -----"), s.index("      capTimes.forEach")
p.write_text(s[:a] + HOOK + s[b:], encoding="utf-8")
patch("template.html", [
    ("สุขภาพ · ข้อมูลทั่วไป", "ความปลอดภัย · ข้อมูลทั่วไป"),
    ('<div id="shout">แม่!!</div>', '<div id="shout">ผิด!</div><div id="shout2">อย่าเพิ่ง!</div>'),
    ("#shout { position: absolute; left: 60px; top: 360px;", "#shout, #shout2 { position: absolute; left: 60px; top: 360px;"),
    ('<div class="h1">แม่เจ็บหน้าอก!?</div><div class="h2">7 ข้อ หัวใจวาย</div><div class="h3">คนวัย 40+ ต้องรู้ 📌</div>',
     '<div class="h1">ลิฟต์ร่วง!?</div><div class="h2">ไฟดับ ติดลิฟต์ 7 ข้อ</div><div class="h3">คนอยู่คอนโด ต้องรู้ 📌</div>'),
    ('<div class="rule no" id="r0">✕ อย่ารอดูอาการ</div>', '<div class="rule no" id="r0">⚠ ไฟดับ · ไฟไหม้ · แผ่นดินไหว</div>'),
    ('<div class="rule no" id="r1">✕ ห้ามขับรถไปเอง</div>', '<div class="rule no" id="r1">✕ ห้ามใช้ลิฟต์</div>'),
    ('<div class="rule ok" id="r2">☎ โทร 1669 ทันที</div>', '<div class="rule ok" id="r2">✓ ใช้บันได</div>'),
    ('<div class="rule sh" id="r3">แชร์ให้พ่อแม่ · เพื่อนวัยเดียวกัน</div>', '<div class="rule sh" id="r3">แชร์ให้คนอยู่คอนโด · ออฟฟิศ</div>'),
])
patch("build.py", [
    ("DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS)",
     'KNOCKS = [round(float(k0) + d, 2) for k0 in np.arange(SC[7] + 0.4, STEPS[7]["b"] - 0.3, 1.1) for d in (0, 0.2, 0.4)]\n'
     "DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, HK=HK, STEPS=STEPS, KNOCKS=KNOCKS)"),
    ('{"HK": HK, "SC": SC, "SCE": SCE}', '{"HK": HK, "SC": SC, "SCE": SCE, "KNOCKS": KNOCKS}'),
])
patch("lift.py", [("            f'</g>')\n", "            + tx(1040, 740, \"ภาพจำลอง\", 26, \"#cfd5de\", 600, \"end\")\n            + '</g>')\n")])
print("patched")
