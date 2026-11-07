"""ซับของตอน 081 ของ 7 อย่างในรถ EV + วิธีหนี (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("ถ้ารถอีวี[ไฟไหม้]", "If your EV catches fire"), ("ของ[เจ็ดอย่าง]ที่ต้องมีติดรถ", "these 7 things in your car"),
     ("[ช่วยชีวิต]คุณได้", "can save your life"), ("ไฟในรถจะ[ดับทั้งคัน]", "all power in the car dies"),
     ("ประตูไฟฟ้า[กดเปิดไม่ออก]", "the electric doors won't open"), ("[ควันพิษ]เต็มรถในไม่กี่วินาที", "toxic smoke fills it in seconds"),
     ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ค้อนทุบกระจก]", "No.1: a window hammer"), ("ที่มี[มีดตัดเข็มขัด]", "with a seatbelt cutter"),
     ("วางไว้[ใกล้มือ]", "keep it within reach"), ("ทุบที่[มุมกระจกข้าง]", "hit the corner of a side window"), ("[ไม่ใช่กระจกหน้า]", "not the windshield")],
    [("อย่างที่สอง ไม่ใช่ของ [แต่ต้องรู้]", "No.2: not a thing, but know it"), ("[คันโยกเปิดประตูฉุกเฉิน]", "the manual door release"),
     ("ไฟดับแล้ว[ปุ่มกดใช้ไม่ได้]", "with no power, the button won't work"), ("[เปิดคู่มือ]ดูวันนี้เลย", "check your manual today")],
    [("อย่างที่สาม [ถังดับเพลิงเล็ก]", "No.3: a small extinguisher"), ("ใช้กับ[ไฟเล็ก]ในห้องโดยสาร", "for small fires in the cabin"),
     ("แต่ถ้าไฟลุกจาก[แบตเตอรี่]", "but if the battery is burning"), ("[อย่าดับเอง]", "don't fight it yourself")],
    [("อย่างที่สี่ [หน้ากาก]", "No.4: a mask"), ("หรือ[ผ้าปิดจมูก]", "or a cloth for your nose"),
     ("ควันจากแบตเตอรี่[เป็นพิษมาก]", "battery smoke is highly toxic")],
    [("อย่างที่ห้า [ไฟฉาย]", "No.5: a flashlight"), ("ควันดำ [ไฟในรถดับหมด]", "black smoke, cabin lights out"),
     ("ไฟฉายช่วย[หาทางออก]ได้", "it helps you find the way out")],
    [("อย่างที่หก [สามเหลี่ยมเตือนภัย]", "No.6: a warning triangle"), ("วางไว้[ห่างจากรถ]", "place it away from the car"),
     ("[ไม่ให้ใครเข้าใกล้]", "keep people back")],
    [("อย่างที่เจ็ด [มือถือ]ที่ชาร์จเต็ม", "No.7: a fully charged phone"), ("ไว้โทร[หนึ่งเก้าเก้า]", "to call 199")],
    [("แล้วถ้าเกิดเหตุจริง [หนีแบบนี้]", "If it really happens, escape like this"), ("ได้[กลิ่นไหม้]หรือเห็น[ควัน]", "smell burning or see smoke"),
     ("[จอดชิดซ้าย]ทันที", "pull over at once"), ("[ดับเครื่อง]", "switch off"), ("[ปลดเข็มขัด]", "unbuckle")],
    [("เปิดประตูไม่ได้", "Door won't open?"), ("ดึง[คันโยกฉุกเฉิน]", "pull the emergency release"),
     ("ยังไม่ออก [ทุบกระจกข้าง]", "still stuck? smash a side window"), ("[ทิ้งของ]ทุกอย่าง", "leave everything"), ("[ห้ามย้อนกลับ]ไปเอา", "never go back for it")],
    [("ออกมาแล้ววิ่ง[เหนือลม]", "Once out, run upwind"), ("ห่างอย่างน้อย[สิบห้าเมตร]", "at least 15 metres away"),
     ("โทร[หนึ่งเก้าเก้า]", "call 199"), ("บอกว่าเป็น[รถอีวี]", "say it's an EV"),
     ("เพราะแบตอาจ[ลุกซ้ำ]", "because the battery can reignite"), ("ได้อีก[หลายชั่วโมง]", "for hours afterwards")],
    [("[เซฟคลิปนี้]ไว้", "Save this video"), ("แล้วส่งให้[คนที่ขับรถอีวี]ดู", "and send it to anyone who drives an EV"),
     ("[รู้ไว้ก่อน]", "know it now"), ("ดีกว่ารอให้[ไฟลุก]", "before the fire starts")],
]
assert len(CAPS) == 12
