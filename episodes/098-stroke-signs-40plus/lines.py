"""ซับของตอน 098 7 ข้อสโตรก (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[พ่อ!] พ่อเป็นอะไร!", "Dad! What's wrong?!"), ("[พูดไม่ชัด] [ปากเบี้ยว]", "Slurred speech, drooping mouth"),
     ("นี่อาจเป็น[เส้นเลือดสมอง]", "it may be a stroke"), ("ทุกนาที [เซลล์สมองตายเพิ่ม]", "every minute, more brain cells die"),
     ("[7 ข้อ]นี้ คนวัย [40+] ต้องรู้", "People 40+ must know these 7"), ("[กดบันทึก]ไว้เลย", "Save this")],
    [("ข้อที่หนึ่ง [เดินเซ]", "1: Staggering"), ("[ทรงตัวไม่ได้]", "can't keep balance"), ("เวียนหัวขึ้นมา[กะทันหัน]", "sudden dizziness")],
    [("ข้อที่สอง [ตามัวข้างเดียว]", "2: Blurred vision in one eye"), ("หรือมองเห็น[ภาพซ้อน]", "or double vision"), ("ขึ้นมา[ทันที]", "all of a sudden")],
    [("ข้อที่สาม [หน้าเบี้ยว]", "3: Face drooping"), ("ให้[ลองยิ้ม]", "Ask them to smile"), ("ถ้า[มุมปากตกข้างเดียว]", "if one corner drops"), ("[อันตราย]", "it's dangerous")],
    [("ข้อที่สี่ [แขนขาอ่อนแรงซีกเดียว]", "4: Weakness on one side"), ("ให้[ยกแขนสองข้าง]", "Raise both arms"),
     ("ถ้า[ข้างหนึ่งตกลงมา]", "if one drifts down"), ("[รีบไปโรงพยาบาล]", "go to hospital now")],
    [("ข้อที่ห้า [พูดไม่ชัด] พูดไม่ออก", "5: Slurred or no speech"), ("ให้ลองพูด[ประโยคง่ายๆ]", "Ask for a simple sentence"),
     ("ถ้า[พูดไม่ได้] [อันตราย]", "if they can't, it's dangerous")],
    [("ข้อที่หก [ห้ามเจาะเลือดปลายนิ้ว]", "6: Don't prick fingertips"), ("[ห้ามให้กินยา] กินน้ำ หรืออาหาร", "No medicine, water or food"),
     ("เพราะอาจ[สำลัก]", "they may choke")],
    [("ข้อที่เจ็ด [ดูนาฬิกา]", "7: Check the clock"), ("[จำเวลา]ที่เริ่มมีอาการ", "note when symptoms began"), ("แล้ว[โทร 1669] ทันที", "then call 1669 now")],
    [("จำไว้ ต้องถึงโรงพยาบาล", "Remember: reach a hospital"), ("ภายใน [4 ชั่วโมงครึ่ง]", "within 4.5 hours"),
     ("จะได้[ยาละลายลิ่มเลือด]", "to get clot-busting medicine"), ("[อย่ารอให้หายเอง]", "Don't wait it out"),
     ("[แชร์]ให้พ่อแม่และเพื่อนดูด้วย", "Share with your parents and friends")],
]
assert len(CAPS) == 9
