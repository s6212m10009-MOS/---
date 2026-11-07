"""สร้าง motion-demo.html: ตัวละครจิบิ 2 คนขยับตามฉากสมมติ (ปากขยับตามซองเสียงจำลอง) — เปิดดูด้วย ?t=วินาที เพื่อดูเฟรม"""
import os, json, math
from chars132 import woman20, man20

HERE = os.path.dirname(os.path.abspath(__file__))
# ซองเสียงจำลอง: 20fps ช่วงพูด 0.5–4.0 และ 6.5–9.5 วิ
lip = []
for k in range(0, 200):
    t = k / 20
    talking = 0.5 <= t <= 4.0 or 6.5 <= t <= 9.5
    lv = (0.5 + 0.5 * math.sin(t * 17) * math.sin(t * 5.3)) if talking else 0
    lip.append([round(t, 2), round(max(0, lv), 2)])

svg = ('<svg id="stage" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 900" width="1080" height="900">'
       '<rect width="1080" height="900" fill="#cfe8ff"/><rect y="640" width="1080" height="260" fill="#b9b2a6"/>'
       f'{woman20("w", 300, 760, 1.7)}{man20("m", 780, 760, 1.7)}</svg>')

html = f"""<!doctype html><html><head><meta charset="utf-8"><script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>body{{margin:0;background:#222}}svg{{max-width:100%;height:auto}}</style></head><body>{svg}
<script src="motion132.js"></script>
<script>
var tl = gsap.timeline({{paused:true}}), LIP = {json.dumps(lip)};
charLife(tl,"w",0,12); charLife(tl,"m",0,12);
// 0.5–4.0 หญิงพูด (ชี้ขึ้นตอนเน้น) ชายฟังแล้วตกใจ 2.8
charTalk(tl,"w",LIP.filter(function(a){{return a[0]>=0.5&&a[0]<=4.0}}));
charMood(tl,"w","n",0); charMood(tl,"m","n",0);
charGesture(tl,"w","point",1.6);
charGaze(tl,"m","l",0.6);
charReact(tl,"m","shock",2.8);
charReact(tl,"m","slump",4.2);
// 6.5–9.5 ชายพูด หญิงพยักหน้า ยักไหล่ แล้วดีใจ
charGaze(tl,"m","c",6.3); charMood(tl,"m","n",6.3); charMood(tl,"w","n",6.3);
charTalk(tl,"m",LIP.filter(function(a){{return a[0]>=6.5&&a[0]<=9.5}}));
charReact(tl,"w","nod",7.0);
charGesture(tl,"m","shrug",8.2);
charReact(tl,"w","cheer",10.0);
window.tl = tl;
var q = new URLSearchParams(location.search).get("t");
if (q !== null) tl.time(parseFloat(q)); else tl.play();
</script></body></html>"""
open(os.path.join(HERE, "motion-demo.html"), "w", encoding="utf-8").write(html)
print("ok")
