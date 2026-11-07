"""ซับของตอน 089 เอกสาร 7 อย่าง ต้องเก็บก่อนน้ำมา (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[น้ำท่วมถึงเอว]", "Flood water up to your waist"), ("บ้านทั้งหลัง[จมน้ำ]", "the whole house under water"),
     ("บัตรประชาชน โฉนด [เปียกหมด]", "ID cards, land deeds, all soaked"), ("[เอกสาร 7 อย่าง]นี้", "these 7 documents"),
     ("ต้องเก็บ[ก่อนน้ำมา]", "must be packed before the water comes"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [บัตรประชาชน]", "No.1: national ID card"), ("กับ[ทะเบียนบ้าน]", "and house registration"),
     ("[ถ่ายรูป]เก็บในมือถือ", "photograph them on your phone"), ("และถ่ายสำเนาไว้ด้วย", "and keep photocopies")],
    [("อย่างที่สอง [โฉนดที่ดิน]", "No.2: land title deed"), ("หรือ[สัญญาเช่า]", "or rental contract"),
     ("หลักฐานว่าบ้านนี้[เป็นของเรา]", "proof the home is yours"), ("ใช้[ยืนยันสิทธิ์]ตอนขอความช่วยเหลือ", "needed when claiming aid")],
    [("อย่างที่สาม [สมุดบัญชี]", "No.3: bank passbook"), ("กับ[เบอร์โทรธนาคาร]", "and the bank's hotline"),
     ("บัตรหาย [อายัดได้ทันที]", "lost card? freeze it right away")],
    [("อย่างที่สี่ [กรมธรรม์ประกัน]", "No.4: insurance policies"), ("บ้าน รถ ชีวิต", "home, car, life"),
     ("มี[เลขกรมธรรม์]", "with the policy number"), ("[เคลมได้เร็วขึ้น]", "you claim faster")],
    [("อย่างที่ห้า [เล่มทะเบียนรถ]", "No.5: car registration book"), ("[รถจมน้ำ]", "if the car floods"),
     ("ต้องใช้ตอน[เคลม]และตอนขาย", "you need it to claim and to sell")],
    [("อย่างที่หก [ใบรายการยา]", "No.6: medication list"), ("และ[ประวัติการรักษา]", "and medical records"),
     ("ไปโรงพยาบาลไหน[ก็ต่อได้ทันที]", "any hospital can continue your care")],
    [("อย่างที่เจ็ด [สูติบัตรลูก]", "No.7: children's birth certificates"), ("กับ[วุฒิการศึกษา]", "and diplomas"),
     ("ของที่[ทำใหม่ยาก] ใช้เวลานาน", "hard and slow to replace")],
    [("ใส่[ถุงซิปล็อกสองชั้น]", "Double zip-lock bags"), ("[รวมไว้ในแฟ้มเดียว]", "all in one folder"), ("[เก็บไว้ที่สูง]", "stored up high"),
     ("แล้ว[ถ่ายรูปขึ้นคลาวด์]", "and photos backed up to the cloud"), ("ถ้าเสียหายจริง", "if they do get ruined"),
     ("ติดต่อหน่วยงานที่ออกให้ [ขอทำใหม่ได้]", "the issuing office can replace them"), ("[แชร์]ให้คนที่บ้านอยู่ที่ลุ่มดูด้วย", "Share with anyone living in low-lying areas")],
]
assert len(CAPS) == 9
