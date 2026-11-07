"""ซับของตอน 095 งูกัด 7 อย่างที่ต้องทำ–ห้ามทำ (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("ตีสอง [งูเข้าบ้าน]", "2 a.m., a snake gets in"), ("[ฉกเท้า]แล้วเลื้อยหาย", "bites a foot and slips away"),
     ("[7 อย่าง]นี้ ต้องรู้ไว้ก่อน", "know these 7 things first"), ("[ทำผิดอาจถึงตาย]", "doing it wrong can kill"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ตั้งสติ]", "No.1: stay calm"), ("[ถอยห่าง]จากงู", "move away from the snake"),
     ("อย่าพยายาม[จับหรือตีงู]", "don't try to catch or hit it"), ("[เสี่ยงโดนกัดซ้ำ]", "you risk another bite")],
    [("อย่างที่สอง [จำสีกับลวดลาย]งู", "No.2: remember its colour and pattern"), ("หรือ[ถ่ายรูปจากระยะไกล]", "or photograph it from far away"),
     ("ช่วยหมอ[เลือกเซรุ่ม]ได้ถูก", "helps doctors choose the right antivenom")],
    [("อย่างที่สาม [ถอดแหวน กำไล นาฬิกา]", "No.3: remove rings, bracelets, watches"), ("ก่อน[แขนขาบวม]", "before the limb swells")],
    [("อย่างที่สี่ ให้ส่วนที่ถูกกัด[อยู่นิ่งที่สุด]", "No.4: keep the bitten limb still"), ("[ใช้ไม้ดาม]ได้", "a splint helps"),
     ("ยิ่งขยับ [พิษยิ่งกระจาย]", "moving spreads the venom")],
    [("อย่างที่ห้า [ห้ามกรีดแผล] [ห้ามดูดพิษ]", "No.5: don't cut, don't suck"), ("แบบในหนัง", "like in the movies"),
     ("[ไม่ช่วยและติดเชื้อ]", "it doesn't help and causes infection")],
    [("อย่างที่หก [ห้ามขันชะเนาะ]แน่นๆ", "No.6: no tight tourniquet"), ("เลือดไม่เดิน [อาจเสียอวัยวะ]", "cuts blood flow, could cost the limb")],
    [("อย่างที่เจ็ด [ห้ามประคบน้ำแข็ง]", "No.7: no ice"), ("[ห้ามกินเหล้า]", "no alcohol"), ("[ห้ามรอดูอาการ]", "don't wait and see")],
    [("[ไปโรงพยาบาลเร็วที่สุด]", "Get to hospital as fast as possible"), ("หรือ[โทร 1669]", "or call 1669"),
     ("ข้อมูลทั่วไป ไม่ใช่คำแนะนำแพทย์", "general info, not medical advice"), ("[แชร์]ให้คนที่บ้านต่างจังหวัดดูด้วย", "Share with family in the countryside")],
]
assert len(CAPS) == 9
