# EP.056 มือถือเตือนฝุ่น แปลว่าอะไร

ความยาว ~52 วินาที | 9:16 | เสียง ElevenLabs Mogul (eleven_v4) | ข้อมูลเช้า 24 ธ.ค. 2569
บทพูดและซับอยู่ใน `make_pm25.py` · ภาพทั้งหมดวาดด้วยโค้ดใน `film_template.txt`

## ที่มา (อ่านจากผลค้นหา ยังไม่ได้เปิดบทความเต็ม)
- 81.9 มคก./ลบ.ม. อ.เมืองนครปฐม: ข้อความแจ้งเตือน ปภ. เช้า 24 ธ.ค. 2569 ตรงกับ https://th.headtopics.com/news/358836093585361181332-91003517
- แจ้งเตือนเมื่อเฉลี่ย 24 ชม. เกิน 75: https://www.dailynews.co.th/news/5765605/
- กทม. 23 เขต / 26 พื้นที่ (ใช้คำว่า "กว่า 20 พื้นที่"): https://www.thairath.co.th/news/local/bangkok/2980042 · https://mgronline.com/qol/detail/9690000120632
- ลมอ่อน และอาจดีขึ้น 26–27 ธ.ค.: https://mgronline.com/qol/detail/9690000120344 · แย้งกับคาดการณ์ว่ายังเพิ่มถึง 29 ธ.ค.: https://www.bangkokbiznews.com/news/news-update/1265826
- คำแนะนำฝุ่นสีแดง: https://www.thansettakij.com/health-wellness/675669
- คำนวณเอง: 81.9 ÷ 37.5 = 2.18 เท่า
- ช่วงสีฟ้า/เขียว/เหลือง (0–15, 15.1–25, 25.1–37.5) มาจากความรู้ทั่วไป ควรเทียบกับ Air4Thai
- หน้าจอมือถือในคลิปเป็นภาพจำลอง

## วิธีทำ
วาง voice/01–07.mp3 → `python getcues.py ผลลัพธ์.json` → `python make_pm25.py` → เรนเดอร์ film.html แล้วรวม mix.wav
