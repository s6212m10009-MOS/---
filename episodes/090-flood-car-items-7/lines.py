"""ซับของตอน 090 ของ 7 อย่างในรถ หน้าน้ำท่วม (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("ขับรถ[ฝ่าน้ำท่วม]", "Driving through a flood"), ("น้ำขึ้นถึงประตู [เครื่องดับ]", "water at the doors, engine dies"),
     ("[ประตูเปิดไม่ออก]", "the doors won't open"), ("[ของ 7 อย่าง]นี้", "these 7 things"), ("ต้องมีในรถ[ก่อนหน้าฝน]", "belong in your car before rainy season"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ค้อนทุบกระจก]", "No.1: window-breaker hammer"), ("กับ[มีดตัดเข็มขัด]", "and seatbelt cutter"),
     ("วางไว้[ใกล้มือคนขับ]", "within the driver's reach"), ("[ไม่ใช่ในท้ายรถ]", "not in the trunk")],
    [("อย่างที่สอง [ไฟฉาย]", "No.2: flashlight"), ("กับ[นกหวีด]", "and a whistle"),
     ("กลางคืนฝนตก", "at night in the rain"), ("ให้คน[เห็น] ให้คน[ได้ยิน]", "so people can see and hear you")],
    [("อย่างที่สาม [พาวเวอร์แบงก์]", "No.3: power bank"), ("กับสายชาร์จ", "and a cable"),
     ("มือถือ[ต้องไม่ดับ]", "your phone must stay alive"), ("ตอน[โทรขอความช่วยเหลือ]", "when you call for help")],
    [("อย่างที่สี่ [น้ำดื่ม]", "No.4: drinking water"), ("กับ[ขนมแห้ง]", "and dry snacks"),
     ("รถติดน้ำท่วมที [หลายชั่วโมง]", "flood traffic can last hours")],
    [("อย่างที่ห้า [ถุงกันน้ำ]", "No.5: waterproof pouch"), ("ใส่มือถือ เงิน และ[เอกสารรถ]", "for phone, cash and car papers")],
    [("อย่างที่หก [เสื้อกันฝน]", "No.6: raincoat"), ("กับ[รองเท้าบูท]", "and rubber boots"),
     ("ลุยน้ำ[อย่าใส่แตะ]", "never wade in sandals"), ("[ของมีคม]จมอยู่ใต้น้ำ", "sharp things hide under water")],
    [("อย่างที่เจ็ด [เสื้อชูชีพ]", "No.7: life jacket"), ("บ้านอยู่[ที่ลุ่ม]", "if you live in low-lying areas"),
     ("มีไว้ในรถสักตัว", "keep one in the car")],
    [("จำไว้ น้ำสูง[เกินครึ่งล้อ]", "Remember: water above half the wheel"), ("[อย่าขับฝ่า]", "don't drive through"),
     ("ถ้ารถเริ่มลอย", "if the car starts to float"), ("[ปลดเข็มขัด] [เปิดกระจก]", "unbuckle, open the window"),
     ("[ออกทางหน้าต่าง]ทันที", "get out through the window now"), ("อย่ารอให้น้ำเข้าเต็ม", "don't wait for it to fill"),
     ("สายด่วน ปภ. [1784]", "Disaster hotline 1784"), ("[แชร์]ให้คนที่ขับรถหน้าฝนดูด้วย", "Share with anyone driving this rainy season")],
]
assert len(CAPS) == 9
