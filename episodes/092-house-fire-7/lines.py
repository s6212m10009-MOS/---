"""ซับของตอน 092 ไฟไหม้บ้านกลางดึก ของ 7 อย่าง (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[ตีสาม ไฟไหม้]", "3 a.m., fire"), ("[ควันเต็มบ้าน]", "smoke fills the house"), ("[มองไม่เห็นทางออก]", "you can't see the way out"),
     ("[ของ 7 อย่าง]นี้", "these 7 things"), ("ต้องมีในบ้านไว้ก่อน", "every home needs them"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [เครื่องตรวจจับควัน]", "No.1: smoke alarm"), ("ติดเพดาน[หน้าห้องนอน]", "on the ceiling outside bedrooms"),
     ("ควันมาตอนหลับ", "smoke comes while you sleep"), ("[มันปลุกเราทัน]", "it wakes you in time")],
    [("อย่างที่สอง [ถังดับเพลิง]", "No.2: fire extinguisher"), ("ไว้ในครัว [ใช้เป็นก่อนเกิดเหตุ]", "in the kitchen, learn it before you need it"),
     ("[ดึงสลัก] [เล็งที่ฐานไฟ]", "pull the pin, aim at the base"), ("[กด] แล้ว[ส่าย]", "squeeze and sweep")],
    [("อย่างที่สาม [ผ้าห่มกันไฟ]", "No.3: fire blanket"), ("ไฟไหม้[กระทะน้ำมัน]", "for a burning oil pan"),
     ("[ห้ามราดน้ำ]", "never pour water"), ("คลุมแล้ว[ปิดแก๊ส]", "cover it and turn off the gas")],
    [("อย่างที่สี่ [ไฟฉายข้างเตียง]", "No.4: bedside flashlight"), ("ไฟดับ ควันเต็มทาง", "power out, smoke everywhere"),
     ("[ต้องเห็นทางออก]", "you must see the exit")],
    [("อย่างที่ห้า [ผ้าชุบน้ำ]", "No.5: a wet cloth"), ("ปิดจมูกปากตอนหนี", "over nose and mouth as you escape"),
     ("[ควันฆ่าคนมากกว่าไฟ]", "smoke kills more people than flames")],
    [("อย่างที่หก [กุญแจประตู]", "No.6: door keys"), ("[วางที่เดิมทุกคืน]", "in the same spot every night"),
     ("[ประตูเหล็กดัด]ล็อก หากุญแจไม่เจอ", "locked security gate, keys missing"), ("[ออกไม่ได้]", "you can't get out")],
    [("อย่างที่เจ็ด [ปลั๊กพ่วงมาตรฐาน]", "No.7: certified power strip"), ("[อย่าเสียบหลายเครื่องรวมกัน]", "don't overload it"),
     ("ต้นเหตุไฟไหม้บ้าน[อันดับต้นๆ]", "a leading cause of house fires")],
    [("ตอนหนี [ก้มต่ำ] [คลานใต้ควัน]", "Escape low, crawl under smoke"), ("[แตะประตู]ก่อนเปิด", "touch the door before opening"),
     ("ถ้าร้อน[ห้ามเปิด]", "if it's hot, don't open it"), ("ออกมาแล้ว[ห้ามกลับเข้าไป]", "once out, never go back in"),
     ("[โทร 199]", "call 199"), ("[แชร์]ให้คนที่บ้านดูด้วย", "Share with your family")],
]
assert len(CAPS) == 9
