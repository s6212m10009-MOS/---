"""ซับของตอน 057 ฝุ่นกัมมันตรังสี ปิดห้องยังไง (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("ถ้าวันหนึ่ง มี[ฝุ่นกัมมันตรังสี]ตกลงมา", "If radioactive dust fell one day"), ("และคุณมีเวลาแค่ไม่กี่นาที", "and you had only minutes,"),
     ("จะ[ปิดห้อง]ในบ้านยังไงให้ปลอดภัย?", "how would you seal a room?"), ("นี่คือ[สถานการณ์สมมติ]", "This is a hypothetical scenario")],
    [("กฎข้อแรก [เข้าไปในอาคาร]", "Rule one: get inside,"), ("อยู่ข้างใน และติดตามข่าว", "stay inside, stay tuned"),
     ("อย่าออกไป[ขับรถหนี]", "Don't drive away —"), ("เพราะรถกันฝุ่นไม่ได้", "cars don't keep dust out")],
    [("เลือก[ห้องกลางบ้าน]", "Pick a room in the middle"), ("หรือชั้นล่างสุด", "or on the lowest floor,"),
     ("ห่างจากหลังคาและผนังด้านนอก", "away from roof and outer walls"), ("ผนัง[อิฐหรือคอนกรีต] ยิ่งหนายิ่งดี", "thick brick or concrete is best")],
    [("[ปิดประตูหน้าต่าง]ให้หมด", "Shut all doors and windows,"), ("ปิดพัดลมดูดอากาศ", "turn off exhaust fans"),
     ("และเครื่องที่ดึง[อากาศข้างนอก]เข้ามา", "and anything pulling in outside air")],
    [("ถ้ามีเวลา ใช้[เทปกาวกับพลาสติก]", "If there's time, use tape and plastic"), ("ปิดร่องหน้าต่างและช่องลม", "to seal window gaps and vents"),
     ("ร่องใต้ประตู ใช้[แถบปิดร่องประตู]", "Under the door, use a door seal strip"), ("หรือผ้าเปียกอุดไว้", "or a wet towel")],
    [("ใครเพิ่งเข้ามาจากข้างนอก", "If you just came in,"), ("[ถอดเสื้อผ้าชั้นนอก]ใส่ถุงมัดปาก", "bag your outer clothes"),
     ("ลดฝุ่นติดตัวได้ถึง [90%]", "removes up to 90% of the dust")],
    [("อาบน้ำด้วย[สบู่และแชมพู]", "Shower with soap and shampoo,"), ("แต่[ห้ามใช้ครีมนวด]", "but no conditioner —"),
     ("ทำให้ฝุ่นเกาะผมแน่นขึ้น", "it binds dust to hair")],
    [("อาหารใน[ภาชนะปิด]และน้ำขวดยังใช้ได้", "Sealed food and bottled water are fine"), ("พาสัตว์เลี้ยงเข้าบ้าน", "Bring pets inside"),
     ("อยู่ข้างในอย่างน้อย [24 ชั่วโมง]", "Stay in at least 24 hours"), ("จนกว่าทางการจะบอกว่าปลอดภัย", "until officials say it's safe")],
    [("ตอนนี้[ยังไม่มีเหตุ]แบบนี้ในไทย", "There's no such event in Thailand now"), ("แต่รู้ไว้ไม่เสียหาย", "but it's good to know"),
     ("บ้านคุณ[ห้องไหนปลอดภัยที่สุด]?", "Which room in your home is safest?"), ("คอมเมนต์บอกกันหน่อย", "Tell us in the comments")],
]
assert len(CAPS) == 9
