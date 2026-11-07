"""ซับของตอน 105 7 ข้อไข้เลือดออก (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[แม่!] ตัวร้อนจี๋เลย!", "Mom! You're burning up!"), ("[ไข้สูงสามวัน]ไม่ลด", "High fever for 3 days"),
     ("หลังน้ำท่วม[ยุงลายเต็มบ้าน]", "mosquitoes everywhere after the flood"), ("นี่อาจเป็น[ไข้เลือดออก]", "it may be dengue"),
     ("ปีนี้[ตายแล้ว 47 คน]", "47 deaths this year"), ("[7 ข้อ]นี้ คนวัย [40+] ต้องรู้", "People 40+ must know these 7"), ("[กดบันทึก]ไว้เลย", "Save this")],
    [("ข้อที่หนึ่ง [ไข้สูงลอย]", "1: High, persistent fever"), ("[39–40 องศา]", "39–40 °C"), ("กินยาลดไข้[ก็ไม่ค่อยลง]", "barely drops with medicine")],
    [("ข้อที่สอง [ปวดหัว]", "2: Headache"), ("[ปวดกระบอกตา]", "pain behind the eyes"), ("ปวดเมื่อยตัว [หน้าแดง]", "body aches, flushed face")],
    [("ข้อที่สาม มี[จุดแดงเลือดออก]ตามผิว", "3: Red bleeding spots on skin"), ("[เลือดกำเดาไหล]", "nosebleeds"), ("เลือดออก[ตามไรฟัน]", "bleeding gums")],
    [("ข้อที่สี่ [ห้ามกินแอสไพริน]", "4: No aspirin"), ("หรือ[ไอบูโพรเฟน]", "or ibuprofen"), ("ลดไข้ใช้ได้แค่[พาราเซตามอล]", "use only paracetamol")],
    [("ข้อที่ห้า [เช็ดตัวด้วยน้ำธรรมดา]", "5: Sponge with room-temp water"), ("จิบ[น้ำเกลือแร่]บ่อยๆ", "sip oral rehydration salts often")],
    [("ข้อที่หก [ช่วงไข้ลด]", "6: When the fever drops"), ("[อันตรายที่สุด]", "is the most dangerous time"), ("ถ้า[ซึม] [มือเท้าเย็น]", "if drowsy, cold hands and feet"),
     ("[ปวดท้องมาก] รีบไป[โรงพยาบาล]ทันที", "severe belly pain: go to hospital now")],
    [("ข้อที่เจ็ด [คว่ำภาชนะ] [ปิดฝาโอ่ง]", "7: Tip over containers, cover jars"), ("[กำจัดน้ำขัง]รอบบ้าน", "remove standing water"),
     ("ไม่ให้[ยุงลายวางไข่]", "so mosquitoes can't breed")],
    [("จำไว้ [ไข้สูงเกินสองวัน]", "Remember: fever over 2 days"), ("[อย่ารอ] ไปหาหมอ", "don't wait, see a doctor"),
     ("[แชร์]ให้คนที่บ้านน้ำท่วมดูด้วย", "Share with flood-hit families")],
]
assert len(CAPS) == 9
