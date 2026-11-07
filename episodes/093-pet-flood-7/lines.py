"""ซับของตอน 093 น้ำท่วม หมาแมวติดบ้าน ของ 7 อย่าง (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[น้ำท่วมกลางดึก]", "Flooding in the night"), ("ต้อง[อพยพด่วน]", "you must evacuate now"),
     ("แต่[หมากับแมว]ยังติดอยู่ในบ้าน", "but your dog and cat are still inside"), ("[ของ 7 อย่าง]นี้", "these 7 things"),
     ("[คนเลี้ยงสัตว์]ต้องเตรียมไว้ก่อน", "every pet owner should prepare"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [กรงหรือกระเป๋าพกพา]", "No.1: carrier or crate"), ("[ฝึกให้เข้า]ไว้ก่อน", "train them to go in beforehand"),
     ("ตอนตกใจ [จับใส่ยากมาก]", "scared pets are hard to catch")],
    [("อย่างที่สอง [อาหารกับน้ำ]", "No.2: food and water"), ("อย่างน้อย [3 วัน]", "at least 3 days"),
     ("ศูนย์อพยพ[ไม่มีอาหารสัตว์]", "shelters don't stock pet food")],
    [("อย่างที่สาม [สายจูงกับปลอกคอ]", "No.3: leash and collar"), ("ตอนคนเยอะ เสียงดัง", "crowds and noise"),
     ("สัตว์[วิ่งหนีหาย]ได้", "pets can bolt and get lost")],
    [("อย่างที่สี่ [ป้ายชื่อ]ติดปลอกคอ", "No.4: ID tag on the collar"), ("มี[เบอร์โทรเจ้าของ]", "with the owner's phone number"),
     ("หลงแล้ว[มีคนติดต่อกลับได้]", "so a finder can call you")],
    [("อย่างที่ห้า [รูปถ่ายคู่กับเจ้าของ]", "No.5: a photo of you together"), ("ใช้[ยืนยันว่าเป็นของเรา]", "proves the pet is yours"),
     ("ตอนตามหา", "when you search for them")],
    [("อย่างที่หก [สมุดวัคซีน]", "No.6: vaccination record"), ("กับ[ยาประจำตัว]", "and regular medicine"),
     ("บางที่[รับเฉพาะตัวที่ฉีดวัคซีนแล้ว]", "some shelters only take vaccinated pets")],
    [("อย่างที่เจ็ด [ทรายแมว] [ถุงเก็บอึ]", "No.7: cat litter, poop bags"), ("[แผ่นรองฉี่]", "pee pads"),
     ("อยู่รวมกับคนอื่น [ต้องสะอาด]", "shared spaces must stay clean")],
    [("[ห้ามล่ามทิ้งไว้ในบ้าน]ตอนน้ำขึ้น", "Never leave them tied up as water rises"), ("ถ้าพาไปไม่ได้จริงๆ", "if you truly can't take them"),
     ("[ปล่อยสายไว้]", "unclip the leash"), ("ให้มัน[หนีขึ้นที่สูง]ได้", "so they can escape to high ground"),
     ("[แชร์]ให้คนเลี้ยงหมาแมวดูด้วย", "Share with dog and cat owners")],
]
assert len(CAPS) == 9
