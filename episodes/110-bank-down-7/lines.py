"""ซับของตอน 110 ถ้าระบบธนาคารล่ม โอนไม่ได้ (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[อ้าว!] [โอนไม่ได้!]", "What? The transfer failed!"), ("แอปเด้ง [ระบบขัดข้อง]", "app crashed, system error"),
     ("[สแกนจ่าย]ก็ไม่ได้", "can't scan to pay"), ("[ตู้ ATM] ก็กดไม่ได้", "ATMs don't work either"),
     ("ในไทย[เคยล่มพร้อมกัน]ทุกธนาคารมาแล้ว", "it has happened to all Thai banks at once"),
     ("ถ้าเกิดตอน[เงินหมดกระเป๋า]", "if it hits when your wallet is empty"), ("[7 อย่าง]นี้ต้องเตรียม", "prepare these 7"), ("[กดบันทึก]ไว้เลย", "Save this")],
    [("ข้อที่หนึ่ง [เก็บเงินสดติดบ้าน]", "1: Keep cash at home"), ("[พอใช้ 3 วัน]", "enough for 3 days"),
     ("เป็น[แบงก์ร้อย แบงก์ยี่สิบ]", "in 100 and 20 baht notes"), ("ร้านค้าอาจ[ไม่มีเงินทอน]", "shops may have no change")],
    [("ข้อที่สอง มีบัญชี[อย่างน้อย 2 ธนาคาร]", "2: Have at least 2 bank accounts"), ("ถ้าแอปหนึ่ง[ล่ม]", "if one app is down"), ("ยังมี[อีกแอป]ให้ใช้", "you still have another")],
    [("ข้อที่สาม โอนแล้วค้าง", "3: Transfer stuck?"), ("[ห้ามกดโอนซ้ำ]", "don't tap again"), ("เงินอาจ[ถูกตัดสองรอบ]", "you may be charged twice"), ("ให้[เช็กยอด]ก่อน", "check your balance first")],
    [("ข้อที่สี่ [ระวังมิจฉาชีพ]", "4: Beware of scammers"), ("ส่งลิงก์ หรือโทรมาบอกว่า[จะช่วยแก้ระบบ]", "links or calls offering to 'fix' it"),
     ("ธนาคาร[ไม่ส่งลิงก์ให้กรอกรหัส]", "banks never send links asking for your PIN")],
    [("ข้อที่ห้า [พกบัตรเดบิต] หรือบัตรเครดิตไว้", "5: Carry a debit or credit card"), ("[ระบบบัตรแยกจากแอป]", "card systems are separate from the app"), ("[บางครั้งยังรูดได้]", "sometimes cards still work")],
    [("ข้อที่หก [จ่ายค่างวด ค่าไฟ ค่าน้ำ]", "6: Pay loans and bills"), ("[ก่อนวันครบกำหนด]", "before the due date"), ("[อย่ารอวันสุดท้าย]", "don't wait for the last day")],
    [("ข้อที่เจ็ด [จดเบอร์คอลเซ็นเตอร์]ธนาคารไว้", "7: Write down your bank's hotline"), ("ดูประกาศจาก[เพจทางการเท่านั้น]", "trust only official pages")],
    [("จำไว้ [เงินในแอป]", "Remember: money in the app"), ("[ยังไม่ใช่เงินในมือ]", "isn't money in your hand"),
     ("[เก็บเงินสด]ไว้บ้าง", "keep some cash"), ("[แชร์]ให้พ่อแม่ดูเลย", "Share with your parents")],
]
assert len(CAPS) == 9
