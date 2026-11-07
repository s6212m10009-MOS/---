"""ซับของตอน 099 7 ข้อหัวใจวาย (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[แม่!] แม่เป็นอะไร!", "Mom! What's wrong?!"), ("[เจ็บแน่นหน้าอก] [เหงื่อแตก]", "Crushing chest pain, sweating"),
     ("[หายใจไม่ออก]", "can't breathe"), ("นี่อาจเป็น[หัวใจวาย]", "it may be a heart attack"),
     ("ทุกนาที [กล้ามเนื้อหัวใจตายเพิ่ม]", "every minute, more heart muscle dies"),
     ("[7 ข้อ]นี้ คนวัย [40+] ต้องรู้", "People 40+ must know these 7"), ("[กดบันทึก]ไว้เลย", "Save this")],
    [("ข้อที่หนึ่ง [เจ็บแน่นหน้าอก]", "1: Chest pain or pressure"), ("เหมือน[มีของหนักทับ]", "like a heavy weight"), ("นาน[หลายนาทีไม่หาย]", "lasting several minutes")],
    [("ข้อที่สอง [เจ็บร้าว]", "2: Pain spreading"), ("ไป[แขนซ้าย] [ไหล่]", "to the left arm, shoulder"), ("[คอ] หรือ[กราม]", "neck or jaw")],
    [("ข้อที่สาม [เหงื่อแตก] [ตัวเย็น]", "3: Cold sweat"), ("[ใจสั่น] [หน้ามืด]", "palpitations, faintness")],
    [("ข้อที่สี่ [หายใจไม่อิ่ม]", "4: Short of breath"), ("[คลื่นไส้]", "nausea"), ("บางคนนึกว่า[แค่โรคกระเพาะ]", "some think it's just their stomach")],
    [("ข้อที่ห้า [หยุดทุกอย่าง]", "5: Stop everything"), ("ให้[นั่งพิงพัก]", "sit and lean back"), ("[ห้ามเดิน] [ห้ามออกแรง]", "no walking, no effort")],
    [("ข้อที่หก [ห้ามขับรถไปโรงพยาบาลเอง]", "6: Don't drive yourself"), ("[โทร 1669]", "call 1669"), ("บอกว่า[เจ็บแน่นหน้าอก]", "say it's chest pain")],
    [("ข้อที่เจ็ด ถ้า[หมดสติ] [ไม่หายใจ]", "7: If unconscious and not breathing"), ("ให้[กดหน้าอกแรงและเร็ว]", "push hard and fast on the chest"),
     ("จนกว่า[รถพยาบาล]จะมา", "until the ambulance arrives")],
    [("จำไว้ [อย่ารอดูอาการ]", "Remember: don't wait and see"), ("ยิ่งถึงโรงพยาบาล[เร็ว]", "the faster you reach hospital"),
     ("[หัวใจยิ่งรอด]", "the more heart survives"), ("[แชร์]ให้พ่อแม่และเพื่อนดูด้วย", "Share with your parents and friends")],
]
assert len(CAPS) == 9
