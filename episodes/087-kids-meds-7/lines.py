"""ซับของตอน 087 ยาเด็ก 7 อย่างติดบ้าน (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("ลูก[ไข้ขึ้น]ตอนตีสอง", "Your child spikes a fever at 2 a.m."), ("[ร้านขายยาปิด] ถนนน้ำท่วม", "pharmacy closed, roads flooded"),
     ("[ยาเด็ก 7 อย่าง]นี้", "these 7 kids' medicine items"), ("ต้องมีติดบ้านไว้ก่อน", "keep them at home first"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ยาพาราน้ำเด็ก]", "No.1: children's liquid paracetamol"), ("ให้ตาม[น้ำหนักตัว]", "dose by body weight"),
     ("ไม่ใช่ตามอายุ", "not by age"), ("ดู[ฉลาก] หรือถาม[เภสัชกร]", "read the label or ask a pharmacist")],
    [("อย่างที่สอง [ไซริงค์] หรือถ้วยตวงยา", "No.2: oral syringe or dosing cup"), ("[ห้ามใช้ช้อนกินข้าว]", "never a kitchen spoon"),
     ("เพราะขนาดไม่เท่ากัน", "spoons aren't the same size")],
    [("อย่างที่สาม [ปรอทวัดไข้ดิจิทัล]", "No.3: digital thermometer"), ("จด[อุณหภูมิกับเวลา]ไว้", "write down temperature and time"),
     ("ไปหาหมอจะได้บอกได้ทันที", "so you can tell the doctor right away")],
    [("อย่างที่สี่ [ผ้าเช็ดตัวลดไข้]", "No.4: sponging cloth"), ("ใช้[น้ำอุ่น]หรือน้ำธรรมดา", "use lukewarm or room-temp water"),
     ("[ห้ามน้ำเย็นจัด ห้ามแอลกอฮอล์]", "no ice water, no alcohol")],
    [("อย่างที่ห้า [ผงเกลือแร่]", "No.5: oral rehydration salts"), ("ท้องเสีย อาเจียน", "diarrhea, vomiting"),
     ("เด็ก[ขาดน้ำเร็ว]กว่าผู้ใหญ่", "kids dehydrate faster than adults"), ("[ไม่ใช่]เครื่องดื่มเกลือแร่นักกีฬา", "sports drinks are NOT the same")],
    [("อย่างที่หก [โลชั่นกันยุงเด็ก]", "No.6: kids' mosquito repellent"), ("น้ำท่วม ยุงเยอะ", "floods bring mosquitoes"),
     ("[ไข้เลือดออก]มาพร้อมน้ำ", "dengue comes with the water"), ("ใช้ตาม[อายุบนฉลาก]", "follow the age on the label")],
    [("อย่างที่เจ็ด [น้ำเกลือล้างจมูก]", "No.7: saline nasal rinse"), ("กับ[ลูกยางดูดน้ำมูก]", "and a nasal bulb"),
     ("เด็กเล็กสั่งน้ำมูกเองไม่เป็น", "little kids can't blow their noses")],
    [("แต่ถ้า[ไข้สูงไม่ลด] ซึม ชัก", "But high fever that won't drop, drowsy, seizures"), ("[หายใจหอบ] ไม่ยอมกินน้ำ", "fast breathing, refusing fluids"),
     ("หรือลูก[ต่ำกว่า 3 เดือน]มีไข้", "or a baby under 3 months with fever"), ("[ไปโรงพยาบาลทันที]", "go to hospital now"),
     ("[ห้ามให้แอสไพริน]กับเด็ก", "never give aspirin to children"), ("ข้อมูลทั่วไป ไม่ใช่คำแนะนำแพทย์", "general info, not medical advice"),
     ("[แชร์]ให้พ่อแม่ที่มีลูกเล็กดูด้วย", "Share with parents of little kids")],
]
assert len(CAPS) == 9
