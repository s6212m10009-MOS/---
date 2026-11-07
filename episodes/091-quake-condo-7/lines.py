"""ซับของตอน 091 แผ่นดินไหว ของ 7 อย่างติดห้องคอนโด (เสียงอ่านจาก script.md ด้วย make_voice_el.py)
CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นสีเหลือง — ต้องเรียงตามประโยคใน script.md"""

CAPS = [
    [("[ตึกสั่น] โคมไฟแกว่ง", "The building shakes, the lamp swings"), ("คอนโด[ชั้น 20]", "20th floor condo"),
     ("[ลิฟต์ใช้ไม่ได้]", "elevators are out"), ("[ของ 7 อย่าง]นี้", "these 7 things"), ("ต้องมี[ติดห้อง]ไว้ก่อน", "keep them in your room"), ("[กดบันทึก]ไว้เลย", "Save this post")],
    [("อย่างที่หนึ่ง [รองเท้าหุ้มส้น]", "No.1: closed shoes"), ("วางไว้[ข้างเตียง]", "right by the bed"),
     ("[กระจกแตก]เต็มพื้น", "broken glass everywhere"), ("เดินเท้าเปล่าไม่ได้", "you can't walk barefoot")],
    [("อย่างที่สอง [ไฟฉาย]", "No.2: flashlight"), ("ไฟดับ [บันไดหนีไฟมืดสนิท]", "power out, fire stairs pitch dark")],
    [("อย่างที่สาม [นกหวีด]", "No.3: whistle"), ("ถ้า[ติดอยู่ใต้ซาก]", "if you're trapped under debris"),
     ("เป่านกหวีด[ดีกว่าตะโกน]", "a whistle beats shouting"), ("[ประหยัดแรง]", "it saves your strength")],
    [("อย่างที่สี่ [น้ำดื่ม]กับอาหารแห้ง", "No.4: water and dry food"), ("อย่างน้อย [3 วัน]", "at least 3 days")],
    [("อย่างที่ห้า [หมวกแข็ง]", "No.5: hard hat"), ("กัน[ของตกใส่หัว]", "against falling objects"),
     ("ตอนวิ่งลงบันได", "while you run down the stairs")],
    [("อย่างที่หก [ถุงมือหนา]", "No.6: thick gloves"), ("กับ[หน้ากากกันฝุ่น]", "and a dust mask"),
     ("[ฝุ่นปูน]ฟุ้งเต็มทาง", "concrete dust fills the way")],
    [("อย่างที่เจ็ด [กระเป๋าฉุกเฉิน]", "No.7: grab bag"), ("วาง[ใกล้ประตู]", "by the door"),
     ("มีเอกสาร ยา เงินสด", "documents, meds, cash"), ("[หยิบแล้วออกได้เลย]", "grab it and go")],
    [("ตอนสั่น [ก้มลง]", "While it shakes: drop"), ("[หาที่กำบัง] [จับให้มั่น]", "cover, hold on"),
     ("อยู่[ห่างหน้าต่าง]", "stay away from windows"), ("[ห้ามใช้ลิฟต์]", "never use the elevator"),
     ("หยุดสั่นแล้วค่อยลงบันได", "take the stairs after it stops"), ("[แชร์]ให้คนที่อยู่คอนโดดูด้วย", "Share with anyone living in a condo")],
]
assert len(CAPS) == 9
