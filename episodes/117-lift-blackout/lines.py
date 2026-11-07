"""ซับของตอน 117 ไฟดับ ติดลิฟต์ (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[ไฟดับ!]", "Blackout!"), ("ลิฟต์ของคุณ[ร่วงจากชั้น 20!]", "your lift falls from floor 20!"),
     ("นี่คือภาพที่[ทุกคนกลัว]", "the scene everyone fears"), ("แต่[ผิดครับ]", "but that's wrong"),
     ("ลิฟต์มี[เบรกนิรภัย]", "lifts have safety brakes"), ("ที่อันตรายจริง คือสิ่งที่[คุณกำลังจะทำ]", "the real danger is what you do next"),
     ("[อย่าเพิ่งงัดประตู!]", "Don't pry the door!"), ("[7 ข้อ]นี้ [กดบันทึก]ไว้เลย", "Save these 7")],
    [("ข้อที่หนึ่ง [ตั้งสติ]", "1: Stay calm"), ("ลิฟต์มี[สลิงหลายเส้น]", "lifts hang on several cables"),
     ("และ[เบรกนิรภัย]", "plus safety brakes"), ("[ไฟฉุกเฉิน]จะติดเอง", "emergency light comes on")],
    [("ข้อที่สอง [กดปุ่มกระดิ่ง]", "2: Press the alarm bell"), ("หรือ[ปุ่มรูปโทรศัพท์]ในลิฟต์", "or the phone button"), ("[ค้างไว้]", "and hold it")],
    [("ข้อที่สาม โทรหา [รปภ.] หรือ[นิติบุคคล]", "3: Call security or building office"),
     ("บอก[ชื่อตึก] [ลิฟต์ตัวไหน]", "say the building, which lift"), ("[ค้างชั้นไหน]", "which floor"),
     ("ไม่มีใครรับ [โทร 191]", "no answer? call 191")],
    [("ข้อที่สี่ [ห้ามงัดประตู]", "4: Don't pry the door"), ("[ห้ามปีนออก]ทางเพดาน", "don't climb out the ceiling"),
     ("ลิฟต์อาจ[ขยับเอง]ได้ทุกเมื่อ", "the lift can move any moment")],
    [("ข้อที่ห้า [อากาศไม่หมด]", "5: The air won't run out"), ("แต่[พัดลมอาจดับ]", "but the fan may stop"),
     ("[หายใจช้าๆ] [พูดให้น้อย]", "breathe slowly, talk less")],
    [("ข้อที่หก [ประหยัดแบต]มือถือ", "6: Save phone battery"), ("เปิด[ไฟฉาย]เท่าที่จำเป็น", "use the flashlight only when needed")],
    [("ข้อที่เจ็ด [เคาะประตูแรงๆ]", "7: Bang on the door"), ("[เป็นระยะ]", "every so often"),
     ("ตะโกนบอกว่า[ติดอยู่ชั้นไหน]", "shout which floor you're on")],
    [("จำไว้ [ไฟดับ] [ไฟไหม้] [แผ่นดินไหว]", "Remember: blackout, fire, earthquake"), ("[ห้ามใช้ลิฟต์]", "never use the lift"),
     ("ให้[ใช้บันได]", "take the stairs"), ("[แชร์]ให้คนที่อยู่คอนโดดูด้วย", "Share with friends in condos")],
]
assert len(CAPS) == 9
