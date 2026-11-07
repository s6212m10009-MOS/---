"""ซับของตอน 111 ประกาศอพยพ มีเวลา 10 นาที (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[ด่วน!] [ประกาศอพยพ!]", "Urgent! Evacuation order!"), ("[น้ำกำลังมา]", "the water is coming"), ("มีเวลา[แค่ 10 นาที]", "you have only 10 minutes"),
     ("ทุกคน[ต้องออกจากบ้านเดี๋ยวนี้]", "everyone must leave now"), ("ส่วนใหญ่ลนจน[ลืมของสำคัญ]", "most people panic and forget key things"),
     ("[7 อย่าง]นี้ต้องจำ", "remember these 7"), ("[กดบันทึก]ไว้เลย", "Save this")],
    [("ข้อที่หนึ่ง คว้า[กระเป๋าฉุกเฉิน]", "1: Grab your emergency bag"), ("และ[ยาประจำตัว]", "and your regular medicine"), ("ยาบางตัว[หาซื้อที่ศูนย์พักพิงไม่ได้]", "some can't be found at shelters")],
    [("ข้อที่สอง [บัตรประชาชน สมุดบัญชี โฉนด]", "2: ID card, bankbook, land deed"), ("ใส่[ถุงซิปล็อก]", "in a zip-lock bag"), ("และ[ถ่ายรูปเก็บ]ไว้ในมือถือ", "and photograph them on your phone")],
    [("ข้อที่สาม [มือถือ สายชาร์จ พาวเวอร์แบงก์]", "3: Phone, charger, power bank"), ("ไม่มีแบต ก็[ติดต่อใครไม่ได้]", "no battery, no contact")],
    [("ข้อที่สี่ [ปิดแก๊ส]", "4: Turn off the gas"), ("[ตัดเบรกเกอร์ไฟใหญ่]", "switch off the main breaker"), ("ถ้า[มือแห้ง] และ[พื้นไม่เปียก]", "only if hands and floor are dry")],
    [("ข้อที่ห้า [ใส่รองเท้าหุ้มส้น] เสื้อแขนยาว", "5: Closed shoes, long sleeves"), ("ในน้ำมี[เศษแก้ว ตะปู]", "the water hides glass and nails"), ("และ[สัตว์มีพิษ]", "and venomous animals")],
    [("ข้อที่หก [โทรบอกญาติ]", "6: Call your relatives"), ("ว่าจะไปที่ไหน", "say where you're going"), ("[นัดจุดเจอกัน]ไว้ ถ้าพลัดหลง", "set a meeting point")],
    [("ข้อที่เจ็ด ออกจากบ้านแล้ว", "7: Once you're out"), ("[ห้ามกลับเข้าไปเอาของ]", "never go back for things"), ("[ชีวิตสำคัญกว่าทรัพย์สิน]", "life matters more than property")],
    [("จำไว้", "Remember"), ("[10 นาทีผ่านไปเร็วมาก]", "10 minutes go fast"), ("[เตรียมไว้ตั้งแต่วันนี้]", "prepare today"), ("[แชร์]ให้พ่อแม่ดูเลย", "Share with your parents")],
]
assert len(CAPS) == 9
