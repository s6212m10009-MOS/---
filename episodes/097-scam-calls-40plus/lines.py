"""ซับของตอน 097 7 มุกแก๊งคอลเซ็นเตอร์ (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("สายเข้าจาก[ตำรวจ]", "A call from the 'police'"), ("บอกว่าบัญชีคุณ[พัวพันฟอกเงิน]", "says your account is tied to money laundering"),
     ("ต้อง[โอนเงินไปตรวจสอบ]ภายในวันนี้", "transfer your money for 'checking' today"), ("คนวัย [40+] โดนแบบนี้ทุกวัน", "People 40+ get this every day"),
     ("[7 มุก]นี้ต้องรู้ทัน [กดบันทึก]ไว้เลย", "Know these 7 tricks. Save this")],
    [("มุกที่หนึ่ง [พัสดุผิดกฎหมาย]", "Trick 1: an illegal parcel"), ("อ้างว่าเจอ[ยาเสพติด]ในกล่อง", "claims drugs were found in a box"),
     ("ที่ส่งใน[ชื่อคุณ]", "sent in your name"), ("แล้ว[โอนสายไปหาตำรวจปลอม]", "then transfers you to a fake cop")],
    [("มุกที่สอง ตำรวจ[วิดีโอคอล]มา", "Trick 2: a 'police' video call"), ("ใส่[เครื่องแบบ] โชว์[หมายจับ]", "in uniform, showing an arrest warrant"),
     ("สั่งให้[โอนเงินไปบัญชีตรวจสอบ]", "orders you to move money to a 'check' account"), ("[เจ้าหน้าที่จริงไม่ทำแบบนี้]", "Real officers never do this")],
    [("มุกที่สาม [ลูกโดนจับ]", "Trick 3: 'your child was arrested'"), ("หรือ[เกิดอุบัติเหตุ] มีเสียงร้องไห้", "or had an accident, with crying"),
     ("เร่งให้[โอนค่าประกันตัว]ด่วน", "rushing you to pay bail"), ("[วางสาย]แล้ว[โทรหาลูกเอง]ก่อน", "Hang up and call your child yourself")],
    [("มุกที่สี่ [การไฟฟ้า]", "Trick 4: the 'electricity authority'"), ("จะ[คืนเงินประกันมิเตอร์]", "will refund your meter deposit"),
     ("ให้[แอดไลน์] แล้ว[กดลิงก์ลงแอป]", "add them on LINE, tap a link, install an app"), ("[เงินหายหมดบัญชี]", "and your account is emptied")],
    [("มุกที่ห้า [ร้านค้าออนไลน์]โทรมาขอโทษ", "Trick 5: an online shop apologizes"), ("บอกว่า[สินค้าชำรุด] จะคืนเงินให้", "says your item is faulty, offers a refund"),
     ("แต่ต้อง[โอนค่าธรรมเนียม]ก่อน", "but you must pay a fee first")],
    [("มุกที่หก [ค่ายมือถือ]แจ้งว่า", "Trick 6: your 'mobile operator' says"), ("[เบอร์คุณจะถูกระงับ]", "your number will be suspended"),
     ("เพราะมีคนเอาไปทำผิด", "because someone misused it"), ("[กด 9] เพื่อคุยกับเจ้าหน้าที่", "press 9 to talk to staff")],
    [("มุกที่เจ็ด ข้อความแจ้งว่า", "Trick 7: a text message says"), ("มี[เงินคืนภาษี] แนบลิงก์", "you have a tax refund, with a link"),
     ("ให้กรอก[เลขบัตร] และ[รหัสธนาคาร]", "asking for your ID and bank PIN")],
    [("จำไว้ เจ้าหน้าที่จริง[ไม่สั่งให้โอนเงิน]", "Remember: real officials never ask for transfers"), ("[ไม่ส่งลิงก์ให้ลงแอป]", "never send links to install apps"),
     ("[วางสาย] แล้วโทรเช็กเอง", "Hang up and check yourself"), ("หรือ[โทร 1441]", "or call 1441"),
     ("[แชร์]ให้พ่อแม่และเพื่อนดูด้วย", "Share with your parents and friends")],
]
assert len(CAPS) == 9
