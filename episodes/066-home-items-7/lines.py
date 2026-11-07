"""ซับของตอน 066 ของใช้ 7 อย่างติดบ้าน (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[ไฟดับ] น้ำไม่ไหล เน็ตล่ม", "Power out, no water, no internet"), ("[สามวัน]", "for 3 days"),
     ("ของ[เจ็ดอย่าง]นี้ ต้องมีติดบ้านไว้ก่อน", "keep these 7 things at home"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ไฟฉาย]กับถ่านสำรอง", "No.1: a flashlight and spare batteries"), ("ไฟดับตอนกลางคืน มองไม่เห็นอะไรเลย", "in a night blackout you can't see a thing"),
     ("[อย่าใช้เทียน]", "don't use candles"), ("เสี่ยงไฟไหม้", "fire risk")],
    [("อย่างที่สอง [พาวเวอร์แบงก์]ที่ชาร์จเต็ม", "No.2: a fully charged power bank"), ("กับ[วิทยุใช้ถ่าน]", "and a battery radio"),
     ("เน็ตล่ม แบตมือถือหมด", "internet down, phone battery dead"), ("วิทยุคือ[ทางเดียว]ที่ฟังประกาศได้", "the radio may be the only way to hear alerts")],
    [("อย่างที่สาม [น้ำดื่ม]", "No.3: drinking water"), ("คนละประมาณ [3 ลิตร]ต่อวัน", "about 3 liters per person per day"),
     ("อย่างน้อย[สามวัน]", "for at least 3 days"), ("บ้านสี่คน ก็[36 ลิตร]", "a family of four needs 36 liters")],
    [("อย่างที่สี่ [อาหารแห้ง]ที่กินได้เลย", "No.4: ready-to-eat dry food"), ("ปลากระป๋อง ขนมปัง ซีเรียล", "canned fish, bread, cereal"),
     ("[ไม่ต้องใช้ไฟ]", "no cooking needed"), ("อย่าลืม[ที่เปิดกระป๋อง]", "don't forget a can opener")],
    [("อย่างที่ห้า [ถุงกันน้ำ]", "No.5: a waterproof bag"), ("ใส่บัตรประชาชน ทะเบียนบ้าน โฉนด", "for ID card, house registration, land deed"),
     ("พร้อม[เงินสด]ติดบ้านไว้บ้าง", "plus some cash at home"), ("ไฟดับ [ตู้เอทีเอ็ม]กดไม่ได้", "no power, no ATM")],
    [("อย่างที่หก [รองเท้าบูท]กับถุงมือยาง", "No.6: rubber boots and gloves"), ("ใต้น้ำท่วมมีเศษแก้ว ตะปู สัตว์มีพิษ", "floodwater hides glass, nails, venomous animals"),
     ("ก่อนน้ำเข้าบ้าน", "before water enters the house"), ("[สับคัทเอาต์ไฟ]ก่อนเสมอ", "always switch off the main breaker first")],
    [("อย่างที่เจ็ด [กระเป๋ายา]เจ็ดอย่าง", "No.7: the 7-medicine kit"), ("ที่เล่าไปในคลิปที่แล้ว", "from our last video"),
     ("เอามา[รวมไว้ชุดเดียวกัน]", "keep it together with this set")],
    [("เก็บทั้งหมดใน[กล่องเดียว]", "Keep it all in one box"), ("ที่สูง หยิบง่าย", "somewhere high and easy to grab"),
     ("ตรวจ[ถ่าน]กับวันหมดอายุทุก 6 เดือน", "check batteries and expiry dates every 6 months"),
     ("บ้านคุณ[ขาดตัวไหน]?", "Which one is missing at your home?"), ("คอมเมนต์บอกกัน", "Tell us in the comments")],
]
assert len(CAPS) == 9
