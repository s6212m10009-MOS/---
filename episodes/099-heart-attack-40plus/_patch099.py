"""แพตช์ครั้งเดียว: ดัดแปลง build/template/make_sfx/make_cover จาก ep.098 เป็น ep.099"""
from pathlib import Path


def edit(fn, pairs):
    p = Path(fn); s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in s, (fn, a[:70]); s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")


def cut(fn, start, end, new):
    p = Path(fn); s = p.read_text(encoding="utf-8")
    i = s.index(start); j = s.index(end, i)
    p.write_text(s[:i] + new + s[j:], encoding="utf-8")


# ---------------- build.py ----------------
edit("build.py", [
    ('"""ตอน 098 7 ข้อสโตรก (คนวัย 40+) — ฉากห้องนั่งเล่น ep.097 + มือถือ "เช็กอาการ BEFAST"', '"""ตอน 099 7 ข้อหัวใจวาย (คนวัย 40+) — ฉากห้องนั่งเล่น ep.097 + มือถือ "เช็กอาการหัวใจ" + ฮุกอันตราย'),
    ("import screens098 as s98\n", "import screens099 as s98\n"),
    ('[("dad", "พ่อเป็นอะไร"), ("cop", "พูดไม่ชัด"), ("launder", "ปากเบี้ยว"), ("transfer", "นี่อาจเป็น"), ("minute", "ทุกนาที"), ("age", "คนวัย"), ("seven", "เจ็ดข้อ"), ("save", "กดบันทึก")]',
     '[("dad", "แม่เป็นอะไร"), ("cop", "เจ็บแน่นหน้าอก"), ("launder", "เหงื่อแตก"), ("transfer", "นี่อาจเป็น"), ("minute", "ทุกนาที"), ("age", "คนวัย"), ("seven", "เจ็ดข้อ"), ("save", "กดบันทึก")]'),
    ('dict(dad=0.56, cop=1.67, launder=2.46, transfer=3.27, minute=4.91, seven=6.94, age=7.69, save=9.66)',
     'dict(dad=0.62, cop=1.72, launder=2.5, breath=3.0, transfer=4.07, heart=4.7, minute=5.8, seven=8.0, age=9.05, save=10.96)'),
    ('STEPS = {0: {"who": "m", "b": HK["cop"], "c": HK["transfer"]}}', 'STEPS = {0: {"who": "w", "b": HK["cop"], "c": HK["heart"]}}'),
    ('STAMPS = {1: "อันตราย!", 2: "อันตราย!", 3: "อันตราย!", 4: "อันตราย!", 5: "อันตราย!", 6: "ห้ามทำ!", 7: "โทรด่วน!"}',
     'STAMPS = {1: "อันตราย!", 2: "อันตราย!", 3: "อันตราย!", 4: "อันตราย!", 5: "หยุด!", 6: "ห้ามขับ!", 7: "กดเลย!"}'),
    ('"sy": -120 if i in (6, 7) else 0}', '"sy": -150 if i in (5, 7) else (-60 if i == 6 else 0)}'),
    ('STEPS[8] = {"who": "both", "rules": [st(8, 1), st(8, 2), st(8, 3)], "dial": st(8, 1), "share": st(8, 4)}',
     'STEPS[8] = {"who": "both", "rules": [st(8, 0), st(8, 1), st(8, 2)], "dial": st(8, 2), "share": st(8, 3)}'),
    ('<g id="who-w" opacity="0">{sc.woman("w", 330, 470)}</g><g id="who-m">', '<g id="who-w">{sc.woman("w", 330, 470)}</g><g id="who-m" opacity="0">'),
    ('TR = ["เดินเซ", "ตามัว", "หน้าเบี้ยว", "แขนตก", "พูดไม่ชัด", "ห้ามทำ", "โทร 1669"]', 'TR = ["แน่นอก", "ร้าวแขน", "เหงื่อแตก", "หอบ", "นั่งพัก", "ห้ามขับ", "ปั๊มหัวใจ"]'),
])
cut("build.py", "SPEC = {", "STAMPS = {", '''SPEC = {
    1: ("w", 0, 1, None, "เกิน 5 นาทีไม่หาย โทร 1669"),
    2: ("m", 0, 1, None, "ปวดกรามก็ใช่ อย่ามองข้าม"),
    3: ("w", 0, 1, None, "อย่าคิดว่าแค่ร้อนหรือเหนื่อย"),
    4: ("m", 1, 2, None, "อย่าซื้อยากระเพาะกินเอง"),
    5: ("w", 1, 2, None, "นั่งพิง คลายเสื้อผ้าให้หลวม"),
    6: ("m", 1, 2, None, "เปิดประตูบ้าน รอรถพยาบาล"),
    7: ("w", 1, 2, None, "กดกลางอก ลึก 5 ซม."),
}
''')
cut("build.py", "TAGS = [", "tags_html", '''TAGS = ["<r>⚠ อันตราย!</r> หัวใจวาย", "ข้อ 1 · <r>เจ็บแน่นหน้าอก</r>", "ข้อ 2 · <r>ร้าวแขนซ้าย</r>", "ข้อ 3 · <r>เหงื่อแตก</r>",
        "ข้อ 4 · <r>หายใจไม่อิ่ม</r>", "ข้อ 5 · <r>หยุด นั่งพัก</r>", "ข้อ 6 · <r>ห้ามขับเอง</r>", "ข้อ 7 · <r>กดหน้าอก</r>", "จำไว้ · <r>อย่ารอดูอาการ</r>"]
''')

# ---------------- template.html ----------------
edit("template.html", [
    ('<div class="h1">พ่อปากเบี้ยว!?</div><div class="h2">7 ข้อ เส้นเลือดสมอง</div>', '<div class="h1">แม่เจ็บหน้าอก!?</div><div class="h2">7 ข้อ หัวใจวาย</div>'),
    ('<div id="shout">พ่อ!!</div>', '<div id="shout">แม่!!</div>'),
    ('<div class="rule ok" id="r0">⏱ ถึง รพ. ภายใน 4.5 ชม.</div>\n        <div class="rule ok" id="r1">💉 ได้ยาละลายลิ่มเลือด</div>\n        <div class="rule no" id="r2">✕ อย่ารอให้หายเอง</div>',
     '<div class="rule no" id="r0">✕ อย่ารอดูอาการ</div>\n        <div class="rule no" id="r1">✕ ห้ามขับรถไปเอง</div>\n        <div class="rule ok" id="r2">☎ โทร 1669 ทันที</div>'),
    ('face(P, i === 3 ? "d" : "o", s.c);', 'face(P, "o", s.c);'),
    ('if (i !== 3) face(P, "w", s.tip);', 'face(P, "w", s.tip);'),
    ('face("m", "n", 0);', 'face("w", "w", 0);'),
    ('face("m", "o", Math.max(0.15, HK.dad - 0.5));', 'face("w", "o", Math.max(0.15, HK.dad - 0.5));'),
    ('face("m", "d", HK.launder);', ''),
    ('face("w", "w", SC[8]); face("m", "d", SC[8]);', 'face("w", "w", SC[8]); face("m", "w", SC[8]);'),
    ('tl.fromTo("#bowl0", { y: 0, rotation: 0, opacity: 1 }, { y: 180, rotation: 75, svgOrigin: "0 0", opacity: 0, duration: 0.45, ease: "power2.in", immediateRender: false }, 0.08);',
     '''// ECG วิ่ง + เส้นตรงตอน "หัวใจวาย"
      tl.fromTo("#ecg0", { strokeDasharray: "2400 2400", strokeDashoffset: 2400 }, { strokeDashoffset: 0, duration: 1.1, ease: "none", repeat: Math.max(0, Math.floor(HK.heart / 1.1) - 1), immediateRender: false }, 0.02);
      tl.set("#ecg0", { strokeDasharray: "2400 2400", strokeDashoffset: 1600 }, 0);
      tl.fromTo("#redalert", { opacity: 1 }, { opacity: 0.6, duration: 0.12, yoyo: true, repeat: 7, immediateRender: false }, HK.heart);'''),
    ('{ v: 16200 }, { v: 16200 - 14 * 60 - 37, duration: Math.max(1, SCE[0] - HK.transfer - 0.2), ease: "power1.in"',
     '{ v: 0 }, { v: 17 * 60 + 42, duration: Math.max(1, SCE[0] - HK.heart - 0.2), ease: "power1.in"'),
    ('var cd = { v: 16200 };', 'var cd = { v: 0 };'),
    ('h = Math.floor(v / 3600), m = Math.floor(v / 60) % 60, s2 = v % 60;', 'm = Math.floor(v / 60), s2 = v % 60;'),
    ('textContent = h + ":" + (m < 10 ? "0" : "") + m', 'textContent = (m < 10 ? "0" : "") + m'),
    ('{ v: 0 }, { v: 17 * 60 + 42, duration: Math.max(1, SCE[0] - HK.heart - 0.2), ease: "power1.in", immediateRender: false,\n        onUpdate', '{ v: 0 }, { v: 17 * 60 + 42, duration: Math.max(1, SCE[0] - HK.heart - 0.2), ease: "power1.in", immediateRender: false,\n        onUpdate'),
])
p = Path("template.html"); s = p.read_text(encoding="utf-8")
# ตัวนับเริ่มตอนเส้นตรง (HK.heart) แทน HK.transfer
k = s.index("var cd = { v: 0 };"); e = s.index("}, HK.transfer);", k)
s = s[:e] + "}, HK.heart);" + s[e + len("}, HK.transfer);"):]
# ฉากเฉพาะ: แทน 1/4/7 ของ 098
i = s.index("      // 1 เดินเซ: โยกตัว"); j = s.index("      // 8 CTA")
s = s[:i] + '''      // 1 ตุ้มน้ำหนักตกทับ
      tl.fromTo("#wt", { y: -260 }, { y: 0, duration: 0.35, ease: "bounce.out", immediateRender: false }, ST[1].b);
      // 2 เส้นปวดร้าววิ่ง
      tl.fromTo("#pain", { opacity: 0.4 }, { opacity: 1, duration: 0.25, yoyo: true, repeat: 9, immediateRender: false }, ST[2].b);
      // 7 ปั๊มหัวใจ
      loop("#cpr", { y: 18 }, ST[7].a0 || SC[7] + 0.3, SCE[7] - 0.1, 0.27);
      // 8 หัวใจเต้น
      loop("#hb8", { scale: 1.15, transformOrigin: "50% 50%" }, SC[8] + 0.2, SCE[8] - 0.2, 0.4);
''' + s[j:]
p.write_text(s, encoding="utf-8")

# ---------------- make_sfx.py ----------------
cut("make_sfx.py", "hk_end = SC[1]", "for i in range(1, 8):", '''def monitor_beep(f=1000):  # ปี๊บเครื่องวัดหัวใจ
    n = int(SR * 0.11); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * env(n, 0.003, 0.03) * 0.5


def flatline(dur=2.2):  # ปี๊ยาว เส้นตรง
    n = int(SR * dur); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1000 * t) + 0.15 * np.sin(2 * np.pi * 2000 * t)) * env(n, 0.005, 0.25) * 0.45


def scream_hit():  # stinger กรีดสูง + ตูม (แทนเสียงกรีดร้อง)
    n = int(SR * 1.2); t = np.arange(n) / SR
    f = 1400 + 500 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 2)
    y = sum(np.sin(2 * np.pi * np.cumsum(f * r) / SR) / r for r in (1, 1.5, 2.01)) * np.exp(-t * 3.5) * 0.35
    return y + lowpass(rng.standard_normal(n), 6000) * np.exp(-t * 9) * 0.5


def defib(dur=1.6):  # ชาร์จเครื่องกระตุกหัวใจ -> ตึง!
    n = int(SR * dur); t = np.arange(n) / SR
    whine = np.sin(2 * np.pi * np.cumsum(600 + 2600 * (t / dur) ** 1.5) / SR) * (t / dur) * 0.3
    return whine


hk_end = SC[1]
# ฮุก (ep.099): กรีด+ชามแตก -> ECG ปี๊บรัว -> สัญญาณเตือนภัย -> เส้นตรง (เงียบ) -> braam -> ชาร์จ defib + ตึง -> นาฬิกา + riser -> ตูม
put(0.0, crash(), 0.9); put(0.0, scream_hit(), 0.8); put(0.0, B("impact/metal"), 0.6); put(0.02, B("impact/deep"), 0.8)
tb, per = 0.35, 0.42
while tb < HK["heart"] - 0.15:
    put(tb, monitor_beep(), 0.9); put(tb, heartbeat(1, 140), 0.5); tb += per; per = max(0.26, per * 0.95)
put(HK["cop"], B("whoosh_fast/heavy"), 0.6); put(HK["cop"], B("impact/punch"), 0.7)
put(HK["launder"], eas(1.4), 0.6); put(HK["launder"], B("impact/classic"), 0.8)
put(HK["heart"], flatline(min(2.4, HK["minute"] - HK["heart"] + 0.4)), 1.0); put(HK["heart"], B("sub_drop/808"), 0.9)
put(HK["heart"], braam(2.6), 0.9)
put(HK["minute"] - 1.5 if HK["minute"] - 1.5 > HK["heart"] + 0.8 else HK["heart"] + 0.8, defib(1.3), 0.8)
put(HK["minute"], B("impact/blast"), 0.9); put(HK["minute"], thud(), 0.8)
tt_, k = HK["minute"] + 0.5, 0
while tt_ < HK["seven"] - 0.1:
    put(tt_, tock(1200 if k % 2 else 900), 0.7); tt_ += 0.45; k += 1
r = B("riser/tension"); rl = len(r) / SR
put(max(HK["minute"], HK["seven"] - rl), r, 0.6)
put(HK["seven"], B("impact/deep", 2), 0.9); put(HK["seven"], stinger(), 0.6)
for tb in np.arange(HK["seven"] + 0.4, hk_end - 0.3, 0.5):
    put(tb, monitor_beep(), 0.45)
put(HK["save"], click_save(), 0.9)
''')
edit("make_sfx.py", [
    ('put(STEPS["1"]["b"], whoosh(0.8), 0.5)\nput(STEPS["4"]["b"] + 0.35, thud(), 0.6)\nfor k, f in enumerate("1669"):\n    put(STEPS["7"]["c"] + 0.2 + k * 0.22, dtmf9(), 0.5)',
     'put(STEPS["1"]["b"], whoosh(0.4), 0.5); put(STEPS["1"]["b"] + 0.3, B("impact/deep"), 0.9)\nfor k, f in enumerate("1669"):\n    put(STEPS["6"]["b"] + 0.2 + k * 0.22, dtmf9(), 0.5)\nfor tb in np.arange(SC[7] + 0.3, SCE[7] - 0.2, 0.54):\n    put(tb, thud(), 0.35)'),
    ('put(STEPS["7"]["c"] + 1.2, amb_siren(min(4.0, SC[8] - STEPS["7"]["c"])), 0.55)', 'put(STEPS["7"]["c"], amb_siren(min(4.0, SC[8] - STEPS["7"]["c"] + 1.5)), 0.55)'),
])

# ---------------- make_cover.py ----------------
edit("make_cover.py", [
    ('<div class="abs t t1">พ่อปากเบี้ยว!?</div>', '<div class="abs t t1">แม่เจ็บหน้าอก!?</div>'),
    ('<div class="abs t t2">อย่ารอให้หายเอง</div>', '<div class="abs t t2">อย่ารอดูอาการ</div>'),
    ('<b>7 ข้อ</b> เส้นเลือดสมอง', '<b>7 ข้อ</b> หัวใจวาย'),
    ('เวลาทอง 4.5 ชม. · โทร 1669', 'ห้ามขับไปเอง · โทร 1669'),
])
print("ok")
