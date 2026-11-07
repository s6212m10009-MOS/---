"""ซับของตอน 118 มือถือหาย 1 ชั่วโมงแรก (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[มือถือของคุณหาย]", "Your phone is gone"), ("แล้ว[เงินในบัญชี]กำลังถูกโอนออก!", "and money is leaving your account!"),
     ("สิ่งแรกที่คุณจะทำ", "the first thing you'll do"), ("คือ[โทรหาเครื่อง]ใช่ไหม", "is call your phone, right?"),
     ("[ผิดครับ]", "Wrong"), ("ใน[1 ชั่วโมงแรก]", "in the first hour"), ("มี[อย่างหนึ่ง]ที่ต้องทำก่อน", "one thing comes first"),
     ("[อย่าเพิ่งตามหาเครื่อง!]", "Don't chase the phone yet!"), ("[7 ข้อ]นี้ [กดบันทึก]ไว้เลย", "Save these 7")],
    [("ข้อที่หนึ่ง ที่ต้องทำก่อนคือ", "1: What comes first"), ("[โทรหาธนาคาร]", "call your bank"),
     ("ขอ[ระงับแอปธนาคาร]", "freeze the banking app"), ("[ทุกธนาคาร]ที่มีในเครื่อง", "every bank on the phone")],
    [("ข้อที่สอง โทรหา[ค่ายมือถือ]", "2: Call your mobile carrier"), ("[ระงับซิม]", "suspend the SIM"),
     ("คนร้ายจะได้[รับรหัส OTP ไม่ได้]", "so thieves can't get OTP codes")],
    [("ข้อที่สาม ใช้[ระบบค้นหาอุปกรณ์]", "3: Use find-my-device"), ("จาก[เครื่องอื่น]", "from another device"),
     ("สั่ง[ล็อกเครื่อง] หรือ[ลบข้อมูล]", "lock it or wipe it")],
    [("ข้อที่สี่ [เปลี่ยนรหัสผ่าน]", "4: Change passwords"), ("[อีเมล]และ[แอปแชท]", "email and chat apps"),
     ("แล้วสั่ง[ออกจากระบบทุกเครื่อง]", "and log out everywhere")],
    [("ข้อที่ห้า บอก[ครอบครัวและเพื่อน]", "5: Tell family and friends"), ("ถ้ามีข้อความจากคุณ[ขอยืมเงิน]", "if 'you' ask to borrow money"),
     ("[ห้ามโอน]", "don't transfer")],
    [("ข้อที่หก ถ้า[เงินหายแล้ว]", "6: If money is already gone"), ("[โทร 1441]", "call 1441"),
     ("แล้ว[แจ้งความ]", "and file a police report"), ("[เก็บหลักฐาน]ไว้ให้หมด", "keep all evidence")],
    [("ข้อที่เจ็ด [กันไว้ก่อน]", "7: Prevent it"), ("ตั้ง[รหัสล็อกหน้าจอ]", "set a screen lock"),
     ("ตั้ง[รหัสแอปธนาคาร]", "set a banking app PIN"), ("[ห้ามจดรหัส]ไว้ในเครื่อง", "never store PINs on the phone")],
    [("จำไว้ มือถือหาย", "Remember: phone lost"), ("[โทรธนาคารก่อน]", "call the bank first"),
     ("[ระงับซิม] [ล็อกเครื่อง]", "suspend SIM, lock phone"), ("[แชร์]ให้พ่อแม่และเพื่อนดูด้วย", "Share with parents and friends")],
]
assert len(CAPS) == 9
