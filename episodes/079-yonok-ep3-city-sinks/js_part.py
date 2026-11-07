JS = r'''
      var SC = D.SC, SCE = D.SCE, N = SC.length;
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
      tl.to(".tw", { opacity: 0.3, duration: 0.5, yoyo: true, repeat: Math.floor(D.TOTAL / 0.5), ease: "sine.inOut", stagger: { each: 0.07, from: "random" } }, 0);
      tl.fromTo(".wglow", { scale: 0.6, opacity: 0.5, transformOrigin: "50% 50%" }, { scale: 1.3, opacity: 1, duration: 0.45, yoyo: true, repeat: Math.floor(D.TOTAL / 0.45), ease: "sine.inOut", immediateRender: false }, 0);
      document.querySelectorAll("[data-t]").forEach(function (el) {
        var t = +el.dataset.t, k = el.dataset.k, d = +(el.dataset.d || 0.8);
        if (k === "draw") { tl.set(el, { strokeDasharray: 1, strokeDashoffset: 1 }, 0); tl.to(el, { strokeDashoffset: 0, duration: d, ease: "power1.inOut" }, t); }
        else if (k === "pop") tl.fromTo(el, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2.5)", immediateRender: false }, t);
        else if (k === "fade") tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
        else if (k === "stamp") { tl.fromTo(el, { scale: 2.3, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.16, ease: "power3.in", immediateRender: false }, t);
                                  tl.fromTo("#mapwrap", { x: 0, y: 0 }, { x: 12, y: -6, duration: 0.04, yoyo: true, repeat: 3, immediateRender: false }, t + 0.15); }
      });
      var pop = function (sel, t) { tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)", immediateRender: false }, t); };
      var walk = function (sel, x0, t, d) { tl.fromTo(sel, { x: x0 }, { x: 0, duration: d, ease: "power1.out", immediateRender: true }, t); tl.fromTo(sel, { y: 0 }, { y: -14, duration: 0.15, yoyo: true, repeat: 2 * Math.max(1, Math.round(d / 0.3)) - 1, ease: "sine.inOut", immediateRender: false }, t); };
      var jump = function (sel, t, n) { tl.fromTo(sel, { y: 0 }, { y: -50, duration: 0.18, yoyo: true, repeat: 2 * n - 1, ease: "power2.out", immediateRender: false }, t); };
      var shake = function (sel, t, n, a) { tl.fromTo(sel, { x: 0 }, { x: a || 12, duration: 0.04, yoyo: true, repeat: n || 5, immediateRender: false }, t); };
      var flash = function (t, o) { tl.fromTo("#flash", { opacity: 0 }, { opacity: o || 0.85, duration: 0.06, yoyo: true, repeat: 3, immediateRender: false }, t); };
      var OLD = "sepia(.85) saturate(1.15) contrast(1.15) brightness(1.3) hue-rotate(22deg)", REAL = "sepia(0) saturate(1.25) contrast(1.05) brightness(1.25) hue-rotate(0deg)";
      var toReal = function (t, d) { tl.fromTo("#mapplane img", { filter: OLD }, { filter: REAL, duration: d, immediateRender: false }, t);
                                     tl.fromTo(["#night", "#paper", "#grain", "#oldmap"], { opacity: 1 }, { opacity: 0.12, duration: d, immediateRender: false }, t); };
      var toOld = function (t, d) { tl.to("#mapplane img", { filter: OLD, duration: d }, t); tl.to(["#night", "#paper", "#grain", "#oldmap"], { opacity: 1, duration: d }, t); };
      var sinkCity = function (p, t0, t1) {
        tl.set("." + p, { opacity: 1 }, 0);
        tl.to("." + p, { opacity: 0, scale: 0.4, svgOrigin: "0 0", duration: 0.4, stagger: { each: (t1 - t0) / 40, from: "random" } }, t0);
        tl.to("." + p + "t", { opacity: 0, y: 30, duration: 0.6 }, t1 - 0.3);
        tl.to("." + p + "w", { opacity: 0, duration: 0.8 }, t1);
      };

      // ===== 0 ฮุก =====
      tl.set(".crk0", { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
      tl.to(".crk0", { strokeDashoffset: 0, duration: 0.5, ease: "power3.in", stagger: 0.1 }, 0.1);
      tl.fromTo("#lk0", { opacity: 0, scale: 0.3, svgOrigin: "0 0" }, { opacity: 1, scale: 1, duration: 1.4, ease: "power2.out", immediateRender: false }, 0.5);
      sinkCity("h0", 0.4, K.left - 0.2);
      shake("#mapwrap", 0.1, 11, 14);
      tl.set("#h0", { opacity: 0 }, K.left - 0.05);
      tl.fromTo("#h1", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)", immediateRender: false }, K.left);
      tl.set("#h1", { opacity: 0 }, K.real0 - 0.05);
      tl.fromTo("#h2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, K.real0);
      tl.set("#h2", { opacity: 0 }, SCE[0] - 0.05);
      toReal(K.real0 - 0.1, 0.3); toOld(SCE[0] - 0.3, 0.3);
      pop("#s0-real", K.real0);
      tl.fromTo("#k0-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -90, duration: 0.35, ease: "back.out(2)", immediateRender: false }, K.there);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.end + 0.15);
      tl.fromTo("#big", { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.end + 0.17);
      tl.fromTo("#root", { x: 0 }, { x: 16, duration: 0.05, yoyo: true, repeat: 5, immediateRender: false }, K.end + 0.47);
      tl.to(["#big", "#dim"], { opacity: 0, duration: 0.25 }, SCE[0] + 0.05);
      // ===== 1 ทวน EP2 =====
      pop("#s1-ep", SC[1] + 0.2);
      [0, 0.35, 0.7].forEach(function (d, j) { flash(K.thunder1 + d, 0.5 + j * 0.15); tl.fromTo("#s1-win", { opacity: 0 }, { opacity: 1, duration: 0.05, yoyo: true, repeat: 3, immediateRender: false }, K.thunder1 + d); });
      shake("#mapwrap", K.thunder1, 9, 12); jump("#s1-kid", K.thunder1, 2);
      // ===== 2 เมืองจม =====
      tl.set(".crk2", { strokeDasharray: 1, strokeDashoffset: 1 }, 0);
      tl.to(".crk2", { strokeDashoffset: 0, duration: 0.6, ease: "power3.in", stagger: 0.15 }, K.split);
      shake("#mapwrap", K.split, 11, 14);
      tl.fromTo("#lk2", { opacity: 0, scale: 0.2, svgOrigin: "0 0" }, { opacity: 1, scale: 1, duration: SCE[2] - K.gush, ease: "power1.inOut", immediateRender: false }, K.gush);
      sinkCity("h2", K.wat - 0.3, SCE[2] - 0.6);
      tl.set("#s2-crack", { strokeDasharray: 1, strokeDashoffset: 1 }, SC[2]);
      tl.to("#s2-crack", { strokeDashoffset: 0, duration: 0.6, ease: "power3.in" }, K.split);
      shake("#sc2", K.split + 0.2, 9, 12);
      tl.fromTo("#s2-water", { y: 1100 }, { y: 860, duration: 0.8, ease: "power2.out", immediateRender: true }, K.gush);
      tl.to("#s2-water", { y: 640, duration: SCE[2] - K.wat, ease: "none" }, K.wat);
      tl.to("#s2-city", { y: 260, duration: SCE[2] - K.wat, ease: "power1.in" }, K.wat);
      tl.fromTo("#s2-kid", { y: 0 }, { y: -260, duration: SCE[2] - K.wat, ease: "none", immediateRender: false }, K.wat);
      tl.fromTo("#k2", { rotation: -4, transformOrigin: "50% 100%" }, { rotation: 4, duration: 0.4, yoyo: true, repeat: 20, ease: "sine.inOut", immediateRender: false }, K.gush);
      // ===== 3 รุ่งเช้า =====
      tl.fromTo("#s3-mist", { x: -200 }, { x: 200, duration: SCE[3] - SC[3], ease: "none", immediateRender: false }, SC[3]);
      pop("#s3-is2", K.island);
      // ===== 4 เวียงหนองล่ม =====
      pop("#s4-mm", K.mmai);
      // ===== 5 ปัจจุบัน: ภาพดาวเทียมสีจริง =====
      toReal(SC[5] - 0.1, 0.8);
      tl.fromTo("#mapwrap", { scaleX: 1 }, { scaleX: 0.02, duration: 0.18, yoyo: true, repeat: 1, ease: "sine.in", transformOrigin: "50% 50%", immediateRender: false }, SC[5] - 0.2);
      tl.fromTo(".bd", { x: 0, y: 0 }, { x: 260, y: -60, duration: SCE[5] - SC[5], ease: "none", immediateRender: false }, SC[5]);
      pop("#s5-now", K.today);
      tl.fromTo("#k5-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -60, duration: 0.3, ease: "back.out(2)", immediateRender: false }, K.wet);
      // ===== 6 รอยเลื่อน =====
      tl.fromTo(".qk", { opacity: 0.9, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 0, scale: 3, duration: 1.2, stagger: 0.6, repeat: 3, ease: "power1.out", immediateRender: false }, K.ancient);
      shake("#mapwrap", K.ancient + 0.2, 9, 10);
      tl.set(["#s6-crack", "#s6-seis"], { strokeDasharray: 1, strokeDashoffset: 1 }, SC[6]);
      tl.to("#s6-seis", { strokeDashoffset: 0, duration: 2.2, ease: "none" }, K.fault);
      tl.to("#s6-crack", { strokeDashoffset: 0, duration: 0.6, ease: "power3.in" }, K.ancient);
      shake("#sc6", K.ancient + 0.3, 7, 8);
      pop("#s6-q", K.some + 0.2);
      // ===== 7 ปิดซีรีส์ =====
      tl.fromTo("#s7-l", { rotation: 0, transformOrigin: "50% 100%" }, { rotation: -6, duration: 0.2, yoyo: true, repeat: 3, immediateRender: false }, K.eel);
      tl.fromTo("#s7-r", { rotation: 0, transformOrigin: "50% 100%" }, { rotation: 6, duration: 0.2, yoyo: true, repeat: 3, immediateRender: false }, K.quake);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.cmt - 0.1);
      tl.fromTo("#endc", { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.cmt - 0.08);
      tl.set("#t7", { opacity: 0 }, K.cmt - 0.1);
      tl.fromTo("#cmt", { rotation: 0 }, { rotation: 4, duration: 0.12, yoyo: true, repeat: 7, immediateRender: false }, K.cmt);
      tl.fromTo("#fol", { scale: 1 }, { scale: 1.15, duration: 0.25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, K.follow);
'''
