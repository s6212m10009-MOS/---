"""ซับของตอน 086 ของ 7 อย่างไปคอนเสิร์ต (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("ถ้าไปคอนเสิร์ตแล้ว[มือถือแบตหมด]", "If your phone dies at a concert"), ("[หาเพื่อนไม่เจอ]", "you can't find your friends"),
     ("[เน็ตก็ล่ม]", "the network is down"), ("[กลับบ้านไม่ได้]", "you can't get home"),
     ("ของ[เจ็ดอย่าง]นี้ต้องพกไปทุกครั้ง", "bring these 7 things every time"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [บัตร]กับ[บัตรประชาชน]", "No.1: ticket and ID card"), ("[แคปหน้าจอบัตร]ไว้ก่อน", "screenshot your ticket first"),
     ("เพราะคนเป็นหมื่น", "with tens of thousands of people"), ("เน็ตหน้างานจะ[ช้ามาก]", "the venue network crawls")],
    [("อย่างที่สอง [พาวเวอร์แบงก์]ชาร์จเต็ม", "No.2: a full power bank"), ("ถ่ายคลิปทั้งคืน", "filming all night"),
     ("แบตหมดก่อน[เพลงสุดท้าย]", "your battery dies before the last song"), ("แต่[เช็กกฎงาน]ก่อน", "but check the event rules"),
     ("บางงาน[จำกัดขนาด]", "some limit the size")],
    [("อย่างที่สาม [ที่อุดหู]", "No.3: earplugs"), ("เสียงหน้าเวทีดังเกิน[ร้อยเดซิเบล]", "it's over 100 decibels by the stage"),
     ("ฟังนาน[หูอื้อ]ได้หลายวัน", "your ears can ring for days")],
    [("อย่างที่สี่ [เงินสด]", "No.4: cash"), ("เน็ตล่ม [สแกนจ่ายไม่ได้]", "network down, QR pay fails"),
     ("ซื้อน้ำ เรียกรถ", "for drinks and a ride home"), ("ต้องใช้[เงินสด]", "you need cash")],
    [("อย่างที่ห้า [กระเป๋าเล็ก]", "No.5: a small bag"), ("หรือ[กระเป๋าใส]", "or a clear bag"),
     ("[เข้าจุดตรวจเร็ว]", "faster through security"), ("หลายงาน[ห้ามกระเป๋าใหญ่]", "many events ban big bags")],
    [("อย่างที่หก [เสื้อกันฝน]", "No.6: a raincoat"), ("งานกลางแจ้ง[ห้ามเอาร่มเข้า]", "umbrellas are banned outdoors"),
     ("ฝนตกมา[ไม่มีที่หลบ]", "nowhere to hide from rain")],
    [("อย่างที่เจ็ด [ยาประจำตัว]", "No.7: your medicine"), ("กับ[พลาสเตอร์ยา]", "and plasters"),
     ("ยืนนาน[หลายชั่วโมง]", "standing for hours"), ("[รองเท้ากัด]แน่นอน", "your shoes will rub")],
    [("ทริกก่อนเข้างาน", "Tip before going in"), ("[นัดจุดเจอ]กับเพื่อนไว้เลย", "agree on a meeting point"),
     ("ถ้าหลงกัน [ไม่ต้องโทร]", "if you get separated, don't call"), ("[เดินไปที่นั่น]", "just go there")],
    [("เลิกงานแล้ว", "When it ends"), ("รอสัก[สิบห้านาที]", "wait about 15 minutes"),
     ("[ให้คนซา]", "let the crowd thin out"), ("ปลอดภัยกว่า[เบียดออกพร้อมกัน]", "safer than squeezing out together")],
    [("[เซฟคลิปนี้]ไว้", "Save this video"), ("แล้ว[แท็กเพื่อน]ที่จะไปคอนด้วยกัน", "and tag your concert buddy"),
     ("[คอนไหน]ที่รอไปอยู่", "which concert are you waiting for?"), ("[คอมเมนต์]บอกหน่อย", "tell us in the comments")],
]
assert len(CAPS) == 11
