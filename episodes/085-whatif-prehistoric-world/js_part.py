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
                                  tl.fromTo("#mapplane img", { filter: "saturate(1.15) contrast(1.05)" }, { filter: "saturate(1.7) hue-rotate(28deg) brightness(.82) contrast(1.15)", duration: 0.3, immediateRender: false }, t); };

      var shake = function (sel, t, n, a) { tl.fromTo(sel, { x: 0, y: 0 }, { x: a || 12, y: -(a || 12) / 2, duration: 0.04, yoyo: true, repeat: n || 3, immediateRender: false }, t); };
      // ===== 0 ฮุก: เงาไดโนเสาร์เดินผ่านแผนที่ + ขาเหยียบหน้าบ้าน =====
      tl.fromTo("#dshg", { x: 250 }, { x: -1500, duration: SCE[0] + 0.4, ease: "none", immediateRender: true }, 0);
      tl.fromTo("#dshg", { y: 0 }, { y: 24, duration: 0.31, yoyo: true, repeat: Math.ceil(SCE[0] / 0.31), ease: "sine.inOut", immediateRender: false }, 0);
      tl.to("#dsh", { opacity: 0, duration: 0.3 }, SCE[0]);
      [0.25, 0.87, 1.49, 2.11, 2.73, 3.35, 3.97].forEach(function (t) { shake("#mapwrap", t, 3, 10); });
      [0.4, 1.7, 3.0].forEach(function (t) { tl.fromTo("#s0-leg", { y: -140 }, { y: 0, duration: 0.22, ease: "power3.in", immediateRender: false }, t - 0.22); shake("#sc0", t, 3, 10); });
      tl.fromTo("#k0j", { y: 0 }, { y: -50, duration: 0.18, yoyo: true, repeat: 1, immediateRender: false }, K.back);
      pop("#s0-q", K.back + 0.1);
      tl.set("#h0", { opacity: 0 }, K.dino0 - 0.1);
      tl.fromTo("#h1", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power3.in", immediateRender: false }, K.dino0);
      tl.set("#h1", { opacity: 0 }, SCE[0] - 0.05);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.days - 0.1);
      tl.fromTo("#big", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.days - 0.05);
      shake("#root", K.days + 0.25, 5, 14);
      tl.to(["#big", "#dim"], { opacity: 0, duration: 0.25 }, SCE[0] + 0.15);
      // ===== 1 ภูเวียง =====
      tl.fromTo("#s1-br", { rotation: -18, transformOrigin: "0% 0%" }, { rotation: 18, duration: 0.18, yoyo: true, repeat: Math.ceil((SCE[1] - SC[1]) / 0.18), ease: "sine.inOut", immediateRender: false }, SC[1]);
      tl.fromTo("#s1-ghost", { opacity: 0 }, { opacity: 0.4, duration: 0.6, immediateRender: false }, K.named);
      pop("#s1-wow", K.phu);
      // ===== 2 WHAT IF =====
      whatif(K.wif);
      tl.fromTo("#s2-wif", { opacity: 0, scale: 2.5, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, K.wif);
      tl.to("#s2-wif", { opacity: 0, duration: 0.3 }, K.sea);
      tl.fromTo("#sea2", { opacity: 0 }, { opacity: 1, duration: 1.2, ease: "power2.out", immediateRender: true }, K.sea);
      tl.fromTo("#s2-sea", { y: 60 }, { y: -40, duration: 2.5, ease: "power1.inOut", immediateRender: true }, K.sea);
      tl.fromTo("#s2-fern", { scale: 0, transformOrigin: "50% 100%" }, { scale: 1, duration: 0.5, ease: "back.out(2)", immediateRender: true }, K.shop);
      tl.to("#s2-shop", { opacity: 0, duration: 0.35 }, K.shop);
      tl.to(".smk", { y: -40, opacity: 0.2, duration: 2.4, repeat: Math.ceil(D.TOTAL / 2.4), ease: "none", stagger: 0.3 }, 0);
      // ===== 3 อาหาร =====
      tl.fromTo("#s3-fish", { scale: 0, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: true }, K.fish);
      tl.fromTo("#s3-fish", { rotation: -20 }, { rotation: 20, duration: 0.2, yoyo: true, repeat: Math.ceil((SCE[3] - K.fish) / 0.2), immediateRender: false }, K.fish + 0.3);
      pop("#s3-gr", K.food); tl.to("#s3-gr", { opacity: 0, duration: 0.3 }, K.hunt);
      tl.fromTo("#k3", { y: 0 }, { y: -12, duration: 0.1, yoyo: true, repeat: 5, immediateRender: false }, K.food);
      pop("#s3-m1", K.mush); pop("#s3-m2", K.mush + 0.2);
      tl.fromTo("#s3-wat", { x: 0 }, { x: -60, duration: 1.2, yoyo: true, repeat: Math.ceil((SCE[3] - SC[3]) / 1.2), ease: "sine.inOut", immediateRender: false }, SC[3]);
      // ===== 4 ผู้ล่า =====
      tl.fromTo("#s4-rexw", { x: -120 }, { x: 640, duration: SCE[4] - K.big, ease: "none", immediateRender: true }, K.big);
      tl.fromTo("#s4-rexw", { y: 0 }, { y: -16, duration: 0.3, yoyo: true, repeat: Math.ceil((SCE[4] - K.big) / 0.3), ease: "sine.inOut", immediateRender: false }, K.big);
      for (var st = K.big; st < SCE[4] - 0.3; st += 0.6) shake("#sc4", st, 1, 6);
      tl.fromTo("#s4-fr", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: true }, K.group);
      pop("#s4-sh", K.tree);
      // ===== 5 แมลง + เชื้อโรค =====
      tl.fromTo("#dark", { opacity: 0 }, { opacity: 1, duration: 0.5, immediateRender: false }, K.wait);
      tl.to("#dark", { opacity: 0, duration: 0.4 }, SCE[5] - 0.2);
      tl.fromTo("#s5-mqw", { x: 500, y: -300 }, { x: 0, y: 0, duration: 0.8, ease: "power2.out", immediateRender: true }, K.bug - 0.3);
      tl.fromTo("#s5-mq", { y: -10 }, { y: 10, duration: 0.12, yoyo: true, repeat: Math.ceil((SCE[5] - SC[5]) / 0.12), immediateRender: false }, SC[5]);
      tl.fromTo(".wg", { opacity: 1 }, { opacity: 0.3, duration: 0.04, yoyo: true, repeat: Math.ceil((SCE[5] - SC[5]) / 0.04), immediateRender: false }, SC[5]);
      tl.fromTo("#k5-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -70, duration: 0.12, yoyo: true, repeat: 3, immediateRender: false }, K.bug + 0.7);
      document.querySelectorAll(".dot").forEach(function (d, j) { tl.fromTo(d, { opacity: 0, scale: 0, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.2, immediateRender: false }, K.germ + j * 0.15); });
      ["#s5-g1", "#s5-g2", "#s5-g3"].forEach(function (g, j) { pop(g, K.germ + 0.2 + j * 0.25); tl.to(g, { rotation: 360, transformOrigin: "50% 50%", duration: 3, ease: "none" }, K.germ + 0.6); });
      document.querySelectorAll(".mq").forEach(function (m, j) {
        tl.fromTo(m, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, K.bug + j * 0.08);
        tl.fromTo(m, { x: 0, y: 0 }, { x: ((j * 53) % 120) - 60, y: ((j * 71) % 90) - 45, duration: 0.25, yoyo: true, repeat: Math.ceil((SCE[5] - K.bug) / 0.25), ease: "sine.inOut", immediateRender: false }, K.bug + j * 0.08);
        tl.to(m, { opacity: 0, duration: 0.3 }, SCE[5] - 0.3); });
      // ===== 6 ไก่ =====
      tl.fromTo("#s6-dr", { rotation: 0, transformOrigin: "0% 100%" }, { rotation: -25, duration: 0.3, yoyo: true, repeat: Math.ceil((SCE[6] - SC[6]) / 0.3), ease: "sine.inOut", immediateRender: false }, SC[6]);
      tl.fromTo("#s6-dino", { x: 400 }, { x: 0, duration: 0.7, ease: "power2.out", immediateRender: true }, K.chick);
      pop("#s6-hm", K.rel + 0.3);
      // ===== 7 ปิด =====
      ["#s7-i0", "#s7-i1", "#s7-i2", "#s7-i3"].forEach(function (s, j) { pop(s, K.one - 0.4 + j * 0.2); });
      tl.fromTo("#k7-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -60, duration: 0.3, yoyo: true, repeat: 3, immediateRender: false }, K.one);
      pop("#s7-cmt", K.cmt);
      tl.fromTo("#s7-cmt", { scale: 1 }, { scale: 1.08, duration: 0.35, yoyo: true, repeat: 5, immediateRender: false, transformOrigin: "50% 50%" }, K.cmt + 0.5);
'''
