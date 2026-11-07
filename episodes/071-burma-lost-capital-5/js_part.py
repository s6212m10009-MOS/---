JS = r'''
      var SC = D.SC, SCE = D.SCE, N = SC.length;
      // ---- กล้องแผนที่ ----
      var plane = document.getElementById("mapplane"), CY = 660, cam = { fx: D.CAM0[0], fy: D.CAM0[1], s: D.CAM0[2], b: 0 };
      function applyCam() {
        plane.style.transform = "translate(" + (540 - cam.fx * cam.s) + "px," + (CY - cam.fy * cam.s) + "px) scale(" + cam.s + ")";
        plane.style.filter = cam.b > 0.05 ? "blur(" + cam.b.toFixed(1) + "px)" : "none";
        var pins = document.querySelectorAll(".pin"); for (var q = 0; q < pins.length; q++) { var el = pins[q]; el.setAttribute("transform", "translate(" + el.dataset.x + "," + el.dataset.y + ") scale(" + (1 / cam.s).toFixed(4) + ")"); }
        var lns = document.querySelectorAll(".ln"); for (var q2 = 0; q2 < lns.length; q2++) lns[q2].setAttribute("stroke-width", (lns[q2].dataset.w / cam.s).toFixed(2));
      }
      applyCam();
      tl.to(cam, { s: D.CAM0[2] * 1.06, duration: K.but - 0.3, ease: "none", onUpdate: applyCam }, 0);
      tl.to(cam, { fx: D.CAM[0][0], fy: D.CAM[0][1], s: D.CAM[0][2], duration: 0.75, ease: "power3.inOut", onUpdate: applyCam }, K.but - 0.25);
      tl.to(cam, { b: 7, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut", onUpdate: applyCam }, K.but - 0.25);
      tl.to(cam, { s: D.CAM[0][2] * 1.05, duration: SCE[0] - K.but - 0.6, ease: "none", onUpdate: applyCam }, K.but + 0.55);
      for (var i = 1; i < N; i++) {
        var c = D.CAM[i];
        tl.to(cam, { fx: c[0], fy: c[1], s: c[2], duration: 1.1, ease: "power2.inOut", onUpdate: applyCam }, SC[i] - 0.1);
        tl.to(cam, { s: c[2] * 1.07, duration: Math.max(0.5, SCE[i] - SC[i] - 1.1), ease: "none", onUpdate: applyCam }, SC[i] + 1.0);
      }
      for (var i = 0; i < N; i++) { if (i) tl.set("#ov" + i, { opacity: 1 }, SC[i]); if (i < N - 1) tl.set("#ov" + i, { opacity: 0 }, SCE[i]); }
      // ---- ฉากในกรอบ + ป้ายบน ----
      for (var i = 0; i < N; i++) {
        var s = SC[i], e = SCE[i];
        if (i) { tl.set("#sc" + i, { opacity: 1 }, s); tl.fromTo("#sc" + i, { scale: 1.06 }, { scale: 1, duration: 0.45, ease: "power2.out", immediateRender: false }, s);
                 tl.fromTo("#t" + i, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, s + 0.05); }
        if (i < N - 1) { tl.set("#sc" + i, { opacity: 0 }, e); if (i) tl.set("#t" + i, { opacity: 0 }, e - 0.05); }
        var hd = document.querySelectorAll("#sc" + i + " .hd");
        for (var q = 0; q < hd.length; q++) tl.fromTo(hd[q], { rotation: -4, transformOrigin: "50% 100%" }, { rotation: 4, duration: 0.6 + (q % 3) * 0.08, yoyo: true, repeat: Math.ceil((e - s) / 0.6), ease: "sine.inOut", immediateRender: false }, s);
      }
      tl.to(".fl", { scaleY: 1.18, scaleX: 0.92, transformOrigin: "50% 100%", duration: 0.16, yoyo: true, repeat: Math.floor(D.TOTAL / 0.16), ease: "sine.inOut", stagger: { each: 0.05, from: "random" } }, 0);
      tl.to(".sm", { y: -90, x: 30, duration: D.TOTAL, ease: "none", stagger: 0.2 }, 0);
      // ---- องค์ประกอบที่มี data-t (ลูกศร ตรา ป้าย) ----
      document.querySelectorAll("[data-t]").forEach(function (el) {
        var t = +el.dataset.t, k = el.dataset.k, d = +(el.dataset.d || 0.8);
        if (k === "draw") { tl.set(el, { strokeDasharray: 1, strokeDashoffset: 1 }, 0); tl.to(el, { strokeDashoffset: 0, duration: d, ease: "power1.inOut" }, t); }
        else if (k === "pop") tl.fromTo(el, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)", immediateRender: false }, t);
        else if (k === "fade") tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
        else if (k === "stamp") { tl.fromTo(el, { scale: 2.3, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.16, ease: "power3.in", immediateRender: false }, t);
                                  tl.fromTo("#mapwrap", { x: 0, y: 0 }, { x: 12, y: -6, duration: 0.04, yoyo: true, repeat: 3, immediateRender: false }, t + 0.15); }
        else if (k === "glow") { tl.fromTo(el, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1.4, duration: 0.5, immediateRender: false }, t);
                                 tl.to(el, { scale: 1.9, duration: 0.4, yoyo: true, repeat: 7, ease: "sine.inOut" }, t + 0.5); }
      });
      // ตัวนับเสียกรุง (เริ่มฉาก 1)
      tl.fromTo("#prog", { opacity: 0 }, { opacity: 1, duration: 0.4, immediateRender: false }, SC[1]);
      [K.grab, K.smash, K.burn + 0.4, K.avab + 0.3, K.mdy + 0.4].forEach(function (t, k) {
        tl.to("#pg" + k, { backgroundColor: "#b3261e", borderStyle: "solid", borderColor: "#ffcf4a", color: "#fff3e0", duration: 0.1 }, t);
        tl.fromTo("#pg" + k, { scale: 1.8 }, { scale: 1, duration: 0.25, ease: "power3.in", immediateRender: false }, t);
      });
      tl.fromTo("#pg5", { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }, K.six);
      tl.to("#prog", { opacity: 0, duration: 0.3 }, SC[7]);

      // ===== 0 ฮุก =====
      tl.fromTo("#mapwrap", { scaleY: 1 }, { scaleY: 0.94, duration: 0.18, yoyo: true, repeat: 1, ease: "sine.inOut", transformOrigin: "50% 0%", immediateRender: false }, K.but - 0.2);
      tl.set("#arr", { strokeDasharray: 1, strokeDashoffset: 0.55 }, 0);
      tl.to("#arr", { strokeDashoffset: 0, duration: 0.9, ease: "power2.out" }, 0);
      tl.fromTo("#sAyuS", { scale: 1.5, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.25, ease: "power3.in", immediateRender: false }, K.two - 0.05);
      tl.fromTo("#mapwrap", { x: 0 }, { x: 10, duration: 0.04, yoyo: true, repeat: 5, immediateRender: false }, K.two + 0.2);
      tl.fromTo(".gl", { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1.5, duration: 0.5, ease: "power2.out", immediateRender: false }, K.self + 0.2);
      tl.to(".gl", { scale: 2.1, duration: 0.35, yoyo: true, repeat: 7, ease: "sine.inOut" }, K.self + 0.7);
      tl.fromTo("#fire", { opacity: 0 }, { opacity: 1, duration: 0.4, immediateRender: false }, K.more - 0.1);
      tl.to("#fire", { opacity: 0.6, duration: 0.11, yoyo: true, repeat: 2 * Math.floor((SCE[0] - K.more - 0.8) / 0.22) - 1, ease: "none" }, K.more + 0.3);
      tl.to("#fire", { opacity: 0, duration: 0.4 }, SCE[0] - 0.4);
      var ems = document.querySelectorAll(".em");
      for (var e = 0; e < ems.length; e++) tl.fromTo(ems[e], { opacity: 0, y: 0, x: 0 }, { opacity: 1, y: -700 - (e % 5) * 120, x: ((e * 37) % 80) - 40, duration: 2.0 + (e % 4) * 0.3, ease: "power1.out", immediateRender: false }, K.more - 0.1 + (e % 9) * 0.1);
      tl.to("#embers", { opacity: 0, duration: 0.4 }, SCE[0] - 0.2);
      for (var s5 = 1; s5 <= 5; s5++) {
        var t5 = K.five - 0.04 + (s5 - 1) * 0.13;
        tl.set("#st" + s5 + "w", { opacity: 1 }, t5);
        tl.fromTo("#st" + s5, { scale: 2.3, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.14, ease: "power3.in", immediateRender: false }, t5);
        tl.fromTo("#mapwrap", { x: 0, y: 0 }, { x: (s5 % 2 ? 14 : -14), y: (s5 % 2 ? -8 : 8), duration: 0.04, yoyo: true, repeat: 1, immediateRender: false }, t5 + 0.13);
      }
      tl.set("#h0", { opacity: 0 }, K.but - 0.05);
      tl.fromTo("#h1", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)", immediateRender: false }, K.but);
      tl.set("#h1", { opacity: 0 }, K.five - 0.05);
      tl.fromTo("#h2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, K.five);
      tl.set("#h2", { opacity: 0 }, SCE[0] - 0.05);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.end);
      tl.fromTo("#big", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.end + 0.02);
      tl.fromTo("#root", { x: 0 }, { x: 18, duration: 0.05, yoyo: true, repeat: 5, immediateRender: false }, K.end + 0.32);
      tl.to(["#big", "#dim"], { opacity: 0, duration: 0.3 }, SCE[0] - 0.3);
      tl.fromTo("#s0-scroll", { scaleX: 0.15, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 0.6, ease: "back.out(1.6)", immediateRender: false }, 0.25);
      tl.fromTo("#k0-al", { rotation: 0, transformOrigin: "100% 0%" }, { rotation: 115, duration: 0.35, ease: "back.out(2)", immediateRender: false }, K.but);
      tl.fromTo("#k0j", { y: 0 }, { y: -50, duration: 0.18, yoyo: true, repeat: 3, ease: "power2.out", immediateRender: false }, K.five);
      tl.fromTo("#sc0", { x: 0 }, { x: 10, duration: 0.04, yoyo: true, repeat: 5, immediateRender: false }, K.five + 0.1);
      var pop = function (sel, t) { tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)", immediateRender: false }, t); };
      var walk = function (sel, x0, t, d) { tl.fromTo(sel, { x: x0 }, { x: 0, duration: d, ease: "power1.out", immediateRender: true }, t); tl.fromTo(sel, { y: 0 }, { y: -14, duration: 0.15, yoyo: true, repeat: 2 * Math.max(1, Math.round(d / 0.3)) - 1, ease: "sine.inOut", immediateRender: false }, t); };
      var calc = function (id, n, t, d) { var o = { v: 0 }, el = document.getElementById(id + "-n"); pop("#" + id, t); tl.to(o, { v: n, duration: d, ease: "power1.inOut", onUpdate: function () { el.textContent = Math.round(o.v); } }, t + 0.2); };
      pop("#s0-ex", K.more);
      // ===== 1 พุกาม =====
      tl.fromTo("#s1-kid", { y: 160 }, { y: 0, duration: 0.5, ease: "back.out(2)", immediateRender: true }, SC[1] + 0.2);
      tl.fromTo("#s1-mg", { x: -900 }, { x: 1500, duration: 2.4, ease: "none", immediateRender: true }, K.mongol - 0.2);
      tl.fromTo("#s1-mg", { y: 0 }, { y: -18, duration: 0.12, yoyo: true, repeat: 19, ease: "sine.inOut", immediateRender: false }, K.mongol - 0.2);
      tl.set("#s1-crack", { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
      tl.to("#s1-crack", { strokeDashoffset: 0, duration: 0.4, ease: "power3.in" }, K.mongol + 0.9);
      tl.fromTo("#s1-stupa", { rotation: 0, transformOrigin: "50% 100%" }, { rotation: 3, duration: 0.06, yoyo: true, repeat: 7, immediateRender: false }, K.mongol + 1.2);
      walk("#s1-br", -800, K.bro, 1.4);
      pop("#s1-up", K.up);
      // ===== 2 อังวะ =====
      walk("#s2-army", -900, K.army - 0.1, K.ava - K.army + 0.6);
      tl.fromTo("#s2-dl", { rotation: 0, transformOrigin: "0% 100%" }, { rotation: -85, duration: 0.35, ease: "power3.in", immediateRender: false }, K.smash);
      tl.fromTo("#s2-dr", { rotation: 0, transformOrigin: "100% 100%" }, { rotation: 85, duration: 0.35, ease: "power3.in", immediateRender: false }, K.smash);
      tl.fromTo("#sc2", { x: 0 }, { x: 12, duration: 0.04, yoyo: true, repeat: 5, immediateRender: false }, K.smash + 0.35);
      calc("s2-cal", 28, K.years, 1.6);
      tl.to("#s2-cal", { opacity: 0, duration: 0.3 }, K.bnn - 0.1);
      walk("#s2-bnn", 600, K.bnn, 0.8);
      pop("#s2-run", K.bnn + 0.7);
      tl.to("#s2-army", { x: -1200, duration: 1.0, ease: "power2.in" }, K.bnn + 0.8);
      // ===== 3 หงสาวดี =====
      walk("#s3-tg", 700, K.siege, 0.9); walk("#s3-ar", -700, K.siege + 0.3, 0.9);
      tl.fromTo("#s3-nd", { y: 120 }, { y: 0, duration: 0.4, ease: "back.out(2)", immediateRender: true }, K.nanda);
      tl.fromTo("#nd3-ar", { rotation: 0, transformOrigin: "0% 100%" }, { rotation: -10, duration: 0.25, yoyo: true, repeat: 5, immediateRender: false }, K.surr);
      tl.fromTo("#s3-fire", { opacity: 0 }, { opacity: 1, duration: 0.4, immediateRender: false }, K.burn);
      tl.fromTo("#s3-ash", { opacity: 0 }, { opacity: 1, duration: 0.9, immediateRender: false }, K.nare - 0.3);
      tl.to(["#s3-tg", "#s3-ar", "#s3-nd"], { opacity: 0, duration: 0.5 }, K.nare - 0.3);
      walk("#s3-ay", -800, K.nare, 1.2);
      pop("#s3-q", K.ash);
      tl.fromTo("#k3", { y: 0 }, { y: -30, duration: 0.2, yoyo: true, repeat: 1, immediateRender: false }, K.ash + 0.1);
      // ===== 4 มอญ =====
      walk("#s4-mon", -900, K.mon - 0.1, 1.4);
      calc("s4-cal", 12, K.y12, 1.0);
      tl.to("#s4-cal", { opacity: 0, duration: 0.3 }, K.avab);
      tl.fromTo("#s4-fire", { opacity: 0 }, { opacity: 1, duration: 0.4, immediateRender: false }, K.avab + 0.2);
      tl.fromTo("#k4", { y: 0 }, { y: -40, duration: 0.18, yoyo: true, repeat: 3, immediateRender: false }, K.dyn + 0.4);
      pop("#s4-two", K.two2);
      walk("#s4-alp", 700, K.alp - 0.1, 0.7);
      tl.to("#s4-mon", { x: -1300, duration: 0.9, ease: "power2.in" }, K.alp + 0.5);
      // ===== 5 อังกฤษ =====
      tl.fromTo("#s5-ship", { x: 900 }, { x: 0, duration: 2.0, ease: "power2.out", immediateRender: true }, K.brit);
      tl.to("#s5-smoke", { y: -40, x: 30, duration: SCE[5] - SC[5], ease: "none" }, SC[5]);
      tl.fromTo("#s5-br", { y: 200, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "back.out(2)", immediateRender: true }, K.mdy);
      tl.to("#s5-tb", { x: -900, duration: 2.4, ease: "power1.in" }, K.exile + 0.3);
      tl.to("#k5", { rotation: 12, transformOrigin: "50% 100%", duration: 0.5 }, K.close);
      pop("#s5-end", K.close + 0.3);
      // ===== 6 ครั้งที่ 6? =====
      pop("#s6-wait", K.wait); tl.to("#s6-wait", { opacity: 0, duration: 0.3 }, K.mon6 + 0.6);
      tl.fromTo("#s6-kid", { y: 0 }, { y: -40, duration: 0.15, yoyo: true, repeat: 1, immediateRender: false }, K.wait);
      tl.fromTo("#s6-ghost", { opacity: 0 }, { opacity: 0.55, duration: 0.8, immediateRender: false }, K.mon6);
      pop("#s6-sign", K.six);
      tl.fromTo("#s6-sign", { rotation: -6, transformOrigin: "50% 100%" }, { rotation: 6, duration: 0.25, yoyo: true, repeat: 7, immediateRender: false }, K.six + 0.4);
      // ===== 7 ปิด =====
      [K.n1, K.n2, K.n3, K.n4].forEach(function (t, k) { tl.fromTo("#r7" + k, { opacity: 0, y: 140 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)", immediateRender: false }, t); });
      pop("#s7-cmt", K.cmt);
      tl.fromTo("#s7-cmt", { scale: 1 }, { scale: 1.08, duration: 0.35, yoyo: true, repeat: 5, immediateRender: false, transformOrigin: "50% 50%" }, K.cmt + 0.5);
      tl.fromTo("#k7-al", { rotation: 0, transformOrigin: "100% 0%" }, { rotation: 100, duration: 0.3, ease: "back.out(2)", immediateRender: false }, K.who);
'''
