from pathlib import Path
H = Path(__file__).parent
s = (H / "make_sfx.py").read_text(encoding="utf-8")
s = s.replace("EP.048 (What if ซูเปอร์เอลนีโญ)", "EP.058 (ฝนเหล็กโอกินาว่า)").replace("default_rng(48)", "default_rng(58)")
s = s.replace("SC = [0.0, 6.0, 17.0, 35.0, 45.0]\nTOTAL = 52.0", "SC = [0.0, 7.4, 17.1, 26.3, 33.4, 43.1]\nTOTAL = 52.6")
s = s.replace("for i in range(1, 5)]", "for i in range(1, 6)]")
a = s.index("# ===== ฉาก 1: ฮุก What if")
b = s.index("# เงียบ 0.3 วิ หลังฮุกก่อนเข้าฉาก 2")
new = '''# ===== ฮุก =====
SY = json.loads((HERE / "video" / "sync.json").read_text(encoding="utf-8"))
K = SY["SYNC"]
ck = lambda li, ci: K[li][min(ci, len(K[li]) - 1)][0]
put(0.08, boom(), 1.0)
put(0.9, whoosh(0.8), 0.55)
put(1.2, riser(SC[1] - 1.7, 70, 1200, 0.4), 0.8)
put(ck(0, 2), boom(), 0.5)
put(SC[1] - 0.05, whoosh(0.8), 0.6)
for st in SY["STANDS"]:
    for w in st["show"]:
        if w[1] < TOTAL:
            put(w[1] - 0.05, whoosh(0.35), 0.35); put(w[1] + 0.32, thud(), 0.75)
for i in (1, 2, 3, 4, 5):
    put(SC[i] - 0.15, whoosh(1.0), 0.6)
    for k in range(len(K[i])):
        put(max(ck(i, k), SC[i] + 0.35), pop(460 + 70 * k, 980 + 70 * k, 0.14), 0.45)
# ฉาก 1: ปืนใหญ่เรือรบทุก ~0.7 วิ ตรงกับจุดระเบิด
t_ = SC[1] + 1.0
while t_ < SC[2] - 0.8:
    put(t_, boom(), 0.5); put(t_ + 0.35, crack(), 0.5)
    t_ += rng.uniform(0.55, 0.9)
put(ck(1, 5), boom(), 0.9); put(ck(1, 5), ding(1568, 0.8), 0.4)
# ฉาก 2: ระเบิดจากฟ้า ถี่กว่า
t_ = SC[2] + 1.4
while t_ < SC[3] - 0.8:
    put(t_, thud(), 0.8); put(t_, crack(), 0.6)
    t_ += rng.uniform(0.2, 0.45)
# ฉาก 3: เครามะ
put(SC[3] + 0.6, ding(1046, 1.4), 0.6)
put(ck(3, 2), thud(), 0.9)
# ฉาก 4: กองเรือเข้าหาด
put(SC[4] + 0.5, riser(4.0, 80, 900, 0.5), 0.7)
put(ck(4, 0), boom(), 0.9); put(ck(4, 0), crack(), 0.8)
for c in range(14):
    put(ck(4, 2) + c * 0.2, pop(300 + 30 * c, 600 + 30 * c, 0.1), 0.4)
put(ck(4, 4), boom(), 0.8); put(ck(4, 4), ding(880, 1.2), 0.5)
# ฉาก 5: ปิด
put(SC[5] + 0.35, ding(1046, 1.4), 0.7)
put(SC[5] + 0.5, ding(1318, 1.4), 0.5)

'''
s = s[:a] + new + s[b:]
s = s.replace("heat = np.clip(t / SC[3], 0, 1) * (1 - np.clip((t - SC[4]) / 2.0, 0, 1))", "heat = np.clip(t / SC[4], 0, 1) * (1 - np.clip((t - SC[5]) / 2.0, 0, 1))")
s = s.replace("np.clip((t - SC[4]) / 2.5, 0, 1) * (np.sin", "np.clip((t - SC[5]) / 2.5, 0, 1) * (np.sin")
(H / "make_sfx.py").write_text(s, encoding="utf-8")
