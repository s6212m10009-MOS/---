"""ตอน 136 ถ้าทั้งกรุงเทพฯ ลอยกระทงดิจิทัล — แนวเรื่องเล่า จิบิหัวโต ท่าน้ำจุดเดียวสามเวลา
  python build.py   (ต้องมี video/timing_gm.json + video/audio_gm/NN_t.wav จาก make_voice_el.py)
  -> video/index.html + video/cues.json"""
import json, re, shutil, subprocess
from pathlib import Path
import numpy as np
from lines import CAPS
from chars136 import aunt, kid, dad, mom, boatman, host, man20, woman20, krathong, dkrathong

HERE = Path(__file__).resolve().parent
V = HERE / "video"
timing = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, LINES = timing["total"], timing["lines"]
N = len(LINES)
SR = 16000
INK = "#3a2a22"
assert N == len(CAPS)


def envelope(wav):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.abs(np.frombuffer(raw, dtype="<f4"))
    win = int(SR * 0.03)
    c = np.cumsum(np.concatenate([[0], x]))
    m = (c[win:] - c[:-win]) / win
    return np.concatenate([m, np.full(len(x) - len(m), m[-1])])


SYNC, LIP = [], []
for i, chunks in enumerate(CAPS):
    env = envelope(V / "audio_gm" / f"{i:02}_t.wav")
    voiced = np.where(env > env.max() * 0.08)[0]
    t0, t1 = voiced[0] / SR, voiced[-1] / SR
    w = [len(re.sub(r"[\s\[\]]", "", c[0])) for c in chunks]
    cuts, acc = [], 0
    for k in range(len(chunks) - 1):
        acc += w[k]
        t = t0 + (t1 - t0) * acc / sum(w)
        a, b = max(int((t - .4) * SR), int(t0 * SR)), min(int((t + .4) * SR), int(t1 * SR))
        cuts.append((a + int(np.argmin(env[a:b]))) / SR if b > a else t)
    starts = [t0] + cuts
    for k in range(1, len(starts)):
        starts[k] = max(starts[k], starts[k - 1] + .5)
    off = LINES[i]["start"]
    SYNC.append([[round(off + s, 2), round(off + (starts[k + 1] if k + 1 < len(starts) else t1 + .3), 2)] for k, s in enumerate(starts)])
    if i >= 8:
        ref = env.max() * 0.55
        for k in range(int(t0 * 20), int(t1 * 20) + 1):
            LIP.append([round(off + k / 20, 2), round(float(min(1.0, env[min(len(env) - 1, int(k / 20 * SR))] / ref)), 2)])
        LIP.append([round(off + t1 + 0.05, 2), 0])

SC = [0.0] + [round(LINES[i]["start"] - 0.2, 3) for i in range(1, N)]
SCE = SC[1:] + [TOTAL]
ck = lambda i, k: SYNC[i][min(k, len(SYNC[i]) - 1)][0]

EV = dict(
    q5=ck(1, 2), who=ck(1, 3), stamp=ck(2, 0), allTap=ck(2, 2), dusk=round(ck(2, 3) - 0.1, 2), first=ck(2, 4),
    aunt0=SC[3], fold=ck(3, 1), sold=ck(3, 2), walk=ck(3, 3), phones=ck(3, 4),
    night=SC[4], family=ck(4, 1), tap=ck(4, 2), float=ck(4, 3), kidPoint=ck(4, 4), ask=ck(4, 5),
    dawn=SC[5], net=ck(5, 1), ghost=ck(5, 2), lift=ck(5, 4), empty=ck(5, 5),
    reveal=SC[6], crew=ck(6, 0), count=ck(6, 2), night1=ck(6, 3), online=ck(6, 4), small=ck(6, 5),
    split=SC[7], p1=ck(7, 0), p2=ck(7, 1), p3=ck(7, 2),
    lesson=SC[8], c1=ck(8, 1), c2=ck(8, 2), c3=ck(8, 3), c4=ck(8, 4), cta=SC[9], v1=ck(9, 1), v2=ck(9, 2), v3=ck(9, 3),
)


def tx(x, y, s, size, col="#fff", w=800, anchor="middle", sw=None, extra=""):
    sw = size // 7 if sw is None else sw
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" font-family="Kanit" stroke="{INK}" stroke-width="{sw}" paint-order="stroke" {extra}>{s}</text>'


def rect(x, y, w, h, fill, r=0, sw=5, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'


def grad(gid, stops):
    return f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient></defs>'


def wavy(y, x0=0, x1=1080, amp=8, step=70, col="#ffffff", sw=4, op=.4):
    d = f"M{x0},{y}" + "".join(f" q{step // 2},{-amp} {step},0" for _ in range((x1 - x0) // step + 1))
    return f'<path d="{d}" stroke="{col}" stroke-width="{sw}" fill="none" opacity="{op}" stroke-linecap="round"/>'


PAL = {  # ท้องฟ้าบน, ล่าง, น้ำบน, น้ำล่าง, ตึก, หน้าต่าง, คลื่น
    "night": ("#070d24", "#2a2f5e", "#14234a", "#0a1430", "#1b1f3d", "#ffd56a", "#8fa8ff"),
    "dusk": ("#5a4ab0", "#ffa35c", "#d98a5a", "#7a4a5a", "#4a3a6a", "#ffe0a0", "#ffd2a0"),
    "dawn": ("#9fb2cc", "#f2dcc8", "#9db4c0", "#6f8a9a", "#7a8aa0", "#e8eef4", "#ffffff"),
}


def skyline(mode, sid):
    _, _, _, _, bld, win, _ = PAL[mode]
    out, x = "", -20
    rnd = np.random.default_rng(7)
    while x < 1100:
        w, h = int(rnd.integers(50, 110)), int(rnd.integers(80, 260))
        out += f'<rect x="{x}" y="{780 - h}" width="{w}" height="{h + 4}" fill="{bld}"/>'
        if mode != "dawn":
            for wy in range(780 - h + 16, 770, 28):
                for wx in range(x + 10, x + w - 12, 22):
                    if rnd.random() < (.55 if mode == "night" else .25):
                        out += f'<rect x="{wx}" y="{wy}" width="10" height="12" fill="{win}" opacity=".85"/>'
        x += w + int(rnd.integers(0, 14))
    # เจดีย์ทรงปรางค์ (ทั่วไป ไม่ใช่วัดใดวัดหนึ่ง)
    out += (f'<path d="M700,780 L716,640 Q724,560 736,520 L740,450 L744,520 Q756,560 764,640 L780,780Z" fill="{bld}"/>'
            f'<path d="M660,780 L676,700 L690,690 L704,780Z M776,780 L790,690 L804,700 L820,780Z" fill="{bld}"/>')
    if mode == "night":
        out += '<path d="M740,450 L744,520 Q756,560 764,640 L780,780" stroke="#ffcf6a" stroke-width="3" fill="none" opacity=".7"/>'
    return out


def screen_barge(sid):
    """จอ LED ลอยน้ำกลางแม่น้ำ (ฉายกระทงดิจิทัล)"""
    kr = "".join(dkrathong(x, 1000, .62, c, f'class="dk-{sid}"') for x, c in [(310, "#4cf0ff"), (520, "#ff6ad5"), (740, "#ffe14c")])
    return (f'<g id="barge-{sid}"><rect x="170" y="1040" width="740" height="60" rx="10" fill="#2a2a38" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="200" y="820" width="680" height="230" rx="14" fill="#0b1630" stroke="#7a86ff" stroke-width="8"/>'
            f'<defs><clipPath id="scr-{sid}"><rect x="210" y="830" width="660" height="210" rx="8"/></clipPath></defs>'
            f'<g clip-path="url(#scr-{sid})"><rect x="210" y="830" width="660" height="210" fill="#0d1d44"/>{wavy(1005, 210, 870, 6, 50, "#3a6aff", 4, .6)}'
            f'<g id="dkrow-{sid}">{kr}</g><g id="dknew-{sid}" opacity="0">{dkrathong(180, 1000, .62, "#7dff8a")}</g></g>'
            f'<rect x="190" y="1098" width="700" height="30" fill="#7a86ff" opacity=".25"/></g>')


def crowd(y, n=11, glow=True):
    """แถวคนเงาดำยืนพิงราว ถือมือถือเรืองแสง"""
    rnd = np.random.default_rng(3)
    out = ""
    for k in range(n):
        x = 30 + k * 98 + int(rnd.integers(-16, 16))
        s = .9 + rnd.random() * .25
        out += (f'<g transform="translate({x},{y}) scale({s:.2f})"><ellipse cx="0" cy="-150" rx="34" ry="38" fill="#141830"/>'
                f'<path d="M-52,10 Q-56,-96 0,-108 Q56,-96 52,10Z" fill="#141830"/>')
        if glow:
            ph = 22 if k % 2 else -22
            out += (f'<g class="phone"><circle cx="{ph}" cy="-200" r="30" fill="#8fe0ff" opacity=".28"/>'
                    f'<rect x="{ph - 11}" y="-222" width="22" height="38" rx="4" fill="#bff0ff" stroke="#0b0f20" stroke-width="3"/>'
                    f'<path d="M{ph},-108 L{ph},-184" stroke="#141830" stroke-width="14" stroke-linecap="round"/></g>')
        out += '</g>'
    return out


def pier(mode, sid, barge=False, crowd_on=False):
    s0, s1, w0, w1, _, _, wv = PAL[mode]
    moon = ('<circle cx="860" cy="250" r="150" fill="#fff6d0" opacity=".12"/><circle cx="860" cy="250" r="92" fill="#fff6d0" stroke="#3a2a22" stroke-width="5"/>'
            '<circle cx="830" cy="230" r="16" fill="#eadfb0"/><circle cx="886" cy="280" r="11" fill="#eadfb0"/>') if mode == "night" else ""
    sun = ('<circle cx="250" cy="640" r="90" fill="#ffd05a" stroke="#3a2a22" stroke-width="5"/>' if mode == "dusk" else
           '<circle cx="840" cy="700" r="70" fill="#fff0d0" opacity=".9"/>' if mode == "dawn" else "")
    refl = ('<g opacity=".7">' + "".join(f'<rect x="{830 - w // 2}" y="{y}" width="{w}" height="8" rx="4" fill="#fff6d0"/>' for y, w in [(820, 90), (860, 130), (900, 70), (950, 110), (1010, 60), (1080, 90)]) + '</g>') if mode == "night" else ""
    mist = ('<g id="mist-' + sid + '">' + "".join(f'<rect x="-100" y="{y}" width="1300" height="{h}" rx="{h // 2}" fill="#ffffff" opacity="{o}"/>' for y, h, o in [(720, 70, .45), (800, 50, .35), (930, 60, .3), (1080, 50, .25)]) + '</g>') if mode == "dawn" else ""
    deck = (grad(f"dk{sid}", [(0, "#8a5a32" if mode != "night" else "#3a2a2a"), (1, "#5a3a22" if mode != "night" else "#1e1616")])
            + f'<rect y="1240" width="1080" height="680" fill="url(#dk{sid})"/>'
            + "".join(f'<path d="M0,{y} H1080" stroke="#2a1a12" stroke-width="4" opacity=".6"/>' for y in range(1300, 1920, 70))
            + f'<rect x="0" y="1200" width="1080" height="16" fill="#c8a070" stroke="{INK}" stroke-width="4"/>'
            + "".join(f'<rect x="{x}" y="1200" width="16" height="60" fill="#b08858" stroke="{INK}" stroke-width="3"/>' for x in range(20, 1080, 120)))
    if mode == "night":
        deck += "".join(f'<circle cx="{x}" cy="1180" r="9" fill="#ffd56a"/><path d="M{x - 60},1176 Q{x},1196 {x + 60},1176" stroke="#5a4a30" stroke-width="2" fill="none"/>' for x in range(60, 1080, 120))
    return (grad(f"sky{sid}", [(0, s0), (1, s1)]) + f'<rect width="1080" height="800" fill="url(#sky{sid})"/>' + moon + sun
            + skyline(mode, sid)
            + grad(f"riv{sid}", [(0, w0), (1, w1)]) + f'<rect y="780" width="1080" height="470" fill="url(#riv{sid})"/>'
            + refl + "".join(wavy(y, amp=6, step=80, col=wv, op=.35) for y in (830, 900, 980, 1060, 1140))
            + (screen_barge(sid) if barge else "") + mist + deck
            + (f'<g id="crowd-{sid}">{crowd(1330)}</g>' if crowd_on else ""))


DEFS = ('<defs><filter id="neon" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')


# ---------- A ฮุค: กลางคืน คนเต็มท่า ไม่มีกระทงในน้ำ ----------
def sceneA():
    return (pier("night", "A", barge=True, crowd_on=True)
            + f'<g id="who-dA">{dad("dA", 230, 1470, .58)}</g><g id="who-mA">{mom("mA", 480, 1475, .56)}</g>'
            + f'<g id="who-kA">{kid("kA", 740, 1480, .48)}</g>'
            + '<g id="stampA" opacity="0" transform="translate(540,620) rotate(-8)"><rect x="-190" y="-70" width="380" height="130" rx="18" fill="#000" fill-opacity=".35" stroke="#ff4458" stroke-width="10"/>'
            + tx(0, 30, "สมมุติ", 92, "#ff4458", 800, "middle", 0) + '</g>')


# ---------- B 17:00 แผงกระทงใบตอง ----------
def sceneB():
    stall = (rect(40, 1300, 560, 40, "#c8402a", 8) + f'<path d="M40,1300 L80,1180 H560 L600,1300Z" fill="#e8d3a0" stroke="{INK}" stroke-width="5"/>'
             + "".join(f'<path d="M{x},1300 L{x + 20},1180" stroke="#c8402a" stroke-width="18"/>' for x in range(70, 560, 70))
             + rect(60, 1340, 520, 200, "#8a5a32", 6) + rect(60, 1340, 520, 26, "#a8744a", 4))
    krs = "".join(krathong(x, y, .55, flame=False) for x, y in [(130, 1340), (230, 1340), (330, 1340), (430, 1340), (530, 1340), (180, 1290), (280, 1290), (380, 1290), (480, 1290)])
    sign = (f'<g transform="translate(320,1110)">{rect(-150, -50, 300, 90, "#fff4d6", 14)}{tx(0, 14, "กระทงใบตอง", 46, "#2f6a2a", 800, "middle", 0)}</g>')
    return (pier("dusk", "B") + f'<g id="who-aB">{aunt("aB", 760, 1470, .58)}</g>' + stall + f'<g id="krB">{krs}</g>' + sign
            + f'<g id="who-p1">{man20("p1", 1300, 1480, .5, True, hood=("#2fb08a", "#1f8a6a"))}</g>'
            + f'<g id="who-p2">{woman20("p2", 1300, 1480, .48, True)}</g>'
            + f'<g id="who-p3">{man20("p3", 1300, 1480, .5, True, hood=("#e85d5d", "#c04040"))}</g>')


# ---------- C 20:00 ครอบครัว กดปุ่ม กระทงแสงบนจอ ----------
def sceneC():
    bubble = (f'<g id="askC" opacity="0" transform="translate(640,1000)"><path d="M-300,-140 H300 Q330,-140 330,-110 V20 Q330,50 300,50 H120 L90,110 L60,50 H-300 Q-330,50 -330,20 V-110 Q-330,-140 -300,-140Z" fill="#fff" stroke="{INK}" stroke-width="7"/>'
              + tx(0, -60, "แล้วกระทงของหนู", 58, "#1e1e24", 800, "middle", 0) + tx(0, 14, "อยู่ไหน?", 64, "#e0243a", 800, "middle", 0) + '</g>')
    return (pier("night", "C", barge=True, crowd_on=False) + f'<g id="crowdC">{crowd(1330, 11, True)}</g>'
            + f'<g id="who-dC">{dad("dC", 200, 1470, .6)}</g><g id="who-mC">{mom("mC", 450, 1475, .58)}</g>'
            + f'<g id="who-kC">{kid("kC", 720, 1480, .52)}</g>' + bubble)


# ---------- D 05:00 เรือเก็บขยะ ตาข่ายว่าง ----------
def sceneD():
    ghosts = "".join(krathong(x, y, .42, flame=False) for y in range(900, 1200, 55) for x in range(-20 + (y // 55 % 2) * 40, 1100, 95))
    netpole = (f'<g id="netD"><path d="M0,0 L-260,-200" stroke="#6b4a2e" stroke-width="16" stroke-linecap="round"/>'
               f'<g id="netBag"><path d="M-300,-200 Q-330,-60 -260,-30 Q-190,-60 -220,-200Z" fill="#2f7a4a" fill-opacity=".25" stroke="#1f5a3a" stroke-width="5"/>'
               + "".join(f'<path d="M{-300 + k * 16},-200 Q{-290 + k * 10},-90 -260,-36" stroke="#1f5a3a" stroke-width="3" fill="none"/>' for k in range(6))
               + '<g id="drips" opacity="0">' + "".join(f'<path d="M{x},{y} q6,12 0,18 q-6,-6 0,-18Z" fill="#9fdcff" stroke="#3c8fc2" stroke-width="2"/>' for x, y in [(-270, -10), (-250, 10), (-282, 26)]) + '</g></g></g>')
    boat = (f'<g id="boatD" transform="translate(0,0)">'
            f'<path d="M140,1110 H760 Q800,1110 820,1060 H90 Q110,1110 140,1110Z" fill="#e8eef4" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M90,1060 H820 L800,1030 H110Z" fill="#ff7a1c" stroke="{INK}" stroke-width="5"/>'
            f'{rect(520, 900, 200, 130, "#f4f4f4", 10)}{rect(540, 920, 70, 50, "#9fd0e6", 6, 4)}{rect(630, 920, 70, 50, "#9fd0e6", 6, 4)}'
            f'<g transform="translate(300,1040)">{netpole}</g>'
            f'<g id="who-bD">{boatman("bD", 400, 1010, .5)}</g></g>')
    return (pier("dawn", "D") + f'<g id="ghostD" opacity="0">{ghosts}</g>' + boat
            + f'<g id="ghostLbl" opacity="0">{tx(540, 1300, "ปีก่อนๆ ตรงนี้", 60, "#fff", 800)}</g>')


# ---------- E เฉลย ตัวเลขจริง ----------
def sceneE():
    rnd = np.random.default_rng(11)
    pile = "".join(krathong(int(x), int(y), .34 + rnd.random() * .1, flame=False) for x, y in zip(rnd.uniform(-30, 1110, 70), np.sort(rnd.uniform(1280, 1480, 70))))
    return (grad("gEE", [(0, "#0b1630"), (1, "#1d2a55")]) + '<rect width="1080" height="1920" fill="url(#gEE)"/>'
            + '<rect y="1240" width="1080" height="680" fill="#24345e"/>' + f'<g id="pileE">{pile}</g>'
            + f'<g id="who-bE">{boatman("bE", 975, 1300, .42)}</g>')


# ---------- F พลิกมุม 3 ช่อง ----------
def panel(k, y, inner, label, col):
    return (f'<g id="pF{k}" opacity="0"><defs><clipPath id="clipF{k}"><rect x="40" y="{y}" width="1000" height="330" rx="26"/></clipPath></defs>'
            f'<g clip-path="url(#clipF{k})">{inner}</g><rect x="40" y="{y}" width="1000" height="330" rx="26" fill="none" stroke="{INK}" stroke-width="8"/>'
            f'<g transform="translate(70,{y + 30})"><rect x="0" y="0" width="{len(label) * 30 + 40}" height="70" rx="16" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            + tx(20, 50, label, 46, "#fff", 800, "start", 0) + '</g></g>')


def sceneF():
    y1, y2, y3 = 260, 610, 960
    river = (f'<rect x="40" y="{y1}" width="1000" height="330" fill="#7fc8e8"/><rect x="40" y="{y1 + 180}" width="1000" height="150" fill="#3a9ac8"/>'
             + wavy(y1 + 220, 40, 1040, 6, 70, "#fff", 4, .7) + wavy(y1 + 280, 40, 1040, 6, 70, "#fff", 4, .7)
             + "".join(f'<path d="M{x},{y} l8,-20 l8,20 l20,8 l-20,8 l-8,20 l-8,-20 l-20,-8Z" fill="#fff" class="spark"/>' for x, y in [(700, y1 + 210), (860, y1 + 260), (560, y1 + 290)]))
    stall = (f'<rect x="40" y="{y2}" width="1000" height="330" fill="#f2b880"/>' + f'<g transform="translate(-60,{y2 - 1050}) scale(1)">'
             + "".join(krathong(x, 1350, .55, flame=False) for x in (560, 660, 760, 860, 960)) + '</g>'
             + f'<g id="who-aF">{aunt("aF", 280, y2 + 370, .5)}</g>')
    kidp = (f'<rect x="40" y="{y3}" width="1000" height="330" fill="#1d2a55"/><rect x="40" y="{y3 + 170}" width="1000" height="160" fill="#14234a"/>'
            + wavy(y3 + 220, 40, 1040, 6, 70, "#8fa8ff", 4, .4) + f'<g id="who-kF">{kid("kF", 760, y3 + 380, .46)}</g>')
    return (grad("gFF", [(0, "#fff4dc"), (1, "#f2dcc0")]) + '<rect width="1080" height="1920" fill="url(#gFF)"/>'
            + panel(0, y1, river, "✓ แม่น้ำสะอาด", "#2fa05a") + panel(1, y2, stall, "✗ ป้าขายไม่ได้", "#e0243a") + panel(2, y3, kidp, "✗ ไม่มีความทรงจำแรก", "#e0243a"))


# ---------- G บทเรียน ----------
def sceneG():
    return (pier("dusk", "G") + '<rect width="1080" height="1920" fill="#fff" opacity=".18"/>'
            + f'<g id="who-hG">{host("hG", 800, 1475, .66)}</g>'
            + f'<g id="krG">{krathong(930, 1240, .9)}</g>')


# ---------- H CTA กระทงจริงใบเดียว ----------
def sceneH():
    return (pier("night", "H")
            + f'<g id="krH">{krathong(560, 1230, .7)}</g>'
            + f'<g id="who-dH">{dad("dH", 170, 1470, .54)}</g><g id="who-mH">{mom("mH", 380, 1475, .52)}</g>'
            + f'<g id="who-kH">{kid("kH", 580, 1480, .46)}</g><g id="who-hH">{host("hH", 870, 1475, .56)}</g>')


SCENES = [("sA", sceneA), ("sB", sceneB), ("sC", sceneC), ("sD", sceneD), ("sE", sceneE), ("sF", sceneF), ("sG", sceneG), ("sH", sceneH)]
STAGE = ('<svg id="stage" viewBox="0 0 1080 1920" width="1080" height="1920">' + DEFS
         + "".join(f'<g id="{sid}" opacity="{1 if sid == "sA" else 0}"><g id="cam-{sid}">{f()}</g></g>' for sid, f in SCENES) + '</svg>')

TAGS = ["ไม่มีกระทงสักใบ<r>แตะน้ำ</r>", "ไม่มีกระทงสักใบ<r>แตะน้ำ</r>", "<r>สมมุติ</r> · ลอยบนจอทั้งเมือง",
        "17:00 · <r>แผงกระทงใบตอง</r>", "20:00 · <r>ลอยครั้งแรก</r>", "05:00 · <r>ตาข่ายว่างเปล่า</r>",
        "คนที่<r>รู้ตัวก่อน</r>", "ได้อย่าง <r>เสียอย่าง</r>", "ทางกลาง <r>คืนนี้</r>", "<r>คุณ</r>เลือกแบบไหน?"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(TAGS))

CH = {
    1: [("⏰ ตี 5 เช้าวันต่อมา", 2, "", 0), ("❓ ใครรู้ตัวก่อน", 3, "red", 0)],
    3: [("🌿 พับใบตองตั้งแต่ตีสี่", 1, "", 0), ("📱 คนเดินผ่าน ไม่หยุด", 3, "red", 0)],
    5: [("🥅 หย่อนตาข่าย", 1, "", 0), ("ว่างเปล่า", 5, "red big", 0)],
    9: [("📱 ลอยบนจอ", 1, "", 0), ("🌿 ใบเดียวทั้งบ้าน", 2, "", 0), ("💬 เมนต์บอกเหตุผล", 3, "red", 0)],
}
chips, chip_data = [], []
for i, lst in CH.items():
    inner = ""
    for j, (t, k, cls, d) in enumerate(lst):
        inner += f'<div class="chip {cls}" id="c{i}_{j}" style="opacity:0">{t}</div>'
        chip_data.append(dict(i=i, j=j, k=k, d=d))
    chips.append(f'<div class="cg" id="cg{i}">{inner}</div>')

CARDS = [("1", "<b>ลอยใบเดียว</b><br>ทั้งบ้าน"), ("2", "<b>ใบตอง</b> หรือ<br>วัสดุธรรมชาติ"), ("3", "<b>ไม่ใช้โฟม</b>"), ("4", "ซื้อจาก<br><b>แผงป้าแถวบ้าน</b>")]
cards_html = "".join(f'<div class="card" id="cd{k}"><span>{n}</span><div>{t}</div></div>' for k, (n, t) in enumerate(CARDS))

DATA = dict(SC=SC, SCE=SCE, CAPS=CAPS, SYNC=SYNC, TOTAL=TOTAL, LIP=LIP, CHIPS=chip_data, EV=EV)
HTML = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%STAGE%%": STAGE, "%%TAGS%%": tags_html, "%%CHIPS%%": "".join(chips), "%%CARDS%%": cards_html,
             "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    assert k in HTML, k
    HTML = HTML.replace(k, v)
V.mkdir(exist_ok=True)
(V / "index.html").write_text(HTML, encoding="utf-8")
CHIPT = sorted(round(ck(c["i"], c["k"]) + c["d"], 2) for c in chip_data)
(V / "cues.json").write_text(json.dumps(dict(EV=EV, SYNC=SYNC, SC=SC, TOTAL=TOTAL, CHIPT=CHIPT), ensure_ascii=False, indent=1), encoding="utf-8")
shutil.copy(HERE.parent / "134-moken-laboon" / "motion134.js", V / "motion134.js")
shutil.copy(HERE.parent / "134-moken-laboon" / "video" / "hyperframes.json", V / "hyperframes.json")
if not (V / "fonts").exists():
    shutil.copytree(HERE.parent / "134-moken-laboon" / "video" / "fonts", V / "fonts")
print("เขียน video/index.html", len(HTML), "ไบต์,", TOTAL, "วินาที")
print(json.dumps(EV, ensure_ascii=False))
