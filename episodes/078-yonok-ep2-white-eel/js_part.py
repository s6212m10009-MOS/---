JS = r'''
      var SC = D.SC, SCE = D.SCE, N = SC.length;
      // ---- กล้อง ----
      var plane = document.getElementById("mapplane"), CY = 640, cam = { fx: D.CAM0[0], fy: D.CAM0[1], s: D.CAM0[2] };
      function applyCam() {
        plane.style.transform = "translate(" + (540 - cam.fx * cam.s) + "px," + (CY - cam.fy * cam.s) + "px) scale(" + cam.s + ")";
        var pins = document.querySelectorAll(".pin"); for (var q = 0; q < pins.length; q++) { var el = pins[q]; el.setAttribute("transform", "translate(" + el.dataset.x + "," + el.dataset.y + ") scale(" + (1 / cam.s).toFixed(4) + ")"); }
        var lns = document.querySelectorAll(".ln"); for (var q2 = 0; q2 < lns.length; q2++) lns[q2].setAttribute("stroke-width", (lns[q2].dataset.w / cam.s).toFixed(2));
      }
      applyCam();
      tl.to(cam, { fx: D.CAM[0][0], fy: D.CAM[0][1], s: D.CAM[0][2], duration: SCE[0], ease: "power1.inOut", onUpdate: applyCam }, 0);
      for (var i = 1; i < N; i++) {
        var c = D.CAM[i];
        tl.to(cam, { fx: c[0], fy: c[1], s: c[2], duration: 1.1, ease: "power2.inOut", onUpdate: applyCam }, SC[i] - 0.1);
        tl.to(cam, { s: c[2] * 1.07, duration: Math.max(0.5, SCE[i] - SC[i] - 1.1), ease: "none", onUpdate: applyCam }, SC[i] + 1.0);
      }
      document.querySelectorAll(".mi").forEach(function (m, i) { tl.to(m, { x: (i % 2 ? 260 : -260), duration: D.TOTAL, ease: "none" }, 0); });
      for (var i = 0; i < N; i++) { if (i) tl.set("#ov" + i, { opacity: 1 }, SC[i]); if (i < N - 1) tl.set("#ov" + i, { opacity: 0 }, SCE[i]); }
      for (var i = 0; i < N; i++) {
        var s = SC[i], e = SCE[i];
        if (i) { tl.set("#sc" + i, { opacity: 1 }, s); tl.fromTo("#sc" + i, { scale: 1.06 }, { scale: 1, duration: 0.45, ease: "power2.out", immediateRender: false }, s);
                 tl.fromTo("#t" + i, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, s + 0.05); }
        if (i < N - 1) { tl.set("#sc" + i, { opacity: 0 }, e); if (i) tl.set("#t" + i, { opacity: 0 }, e - 0.05); }
        var hd = document.querySelectorAll("#sc" + i + " .hd");
        for (var q = 0; q < hd.length; q++) tl.fromTo(hd[q], { rotation: -4, transformOrigin: "50% 100%" }, { rotation: 4, duration: 0.6 + (q % 3) * 0.08, yoyo: true, repeat: Math.ceil((e - s) / 0.6), ease: "sine.inOut", immediateRender: false }, s);
      }
      tl.to(".fl", { scaleY: 1.18, scaleX: 0.92, transformOrigin: "50% 100%", duration: 0.16, yoyo: true, repeat: Math.floor(D.TOTAL / 0.16), ease: "sine.inOut", stagger: { each: 0.05, from: "random" } }, 0);
      tl.to(".tw", { opacity: 0.3, duration: 0.5, yoyo: true, repeat: Math.floor(D.TOTAL / 0.5), ease: "sine.inOut", stagger: { each: 0.07, from: "random" } }, 0);
      document.querySelectorAll("[data-t]").forEach(function (el) {
        var t = +el.dataset.t, k = el.dataset.k, d = +(el.dataset.d || 0.8);
        if (k === "draw") { tl.set(el, { strokeDasharray: 1, strokeDashoffset: 1 }, 0); tl.to(el, { strokeDashoffset: 0, duration: d, ease: "power1.inOut" }, t); }
        else if (k === "pop") tl.fromTo(el, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }, t);
        else if (k === "fade") tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
        else if (k === "stamp") { tl.fromTo(el, { scale: 2.3, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.16, ease: "power3.in", immediateRender: false }, t);
                                  tl.fromTo("#mapwrap", { x: 0, y: 0 }, { x: 12, y: -6, duration: 0.04, yoyo: true, repeat: 3, immediateRender: false }, t + 0.15); }
      });
      var pop = function (sel, t) { tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)", immediateRender: false }, t); };
      var walk = function (sel, x0, t, d) { tl.fromTo(sel, { x: x0 }, { x: 0, duration: d, ease: "power1.out", immediateRender: true }, t); tl.fromTo(sel, { y: 0 }, { y: -14, duration: 0.15, yoyo: true, repeat: 2 * Math.max(1, Math.round(d / 0.3)) - 1, ease: "sine.inOut", immediateRender: false }, t); };
      var jump = function (sel, t, n) { tl.fromTo(sel, { y: 0 }, { y: -50, duration: 0.18, yoyo: true, repeat: 2 * n - 1, ease: "power2.out", immediateRender: false }, t); };
      var shake = function (sel, t, n, a) { tl.fromTo(sel, { x: 0 }, { x: a || 12, duration: 0.04, yoyo: true, repeat: n || 5, immediateRender: false }, t); };
      var flash = function (t, o) { tl.fromTo("#flash", { opacity: 0 }, { opacity: o || 0.85, duration: 0.06, yoyo: true, repeat: 3, immediateRender: false }, t); };

      // ===== 0 ฮุก =====
      tl.set("#h0", { opacity: 0 }, K.only - 0.05);
      tl.fromTo("#h1", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)", immediateRender: false }, K.only);
      tl.set("#h1", { opacity: 0 }, SCE[0] - 0.05);
      tl.fromTo("#cp0", { scale: 1.8 }, { scale: 1.95, duration: K.surv, ease: "none", svgOrigin: "0 0", immediateRender: false }, 0);
      shake("#mapwrap", K.surv, 5, 10);
      tl.fromTo("#s0-glow", { opacity: 0.4 }, { opacity: 1, duration: 0.3, yoyo: true, repeat: 9, immediateRender: false }, K.only);
      pop("#s0-ok", K.surv);
      tl.fromTo("#k0-head", { x: 0 }, { x: 20, duration: 0.3, immediateRender: false }, K.only);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.end + 0.15);
      tl.fromTo("#big", { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.end + 0.17);
      tl.fromTo("#root", { x: 0 }, { x: 16, duration: 0.05, yoyo: true, repeat: 5, immediateRender: false }, K.end + 0.47);
      tl.to(["#big", "#dim"], { opacity: 0, duration: 0.25 }, SCE[0] + 0.05);
      // ===== 1 ทวน EP1 =====
      tl.set(["#n1b", "#n1bO"], { strokeDasharray: "1 1", strokeDashoffset: 1 }, 0);
      tl.to(["#n1b", "#n1bO"], { strokeDashoffset: 0, duration: 1.2, ease: "power2.inOut" }, K.naga1);
      tl.set("#n1bS", { opacity: 0.95 }, K.naga1 + 1.2);
      tl.fromTo("#n1h", { opacity: 0, scale: 0.2, svgOrigin: "0 0" }, { opacity: 1, scale: 1.2, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }, K.naga1 + 1.15);
      tl.fromTo("#s1-nb", { y: 300 }, { y: 0, duration: 0.8, ease: "back.out(1.3)", immediateRender: true }, K.naga1);
      pop("#s1-ep", SC[1] + 0.2);
      // ===== 2 ลากแห ปลาไหลโผล่ =====
      tl.fromTo("#s2-pull", { x: 0 }, { x: -14, duration: 0.12, yoyo: true, repeat: 25, ease: "sine.inOut", immediateRender: false }, K.heavy);
      tl.fromTo("#s2-eel", { y: 560 }, { y: 0, duration: 1.0, ease: "back.out(1.3)", immediateRender: true }, K.what);
      tl.fromTo("#s2-eye", { y: 560 }, { y: 0, duration: 1.0, ease: "back.out(1.3)", immediateRender: true }, K.what);
      jump("#s2-kid", K.eel, 2);
      pop("#s2-wow", K.palm);
      shake("#sc2", K.eel, 5, 10);
      // ===== 3 ผู้เฒ่าเตือน =====
      walk("#s3-walk", 500, SC[3] + 0.2, 1.4);
      tl.fromTo("#e3-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -60, duration: 0.25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, K.elder);
      pop("#s3-no", K.elder + 0.3);
      tl.fromTo("#s3-sc", { opacity: 0 }, { opacity: 1, duration: 0.6, immediateRender: false }, K.notfish);
      tl.fromTo("#s3-eye", { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.6, duration: 0.25, yoyo: true, repeat: 7, immediateRender: false }, K.notfish);
      tl.fromTo(".redglow", { scale: 0.6, opacity: 0.4, transformOrigin: "50% 50%" }, { scale: 1.3, opacity: 1, duration: 0.4, yoyo: true, repeat: 15, ease: "sine.inOut", immediateRender: false }, SC[3]);
      // ===== 4 แจกทุกบ้าน =====
      walk("#s4-kid", -400, K.share - 0.2, 1.2);
      walk("#s4-ppl", 500, K.lord - 0.2, 1.0);
      tl.fromTo("#s4-dark", { opacity: 0 }, { opacity: 0.55, duration: SCE[4] - SC[4], ease: "none", immediateRender: false }, SC[4]);
      pop("#s4-all", K.alleat);
      // ===== 5 บ้านแม่ม่าย =====
      walk("#s5-kid", -400, SC[5] + 0.1, 1.0);
      tl.fromTo("#w5-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -70, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, K.refuse);
      pop("#s5-no", K.refuse);
      tl.to("#s5-kid", { x: -500, duration: 1.0, ease: "power1.in" }, K.sense);
      tl.to("#s5-wd", { x: 300, duration: 0.8, ease: "power1.inOut" }, K.sense + 0.6);
      tl.fromTo("#s5-door", { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, K.sense + 1.5);
      tl.to("#dark5", { opacity: 0.45, duration: 0.8 }, K.widow);
      tl.fromTo(".wglow", { scale: 0.6, opacity: 0.5, transformOrigin: "50% 50%" }, { scale: 1.4, opacity: 1, duration: 0.45, yoyo: true, repeat: 11, ease: "sine.inOut", immediateRender: false }, K.widow);
      // ===== 6 ฟ้าร้อง 3 ครั้ง =====
      [K.th1, K.th2, K.th3].forEach(function (t, j) {
        flash(t - 0.05, 0.5 + j * 0.2);
        tl.fromTo("#s6-win", { opacity: 0 }, { opacity: 1, duration: 0.05, yoyo: true, repeat: 3, immediateRender: false }, t - 0.05);
        tl.fromTo("#mapwrap", { x: 0, y: 0 }, { x: 8 + j * 8, y: -4 - j * 4, duration: 0.04, yoyo: true, repeat: 5 + j * 4, immediateRender: false }, t);
        tl.fromTo("#s6-pots", { x: 0 }, { x: 6 + j * 5, duration: 0.05, yoyo: true, repeat: 5 + j * 4, immediateRender: false }, t);
        tl.fromTo("#s6-n" + (j + 1), { opacity: 0, scale: 2.2, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.2, ease: "power3.in", immediateRender: false }, t);
        tl.to("#s6-n" + (j + 1), { opacity: 0, duration: 0.3 }, (j < 2 ? [K.th2, K.th3][j] : SCE[6]) - 0.3);
      });
      jump("#s6-kid", K.th1, 1); jump("#s6-kid", K.th3, 2);
      // ===== 7 ดินแยก + CTA =====
      tl.set(".crk", { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
      tl.to(".crk", { strokeDashoffset: 0, duration: 0.6, ease: "power3.in", stagger: 0.15 }, K.crack + 0.2);
      shake("#mapwrap", K.crack + 0.3, 11, 16);
      tl.set(["#s7-cr", "#s7-wt"], { strokeDasharray: 1, strokeDashoffset: 1 }, SC[7]);
      tl.to("#s7-cr", { strokeDashoffset: 0, duration: 0.6, ease: "power3.in" }, K.crack + 0.2);
      tl.to("#s7-wt", { strokeDashoffset: 0, duration: 0.8 }, K.crack + 0.7);
      tl.to("#s7-kid", { x: 60, duration: 0.3 }, K.crack + 0.4);
      shake("#sc7", K.crack + 0.3, 11, 12);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.ep3 - 0.1);
      tl.fromTo("#endc", { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.ep3 - 0.08);
      tl.set("#t7", { opacity: 0 }, K.ep3 - 0.1);
      tl.set("#cmt", { opacity: 0 }, 0);
      tl.fromTo("#fol", { scale: 1 }, { scale: 1.15, duration: 0.25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, K.follow);
      pop("#cmt", K.who);
      tl.fromTo("#cmt", { rotation: 0 }, { rotation: 4, duration: 0.12, yoyo: true, repeat: 7, immediateRender: false }, K.cmt);
'''
