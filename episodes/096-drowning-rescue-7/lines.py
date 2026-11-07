"""ซับของตอน 096 เห็นคนจมน้ำ 7 อย่างที่ต้องทำ (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[เด็กตกน้ำ] ดิ้นอยู่กลางบ่อ", "A child falls in, struggling in a pond"), ("คนรอบข้าง[กระโดดลงไปช่วย]", "someone jumps in to help"),
     ("แล้ว[จมทั้งสองคน]", "and both go under"), ("[7 อย่าง]นี้ ต้องรู้ไว้ก่อน", "know these 7 things"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ตะโกน]", "No.1: SHOUT"), ("เรียกคนช่วย", "call for help"), ("แล้ว[โทร 1669] ทันที", "and call 1669 right away")],
    [("อย่างที่สอง [โยน]", "No.2: THROW"), ("ของที่[ลอยน้ำได้]", "anything that floats"),
     ("[ขวดน้ำเปล่าปิดฝา] แกลลอน ห่วงยาง", "a capped empty bottle, a jerrycan, a ring")],
    [("อย่างที่สาม [ยื่น]", "No.3: REACH"), ("[ไม้ เชือก ผ้า]", "a pole, rope or cloth"),
     ("ให้คนจมน้ำจับ แล้ว[ดึงเข้าฝั่ง]", "let them grab it, pull them in")],
    [("อย่างที่สี่ [ห้ามกระโดดลงไปช่วย]", "No.4: don't jump in"), ("ถ้า[ว่ายน้ำช่วยคนไม่เป็น]", "unless trained in water rescue"),
     ("คนจมน้ำจะ[กอดรัดจนจมด้วยกัน]", "a drowning person will pull you under")],
    [("อย่างที่ห้า ขึ้นฝั่งแล้ว", "No.5: once ashore"), ("[ห้ามอุ้มพาดบ่า] [กระทุ้งท้อง]", "don't sling them over a shoulder or press the belly"),
     ("[เสียเวลา] และอาจสำลัก", "it wastes time and risks choking")],
    [("อย่างที่หก [ไม่หายใจ]", "No.6: not breathing?"), ("ให้[ผายปอดกดหน้าอก]ทันที", "start rescue breaths and chest compressions"),
     ("เจ้าหน้าที่ 1669 [สอนทางโทรศัพท์]ได้", "1669 can coach you by phone")],
    [("อย่างที่เจ็ด [ห่มผ้าให้อุ่น]", "No.7: keep them warm"), ("แล้ว[ส่งโรงพยาบาลทุกครั้ง]", "and always take them to hospital"),
     ("แม้จะดูปกติแล้ว", "even if they seem fine")],
    [("และ[อย่าปล่อยเด็กเล็กอยู่ใกล้น้ำ]ตามลำพัง", "Never leave small kids alone near water"), ("แม้แต่[ถังน้ำในบ้าน]", "not even a bucket at home"),
     ("[แชร์]ให้พ่อแม่ที่มีลูกเล็กดูด้วย", "Share with parents of little kids")],
]
assert len(CAPS) == 9
