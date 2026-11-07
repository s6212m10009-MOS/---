from pathlib import Path
H = Path(__file__).resolve().parent.parent
P = H / "_parts"
r = lambda f: (P / f).read_text(encoding="utf-8")
p = H / "template.html"
s = p.read_text(encoding="utf-8")
a = s.index('      <svg id="crash"'); b = s.index('</svg>', s.index('<g id="flames">')) + 6
s = s[:a] + r('crash.svg').rstrip('\n') + s[b:]
a = s.index('      <div id="status">'); b = s.index('<div id="flash">')
s = s[:a] + r('status.html') + '      ' + s[b:]
a = s.index('      // ----- ฮุก'); b = s.index('      fadeIn("#outTh"')
s = s[:a] + r('hook.js') + s[b:]
s = s.replace('<div class="a1">ถ้ารถ EV ไฟไหม้</div><div class="a2">ของ 7 อย่างที่ต้องมี!</div>', '<div class="a1">ไปคอนแล้วแบตหมด!</div><div class="a2">ของ 7 อย่างต้องพก</div>')
s = s.replace('ความปลอดภัยรถ EV · ข้อมูลทั่วไป', 'ไปคอนเสิร์ต · ข้อมูลทั่วไป')
s = s.replace('s + (i === 0 ? 7.0 : 0.05)', 's + (i === 0 ? 4.3 : 0.05)')
s = s.replace('#crash { position: absolute; left: 0; top: 590px;', '#crash { position: absolute; left: 0; top: 650px;')
p.write_text(s, encoding="utf-8")
print("ok", len(s))
