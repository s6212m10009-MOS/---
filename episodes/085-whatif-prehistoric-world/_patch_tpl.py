"""ครั้งเดียว: ปรับ template.html (ซีเปีย -> ดาวเทียม) และเขียน js_part.py ฉากของ ep.085"""
from pathlib import Path
HERE = Path(__file__).resolve().parent
p = HERE / "template.html"; s = p.read_text(encoding="utf-8")
R = [('--ink: #2a1606', '--ink: #10200f'),
     ('background: #2a1606; font-family', 'background: #10200f; font-family'),
     ('overflow: hidden; background: #2a1606; }', 'overflow: hidden; background: #10200f; }'),
     ('background: #c9a56a; }', 'background: #0b2a44; }'),
     ('#mapplane img { display: block; filter: sepia(.9) saturate(1.25) contrast(1.12) brightness(1.12) hue-rotate(-6deg); }', '#mapplane img { display: block; filter: saturate(1.15) contrast(1.05); }'),
     ('.em { position: absolute; border-radius: 50%; background: #ffb347; box-shadow: 0 0 12px 4px #ff6a00; opacity: 0; }', '.mq { position: absolute; opacity: 0; z-index: 26; filter: drop-shadow(0 4px 6px rgba(0,0,0,.6)); }'),
     ('border: 10px solid #6b3a14', 'border: 10px solid #2e5a2e'),
     ('background: #3a1206; z-index: 20; box-shadow: 0 0 0 5px #e8b23a, 0 0 0 9px #4a2408', 'background: #10200f; z-index: 20; box-shadow: 0 0 0 5px #e8b23a, 0 0 0 9px #14301a'),
     ('rgba(42,22,6,.8) 0%, rgba(42,22,6,.25) 15%, rgba(42,22,6,0) 28%, rgba(42,22,6,0) 50%, rgba(42,22,6,.5) 64%, rgba(42,22,6,.75) 100%',
      'rgba(8,20,10,.8) 0%, rgba(8,20,10,.25) 15%, rgba(8,20,10,0) 28%, rgba(8,20,10,0) 50%, rgba(8,20,10,.5) 64%, rgba(8,20,10,.78) 100%'),
     ('background: rgba(42,22,6,.75); }', 'background: rgba(16,32,15,.75); }')]
for a, b in R:
    assert a in s, a
    s = s.replace(a, b)
a = s.index('        <div id="paper"></div>'); b = s.index('        <div id="burnt"></div>') + len('        <div id="burnt"></div>\n')
s = s[:a] + s[b:]
a = s.index('      <svg id="compass"'); b = s.index('</svg>', a) + len('</svg>\n')
s = s[:a] + s[b:]
s = s.replace('<div id="fire"></div>', '%%DSH%%\n      <div id="dark" style="position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 50% 40%, rgba(4,16,6,.45), rgba(2,8,3,.9));opacity:0;z-index:13"></div>')
s = s.replace('<div id="embers">%%EMBERS%%</div>', '<div id="swarm">%%EMBERS%%</div>')
s = s.replace('rgba(30,12,2,.85), rgba(30,12,2,0)', 'rgba(6,16,6,.85), rgba(6,16,6,0)')
s = s.replace('<div class="n">5</div><div class="s">ครั้งที่พม่าเสียกรุง</div>', '<div class="n">?</div><div class="s">คุณจะรอดได้กี่วัน</div>')
s = s.replace("รู้หรือไม่ · แผนที่ย้อนยุค", "WHAT IF · ยุคดึกดำบรรพ์")
s = s.replace("      .tag r, .cap r", "      .wif { color: #10200f; background: #ffcf4a; -webkit-text-stroke: 0; padding: 0 16px; border-radius: 10px; margin-right: 10px; }\n      .tag r, .cap r")
s = s.replace('-webkit-text-stroke: 16px #3a1605', '-webkit-text-stroke: 16px #10200f').replace('text-shadow: 0 0 50px #ff6a00, 0 0 110px #ff3b00', 'text-shadow: 0 0 50px #7cdb6a, 0 0 110px #2e8b57').replace('-webkit-text-stroke: 12px #3a1605', '-webkit-text-stroke: 12px #10200f')
p.write_text(s, encoding="utf-8")

jp = HERE / "js_part.py"; j = jp.read_text(encoding="utf-8")
head = j[:j.index("      // ===== 0 ฮุก")]
head = head.replace('{ filter: "sepia(.9) saturate(1.25) contrast(1.12) brightness(1.12) hue-rotate(-6deg)" }, { filter: "sepia(.6) saturate(1.6) contrast(1.1) brightness(1.25) hue-rotate(-12deg)", duration: 0.3',
                    '{ filter: "saturate(1.15) contrast(1.05)" }, { filter: "saturate(1.7) hue-rotate(28deg) brightness(.82) contrast(1.15)", duration: 0.3')
assert "hue-rotate(28deg)" in head
body = (HERE / "_scenes.js").read_text(encoding="utf-8")
jp.write_text(head + body + "'''\n", encoding="utf-8")
print("ok")
