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
      tl.to(cam, { s: D.CAM0[2] * 1.08, duration: K.notman, ease: "none", onUpdate: applyCam }, 0);
      tl.to(cam, { fx: D.CAM[0][0], fy: D.CAM[0][1], s: D.CAM[0][2], duration: 0.7, ease: "power3.inOut", onUpdate: applyCam }, K.notman);
      tl.to(cam, { s: D.CAM[0][2] * 1.06, duration: SCE[0] - K.notman - 0.7, ease: "none", onUpdate: applyCam }, K.notman + 0.7);
      for (var i = 1; i < N; i++) {
        var c = D.CAM[i];
        tl.to(cam, { fx: c[0], fy: c[1], s: c[2], duration: 1.1, ease: "power2.inOut", onUpdate: applyCam }, SC[i] - 0.1);
        tl.to(cam, { s: c[2] * 1.07, duration: Math.max(0.5, SCE[i] - SC[i] - 1.1), ease: "none", onUpdate: applyCam }, SC[i] + 1.0);
      }
      document.querySelectorAll(".mi").forEach(function (m, i) { tl.to(m, { x: (i % 2 ? 260 : -260), duration: D.TOTAL, ease: "none" }, 0); });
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
      tl.to(".tw", { opacity: 0.3, duration: 0.5, yoyo: true, repeat: Math.floor(D.TOTAL / 0.5), ease: "sine.inOut", stagger: { each: 0.07, from: "random" } }, 0);
      // ---- data-t ----
      document.querySelectorAll("[data-t]").forEach(function (el) {
        var t = +el.dataset.t, k = el.dataset.k, d = +(el.dataset.d || 0.8);
        if (k === "draw") { tl.set(el, { strokeDasharray: 1, strokeDashoffset: 1 }, 0); tl.to(el, { strokeDashoffset: 0, duration: d, ease: "power1.inOut" }, t); }
        else if (k === "pop") tl.fromTo(el, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)", immediateRender: false }, t);
        else if (k === "fade") tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
        else if (k === "stamp") { tl.fromTo(el, { scale: 2.3, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.16, ease: "power3.in", immediateRender: false }, t);
                                  tl.fromTo("#mapwrap", { x: 0, y: 0 }, { x: 12, y: -6, duration: 0.04, yoyo: true, repeat: 3, immediateRender: false }, t + 0.15); }
      });
      var pop = function (sel, t) { tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)", immediateRender: false }, t); };
      var walk = function (sel, x0, t, d) { tl.fromTo(sel, { x: x0 }, { x: 0, duration: d, ease: "power1.out", immediateRender: true }, t); tl.fromTo(sel, { y: 0 }, { y: -14, duration: 0.15, yoyo: true, repeat: 2 * Math.max(1, Math.round(d / 0.3)) - 1, ease: "sine.inOut", immediateRender: false }, t); };
      var jump = function (sel, t, n) { tl.fromTo(sel, { y: 0 }, { y: -50, duration: 0.18, yoyo: true, repeat: 2 * n - 1, ease: "power2.out", immediateRender: false }, t); };
      var shake = function (sel, t, n, a) { tl.fromTo(sel, { x: 0 }, { x: a || 12, duration: 0.04, yoyo: true, repeat: n || 5, immediateRender: false }, t); };
      var flash = function (t) { tl.fromTo("#flash", { opacity: 0 }, { opacity: 0.85, duration: 0.06, yoyo: true, repeat: 3, immediateRender: false }, t); };
      var nagaDraw = function (p, t0, t1) {
        tl.set(["#" + p + "b", "#" + p + "bO"], { strokeDasharray: "1 1", strokeDashoffset: 1 }, 0);
        tl.to(["#" + p + "b", "#" + p + "bO"], { strokeDashoffset: 0, duration: t1 - t0, ease: "power2.inOut" }, t0);
        tl.set("#" + p + "bS", { opacity: 0.95 }, t1);
        tl.fromTo("#" + p + "h", { opacity: 0, scale: 0.2, svgOrigin: "0 0" }, { opacity: 1, scale: 1.25, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }, t1 - 0.05);
        tl.fromTo("#" + p + "h .eyeglow", { opacity: 0 }, { opacity: 1, duration: 0.2, yoyo: true, repeat: 7, immediateRender: false }, t1);
      };

      // ===== 0 ฮุก =====
      tl.to("#cityG", { scale: 0.86, duration: K.sink, ease: "none", svgOrigin: "0 0" }, 0);
      tl.fromTo("#lakeG", { opacity: 0, scale: 0.3, svgOrigin: "0 0" }, { opacity: 1, scale: 1, duration: 0.9, ease: "power2.out", immediateRender: false }, K.sink);
      tl.to("#cityG", { opacity: 0, scale: 0.55, y: 30, duration: 0.9, ease: "power2.in", svgOrigin: "0 0" }, K.sink);
      tl.fromTo(".mrp", { opacity: 0.9, scale: 0.4, svgOrigin: "0 0" }, { opacity: 0, scale: 1.6, duration: 1.4, ease: "power1.out", stagger: 0.3, immediateRender: false }, K.sink + 0.2);
      shake("#mapwrap", K.sink, 7);
      tl.fromTo("#h0", { scale: 1 }, { scale: 1.15, duration: 0.15, yoyo: true, repeat: 1, immediateRender: false }, K.night0);
      tl.set("#h0", { opacity: 0 }, K.notman - 0.05);
      tl.fromTo("#h1", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)", immediateRender: false }, K.notman);
      tl.set("#h1", { opacity: 0 }, K.naga - 0.05);
      tl.fromTo("#h2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, K.naga);
      tl.set("#h2", { opacity: 0 }, SCE[0] - 0.05);
      nagaDraw("n0", K.notman + 0.1, K.naga + 0.4);
      tl.to("#n0h", { scale: 1.1, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut", svgOrigin: "0 0" }, K.naga + 0.7);
      tl.fromTo("#aura", { opacity: 0, scale: 0.5, svgOrigin: "0 0" }, { opacity: 1, scale: 1.1, duration: 0.6, ease: "power2.out", immediateRender: false }, K.naga);
      flash(K.naga - 0.02);
      tl.fromTo("#mapwrap", { x: 0, y: 0 }, { x: 16, y: -8, duration: 0.04, yoyo: true, repeat: 9, immediateRender: false }, K.naga + 0.05);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.end + 0.2);
      tl.fromTo("#big", { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.end + 0.22);
      tl.fromTo("#root", { x: 0 }, { x: 16, duration: 0.05, yoyo: true, repeat: 5, immediateRender: false }, K.end + 0.52);
      tl.to(["#big", "#dim"], { opacity: 0, duration: 0.25 }, SCE[0] + 0.05);
      tl.fromTo("#k0-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -100, duration: 0.35, ease: "back.out(2)", immediateRender: false }, 0.3);
      tl.fromTo("#s0-roof", { y: -60 }, { y: 70, duration: K.night0 + 0.6, ease: "power1.in", immediateRender: false }, 0);
      tl.fromTo(".rp", { opacity: 0.9, scale: 0.4, transformOrigin: "700px 842px" }, { opacity: 0, scale: 1.4, duration: 1.2, ease: "power1.out", stagger: 0.25, repeat: 2, immediateRender: false }, K.sink);
      tl.set("#s0-ng", { y: 420 }, 0);
      tl.to("#s0-ng", { y: 0, duration: 0.5, ease: "back.out(1.4)" }, K.naga - 0.05);
      tl.to("#k0-ar", { rotation: 0, duration: 0.2 }, K.naga);
      pop("#s0-ex", K.naga + 0.1);
      jump("#k0j", K.naga + 0.05, 2);
      shake("#sc0", K.naga + 0.1, 5, 10);

      // ===== 1 ขบวนอพยพ =====
      walk("#s1-pr", 760, SC[1], 1.6);
      walk("#s1-folk", -520, K.south - 0.2, 1.4);
      tl.to(".hz", { y: -8, duration: 0.2, yoyo: true, repeat: 20, ease: "sine.inOut" }, SC[1]);
      pop("#s1-go", K.newc);
      // ===== 2 ริมโขง ป่ารก =====
      tl.fromTo("#s2-jg", { scale: 0.85, transformOrigin: "800px 1000px" }, { scale: 1.08, duration: SCE[2] - SC[2], ease: "none", immediateRender: false }, SC[2]);
      tl.fromTo("#s2-sw", { opacity: 0, y: 0 }, { opacity: 1, y: 40, duration: 0.8, repeat: 2, immediateRender: false }, K.thick);
      pop("#s2-yr", K.year);
      shake("#s2-kid", K.year + 0.1, 5, 6);
      // ===== 3 คืนนั้น ชายแปลกหน้า =====
      tl.set("#s3-man", { opacity: 0 }, SC[3]);
      tl.fromTo("#s3-man", { opacity: 0, x: 200 }, { opacity: 1, x: 0, duration: 1.0, ease: "power2.out", immediateRender: false }, K.man);
      tl.fromTo("#s3-tail", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.naga3);
      flash(K.naga3 - 0.02);
      shake("#mapwrap", K.naga3, 7, 14);
      pop("#s3-ex", K.naga3 + 0.1);
      jump("#s3-kid", K.naga3 + 0.05, 1);
      tl.fromTo(".eyeglow3", { scale: 0.6, opacity: 0.4, transformOrigin: "50% 50%" }, { scale: 1.3, opacity: 1, duration: 0.4, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, K.naga3 + 0.2);
      // ===== 4 นาคไถดิน =====
      nagaDraw("n4", K.coil - 0.2, K.plow + 0.6);
      tl.set("#moat4", { opacity: 1, strokeDasharray: 1, strokeDashoffset: 1 }, K.moat);
      tl.to("#moat4", { strokeDashoffset: 0, duration: 1.0, ease: "power2.inOut" }, K.moat);
      tl.fromTo("#s4-body", { x: -700 }, { x: 600, duration: K.onenight - K.snake + 0.8, ease: "none", immediateRender: true }, K.snake);
      tl.fromTo("#s4-body", { y: 0 }, { y: -30, duration: 0.3, yoyo: true, repeat: 15, ease: "sine.inOut", immediateRender: false }, K.snake);
      tl.set(["#s4-crack", "#s4-water"], { strokeDasharray: 1, strokeDashoffset: 1 }, SC[4]);
      tl.to("#s4-crack", { strokeDashoffset: 0, duration: 0.8, ease: "power2.in" }, K.plow);
      tl.to("#s4-water", { strokeDashoffset: 0, duration: 0.9, ease: "power1.inOut" }, K.moat);
      pop("#s4-spl", K.moat + 0.2);
      jump("#s4-kj", K.plow + 0.3, 3);
      shake("#sc4", K.plow + 0.3, 7, 10);
      pop("#s4-1n", K.onenight);
      // ===== 5 เวียงโยนกรุ่งเรือง =====
      jump("#s5-kid", K.name5, 1);
      pop("#s5-yr", K.long);
      // ===== 6 คำเตือน =====
      tl.fromTo("#s6-ng", { opacity: 0 }, { opacity: 0.95, duration: 0.8, immediateRender: false }, K.warn);
      tl.fromTo(".s6eye", { opacity: 0.3 }, { opacity: 1, duration: 0.3, yoyo: true, repeat: 9, immediateRender: false }, K.warn + 0.5);
      pop("#s6-sila", K.sila);
      tl.to("#dark6", { opacity: 0.55, duration: 1.0 }, K.decay);
      tl.to("#mapplane img", { filter: "sepia(.85) saturate(.9) contrast(1.2) brightness(.8) hue-rotate(22deg)", duration: 1.0 }, K.decay);
      tl.to("#mapplane img", { filter: "sepia(.85) saturate(1.15) contrast(1.15) brightness(1.3) hue-rotate(22deg)", duration: 0.4 }, SCE[6]);
      shake("#sc6", K.fall, 5, 8);
      // ===== 7 ปลาไหลเผือก + CTA =====
      tl.fromTo("#s7-eel", { y: 520 }, { y: 0, duration: 0.9, ease: "back.out(1.3)", immediateRender: true }, K.eel - 0.1);
      tl.fromTo("#s7-pull", { x: 0 }, { x: -14, duration: 0.12, yoyo: true, repeat: 15, ease: "sine.inOut", immediateRender: false }, SC[7]);
      pop("#s7-cmp", K.palm);
      jump("#s7-kid", K.eel + 0.1, 2);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.ep2 - 0.1);
      tl.fromTo("#endc", { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.ep2 - 0.08);
      tl.set("#t7", { opacity: 0 }, K.ep2 - 0.1);
      tl.set("#cmt", { opacity: 0 }, 0);
      tl.fromTo("#fol", { scale: 1 }, { scale: 1.15, duration: 0.25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, K.follow);
      pop("#cmt", K.eat);
      tl.fromTo("#cmt", { rotation: 0 }, { rotation: 4, duration: 0.12, yoyo: true, repeat: 7, immediateRender: false }, K.cmt);
      tl.fromTo("#k7-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -110, duration: 0.35, ease: "back.out(2)", immediateRender: false }, K.follow);
'''
