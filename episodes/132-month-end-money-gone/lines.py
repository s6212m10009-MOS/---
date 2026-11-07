"""ซับของตอน 132 เงินของคุณหายไปไหน สิ้นเดือน — CAPS = ท่อนซับ (ไทย, อังกฤษ) วงเล็บ [ ] = เน้นเหลือง ต้องเรียงตาม script.md"""
CAPS = [
    [("วันที่ 25 [ยอดเงินเหลือศูนย์]", "Day 25: balance is zero"), ("เงินเดือน[หนึ่งหมื่นแปด]เพิ่งเข้า", "just got paid 18,000"),
     ("ไม่ได้ซื้อ[ของแพง]สักชิ้น", "never bought anything big"), ("แล้ว[เงินไปไหน]?", "so where did it go?"),
     ("เหมือนเคยเป็นกับ[คุณ]ไหม", "ever happened to you?"), ("[ดูให้จบ] นุ่นเพิ่งเจอคำตอบ", "watch to the end")],
    [("วันที่ 1 [เงินเดือนเข้า]", "Day 1: payday"), ("มี[รายการตัดอัตโนมัติ] 3 รายการ", "3 auto-charges"),
     ("แอปดูหนัง แอปเพลง ที่เก็บรูป", "movies, music, cloud"), ("เดือนละ[สามร้อยกว่าบาท]", "300+ baht a month"),
     ("ตัดมา[ครึ่งปี]แล้ว", "for half a year")],
    [("อาทิตย์แรก สั่ง[เดลิเวอรี่]", "Week 1: delivery"), ("ข้าว 50 แต่[ค่าส่ง+บริการ] 30", "meal 50, fees 30"),
     ("วันละมื้อ ทั้งเดือน[เกือบพันบาท]", "nearly 1,000 a month"), ("ค่าโอนข้ามธนาคาร[ทีละนิด]ทุกสัปดาห์", "small transfer fees add up")],
    [("กลางเดือน [ห้างลดราคา]", "Mid-month: mall sale"), ("ซื้อ 2 แถม 1 [ยังไม่ได้แกะ]", "buy 2 get 1, unopened"),
     ("ผ่อน 0% แต่[ราคาเครื่องสูงกว่า]จ่ายสด", "0% installment, higher price"), ("[แอร์เปิดทิ้ง] ค่าไฟพุ่ง", "AC left on, power bill spikes")],
    [("รูที่[ใหญ่ที่สุด]คือ[บัตรเครดิต]", "the biggest leak: credit card"), ("จ่ายแค่[ขั้นต่ำ]มา 3 เดือน", "paying only the minimum"),
     ("ดอกเบี้ยสูงสุดตามกฎ[ร้อยละ 16]ต่อปี", "interest up to 16% a year"), ("[ต้นแทบไม่ลด]", "the principal barely drops")],
    [("รวมทุกรู เดือนนี้รั่ว[ราวห้าพันบาท]", "about 5,000 baht leaked"), ("[ตัวเลขประมาณการ]", "estimates"),
     ("ยกเลิก 3 รายการ ใช้[พร้อมเพย์]", "cancel 3, use PromptPay"), ("จดรายการก่อนเข้าร้าน [จ่ายบัตรเต็มยอด]", "list first, pay card in full")],
    [("ลองเปิด[แอปธนาคาร]ตอนนี้", "open your bank app now"), ("เจอ[กี่ข้อ] คอมเมนต์บอกหน่อย", "how many did you find? comment"),
     ("[กดเซฟ]ไว้ตรวจสิ้นเดือนหน้า", "save it for next month-end")],
]
assert len(CAPS) == 7
