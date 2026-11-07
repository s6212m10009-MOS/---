def crowd(dur):  # เสียงคนเชียร์: noise ช่วงกลาง + กรี๊ดเป็นระลอก
    n = int(SR * dur); t = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 3000) - lowpass(rng.standard_normal(n), 400)
    y *= 0.7 + 0.3 * np.sin(2 * np.pi * 0.6 * t) + 0.15 * np.sin(2 * np.pi * 1.7 * t)
    for k in range(int(dur * 3)):
        o = int(rng.uniform(0, max(dur - 0.6, 0.01)) * SR); m = int(SR * 0.5); tt_ = np.arange(m) / SR
        f = rng.uniform(900, 1500) + 200 * np.sin(2 * np.pi * 5 * tt_)
        y[o:o + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt_ / 0.5) * 0.12
    return y / (np.abs(y).max() + 1e-9) * env(n, 0.05, 0.05)


def kick():
    n = int(SR * 0.3); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(50 + 120 * np.exp(-t * 30)) / SR) * np.exp(-t * 10)


def lowbat():  # เตือนแบตต่ำ: ติ๊ดๆ 2 ครั้ง
    y = np.zeros(int(SR * 0.5))
    for k in range(2):
        n = int(SR * 0.1); t = np.arange(n) / SR; o = int(k * 0.18 * SR)
        y[o:o + n] += np.sin(2 * np.pi * 1200 * t) * env(n, 0.003, 0.03) * 0.6
    return y


HOOK_END = 3.66
put(0.0, crowd(HOOK_END + 0.05), 0.9)
for b in np.arange(0.0, HOOK_END, 0.48):
    put(b, kick(), 0.8)
put(0.8, lowbat(), 0.9)
put(1.3, powerdown(0.8), 0.8)
put(1.3, zap(), 0.6)
put(2.16, pop(700, 350, 0.25), 0.6)
put(2.94, dc_beeps(), 0.8)
put(2.94, glitch(), 0.6)
put(HOOK_END, powerdown(1.4), 1.0)
for tt_ in (3.66, 3.72, 3.78):
    put(tt_, zap(), 0.8)
put(HOOK_END + 0.05, thud(), 0.7)
put(4.25, stinger(), 0.7)
put(6.1, click_save(), 0.9)
NS = len(L)
for i in range(1, NS):
    put(SC[i] - 0.1, whoosh(0.7), 0.5)
    for k in range(ITEMS[str(i)]):
        put(SC[i] + 0.4 + k * 0.14, plop() if k % 2 == 0 else pop(450 + 40 * k, 900, 0.12), 0.7)
put(SC[1] + 3.0, click_save(), 0.6)        # แคปหน้าจอ
put(SC[2] + 3.4, lowbat(), 0.7)            # แบตหมดก่อนเพลงสุดท้าย
put(SC[3] + 1.8, thud(), 0.6)              # 100 dB
put(SC[4] + 1.6, dc_beeps(), 0.6)          # สแกนจ่ายไม่ได้
put(SC[6] + 1.0, thunder(1.6), 0.5)        # ฝน
put(SC[8] + 3.2, ding(), 0.5)              # เจอกัน
put(SC[9] + 2.0, tick(), 0.8)
put(SC[9] + 2.5, ding(), 0.5)              # 15 นาที
for k in range(7):
    put(SC[NS - 1] + 0.7 + k * 0.46 + 0.42, plop(), 0.7)
put(SC[NS - 1] + 0.4, click_save(), 0.8)
put(SC[NS - 1] + 1.6, whoosh_send(), 0.8)
put(SC[NS - 1] + 4.0, ding(), 0.8)

