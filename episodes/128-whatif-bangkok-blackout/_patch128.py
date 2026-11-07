"""แก้ template.html (สำเนาจาก ep.126) ให้เป็นตอน 128 — รันครั้งเดียว"""
import re
p = 'template.html'; s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


rep('#hook .h0 { font-size: 118px; color: #fff; }', '#hook .h0 { font-size: 230px; color: var(--yellow); letter-spacing: 4px; -webkit-text-stroke: 30px var(--ink); }')
rep('#hook .h1 { font-size: 165px; color: var(--yellow); margin-top: 40px; }', '#hook .h1 { font-size: 112px; color: #fff; margin-top: 10px; }')
rep('#hook .h2 { font-size: 160px; color: #ff4b3a; }', '#hook .h2 { font-size: 112px; color: #ff4b3a; margin-top: 16px; }')
rep('#hook { position: absolute; left: 0; top: 560px;', '#hook { position: absolute; left: 0; top: 470px;')
rep('<div id="brk"><b>ด่วน</b><span>กรมอุตุฯ ฉบับ 13 · ฝนหนักมาก นครฯ พัทลุง สงขลา</span></div>', '<div id="brk"><b>สมมติ</b><span>ไฟดับทั้งกรุงเทพฯ 1 คืน · 20:00 น.</span></div>')
rep('<div class="h0">ฝนหนักมาก กลับมา</div><div class="h1">หาดใหญ่</div><div class="h2">จะจมซ้ำไหม?</div>', '<div class="h0">WHAT IF</div><div class="h1">ไฟดับทั้งกรุงเทพฯ</div><div class="h2">1 คืน จะเกิดอะไร?</div>')
rep('<div id="st4" class="stamp no"', '<div id="st4" class="stamp us"')
rep('fillStamp("st1", "us", "A", "ย้ายรถ"); fillStamp("st2", "no", "B", "ยกของขึ้นที่สูง"); fillStamp("st3", "ne", "C", "พาคนในบ้านออกทันที");',
    'fillStamp("st1", "ok", "1", "น้ำดื่ม"); fillStamp("st2", "ok", "2", "ไฟฉาย"); fillStamp("st3", "ok", "3", "เงินสด");')
rep('"<span>สายด่วน ปภ. 1784</span>"', '"<span>ตื่นตัว ไม่ตื่นตระหนก</span>"')
rep('fill="#e8f4ff" opacity="0"', 'fill="#ffffff" opacity="0"')
rep('stroke="#4fc3ff" stroke-opacity="0.35" stroke-width="40"', 'stroke="#3ecf4a" stroke-opacity="0.45" stroke-width="40"')
rep('stroke="#c9f3ff" stroke-width="13"', 'stroke="#b8ffb0" stroke-width="13"')

a = s.index('// ===== ฮุกใหม่'); b = s.index('      // pins')
HOOK = '''// ===== ฮุก ep.128: WHAT IF ค้างตั้งแต่เฟรมแรก -> ไฟเมืองกะพริบแล้วดับทั้งเมือง -> "1 คืน จะเกิดอะไร?" =====
      var HE = SC[1] - 0.3, BL = D.BLACK;
      gsap.set(".db", { opacity: 0 });
      tl.set("#brk", { opacity: 1 }, 0); tl.to("#brk", { opacity: 0, duration: 0.3 }, HE);
      tl.fromTo("#brk b", { opacity: 1 }, { opacity: 0.25, duration: 0.3, yoyo: true, repeat: Math.floor(HE / 0.3) - 1, ease: "none", immediateRender: false }, 0);
      tl.fromTo("#mapg", { x: D.HOOK0[0], y: D.HOOK0[1], scale: D.HOOK0[2] }, { x: CAM[0][0], y: CAM[0][1], scale: CAM[0][2], duration: HE, ease: "sine.inOut", immediateRender: false }, 0);
      gsap.set("#lights", { opacity: 1 });
      tl.to("#lights", { opacity: 0.25, duration: 0.05 }, BL - 0.45); tl.to("#lights", { opacity: 1, duration: 0.05 }, BL - 0.35);
      tl.to("#lights", { opacity: 0.15, duration: 0.05 }, BL - 0.2); tl.to("#lights", { opacity: 0.9, duration: 0.05 }, BL - 0.12);
      tl.to("#lights", { opacity: 0, duration: 0.08 }, BL);
      gsap.set("#night", { opacity: 0.3 });
      tl.to("#night", { opacity: 0.78, duration: 0.1 }, BL);
      tl.to("#night", { opacity: 0.5, duration: 2.5, ease: "power1.inOut" }, BL + 1.2);
      tl.fromTo("#flash", { opacity: 0.45 }, { opacity: 0, duration: 0.25, ease: "power2.out", immediateRender: false }, BL);
      tl.fromTo("#vp", { x: -16, y: 10 }, { x: 0, y: 0, duration: 0.45, ease: "elastic.out(2, 0.25)", immediateRender: false }, BL);
      gsap.set("#hook .h0, #hook .h1", { opacity: 1 }); gsap.set("#hook .h2", { opacity: 0 });
      tl.fromTo("#hook .h0", { scale: 1 }, { scale: 1.06, duration: 0.6, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }, 0.05);
      tl.to("#hook .h1", { opacity: 0.35, duration: 0.05 }, BL); tl.to("#hook .h1", { opacity: 1, duration: 0.08 }, BL + 0.15);
      tl.fromTo("#hook .h2", { opacity: 0, scale: 2.8 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power4.out", immediateRender: false }, BL + 0.35);
      tl.fromTo("#hook", { x: -16, y: 10 }, { x: 0, y: 0, duration: 0.45, ease: "elastic.out(2, 0.25)", immediateRender: false }, BL + 0.45);
      tl.to("#hook", { y: -150, scale: 0.8, duration: 0.6, ease: "power2.inOut" }, 2.6);
      tl.to("#hook", { opacity: 0, y: -230, scale: 0.7, duration: 0.35, ease: "power2.in" }, HE);
      gsap.set("#mekong,#mkglow", { strokeDashoffset: 1.1, opacity: 1 });
      tl.fromTo("#mekong,#mkglow", { strokeDashoffset: 1.1 }, { strokeDashoffset: 0, duration: 1.4, ease: "power1.inOut", immediateRender: false }, at(1, 0.02));
      tl.fromTo("#mkglow", { strokeOpacity: 0.3 }, { strokeOpacity: 0.85, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, at(1, 0.15));
      tl.to("#mekong", { stroke: "#7a7f8a", duration: 0.15 }, at(1, 0.55)); tl.to("#mkglow", { strokeOpacity: 0, duration: 0.15 }, at(1, 0.55));
      tl.to("#mekong", { opacity: 0, duration: 0.4 }, SC[2]);

'''
s = s[:a] + HOOK + s[b:]
rep('''        tl.fromTo(id + " .plab", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)", immediateRender: false }, t);
      });''', '''        tl.fromTo(id + " .plab", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)", immediateRender: false }, t);
        tl.fromTo(id + " .pring", { scale: 1, opacity: 0.95 }, { scale: 5.5, opacity: 0, duration: 1.1, repeat: 3, ease: "power1.out", immediateRender: false }, t);
        tl.fromTo(id + " .pring2", { scale: 1, opacity: 0.8 }, { scale: 4, opacity: 0, duration: 1.1, repeat: 3, ease: "power1.out", immediateRender: false }, t + 0.45);
        tl.fromTo(id + " .pdot", { scale: 1 }, { scale: 1.35, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }, t);
      });
      gsap.set(".pring,.pring2,.pdot", { svgOrigin: "0 0" });''')
s, n = re.subn(r'\n[ \t]*tl\.fromTo\("#mkglow", \{ strokeOpacity: 0\.3 \}, \{ strokeOpacity: 0\.85, duration: 0\.6[^\n]*', '', s)
assert n == 1, n
rep('tl.fromTo("#dred", { opacity: 0 }, { opacity: 0.55, duration: 0.08, yoyo: true, repeat: 3, ease: "none", immediateRender: false }, at(4, 0.05));',
    'tl.fromTo("#dred", { opacity: 0 }, { opacity: 0.4, duration: 0.08, yoyo: true, repeat: 1, ease: "none", immediateRender: false }, D.WATER);')
rep('tl.to("#vg4", { x: 8, duration: 0.05, repeat: 5, yoyo: true }, at(4, 0.4));', 'tl.to("#vg4", { x: 8, duration: 0.05, repeat: 5, yoyo: true }, D.WATER + 0.1);')
rep('popIn("#v4h", at(4, 0.04)); popIn("#v4a", at(4, 0.12)); popIn("#v4b", at(4, 0.3)); popIn("#v4c", at(4, 0.55)); fadeIn("#v4k", at(4, 0.8));',
    'var W4 = SCE[4] - D.WATER; popIn("#v4h", D.WATER); popIn("#v4a", D.WATER + W4 * 0.2); popIn("#v4b", D.WATER + W4 * 0.45); popIn("#v4c", D.WATER + W4 * 0.68); fadeIn("#v4k", D.WATER + W4 * 0.8);')
# ฉาก 4 การ์ดเข้าหลัง "น้ำครับ" ไม่ใช่ต้นฉาก
rep('if (i >= 1 && i <= 4) {', 'if (i >= 1 && i <= 4) { var cin = i === 4 ? D.WATER - 0.35 : s + 0.3;')
rep('{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)", immediateRender: false }, s + 0.3);', '{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)", immediateRender: false }, cin);')
a = s.index('      var f = SC[5], dur = SCE[5] - SC[5];'); b = s.index('      capTimes.forEach')
S5 = '''      var f = SC[5];
      tl.fromTo("#vg5", { opacity: 0, y: 70, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)", immediateRender: false }, f + 0.1);
      tl.fromTo("#v5q", { opacity: 0, scale: 2.2, svgOrigin: "480 300" }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.out", immediateRender: false }, f + 0.9);
      tl.to("#vg5", { opacity: 0, y: -30, duration: 0.25, ease: "power2.in" }, D.ST[0] - 0.3);
      D.ST.forEach(function (t, k) {
        tl.fromTo("#st" + (k + 1), { opacity: 0, scale: 2.6, rotation: -22 }, { opacity: 1, scale: 1, rotation: k === 3 ? 3 : -4, duration: 0.35, ease: "power4.out", immediateRender: false }, t - 0.05);
      });

'''
s = s[:a] + S5 + s[b:]
open(p, 'w', encoding='utf-8').write(s)
print('ok')
