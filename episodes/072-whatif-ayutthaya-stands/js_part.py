JS = r'''
      var SC = D.SC, SCE = D.SCE, N = SC.length;
      // ---- กล้องแผนที่ ----
      var plane = document.getElementById("mapplane"), CY = 660, cam = { fx: D.CAM[0][0], fy: D.CAM[0][1], s: D.CAM[0][2] * 0.9, b: 0 };
      function applyCam() {
        plane.style.transform = "translate(" + (540 - cam.fx * cam.s) + "px," + (CY - cam.fy * cam.s) + "px) scale(" + cam.s + ")";
        plane.style.filter = cam.b > 0.05 ? "blur(" + cam.b.toFixed(1) + "px)" : "none";
        var pins = document.querySelectorAll(".pin"); for (var q = 0; q < pins.length; q++) { var el = pins[q]; el.setAttribute("transform", "translate(" + el.dataset.x + "," + el.dataset.y + ") scale(" + (1 / cam.s).toFixed(4) + ")"); }
        var lns = document.querySelectorAll(".ln"); for (var q2 = 0; q2 < lns.length; q2++) lns[q2].setAttribute("stroke-width", (lns[q2].dataset.w / cam.s).toFixed(2));
      }
      applyCam();
      tl.to(cam, { s: D.CAM[0][2] * 1.05, duration: SCE[0], ease: "power1.inOut", onUpdate: applyCam }, 0);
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
      // ---- องค์ประกอบที่มี data-t ----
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
      var pop = function (sel, t) { tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)", immediateRender: false }, t); };
      var walk = function (sel, x0, t, d) { tl.fromTo(sel, { x: x0 }, { x: 0, duration: d, ease: "power1.out", immediateRender: true }, t); tl.fromTo(sel, { y: 0 }, { y: -14, duration: 0.15, yoyo: true, repeat: 2 * Math.max(1, Math.round(d / 0.3)) - 1, ease: "sine.inOut", immediateRender: false }, t); };
      var calc = function (id, n, t, d) { var o = { v: 0 }, el = document.getElementById(id + "-n"); pop("#" + id, t); tl.to(o, { v: n, duration: d, ease: "power1.inOut", onUpdate: function () { el.textContent = Math.round(o.v); } }, t + 0.2); };
      var whatif = function (t) { tl.fromTo("#mapwrap", { scaleX: 1 }, { scaleX: 0.02, duration: 0.18, yoyo: true, repeat: 1, ease: "sine.in", transformOrigin: "50% 50%", immediateRender: false }, t - 0.2);
                                  tl.fromTo("#mapplane img", { filter: "sepia(.9) saturate(1.25) contrast(1.12) brightness(1.12) hue-rotate(-6deg)" }, { filter: "sepia(.6) saturate(1.6) contrast(1.1) brightness(1.25) hue-rotate(-12deg)", duration: 0.3, immediateRender: false }, t); };

      // ===== 0 ฮุก =====
      tl.set("#h0", { opacity: 0 }, K.bkk0 - 0.1);
      tl.fromTo("#h1", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power3.in", immediateRender: false }, K.bkk0);
      tl.set("#h1", { opacity: 0 }, SCE[0] - 0.05);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.end - 0.35);
      tl.fromTo("#big", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.end - 0.33);
      tl.fromTo("#root", { x: 0 }, { x: 14, duration: 0.05, yoyo: true, repeat: 5, immediateRender: false }, K.end - 0.03);
      tl.to(["#big", "#dim"], { opacity: 0, duration: 0.25 }, SCE[0] + 0.15);
      tl.fromTo("#k0-al", { rotation: 0, transformOrigin: "100% 0%" }, { rotation: -40, duration: 0.35, ease: "back.out(2)", immediateRender: false }, K.bkk0);
      pop("#s0-q", K.bkk0 + 0.3);
      // ===== 1 ล้อมกรุง =====
      walk("#s1-bm", 700, K.siege, 1.2);
      calc("s1-cal", 14, K.siege + 0.6, 1.4);
      tl.to("#s1-cal", { opacity: 0, duration: 0.3 }, K.wall);
      tl.set("#s1-crack", { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
      tl.to("#s1-crack", { strokeDashoffset: 0, duration: 0.35, ease: "power3.in" }, K.wall);
      tl.fromTo("#sc1", { x: 0 }, { x: 12, duration: 0.04, yoyo: true, repeat: 5, immediateRender: false }, K.wall + 0.35);
      tl.fromTo("#s1-fire", { opacity: 0 }, { opacity: 1, duration: 0.4, immediateRender: false }, K.burn);
      tl.fromTo("#fire", { opacity: 0 }, { opacity: 0.85, duration: 0.4, immediateRender: false }, K.burn);
      tl.to("#fire", { opacity: 0, duration: 0.5 }, SCE[1] - 0.5);
      var ems = document.querySelectorAll(".em");
      for (var e2 = 0; e2 < ems.length; e2++) tl.fromTo(ems[e2], { opacity: 0, y: 0, x: 0 }, { opacity: 1, y: -700 - (e2 % 5) * 120, x: ((e2 * 37) % 80) - 40, duration: 2.0 + (e2 % 4) * 0.3, ease: "power1.out", immediateRender: false }, K.burn + (e2 % 9) * 0.12);
      tl.to("#embers", { opacity: 0, duration: 0.4 }, SCE[1] - 0.3);
      tl.to("#s1-kid", { x: -700, duration: 1.4, ease: "power2.in" }, K.docs + 0.2);
      document.querySelectorAll(".lf").forEach(function (lf, j) { tl.fromTo(lf, { opacity: 0, x: 0, y: 0, rotation: 0 }, { opacity: 1, x: 60 + j * 50, y: -260 - j * 40, rotation: 120 + j * 40, duration: 1.2, ease: "power1.out", immediateRender: false }, K.docs + j * 0.1);
                                                     tl.to(lf, { fill: "#2a1606", opacity: 0, duration: 0.6 }, K.docs + 1.0 + j * 0.1); });
      // ===== 2 กู้เอกราช =====
      walk("#s2-tak", 900, K.taksin - 0.2, 1.2);
      walk("#s2-kid", -600, K.taksin + 0.3, 1.0);
      pop("#s2-go", K.thon);
      tl.to("#s2-tak", { x: 700, duration: 1.4, ease: "power2.in" }, K.bkk + 0.3);
      // ===== 3 จีนบุกพม่า =====
      walk("#s3-bm", 0, SC[3], 0.6);
      walk("#s3-qg", 500, K.china + 0.3, 1.0);
      tl.fromTo("#s3-gong", { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }, K.china);
      tl.fromTo("#s3-gong", { rotation: -6 }, { rotation: 6, duration: 0.07, yoyo: true, repeat: 11, transformOrigin: "50% 0%", immediateRender: false }, K.china + 0.3);
      tl.fromTo("#s3-kid", { y: 160 }, { y: 0, duration: 0.5, ease: "back.out(2)", immediateRender: true }, K.faster);
      pop("#s3-back", K.retreat);
      tl.to("#s3-bm", { x: -1100, duration: 1.2, ease: "power2.in" }, K.retreat + 0.3);
      // ===== 4 WHAT IF เมืองหลวงอยุธยา =====
      whatif(K.wif);
      tl.fromTo("#s4-wif", { opacity: 0, scale: 2.5, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, K.wif);
      tl.to("#s4-wif", { opacity: 0, duration: 0.3 }, K.bangkok);
      tl.fromTo("#s4-train", { x: -500 }, { x: 1200, duration: 4.5, ease: "none", immediateRender: true }, K.capital);
      tl.fromTo("#k4-al", { rotation: 0, transformOrigin: "100% 0%" }, { rotation: 100, duration: 0.3, ease: "back.out(2)", immediateRender: false }, K.capital);
      // ===== 5 มรดก =====
      tl.fromTo("#s5-book", { scale: 0.3, opacity: 0, transformOrigin: "50% 100%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, K.read - 0.2);
      pop("#s5-wow", K.read + 0.8);
      tl.to("#mapplane img", { filter: "sepia(.9) saturate(1.25) contrast(1.12) brightness(1.12) hue-rotate(-6deg)", duration: 0.4 }, SCE[5] - 0.2);
      // ===== 6 น้ำท่วม =====
      tl.fromTo("#fl6", { opacity: 0, scaleY: 0.2, transformOrigin: "50% 0%" }, { opacity: 1, scaleY: 1, duration: 2.0, ease: "power1.inOut", immediateRender: false }, K.lowland);
      tl.fromTo("#s6-water", { y: 220 }, { y: 0, duration: 3.0, ease: "power1.inOut", immediateRender: true }, K.lowland);
      tl.fromTo("#s6-rain", { y: -40 }, { y: 40, duration: 0.25, repeat: Math.ceil((SCE[6] - SC[6]) / 0.25), ease: "none", immediateRender: false }, SC[6]);
      tl.fromTo("#k6", { y: 0 }, { y: -30, duration: 0.15, yoyo: true, repeat: 1, immediateRender: false }, K.wait);
      // ===== 7 ปิด =====
      tl.fromTo("#s7-l", { rotation: 0, transformOrigin: "50% 100%" }, { rotation: -8, duration: 0.25, yoyo: true, repeat: 3, immediateRender: false }, K.ayu8);
      tl.fromTo("#s7-r", { rotation: 0, transformOrigin: "50% 100%" }, { rotation: 8, duration: 0.25, yoyo: true, repeat: 3, immediateRender: false }, K.bkk8);
      pop("#s7-cmt", K.cmt);
      tl.fromTo("#s7-cmt", { scale: 1 }, { scale: 1.08, duration: 0.35, yoyo: true, repeat: 5, immediateRender: false, transformOrigin: "50% 50%" }, K.cmt + 0.5);
'''
