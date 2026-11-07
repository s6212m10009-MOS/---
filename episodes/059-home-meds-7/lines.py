"""ซับของตอน 059 ยา 7 อย่างที่ต้องมีติดบ้าน (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("ถ้าเกิด[วิกฤต]", "If a crisis hits"), ("ร้านขายยาปิด ถนนตัน", "pharmacies closed, roads blocked"),
     ("[ยาเจ็ดอย่าง]นี้ ต้องมีติดบ้านไว้ก่อน", "keep these 7 medicines at home"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ยาประจำตัว]", "No.1: your regular meds"), ("ความดัน เบาหวาน หัวใจ", "blood pressure, diabetes, heart"),
     ("สำรองอย่างน้อย [7-14 วัน]", "keep a 7-14 day backup"), ("พร้อมชื่อยาใส่ถุงกันน้ำ", "with drug names, in a waterproof bag")],
    [("อย่างที่สอง [พาราเซตามอล]", "No.2: paracetamol"), ("ลดไข้ แก้ปวด กินตามฉลาก", "fever and pain, follow the label"),
     ("ห้ามเกินวันละ [8 เม็ด] (500 มก.)", "max 8 tablets (500 mg) a day"), ("ไข้สูงช่วงน้ำท่วม", "high fever during floods:"),
     ("[อย่ากินแอสไพรินหรือไอบูโพรเฟน]", "avoid aspirin and ibuprofen"), ("เพราะอาจเป็น[ไข้เลือดออก]", "it could be dengue")],
    [("อย่างที่สาม [ผงเกลือแร่]", "No.3: oral rehydration salts"), ("ท้องเสีย อาเจียน เสียน้ำเร็วมาก", "diarrhea and vomiting drain fluids fast"),
     ("ละลาย[น้ำสะอาด]ตามซอง", "mix with clean water as directed"), ("แล้ว[จิบบ่อยๆ]", "and sip often")],
    [("อย่างที่สี่ [ยาแก้แพ้]", "No.4: antihistamine"), ("เช่น[ลอราทาดีน]", "e.g. loratadine"),
     ("แก้ผื่นคัน แมลงกัด น้ำมูกไหล", "itchy rash, bites, runny nose"), ("และ[ง่วงน้อย]", "and less drowsy")],
    [("อย่างที่ห้า [ยาลดกรด]", "No.5: antacid"), ("แก้ท้องอืด จุกแน่น", "bloating and heartburn"),
     ("เพราะ[เครียด]และกินไม่เป็นเวลา", "from stress and irregular meals")],
    [("อย่างที่หก [น้ำยาฆ่าเชื้อแผล]", "No.6: wound antiseptic"), ("พลาสเตอร์ และผ้าก๊อซ", "plasters and gauze"),
     ("[ล้างแผลด้วยน้ำสะอาด]ก่อนทุกครั้ง", "rinse the wound with clean water first")],
    [("อย่างที่เจ็ด [ยาทาแก้เชื้อรา]", "No.7: antifungal cream"), ("น้ำกัดเท้า", "for athlete's foot"),
     ("ลุยน้ำท่วมนานๆ [เท้าเปื่อย]ได้ง่าย", "wading floods makes feet break down")],
    [("เก็บรวมใน[กระเป๋าปฐมพยาบาล]", "Keep it all in one first-aid bag"), ("ใบเดียว หยิบง่าย", "easy to grab"), ("ตรวจ[วันหมดอายุ]ทุก 6 เดือน", "Check expiry dates every 6 months"), ("[ยาปฏิชีวนะ]อย่าซื้อกินเอง", "don't self-buy antibiotics"),
     ("ถาม[เภสัชกร]ก่อนเสมอ", "ask a pharmacist first"), ("ข้อมูลทั่วไป ไม่ใช่คำแนะนำแพทย์", "general info, not medical advice"),
     ("บ้านคุณ[ขาดตัวไหน]? คอมเมนต์บอกกัน", "Which one is missing at your home?")],
]
assert len(CAPS) == 9
