from pathlib import Path
H = Path(__file__).parent
b = (H / "build_tail.py").read_text(encoding="utf-8")

# --- fleet: เรือรบ (use) แทนวงกลม + เรือฉาก 1 + เครื่องบิน + ทหาร ---
a = b.index("FL = [")
e = b.index("ringOK = ")
new = '''DEFS = (
    '<defs>'
    '<g id="ship">'
    '<polygon points="-1.15,-.18 .75,-.3 1.2,0 .75,.3 -1.15,.18" transform="translate(0,.18)" fill="#05101f"/>'
    '<polygon points="-1.15,-.3 .75,-.3 1.2,0 .75,.3 -1.15,.3" fill="#7e8da3" stroke="#fff" stroke-width="2" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>'
    '<rect x="-.35" y="-.17" width=".7" height=".34" fill="#c9d3e0" stroke="#1e1e24" stroke-width="1.5" vector-effect="non-scaling-stroke"/>'
    '<line x1=".45" y1="-.1" x2="1.0" y2="-.1" stroke="#1e1e24" stroke-width="3" vector-effect="non-scaling-stroke"/>'
    '<line x1=".45" y1=".1" x2="1.0" y2=".1" stroke="#1e1e24" stroke-width="3" vector-effect="non-scaling-stroke"/>'
    '<line x1="-.95" y1="0" x2="-.5" y2="0" stroke="#1e1e24" stroke-width="3" vector-effect="non-scaling-stroke"/>'
    '</g>'
    '<g id="plane">'
    '<polygon points=".25,0 -.45,-.95 -.8,-.95 -.4,0 -.8,.95 -.45,.95" transform="translate(0,.2)" fill="#05101f" opacity=".5"/>'
    '<polygon points=".25,0 -.45,-.95 -.8,-.95 -.4,0 -.8,.95 -.45,.95" fill="#e8eef7" stroke="#1e1e24" stroke-width="1.6" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>'
    '<ellipse cx="0" cy="0" rx="1.05" ry=".17" fill="#ffffff" stroke="#1e1e24" stroke-width="1.6" vector-effect="non-scaling-stroke"/>'
    '<polygon points="-.9,0 -1.15,-.38 -1.25,-.38 -1.1,0 -1.25,.38 -1.15,.38" fill="#e8eef7" stroke="#1e1e24" stroke-width="1.2" vector-effect="non-scaling-stroke"/>'
    '<circle cx=".55" cy="0" r=".07" fill="#e0243a"/>'
    '</g></defs>')
FL = [(127.0 + (k % 7) * .09, 26.56 - (k // 7) * .11 - (k % 7) * .015) for k in range(21)]
fleet = "".join(f'<use class="fl" href="#ship" x="{mx(a)}" y="{my(b)}" opacity="0"/>' for a, b in FL)
ships1 = "".join(f'<use class="sh1" href="#ship" x="{mx(a)}" y="{my(b)}" opacity="0"/>' for a, b, c, d in SHELLS)
PL = [(127.0, 26.30 + k * .07) for k in range(6)]
planes = "".join(f'<use class="pl" href="#plane" x="{mx(a)}" y="{my(b)}" opacity="0"/>' for a, b in PL)


def coast(la):
    return 127.68 + (la - 26.25) / .17 * .04 if la < 26.42 else 127.72 + (la - 26.42) / .08 * .16


SD = [(coast(26.36 + k * .0045), 26.36 + k * .0045) for k in range(24)]
soldiers = "".join(f'<g class="sd" opacity="0"><circle cx="{mx(a) - 0.5}" cy="{my(b)}" r=".17" fill="#fff" stroke="#1e1e24" stroke-width="1.5" vector-effect="non-scaling-stroke"/>'
                   f'<circle cx="{mx(a) - 0.5}" cy="{my(b)}" r=".07" fill="#e0243a"/></g>' for a, b in SD)
'''
b = b[:a] + new + b[e:]
b = b.replace("MAPFX = island + beach + shells + imps + fleet + ringOK + ringKE", "MAPFX = DEFS + island + beach + shells + imps + ships1 + fleet + soldiers + planes + ringOK + ringKE")
(H / "build_tail.py").write_text(b, encoding="utf-8")
(H / "build.py").write_text((H / "build_head.py").read_text(encoding="utf-8") + b, encoding="utf-8")

t = (H / "template.html").read_text(encoding="utf-8")
a = t.index('      document.querySelectorAll(".fl").forEach')
e = t.index('      tl.fromTo("#stamp"')
t = t[:a] + '''      document.querySelectorAll(".fl").forEach(function (el, k) {
        var x0 = +el.getAttribute("x"), y0 = +el.getAttribute("y");
        tl.fromTo(el, { opacity: 0, attr: { x: x0, y: y0 } }, { opacity: 1, attr: { x: x0 + 5.6, y: y0 + 0.8 + (k % 3) * 0.7 }, duration: 3.6, ease: "power1.in", immediateRender: false }, ck(4, 2) + k * 0.08);
        tl.to(el, { opacity: 0, duration: 0.3 }, SCE[4] - 0.2);
      });
      document.querySelectorAll(".sd").forEach(function (el, k) {
        tl.fromTo(el, { opacity: 0, x: 0 }, { opacity: 1, x: 16 + (k % 4) * 3, duration: 2.6, ease: "power1.out", immediateRender: false }, ck(4, 5) + k * 0.05);
        tl.to(el, { opacity: 0, duration: 0.3 }, SCE[4] - 0.1);
      });
''' + t[e:]
t = t.replace('      // ฉาก 2: ทิ้งระเบิดจากฟ้า\n', '''      // เรือรบฉาก 1 + เครื่องบินฉาก 2
      document.querySelectorAll(".sh1").forEach(function (el, k) {
        tl.fromTo(el, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(2)", transformOrigin: "50% 50%", immediateRender: false }, SC[1] + 0.3 + k * 0.12);
        tl.to(el, { opacity: 0, duration: 0.3 }, SCE[1] - 0.2);
      });
      document.querySelectorAll(".pl").forEach(function (el, k) {
        var x0 = +el.getAttribute("x");
        tl.fromTo(el, { opacity: 0, attr: { x: x0 } }, { opacity: 1, attr: { x: x0 + 13 }, duration: 3.4, ease: "none", immediateRender: false }, SC[2] + 0.9 + k * 0.5);
        tl.to(el, { opacity: 0, duration: 0.25 }, SC[2] + 0.9 + k * 0.5 + 3.2);
      });
      // ฉาก 2: ทิ้งระเบิดจากฟ้า
''', 1)
(H / "template.html").write_text(t, encoding="utf-8")
