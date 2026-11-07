"""ซับของตอน 088 ของ 7 อย่าง บ้านที่มีผู้สูงอายุ (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[ไฟดับ]กลางดึก", "Power cut in the middle of the night"), ("ยายลุกเข้าห้องน้ำ [มืดสนิท]", "Grandma gets up for the bathroom, pitch dark"),
     ("แล้ว[ล้มลงกับพื้น]", "and falls to the floor"), ("[ของ 7 อย่าง]นี้", "these 7 things"), ("บ้านที่มี[ผู้สูงอายุ]ต้องมี", "every home with elders needs"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ไฟเซนเซอร์ทางเดิน]", "No.1: motion-sensor night light"), ("หรือ[ไฟฉายข้างเตียง]", "or a bedside flashlight"),
     ("ไฟดับเมื่อไหร่ ทางไปห้องน้ำ[ต้องไม่มืด]", "the way to the bathroom must never be dark")],
    [("อย่างที่สอง [ยาประจำตัว]", "No.2: regular medicines"), ("สำรองอย่างน้อย [7 วัน]", "keep at least 7 days spare"),
     ("ใส่[ตลับแยกมื้อ]", "in a pill organizer"), ("เช้า กลางวัน เย็น ก่อนนอน", "morning, noon, evening, bedtime"), ("กัน[กินซ้ำ] กันลืม", "no double doses, no missed doses")],
    [("อย่างที่สาม [บัตรข้อมูลสุขภาพ]", "No.3: health info card"), ("เขียน[โรคประจำตัว] [ยาที่แพ้]", "conditions and drug allergies"),
     ("[เบอร์ลูกหลาน]", "family phone numbers"), ("ใส่กระเป๋าเสื้อไว้", "keep it in a shirt pocket")],
    [("อย่างที่สี่ [นกหวีด]หรือกริ่งไร้สาย", "No.4: whistle or wireless bell"), ("ล้มแล้ว[ลุกไม่ไหว]", "if they fall and can't get up"),
     ("[เป่าเรียก]คนในบ้านได้ทันที", "they can call for help right away")],
    [("อย่างที่ห้า [แว่นสำรอง]", "No.5: spare glasses"), ("กับ[ถ่านเครื่องช่วยฟัง]", "and hearing-aid batteries"),
     ("พังตอนวิกฤต", "if they break in a crisis"), ("ทั้ง[มองไม่เห็น] ทั้ง[ไม่ได้ยิน]", "they can't see and can't hear")],
    [("อย่างที่หก [ผ้าอ้อมผู้ใหญ่]", "No.6: adult diapers"), ("กับ[ทิชชู่เปียก]", "and wet wipes"),
     ("น้ำไม่ไหล เดินไปห้องน้ำลำบาก", "no water, hard to reach the toilet"), ("[ช่วยได้มาก]", "they help a lot")],
    [("อย่างที่เจ็ด [เครื่องวัดความดัน]", "No.7: blood pressure monitor"), ("[จดค่าไว้]ทุกวัน", "write it down daily"),
     ("หมอถามจะได้ตอบได้", "so you can answer the doctor")],
    [("แต่ถ้าล้มแล้ว[หัวกระแทก]", "But if they hit their head"), ("[เจ็บหน้าอก] ปากเบี้ยว", "chest pain, drooping face"),
     ("[พูดไม่ชัด] แขนขาอ่อนแรง", "slurred speech, weak limbs"), ("[โทร 1669] ทันที", "call 1669 immediately"),
     ("ข้อมูลทั่วไป ไม่ใช่คำแนะนำแพทย์", "general info, not medical advice"), ("[แชร์]ให้ลูกหลานที่มีพ่อแม่สูงวัย", "Share with anyone caring for elderly parents")],
]
assert len(CAPS) == 9
