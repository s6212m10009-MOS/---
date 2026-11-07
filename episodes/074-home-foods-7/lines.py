"""ซับของตอน 074 อาหาร 7 อย่างติดบ้าน (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[ไฟดับ] น้ำไม่ไหล", "Power out, no water"), ("[ตู้เย็น]ใช้ไม่ได้", "the fridge is dead"),
     ("ของสด[เน่าในวันเดียว]", "fresh food spoils in a day"), ("อาหาร[เจ็ดอย่าง]นี้ เก็บได้นาน", "these 7 foods keep for a long time"),
     ("[ไม่ต้องแช่เย็น]", "no fridge needed"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [ข้าวสาร]", "No.1: uncooked rice"), ("ใส่ถังหรือขวด[ปิดสนิท]", "in a sealed bucket or jar"),
     ("กันมอด กันชื้น", "keeps out weevils and damp"), ("เก็บได้[เป็นปี]", "lasts about a year")],
    [("อย่างที่สอง [ปลากระป๋อง]", "No.2: canned fish"), ("เก็บได้[สองถึงสามปี]", "keeps 2-3 years"),
     ("กินได้เลยไม่ต้องอุ่น", "eat it straight, no heating"), ("แต่กระป๋อง[บวม บุบ]หรือเป็นสนิม", "but if the can bulges, dents or rusts"),
     ("[ห้ามกิน]", "don't eat it")],
    [("อย่างที่สาม [อาหารพร้อมทาน]", "No.3: ready meals"), ("แบบ[ซองรีทอร์ท]", "in retort pouches"),
     ("เก็บได้ราว[หนึ่งปี]", "keep about a year"), ("ไม่ต้องแช่เย็น", "no fridge needed"), ("ฉีกซอง[กินได้ทันที]", "tear and eat")],
    [("อย่างที่สี่ [บะหมี่กึ่งสำเร็จรูป]", "No.4: instant noodles"), ("ไม่มีน้ำร้อน", "no hot water?"),
     ("ก็[เคี้ยวแห้ง]ได้", "you can eat them dry"), ("เก็บได้ราว[ครึ่งปี]", "keep about 6 months")],
    [("อย่างที่ห้า [นมกล่องยูเอชที]", "No.5: UHT boxed milk"), ("ไม่ต้องแช่เย็น", "no fridge needed"),
     ("เก็บได้[หลายเดือน]", "keeps for months"), ("บ้านที่มี[เด็ก]ต้องมี", "a must if you have kids")],
    [("อย่างที่หก [ขนมปังกรอบ] แครกเกอร์", "No.6: hard biscuits, crackers"), ("แห้ง เบา [กินอิ่ม]", "dry, light, filling"),
     ("ไม่ต้องทำอะไรเลย", "no prep at all")],
    [("อย่างที่เจ็ด [น้ำผึ้ง]", "No.7: honey"), ("ปิดฝาสนิท [แทบไม่เสีย]", "sealed, it almost never spoils"),
     ("ให้พลังงานเร็ว", "quick energy"), ("แต่[ห้ามให้เด็กต่ำกว่าหนึ่งขวบ]", "but never give it to babies under 1")],
    [("[เซฟคลิปนี้]ไว้", "Save this video"), ("แล้ว[ส่งให้คนที่บ้าน]ดู", "and send it to your family"),
     ("[ตุนไว้ก่อน]", "stock up now"), ("ดีกว่ารอให้[วิกฤตมาถึง]", "don't wait for the crisis")],
]
assert len(CAPS) == 9
