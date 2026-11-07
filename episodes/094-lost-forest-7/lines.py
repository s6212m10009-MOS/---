"""ซับของตอน 094 หลงป่าตอนมืด ของ 7 อย่างต้องพกขึ้นดอย (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[มือถือแบตหมด]", "Phone dead"), ("[หลงทาง]บนดอย", "lost on the mountain"), ("[ฟ้ามืด]ลงทุกนาที", "getting darker every minute"),
     ("หนาวเหลือ [5 องศา]", "down to 5°C"), ("[ของ 7 อย่าง]นี้", "these 7 things"),
     ("ต้องพก[ขึ้นดอยทุกครั้ง]", "go up the mountain with you every time"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ไฟฉายคาดหัว]", "No.1: headlamp"), ("กับ[ถ่านสำรอง]", "with spare batteries"),
     ("มือว่าง เดินได้", "hands free to walk"), ("[ไม่ต้องใช้แบตมือถือ]", "saves your phone battery")],
    [("อย่างที่สอง [นกหวีด]", "No.2: whistle"), ("เป่า[สามครั้ง] แปลว่าขอความช่วยเหลือ", "three blasts means help"),
     ("เสียง[ไปไกลกว่าตะโกน]", "it carries farther than shouting")],
    [("อย่างที่สาม [ผ้าห่มฟอยล์]", "No.3: foil emergency blanket"), ("บางเบา แต่[เก็บความร้อนตัว]ได้", "light but keeps body heat in"),
     ("กัน[ตัวเย็น]ตอนกลางคืน", "prevents chilling at night")],
    [("อย่างที่สี่ [น้ำ]กับ[ขนมพลังงานสูง]", "No.4: water and energy snacks"), ("หลงทีอาจ[หลายชั่วโมง]", "being lost can last hours")],
    [("อย่างที่ห้า [แผนที่ออฟไลน์]", "No.5: offline map"), ("กับ[พาวเวอร์แบงก์]", "and a power bank"),
     ("บนดอย[ไม่มีสัญญาณ]", "no signal up there"), ("[โหลดไว้ก่อนขึ้น]", "download before you go")],
    [("อย่างที่หก [เสื้อกันหนาว]", "No.6: warm jacket"), ("กับ[เสื้อกันฝน]", "and a raincoat"),
     ("กลางวันร้อน [กลางคืนหนาวจัด]", "hot by day, freezing at night")],
    [("อย่างที่เจ็ด [ยาประจำตัว]", "No.7: your medicine"), ("กับ[ชุดปฐมพยาบาล]เล็กๆ", "and a small first-aid kit"),
     ("ข้อเท้าพลิก แผลถลอก", "sprains and scrapes"), ("เกิดง่ายบน[ทางชัน]", "happen easily on steep trails")],
    [("ถ้าหลง [หยุดอยู่กับที่]", "If lost, stay put"), ("[อย่าเดินตอนมืด]", "don't walk in the dark"),
     ("[เป่านกหวีด]เป็นระยะ", "blow the whistle regularly"), ("และ[บอกคนที่บ้าน]ไว้ก่อนเสมอ", "and always tell family first"),
     ("ว่าไปไหน [กลับกี่โมง]", "where you go and when you'll be back"), ("[แชร์]ให้เพื่อนที่จะขึ้นดอยดูด้วย", "Share with friends heading to the mountains")],
]
assert len(CAPS) == 9
