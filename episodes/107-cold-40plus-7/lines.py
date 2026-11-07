"""ซับของตอน 107 หนาวมาแล้ว 7 ข้อ คนวัย 40+ (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[แม่!] มือเย็นเฉียบเลย!", "Mom! Your hands are ice cold!"), ("อากาศ[เย็นลงทันที 3 องศา]", "temperature drops 3 degrees"),
     ("[ความดันพุ่ง] [หัวใจทำงานหนัก]", "blood pressure spikes, heart works harder"), ("หน้าหนาวคือ[ฤดูอันตราย]", "winter is the danger season"),
     ("ของคนวัย [40+]", "for people 40+"), ("[7 ข้อ]นี้ต้องรู้", "know these 7"), ("[กดบันทึก]ไว้เลย", "Save this")],
    [("ข้อที่หนึ่ง อากาศเย็น[เส้นเลือดหดตัว]", "1: Cold narrows blood vessels"), ("[ความดันขึ้น]", "blood pressure rises"), ("ใครมีความดัน [วัดเช้าเย็น]", "check it morning and evening")],
    [("ข้อที่สอง ตื่นเช้า[อย่าลุกพรวด]", "2: Don't jump out of bed"), ("[อย่าออกไปเจอลมหนาวทันที]", "don't step straight into the cold"), ("[ใส่เสื้อกันหนาว]ก่อน", "put on a jacket first")],
    [("ข้อที่สาม [อาบน้ำอุ่น]", "3: Take warm showers"), ("อย่าใช้น้ำ[เย็นจัดหรือร้อนจัด]", "not icy or very hot"), ("ระวัง[หน้ามืดในห้องน้ำ]", "beware fainting in the bathroom")],
    [("ข้อที่สี่ [ห้ามดื่มเหล้าแก้หนาว]", "4: No alcohol to keep warm"), ("ร่างกายจะ[เสียความร้อน]", "your body loses heat"), ("[ตัวเย็นเกินจนตายได้]", "hypothermia can kill")],
    [("ข้อที่ห้า [ห้ามจุดเตาถ่านในห้องปิด]", "5: No charcoal stove in a closed room"), ("ควันพิษ[ไม่มีกลิ่น]", "the poison gas has no smell"), ("[หลับแล้วไม่ตื่น]", "you may never wake up")],
    [("ข้อที่หก [ฉีดวัคซีนไข้หวัดใหญ่]", "6: Get a flu shot"), ("[ปีละครั้ง]", "once a year"), ("โดยเฉพาะ[คนมีโรคประจำตัว]", "especially with chronic illness")],
    [("ข้อที่เจ็ด ถ้า[สั่นมาก] [พูดไม่ชัด]", "7: Severe shivering, slurred speech"), ("[ซึม] [สับสน]", "drowsy, confused"), ("ให้[ห่มผ้าให้อุ่น]ทันที", "warm them up right away"),
     ("แล้ว[โทร 1669]", "then call 1669")],
    [("จำไว้ หนาวนี้[ห่วงพ่อแม่]", "This winter, look after your parents"), ("[โทรไปเตือน]ด้วย", "call and remind them"),
     ("[แชร์]ให้คนที่บ้านดูเลย", "Share with your family")],
]
assert len(CAPS) == 9
