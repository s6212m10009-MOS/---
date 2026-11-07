from pathlib import Path
H = Path(__file__).resolve().parent.parent
p = H / "make_cover.py"
s = p.read_text(encoding="utf-8")
crash = (H / "_parts" / "crash.svg").read_text(encoding="utf-8").strip()
crash = crash.replace('<svg id="crash" width="1080" height="480" viewBox="0 0 1080 480">', '<svg class="abs" style="left:0;top:1000px" width="1080" height="480" viewBox="0 0 1080 480">')
crash = crash.replace('id="p23" x="0" y="20" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">', 'id="p23" x="0" y="20" text-anchor="middle" font-size="46" font-weight="800" fill="#fff" opacity="0">')
crash = crash.replace('fill="#ff3b4d" opacity="0">1%', 'fill="#ff3b4d">1%').replace('id="batbar" x="-38" y="-64" width="68" height="32" rx="4" fill="#1f9d55"', 'id="batbar" x="-38" y="-64" width="6" height="32" rx="4" fill="#e0243a"')
crash = crash.replace('opacity="0">?</text>', '>?</text>')
crash = crash.replace("{", "{{").replace("}", "}}")
a = s.index('<svg class="abs" style="left:0;top:1010px"'); b = s.index('  <div class="abs sub">')
s = s[:a] + crash + "\n" + s[b:]
s = s.replace('<div>รถ EV ต้องรู้</div>', '<div>ไปคอนต้องรู้</div>')
s = s.replace('<div class="abs t t1">ถ้ารถ EV ไฟไหม้</div>', '<div class="abs t t1">ไปคอนแล้วแบตหมด!</div>')
s = s.replace('<div class="abs t t2">ของ 7 อย่างที่ต้องมี!</div>', '<div class="abs t t2">ของ 7 อย่างต้องพก</div>')
s = s.replace('<div class="abs t t3">+ วิธีหนีออกจากรถ</div>', '<div class="abs t t3">+ ทริกไม่หลงเพื่อน</div>')
s = s.replace('.t1 {{ top:380px; font-size:132px;', '.t1 {{ top:390px; font-size:110px;')
s = s.replace("ตอน 081", "ตอน 086").replace("รถ EV ไฟไหม้)", "คอนเสิร์ต มือถือแบตหมด)")
p.write_text(s, encoding="utf-8")
print("ok")
