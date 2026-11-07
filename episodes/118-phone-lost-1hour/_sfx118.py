"""แทนไทม์ไลน์ SFX ใน make_sfx.py (มาจาก ep.117) ด้วยของ ep.118 มือถือหาย (รันครั้งเดียว) — ฟังก์ชันเสียงของ ep.117 ยังใช้ต่อ"""
from pathlib import Path

p = Path(__file__).resolve().parent / "make_sfx.py"
s = p.read_text(encoding="utf-8")
a, b = s.index("hk_end = SC[1]"), s.index("out = out[: int(SR * TOTAL)]")

NEW = r'''hk_end = SC[1]


def sonar():  # ค้นหาเครื่อง: ปิ๊ง
    n = int(SR * 0.7); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1480 * t) + 0.4 * np.sin(2 * np.pi * 2960 * t)) * np.exp(-t * 6) * 0.35


# ฮุก ep.118: แจ้งเตือนโอนออกรัว + เงินไหล -> โทรหาเครื่อง ไม่มีคนรับ -> ผิด! -> นาฬิกาเดิน -> อย่าเพิ่ง!
put(0.0, buzz(0.5), 0.8); put(0.0, ding(), 0.6); put(0.02, B("impact/punch"), 0.5)
for t_ in STEPS["HOOKTX"]:
    put(t_, buzz(0.4), 0.8); put(t_, ding(), 0.7); put(t_ + 0.05, drain(0.9), 0.7); put(t_, B("impact/punch", 2), 0.6)
tb = 0.3
while tb < HK["first"] - 0.1:
    put(tb, heartbeat(1, 120), 0.4); tb += 0.5
put(HK["first"] + 0.1, ringback(1.0), 0.9); put(HK["first"] + 1.5, ringback(0.9), 0.8)
put(HK["wrong"], stamp_hit(), 1.0); put(HK["wrong"], B("impact/deep"), 0.8); put(HK["wrong"] + 0.05, B("sub_drop/808"), 0.6)
k, tb = 0, HK["hour"] + 0.2
while tb < HK["stop"] - 0.1:
    put(tb, tock(1200 if k % 2 else 900), 0.7); tb += 0.45; k += 1
put(HK["one"], pop(500, 950, 0.14), 0.6)
put(HK["stop"], stamp_hit(), 1.0); put(HK["stop"], alarm(0.6), 0.6); put(HK["stop"], B("impact/punch"), 0.7)
r = B("riser/tension"); put(max(HK["stop"] + 0.4, HK["seven"] - len(r) / SR), r, 0.5)
put(HK["seven"], B("impact/deep", 2), 0.9); put(HK["seven"], stinger(), 0.6)
put(HK["save"], click_save(), 0.9)
for i in range(1, 8):
    st_ = STEPS[str(i)]
    put(SC[i] - 0.1, whoosh(0.6), 0.45)
    put(SC[i] + 0.15, ding(), 0.35)
    put(st_["b"], pop(500, 950, 0.12), 0.6)
    put(st_["c"], pop(420, 820, 0.14), 0.6)
    put(st_["stamp"] + 0.22, stamp_hit(), 1.0)
    put(st_["tip"], ding(), 0.45)
S_ = lambda i, k: STEPS[str(i)][k]
put(SC[1] + 0.3, ringback(1.0), 0.8); put(S_(1, "b"), clunk(), 0.6)
for k in range(3):
    put(S_(1, "c") + k * 0.15, plop(), 0.6)
put(S_(2, "b"), buzz(0.5), 0.7); put(S_(2, "b"), ding(), 0.6); put(S_(2, "c"), clunk(), 0.5)
tb = SC[3] + 0.3
while tb < S_(3, "b") - 0.2:
    put(tb, sonar(), 0.8); tb += 0.9
put(S_(3, "b"), clunk(), 0.6); put(S_(3, "c"), powerdown(0.7), 0.6)
put(S_(4, "b") + 0.3, type_ticks(1.4), 0.8); put(S_(4, "c"), whoosh_send(), 0.6)
put(SC[5] + 0.3, pop(600, 1000, 0.12), 0.7); put(SC[5] + 0.6, buzz(0.4), 0.6); put(S_(5, "b"), alarm(0.6), 0.5)
put(S_(5, "c"), ringback(0.9), 0.6)
for k in range(4):
    put(SC[6] + 0.25 + k * 0.22, dtmf9(), 0.5)
for k in range(3):
    put(S_(6, "c") + k * 0.25, tick(), 0.8)
for kt in STEPS["KNOCKS"][:6]:
    put(kt, tick(), 0.9); put(kt, pop(700, 900, 0.06), 0.4)
put(S_(7, "b"), clunk(), 0.6)
for t_ in STEPS["8"]["rules"]:
    put(t_, plop(), 0.8)
put(STEPS["8"]["share"], whoosh_send(), 0.8)

'''
s = s[:a] + NEW + s[b:]
old = 'np.clip((HK["real"] - 0.3 - _tt) / 0.3, 0, 1)'
assert old in s
s = s.replace(old, 'np.clip((HK["one"] - _tt) / 0.3, 0, 1)')
s = s.replace('out *= 1 - 0.65 *', 'out *= 1 - 0.5 *')
p.write_text(s, encoding="utf-8")
print("ok")
