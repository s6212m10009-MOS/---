# 054 · โซลาร์บ้าน รัฐช่วย 75,000 (24 ธ.ค. 2569)

แกนเรื่อง: เงินช่วยเท่ากัน แต่ขนาดที่เลือกเป็นตัวกำหนดว่าต้องควักเงินก่อนหรือไม่ และใช้ไฟกลางวันคุ้มกว่าขายคืน
บทพูดและซับอยู่ใน `make_solar.py` · ภาพอยู่ใน `film_template.txt` · เสียง ElevenLabs Mogul

## ข้อเท็จจริงและที่มา
อ่านจากผลค้นหา (หัวข่าวและสรุป) เปิดหน้าเต็มไม่ได้เพราะเครือข่ายของเครื่องนี้บล็อก ควรเปิดลิงก์ทวนก่อนโพสต์
- ครม. 15 ธ.ค. 2569 เพิ่มจาก 50,000 เป็นสูงสุด 75,000 บาท ลดขั้นต่ำ 5 เหลือ 3 kW (สูงสุด 10) ลงทะเบียนถึง 31 มี.ค. 2570: https://www.pea.co.th/news/corporate-news/2761 , https://www.bangkokpost.com/business/general/3372901/thailands-cabinet-approves-increase-in-rooftop-solar-subsidies
- ไม่กู้ 3 ถึงต่ำกว่า 5 kW จ่ายแค่ส่วนต่าง รัฐจ่ายผู้ติดตั้งโดยตรง; ไม่กู้ 5–10 kW จ่ายเต็มก่อนรับเงินทีหลัง; กู้ได้ทุกขนาดกับ 4 ธนาคารรัฐ: https://www.thansettakij.com/general-news/676046 , https://www.nationtv.tv/pr-news/business/pr-news/378987844
- ราคาอ้างอิง 3 kW 75,000 / 5 kW 140,000 / 10 kW 220,000: https://www.thansettakij.com/economy/675919
- 3 kW ผลิต ~12 หน่วย/วัน ~360 หน่วย/เดือน รับซื้อ 2.20 บาท: https://www.energynewscenter.com/ , https://thestandard.co/cabinet-approves-solar-cell-subsidy-increase/
- ค่าไฟบ้าน ม.ค.–เม.ย. 2570 เฉลี่ย 3.86 บาท ไม่รวม VAT: https://www.thaipbs.or.th/news/content/573512
- เตือนมิจฉาชีพขอข้อมูลและ OTP: https://www.pea.co.th/news/corporate-news/2633
- คุณสมบัติ (ประเภท 1, ชื่อตรงมิเตอร์, ครั้งเดียว): https://www.pea.co.th/news/corporate-news/2641

## คำนวณเอง
- ใช้เองหมด 360 × 3.86 = 1,390 บาท · ขายหมด 360 × 2.20 = 792 บาท (กรณีสุดขั้วสองฝั่ง บ้านจริงอยู่ตรงกลาง)
- 5 kW: 140,000 − 75,000 = 65,000 บาท
