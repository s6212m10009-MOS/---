from pathlib import Path as _P
JS = (_P(__file__).parent if "__file__" in globals() else HERE).joinpath("js_generic.txt").read_text(encoding="utf-8") + r'''
      // ===== 0 ฮุก =====
      tl.fromTo("#lb0", { opacity: 0 }, { opacity: 1, duration: 0.9, immediateRender: false }, K.big0);
      tl.fromTo("#lb0", { fillOpacity: 0.2 }, { fillOpacity: 0.7, duration: 0.3, yoyo: true, repeat: 3, immediateRender: false }, K.big0 + 0.9);
      tl.set("#h0", { opacity: 0 }, K.map0 - 0.1);
      tl.fromTo("#h1", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power3.in", immediateRender: false }, K.map0);
      tl.set("#h1", { opacity: 0 }, SCE[0] - 0.05);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.pct + 0.6);
      tl.fromTo("#big", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.pct + 0.62);
      tl.fromTo("#root", { x: 0 }, { x: 14, duration: 0.05, yoyo: true, repeat: 5, immediateRender: false }, K.pct + 0.92);
      tl.to(["#big", "#dim"], { opacity: 0, duration: 0.25 }, SCE[0] + 0.15);
      tl.fromTo("#k0-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -100, duration: 0.35, ease: "back.out(2)", immediateRender: false }, K.left0);
      pop("#s0-pct", K.pct);
      // ===== 1 ปากน้ำ =====
      tl.fromTo("#s1-boats", { x: 700 }, { x: 0, duration: 2.0, ease: "power2.out", immediateRender: true }, K.ships - 0.3);
      [K.fort, K.fort + 0.7, K.aim].forEach(function (t, j) {
        tl.fromTo("#sc1 .mz", { opacity: 0 }, { opacity: 1, duration: 0.05, yoyo: true, repeat: 1, immediateRender: false }, t);
        tl.fromTo("#s1-splash", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.2, yoyo: true, repeat: 1, immediateRender: false }, t + 0.15);
        tl.fromTo("#s1-cfl", { opacity: 0 }, { opacity: 1, duration: 0.05, yoyo: true, repeat: 1, immediateRender: false }, t + 0.35);
        tl.fromTo("#sc1", { x: 0 }, { x: 10, duration: 0.04, yoyo: true, repeat: 3, immediateRender: false }, t + 0.05);
      });
      tl.fromTo("#s1-kid", { y: 0 }, { y: 120, duration: 0.3, ease: "power2.in", immediateRender: false }, K.fort);
      tl.to("#s1-kid", { y: 40, duration: 0.3 }, K.aim + 0.6);
      // ===== 2 คำขาด =====
      tl.fromTo("#s2-doc", { y: -400, rotation: -30, transformOrigin: "50% 50%" }, { y: 0, rotation: 0, duration: 0.3, ease: "power3.in", immediateRender: true }, K.ult);
      tl.fromTo("#sc2", { x: 0 }, { x: 12, duration: 0.04, yoyo: true, repeat: 3, immediateRender: false }, K.ult + 0.3);
      tl.fromTo("#of2-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: 40, duration: 0.25, yoyo: true, repeat: 1, immediateRender: false }, K.ult - 0.1);
      tl.fromTo("#s2-sweat", { opacity: 0, y: 0 }, { opacity: 1, y: 30, duration: 0.6, repeat: 3, immediateRender: false }, K.cede);
      tl.fromTo("#lb2", { opacity: 0 }, { opacity: 1, duration: 0.6, immediateRender: false }, K.cede + 0.4);
      pop("#s2-clock", K.h48 - 0.1);
      tl.fromTo("#s2-hand", { rotation: 0, svgOrigin: "0 0" }, { rotation: 720, duration: SCE[2] - K.h48, ease: "none", immediateRender: false }, K.h48);
      // ===== 3 สยามยอม =====
      tl.set("#s3-sig", { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
      tl.to("#s3-sig", { strokeDashoffset: 0, duration: 0.9, ease: "power1.inOut" }, K.yes + 0.2);
      tl.fromTo("#k3-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -12, duration: 0.15, yoyo: true, repeat: 5, immediateRender: false }, K.yes + 0.2);
      tl.fromTo("#s3-stamp", { opacity: 0, scale: 2.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.18, ease: "power3.in", immediateRender: false }, K.yes + 0.4);
      tl.fromTo("#k3-head", { y: 0 }, { y: 16, duration: 0.6, immediateRender: false }, K.colony);
      // ===== 4 WHAT IF =====
      whatif(K.wif);
      tl.fromTo("#s4-wif", { opacity: 0, scale: 2.5, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, K.wif);
      tl.to("#s4-wif", { opacity: 0, duration: 0.3 }, K.stay);
      tl.fromTo("#lb4", { opacity: 0 }, { opacity: 1, duration: 0.8, immediateRender: false }, K.wif + 0.3);
      walk("#s4-kid", -500, SC[4] + 0.2, 0.9); walk("#s4-lao", 500, SC[4] + 0.3, 0.9);
      tl.fromTo("#k4-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -110, duration: 0.25, ease: "back.out(2)", immediateRender: false }, K.lpb);
      tl.fromTo("#k4-ar", { rotation: -110 }, { rotation: -80, duration: 0.2, yoyo: true, repeat: 5, immediateRender: false }, K.lpb + 0.3);
      tl.fromTo("#lv4-al", { rotation: 0, transformOrigin: "100% 0%" }, { rotation: 110, duration: 0.25, ease: "back.out(2)", immediateRender: false }, K.vte);
      pop("#s4-noborder", K.mekong);
      // ===== 5 ใหญ่กว่าฝรั่งเศส + เขื่อน =====
      tl.fromTo("#s5-sw", { y: 0 }, { y: 36, duration: 0.12, immediateRender: false }, K.ours);
      tl.fromTo("#s5-glow", { opacity: 0 }, { opacity: 0.55, duration: 0.3, immediateRender: false }, K.ours + 0.1);
      tl.fromTo("#s5-bulb circle", { fill: "#fff3c4" }, { fill: "#ffe14a", duration: 0.2, immediateRender: false }, K.ours + 0.1);
      tl.fromTo("#k5", { y: 0 }, { y: -40, duration: 0.18, yoyo: true, repeat: 3, immediateRender: false }, K.ours + 0.3);
      tl.to("#mapplane img", { filter: "sepia(.9) saturate(1.25) contrast(1.12) brightness(1.12) hue-rotate(-6deg)", duration: 0.4 }, SCE[5] - 0.2);
      // ===== 6 หักมุม =====
      pop("#s6-wait", K.wait); tl.to("#s6-wait", { opacity: 0, duration: 0.3 }, K.lose);
      tl.fromTo("#s6-kid", { y: 0 }, { y: -40, duration: 0.15, yoyo: true, repeat: 1, immediateRender: false }, K.wait);
      tl.fromTo("#siam6", { opacity: 0 }, { opacity: 1, duration: 1.0, immediateRender: false }, K.all);
      tl.fromTo("#mapplane img", { filter: "sepia(.9) saturate(1.25) contrast(1.12) brightness(1.12) hue-rotate(-6deg)" }, { filter: "sepia(.9) saturate(1.1) contrast(1.2) brightness(.8) hue-rotate(-20deg)", duration: 0.5, immediateRender: false }, K.lose);
      tl.to("#mapplane img", { filter: "sepia(.9) saturate(1.25) contrast(1.12) brightness(1.12) hue-rotate(-6deg)", duration: 0.4 }, SCE[6] - 0.2);
      tl.fromTo("#s6-burma", { opacity: 0, scale: 2.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.18, ease: "power3.in", immediateRender: false }, K.burma);
      // ===== 7 ปิด =====
      tl.fromTo("#s7-beam", { rotation: -8, svgOrigin: "0 0" }, { rotation: 8, duration: 0.9, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, SC[7]);
      pop("#s7-cmt", K.cmt);
      tl.fromTo("#s7-cmt", { scale: 1 }, { scale: 1.08, duration: 0.35, yoyo: true, repeat: 5, immediateRender: false, transformOrigin: "50% 50%" }, K.cmt + 0.5);
      tl.fromTo("#k7-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -100, duration: 0.3, ease: "back.out(2)", immediateRender: false }, K.worth);
'''
