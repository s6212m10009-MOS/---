from pathlib import Path
H = Path(__file__).parent
(H / "build.py").write_text((H / "build_head.py").read_text(encoding="utf-8") + (H / "build_tail.py").read_text(encoding="utf-8"), encoding="utf-8")
t = (H / "template.html").read_text(encoding="utf-8")
t = t.replace('<ellipse id="heat" cx="4300" cy="905" rx="320" ry="110" fill="url(#gHeat)" opacity="0"/>\n', '')
a = t.index('<path id="outTh"'); b = t.index('</svg>', a)
t = t[:a] + '%%MAPFX%%\n          ' + t[b:]
t = t.replace('<radialGradient id="gHeat">', '<radialGradient id="gBoom"><stop offset="0" stop-color="#fff2b0" stop-opacity="1"/><stop offset=".4" stop-color="#ff8a1c" stop-opacity=".85"/><stop offset="1" stop-color="#ff3b1f" stop-opacity="0"/></radialGradient>\n              <radialGradient id="gHeat">')
t = t.replace('ซูเปอร์เอลนีโญ · 2570', 'โอกินาว่า · 1945')
t = t.replace('<div id="big"><div class="n">+1.7°C</div><div class="s">อาจร้อนกว่ายุคก่อนอุตสาหกรรม</div></div>\n      <div id="stamp">อาจเกิดขึ้นจริง</div>',
              '<div id="big"><div class="n">13,000 ตัน</div><div class="s">กระสุนปืนใหญ่เรือรบ</div></div>\n      <div id="big4"><div class="n">180,000</div><div class="s">นาย · กองทัพที่ 10</div></div>\n      <div id="stamp">1 เม.ย. 1945 · อีสเตอร์</div>')
t = t.replace('#big { position', '#big, #big4 { position').replace('#big .n {', '#big .n, #big4 .n {').replace('#big .s {', '#big .s, #big4 .s {')
t = t.replace('.vg svg { position: absolute; left: 0; top: 0; overflow: visible; }',
              '.vg video { width: 960px; height: 520px; object-fit: cover; border: 8px solid #fff; border-radius: 22px; box-sizing: border-box; box-shadow: 0 16px 0 rgba(0,0,0,.4); }\n      .vcap { position: absolute; left: 20px; bottom: 14px; font-size: 24px; font-weight: 600; color: #fff; text-shadow: 0 2px 6px #000; }')
t = t.replace('<div class="h1">WHAT IF?</div><div class="h2">ปีหน้า<y>ร้อนที่สุด</y>ในประวัติศาสตร์</div>', '<div class="h1">1945</div><div class="h2"><y>ฝนเหล็ก</y>ล้างเกาะ</div>')
t = t.replace('<audio id="aMusic" data-start="0" data-duration="%%TOTAL%%" data-track-index="4" src="audio/music.wav" data-volume="0.3"></audio>', '')
s = t.index('      // ---------- ฮุก WHAT IF'); e = t.index('      capTimes.forEach')
t = t[:s] + (H / "video" / "anim.js.txt").read_text(encoding="utf-8") + t[e:]
(H / "template.html").write_text(t, encoding="utf-8")
