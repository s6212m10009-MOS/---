"""ตอน 071 พม่าเสียกรุง 5 ครั้ง — ทดลองเรนเดอร์ "ฮุก" (ประโยคที่ 1) ก่อน
แผนที่ดาวเทียมจริง ep.069 ย้อมเป็นแผนที่โบราณ (ซีเปีย กระดาษเก่า ขอบไหม้ เส้นหมึก ตราครั่ง) + ฉากการเล่าในกรอบเล็กแบบ ep.070
python build_hook.py -> video/index.html  (ต้องมี video/timing_gm.json, video/audio_gm/00.json จาก make_voice_el.py --n 1)"""
import json, re, math as _m
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L, TEMPO = T["total"], T["lines"], T.get("tempo", 1.0)
INK, SKIN, SEAL, GOLD, PAPER = "#2a1606", "#ffd9b0", "#b3261e", "#e8b23a", "#f3e2bd"

# ---------- เวลาคำสำคัญจากเวลาตัวอักษร ----------
CH = json.loads((V / "audio_gm" / "00.json").read_text(encoding="utf-8"))
TXT = L[0]["text"]; assert len(CH) == len(TXT)
def W(word): i = TXT.find(word); assert i >= 0, word; return round(L[0]["start"] + CH[i]["t"] / TEMPO, 2)
K = dict(two=W("สองครั้ง"), but=W("แต่รู้"), self=W("พม่าเอง"), more=W("มากกว่า"), five=W("ห้าครั้ง"))
K["end"] = round(L[0]["start"] + (CH[-1]["t"] + CH[-1]["d"]) / TEMPO, 2)

# ---------- ซับ ----------
SHOW = [("แตกสองครั้ง", "แตก 2 ครั้ง"), ("สองครั้ง", "2 ครั้ง"), ("ห้าครั้ง", "5 ครั้ง")]
HI = r"(อยุธยา|2 ครั้ง|5 ครั้ง!?|รู้หรือไม่|มากกว่าเรา\S*)"
words, pos = [], 0
for w in TXT.split(" "): words.append((w, pos)); pos += len(w) + 1
chunks, cur = [], None
for w, p in words:
    if cur and len(cur[0]) + len(w) <= 24: cur = (cur[0] + " " + w, cur[1], p + len(w) - 1)
    else:
        if cur: chunks.append(cur)
        cur = (w, p, p + len(w) - 1)
chunks.append(cur)
CAPS = []
for k, (s, a, b) in enumerate(chunks):
    t0 = L[0]["start"] + CH[a]["t"] / TEMPO
    t1 = L[0]["start"] + (CH[chunks[k + 1][1]]["t"] if k + 1 < len(chunks) else CH[b]["t"] + CH[b]["d"] + 0.2) / TEMPO
    for x, y in SHOW: s = s.replace(x, y)
    CAPS.append([re.sub(HI, r"<y>\1</y>", s), round(t0 if k else 0, 2), round(t1 if k + 1 < len(chunks) else TOTAL, 2)])

# ---------- น้องกก ชุดไพร่อยุธยา (โจงกระเบนคราม ผ้าคาดอก ผ้าโพกหัว) ----------
def kid_ay(p, x, y, s=1.0, extra=""):
    eye = ('<ellipse cx="-26" cy="4" rx="9" ry="13" fill="#14202e"/><ellipse cx="26" cy="4" rx="9" ry="13" fill="#14202e"/>'
           '<circle cx="-23" cy="-1" r="4" fill="#fff"/><circle cx="29" cy="-1" r="4" fill="#fff"/>')
    hair = ('<g fill="none" stroke="#14202e" stroke-width="7" stroke-linecap="round">'
            '<path d="M-14,-90 Q-24,-112 -30,-124"/><path d="M0,-92 Q0,-118 4,-132"/><path d="M14,-90 Q26,-110 36,-120"/></g>')
    turban = ('<path d="M-86,-14 Q-94,-96 0,-102 Q94,-96 86,-14 Q0,-44 -86,-14Z" fill="#f4ead2" stroke="#14202e" stroke-width="6"/>'
              '<path d="M-84,-30 Q0,-58 84,-30" stroke="#c0392b" stroke-width="9" fill="none"/>'
              '<path d="M78,-40 q34,-6 40,22 q-22,-4 -36,6Z" fill="#f4ead2" stroke="#14202e" stroke-width="5"/>')
    return (f'<g id="{p}" transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="4" rx="70" ry="16" fill="rgba(0,0,0,.3)"/>'
            f'<path d="M-18,-70 L-20,-6 M18,-70 L20,-6" stroke="#14202e" stroke-width="12" stroke-linecap="round"/>'
            f'<ellipse cx="-22" cy="-4" rx="18" ry="9" fill="#14202e"/><ellipse cx="22" cy="-4" rx="18" ry="9" fill="#14202e"/>'
            f'<g id="{p}-al"><path d="M-44,-132 L-68,-86" stroke="#14202e" stroke-width="12" stroke-linecap="round"/><circle cx="-70" cy="-82" r="12" fill="{SKIN}" stroke="#14202e" stroke-width="4"/></g>'
            f'<rect x="-48" y="-152" width="96" height="94" rx="38" fill="{SKIN}" stroke="#14202e" stroke-width="6"/>'
            f'<path d="M-36,-146 L40,-74" stroke="#c0392b" stroke-width="18" stroke-linecap="round"/><path d="M-36,-146 L40,-74" stroke="#f1c40f" stroke-width="4" stroke-dasharray="8 10"/>'
            f'<path d="M-52,-78 L-58,-28 Q-30,-18 -4,-30 L0,-48 L4,-30 Q30,-18 58,-28 L52,-78 Z" fill="#2b3f8c" stroke="#14202e" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-52" y="-84" width="104" height="14" rx="6" fill="#c0392b" stroke="#14202e" stroke-width="4"/>'
            f'<g id="{p}-ar"><path d="M44,-132 L68,-86" stroke="#14202e" stroke-width="12" stroke-linecap="round"/><circle cx="70" cy="-82" r="12" fill="{SKIN}" stroke="#14202e" stroke-width="4"/>{extra}</g>'
            f'<g transform="translate(0,-226)"><g id="{p}-head"><defs><radialGradient id="{p}-g" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff0dc"/><stop offset=".6" stop-color="{SKIN}"/><stop offset="1" stop-color="#e8a878"/></radialGradient></defs>'
            f'{hair}<circle r="86" fill="url(#{p}-g)" stroke="#14202e" stroke-width="7"/>'
            f'<ellipse cx="-52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/><ellipse cx="52" cy="22" rx="14" ry="9" fill="#ff8a8a" opacity=".55"/>'
            f'<g id="{p}-eyes">{eye}</g><path id="{p}-mouth" d="M-10,32 a10,12 0 1,0 20,0 a10,12 0 1,0 -20,0" stroke="#14202e" stroke-width="6" fill="#7a2a1a" stroke-linecap="round"/>{turban}</g></g></g>')

def flame(i, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{i}" class="fl">'
            f'<path d="M0,0 C-60,-10 -70,-90 -20,-150 C-24,-100 0,-90 4,-120 C20,-80 70,-70 40,-10 Z" fill="#ff7a1a" stroke="#7a2a06" stroke-width="4"/>'
            f'<path d="M0,-6 C-30,-14 -34,-60 -8,-92 C-6,-64 14,-60 16,-80 C30,-50 36,-30 18,-8 Z" fill="#ffd23f"/></g></g>')

# ฉากในกรอบ: กำแพงกรุงศรีที่ไหม้ ปรางค์ด้านหลัง ท้องฟ้าแดงส้ม
bricks = "".join(f'<rect x="{x}" y="{y}" width="58" height="28" fill="none" stroke="#5a2a10" stroke-width="3"/>'
                 for r_, y in enumerate(range(800, 1010, 30)) for x in range(-30 + (r_ % 2) * 30, 1100, 60))
merlons = "".join(f'<path d="M{x},800 v-60 q30,-34 60,0 v60Z" fill="#b8673a" stroke="{INK}" stroke-width="5"/>' for x in range(0, 1080, 110))
S0 = ('<defs><linearGradient id="sky0" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a1206"/><stop offset=".55" stop-color="#c2410c"/><stop offset="1" stop-color="#ff9a3c"/></linearGradient></defs>'
      '<rect y="100" width="1080" height="1000" fill="url(#sky0)"/>'
      # ปรางค์
      f'<g fill="#3a1a0c" opacity=".85"><path d="M760,800 L760,520 Q760,460 800,440 L812,300 Q820,230 830,170 Q840,230 848,300 L860,440 Q900,460 900,520 L900,800Z"/>'
      f'<path d="M600,800 L600,640 Q630,600 660,590 L668,520 L676,590 Q706,600 736,640 L736,800Z"/><path d="M930,800 L930,660 L960,620 L990,660 L990,800Z"/></g>'
      '<g id="s0-smoke" opacity=".7">' + "".join(f'<circle class="sm" cx="{x}" cy="{y}" r="{r}" fill="#4a3a30"/>' for x, y, r in [(820, 420, 90), (700, 360, 70), (920, 330, 80), (620, 260, 60), (860, 230, 70)]) + '</g>'
      + merlons + f'<rect x="0" y="800" width="1080" height="220" fill="#b8673a" stroke="{INK}" stroke-width="5"/>' + bricks
      + f'<path d="M640,800 l30,60 l-24,40 l36,70" stroke="{INK}" stroke-width="7" fill="none"/>'
      + flame("s0-f0", 690, 770, 1.3) + flame("s0-f1", 900, 760, 1.0) + flame("s0-f2", 1020, 775, 1.4) + flame("s0-f3", 560, 780, 0.8)
      + '<path d="M0,1000 H1080 V1100 H0Z" fill="#6b3a1c"/>'
      + '<g id="k0j">' + kid_ay("k0", 330, 1000, 1.35,
               extra='<g transform="translate(80,-84)"><g id="s0-scroll"><rect x="-6" y="-46" width="150" height="84" fill="' + PAPER + '" stroke="#5a2a10" stroke-width="5"/>'
                     '<path d="M14,-20 q30,-16 50,4 t56,-6 M18,8 q40,10 92,-4" stroke="#8a5a2a" stroke-width="4" fill="none"/><circle cx="96" cy="-6" r="9" fill="' + SEAL + '"/></g>'
                     '<rect x="-16" y="-54" width="22" height="100" rx="10" fill="#d9b779" stroke="#5a2a10" stroke-width="5"/></g>') + '</g>'
      + '<g id="s0-ex" opacity="0"><text x="560" y="420" font-size="150" font-weight="800" fill="#ffd23f" stroke="#2a1606" stroke-width="10" paint-order="stroke">!?</text></g>')

# ---------- แผนที่ ----------
TX0, TY0, TZ, TW, TH = map(int, (V / "assets" / "thai-map-origin.txt").read_text().split())
MAPW, MAPH = TW * 256, TH * 256
def P(lon, lat):
    n = 2 ** TZ
    tx = (lon + 180) / 360 * n; ty = (1 - _m.asinh(_m.tan(_m.radians(lat))) / _m.pi) / 2 * n
    return round((tx - TX0) * 256), round((ty - TY0) * 256)
def pth(pts): return "M" + " L".join(f"{x},{y}" for x, y in (P(*q) for q in pts))
def ink(i, pts, col, w, op=1, dash=""):
    return f'<path class="ln" id="{i}" data-w="{w}" d="{pth(pts)}" pathLength="1" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round" {f"stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def pin(i, lon, lat, inner):  # กลุ่มที่สเกลกลับ 1/s (ขนาดคงที่บนจอ)
    x, y = P(lon, lat)
    return f'<g class="pin" id="{i}" data-x="{x}" data-y="{y}">{inner}</g>'
def city(txt, dx=0, dy=-34, fs=34):
    return (f'<circle r="9" fill="{INK}"/><circle r="15" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<text x="{dx}" y="{dy}" text-anchor="middle" font-size="{fs}" font-weight="600" fill="{INK}" stroke="{PAPER}" stroke-width="7" paint-order="stroke">{txt}</text>')
def seal(i, txt, r=70, sub=""):
    return (f'<g id="{i}"><circle r="{r}" fill="{SEAL}" stroke="#7a120c" stroke-width="6"/>'
            f'<circle r="{r-12}" fill="none" stroke="#f3c9a8" stroke-width="3" stroke-dasharray="6 5"/>'
            f'<text y="{-6 if sub else 14}" text-anchor="middle" font-size="{r*0.5:.0f}" font-weight="800" fill="#fff3e0">{txt}</text>'
            + (f'<text y="{r*0.42:.0f}" text-anchor="middle" font-size="{r*0.3:.0f}" font-weight="600" fill="#fff3e0">{sub}</text>' if sub else "") + '</g>')

AYU, PEGU, AVA = (100.57, 14.35), (96.48, 17.34), (95.99, 21.86)
IRRA = [(97.4, 25.38), (97.24, 24.27), (96.33, 24.18), (96.0, 22.9), (96.08, 21.97), (95.95, 21.85), (95.08, 21.33), (94.86, 21.17),
        (94.93, 20.15), (95.22, 18.82), (95.46, 17.65), (95.3, 16.6), (95.2, 15.9)]
SALW = [(98.6, 25.0), (98.75, 23.2), (98.3, 21.6), (97.75, 19.8), (97.55, 18.2), (97.7, 17.0), (97.63, 16.45)]
CHAO = [(100.1, 15.7), (100.45, 15.0), (100.57, 14.35), (100.5, 13.6)]
GRID = "".join(ink(f"g{k}", [(lon, 6), (lon, 29)], INK, 1.5, .35, "0.004 0.006") for k, lon in enumerate(range(92, 107, 2))) + \
       "".join(ink(f"h{k}", [(92, lat), (106.5, lat)], INK, 1.5, .35, "0.004 0.006") for k, lat in enumerate(range(6, 30, 2)))
RIVERS = ink("rv0", IRRA, "#3b2a8a", 5, .55) + ink("rv1", SALW, "#3b2a8a", 4, .45) + ink("rv2", CHAO, "#3b2a8a", 4, .5)
ARROW = ink("arr", [PEGU, (97.6, 16.6), (98.6, 15.6), (99.6, 14.9), (100.35, 14.45)], "#c0170f", 10)
BURN = pin("burn", *AYU, '<circle r="120" fill="url(#burnG)"/>')
# ตำแหน่งตรา 5 ดวง (กระจายรอบเมืองหลวงพม่าตอนบน + หงสาวดี) offset เป็นพิกเซลบนจอ
STAMPS = [("st1", AVA, (-330, -40), "1", "ปินยา·สะกาย"), ("st2", AVA, (-190, -235), "2", "อังวะ"), ("st3", PEGU, (250, -30), "3", "หงสาวดี"),
          ("st4", AVA, (190, -235), "4", "อังวะ"), ("st5", AVA, (330, -40), "5", "มัณฑะเลย์")]
stamp_svg = ""
for i, c, (dx, dy), n, nm in STAMPS:
    stamp_svg += pin(f"{i}p", *c, f'<g id="{i}w" opacity="0"><path d="M0,0 L{dx},{dy}" stroke="{SEAL}" stroke-width="4" stroke-dasharray="10 8"/>'
                                  f'<g transform="translate({dx},{dy})">{seal(i, n, 64, nm)}</g></g>')
GLOW = pin("glA", *AVA, '<circle class="gl" r="60" fill="url(#glowG)"/>') + pin("glP", *PEGU, '<circle class="gl" r="60" fill="url(#glowG)"/>')
CITIES = (pin("cAyu", *AYU, city("อยุธยา", 0, 58, 40)) + pin("cAva", *AVA, city("อังวะ", -70, 10))
          + pin("cPegu", *PEGU, city("หงสาวดี", -95, 12)) + pin("cMdy", 96.08, 21.97, city("มัณฑะเลย์", 70, -24, 30)))
SEAL_AYU = pin("sAyu", *AYU, f'<g transform="translate(150,-90)"><g id="sAyuS">{seal("sAyuIn", "แตก", 74, "× 2 ครั้ง")}</g></g>')
DEFS = ('<defs><radialGradient id="burnG"><stop offset="0" stop-color="#1a0a02" stop-opacity=".85"/><stop offset=".55" stop-color="#3a1a06" stop-opacity=".6"/><stop offset="1" stop-color="#3a1a06" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="glowG"><stop offset="0" stop-color="#ff3b1a" stop-opacity=".95"/><stop offset=".5" stop-color="#ff6a1a" stop-opacity=".5"/><stop offset="1" stop-color="#ff6a1a" stop-opacity="0"/></radialGradient></defs>')
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/thai-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">'
           f'{DEFS}{GRID}{RIVERS}{BURN}{ARROW}{GLOW}{CITIES}{SEAL_AYU}{stamp_svg}</svg></div>')

# กล้อง: อยุธยา+ลูกศร -> กระชากขึ้นพม่าทั้งแผ่นดิน
CAM0 = [*P(98.9, 15.2), 1.45]
CAM1 = [*P(96.55, 20.75), 1.0]
EMBERS = "".join(f'<div class="em" style="left:{(k * 137) % 1060}px;top:{1900 - (k * 53) % 300}px;width:{6 + k % 3 * 3}px;height:{6 + k % 3 * 3}px"></div>' for k in range(26))
TAGS = ["พม่าตี<y>อยุธยา</y>แตก <r>2 ครั้ง</r>", '<span class="band">รู้หรือไม่?</span>', "พม่าเสียกรุง <r>5 ครั้ง!</r>"]
tags_html = "\n".join(f'<div id="t{i}" class="tag" style="opacity:{1 if i == 0 else 0}">{t}</div>' for i, t in enumerate(TAGS))

HTML = r'''<!doctype html>
<html lang="th">
  <head>
    <meta charset="UTF-8" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-thai-800-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }
      @font-face { font-family: "Kanit"; font-weight: 800; src: url("fonts/kanit-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }
      @font-face { font-family: "Kanit"; font-weight: 600; src: url("fonts/kanit-thai-600-normal.woff2") format("woff2"); unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC; }
      @font-face { font-family: "Kanit"; font-weight: 600; src: url("fonts/kanit-latin-600-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+20AC, U+2190-2199, U+2212, U+0E3F; }
      :root { --ink: #2a1606; --red: #e0301e; --gold: #ffcf4a; }
      body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #2a1606; font-family: "Kanit", sans-serif; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #2a1606; }
      #mapwrap { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; background: #c9a56a; }
      #mapplane { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
      #mapplane img { display: block; filter: sepia(.9) saturate(1.25) contrast(1.12) brightness(1.12) hue-rotate(-6deg); }
      #paper { position: absolute; inset: 0; pointer-events: none; mix-blend-mode: multiply;
               background: radial-gradient(ellipse 75% 60% at 50% 45%, rgba(243,226,189,.15) 0%, rgba(205,160,95,.45) 65%, rgba(70,35,8,.95) 100%); }
      #grain { position: absolute; inset: 0; pointer-events: none; mix-blend-mode: multiply; opacity: .55; }
      #burnt { position: absolute; inset: 0; pointer-events: none; box-shadow: inset 0 0 90px 30px #1c0c02, inset 0 0 220px 40px rgba(60,25,5,.7); }
      #fire { position: absolute; inset: 0; pointer-events: none; opacity: 0; box-shadow: inset 0 0 160px 70px rgba(255,90,0,.9), inset 0 0 40px 20px rgba(255,220,80,.9); mix-blend-mode: screen; }
      .em { position: absolute; border-radius: 50%; background: #ffb347; box-shadow: 0 0 12px 4px #ff6a00; opacity: 0; }
      .sc { position: absolute; left: 220px; top: 1240px; font-family: "Kanit", sans-serif; overflow: hidden; border: 10px solid #6b3a14; border-radius: 26px; margin: -10px 0 0 -10px;
            background: #3a1206; z-index: 20; box-shadow: 0 0 0 5px #e8b23a, 0 0 0 9px #4a2408, 0 16px 44px rgba(0,0,0,.7); }
      #vig { position: absolute; inset: 0; pointer-events: none; background: linear-gradient(180deg, rgba(42,22,6,.8) 0%, rgba(42,22,6,.25) 15%, rgba(42,22,6,0) 28%, rgba(42,22,6,0) 50%, rgba(42,22,6,.5) 64%, rgba(42,22,6,.75) 100%); }
      #brand { position: absolute; left: 60px; top: 96px; z-index: 40; font-size: 30px; font-weight: 600; color: var(--gold); text-shadow: 0 2px 6px rgba(0,0,0,.9); }
      #topic { position: absolute; right: 60px; top: 90px; z-index: 40; font-size: 28px; font-weight: 600; color: #f7f0df; border: 2px solid var(--gold); border-radius: 6px; padding: 4px 14px; background: rgba(42,22,6,.75); }
      #tagwrap { position: absolute; left: 0; top: 160px; width: 1080px; height: 120px; display: grid; place-items: center; z-index: 30; }
      .tag { grid-area: 1 / 1; font-size: 70px; font-weight: 800; color: #fff7e6; text-align: center; -webkit-text-stroke: 12px var(--ink); paint-order: stroke fill; }
      .tag r, .cap r { color: var(--red); } .tag y { color: var(--gold); }
      .band { display: inline-block; background: #14090288; padding: 0 40px; border-top: 4px solid var(--gold); border-bottom: 4px solid var(--gold); color: var(--gold); font-size: 92px; -webkit-text-stroke: 12px #140902; }
      #big { position: absolute; left: 0; top: 470px; width: 1080px; text-align: center; z-index: 35; opacity: 0; }
      #big .n { font-size: 380px; font-weight: 800; line-height: 1; color: var(--gold); -webkit-text-stroke: 16px #3a1605; paint-order: stroke fill; text-shadow: 0 0 50px #ff6a00, 0 0 110px #ff3b00; }
      #big .s { font-size: 64px; font-weight: 800; color: #fff7e6; -webkit-text-stroke: 12px #3a1605; paint-order: stroke fill; margin-top: -20px; }
      #compass { position: absolute; left: 892px; top: 1290px; z-index: 15; opacity: .85; }
      .caps { position: absolute; left: 0; top: 1060px; width: 1080px; height: 170px; z-index: 50; }
      .cap { position: absolute; left: 50px; top: 0; width: 980px; text-align: center; opacity: 0; font-size: 64px; font-weight: 800; line-height: 1.25; color: #fff7e6; -webkit-text-stroke: 12px var(--ink); paint-order: stroke fill; text-wrap: balance; }
      .cap y { color: var(--gold); }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="%%TOTAL%%">
      <div id="mapwrap">%%MAP%%
        <div id="paper"></div>
        <svg id="grain" width="1080" height="1920"><filter id="nz"><feTurbulence type="fractalNoise" baseFrequency=".9 .7" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .55  0 0 0 0 .38  0 0 0 0 .2  0 0 0 -1.4 1.05"/></filter><rect width="1080" height="1920" filter="url(#nz)"/>
          <filter id="st"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .28  0 0 0 0 .1  0 0 0 -2.2 1.2"/></filter><rect width="1080" height="1920" filter="url(#st)" opacity=".7"/></svg>
        <div id="burnt"></div>
      </div>
      <svg id="compass" width="160" height="160" viewBox="-80 -80 160 160"><circle r="70" fill="rgba(243,226,189,.55)" stroke="#2a1606" stroke-width="3"/><circle r="56" fill="none" stroke="#2a1606" stroke-width="1.5" stroke-dasharray="3 4"/>
        <path d="M0,-66 L12,0 L0,66 L-12,0Z" fill="#2a1606"/><path d="M-66,0 L0,-12 L66,0 L0,12Z" fill="#8a5a2a"/><path d="M0,-66 L12,0 L-12,0Z" fill="#b3261e"/><text y="-48" text-anchor="middle" font-size="22" font-weight="800" fill="#fff3e0" font-family="Kanit">N</text></svg>
      <div id="fire"></div>
      %%EMBERS%%
      <svg class="sc" id="sc0" viewBox="0 140 1080 869" width="640" height="515">%%S0%%</svg>
      <div id="vig"></div>
      <div id="dim" style="position:absolute;inset:0;background:radial-gradient(ellipse 60% 30% at 50% 36%, rgba(30,12,2,.85), rgba(30,12,2,0));opacity:0;z-index:34"></div><div id="big"><div class="n">5</div><div class="s">ครั้งที่พม่าเสียกรุง</div></div>
      <div id="brand">เล่าไม่รู้บ้าง...รู้บ้าง</div><div id="topic">รู้หรือไม่ · แผนที่ย้อนยุค</div>
      <div id="tagwrap">
%%TAGS%%
      </div>
      <div class="caps" id="caps"></div>
      <audio id="aVO" data-start="0" data-duration="%%TOTAL%%" data-track-index="2" src="audio_gm/vo.wav" data-volume="1"></audio>
      <audio id="aSFX" data-start="0" data-duration="%%TOTAL%%" data-track-index="3" src="audio_gm/sfx.wav" data-volume="0.6"></audio>
    </div>
    <script>
      var D = %%DATA%%, K = D.K;
      var capsEl = document.getElementById("caps");
      D.CAPS.forEach(function (c, ci) { var el = document.createElement("div"); el.className = "cap"; el.id = "cap" + ci; el.innerHTML = c[0]; capsEl.appendChild(el); });
      window.__timelines = window.__timelines || {};
      var tl = gsap.timeline({ paused: true });
      D.CAPS.forEach(function (c, ci) { var id = "#cap" + ci; tl.set(id, { opacity: 1 }, c[1]); if (ci) tl.from(id, { y: 18, duration: 0.25, ease: "power2.out" }, c[1]); tl.set(id, { opacity: 0 }, c[2]); });

      // ---- กล้องแผนที่ ----
      var plane = document.getElementById("mapplane"), CY = 660, cam = { fx: D.CAM0[0], fy: D.CAM0[1], s: D.CAM0[2], b: 0 };
      function applyCam() {
        plane.style.transform = "translate(" + (540 - cam.fx * cam.s) + "px," + (CY - cam.fy * cam.s) + "px) scale(" + cam.s + ")";
        plane.style.filter = cam.b > 0.05 ? "blur(" + cam.b.toFixed(1) + "px)" : "none";
        var pins = document.querySelectorAll(".pin"); for (var q = 0; q < pins.length; q++) { var el = pins[q]; el.setAttribute("transform", "translate(" + el.dataset.x + "," + el.dataset.y + ") scale(" + (1 / cam.s).toFixed(4) + ")"); }
        var lns = document.querySelectorAll(".ln"); for (var q2 = 0; q2 < lns.length; q2++) lns[q2].setAttribute("stroke-width", (lns[q2].dataset.w / cam.s).toFixed(2));
      }
      applyCam();
      tl.to(cam, { s: D.CAM0[2] * 1.06, duration: K.but - 0.3, ease: "none", onUpdate: applyCam }, 0);
      tl.to(cam, { fx: D.CAM1[0], fy: D.CAM1[1], s: D.CAM1[2], duration: 0.75, ease: "power3.inOut", onUpdate: applyCam }, K.but - 0.25);
      tl.to(cam, { b: 7, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut", onUpdate: applyCam }, K.but - 0.25);
      tl.to(cam, { s: D.CAM1[2] * 1.05, duration: D.TOTAL - K.but - 0.6, ease: "none", onUpdate: applyCam }, K.but + 0.55);
      // พลิกกระดาษตอน "แต่รู้หรือไม่"
      tl.fromTo("#mapwrap", { scaleY: 1 }, { scaleY: 0.94, duration: 0.18, yoyo: true, repeat: 1, ease: "sine.inOut", transformOrigin: "50% 0%", immediateRender: false }, K.but - 0.2);

      // ---- 0: ลูกศรทัพพม่า -> อยุธยา, ตราแตก x2 (เห็นตั้งแต่เฟรมแรก) ----
      tl.set("#arr", { strokeDasharray: 1, strokeDashoffset: 0.55 }, 0);
      tl.to("#arr", { strokeDashoffset: 0, duration: 0.9, ease: "power2.out" }, 0);
      tl.fromTo("#sAyuS", { scale: 1.5, svgOrigin: "0 0" }, { scale: 1, duration: 0.25, ease: "power3.in", immediateRender: false }, K.two - 0.05);
      tl.fromTo("#mapwrap", { x: 0 }, { x: 10, duration: 0.04, yoyo: true, repeat: 5, immediateRender: false }, K.two + 0.2);

      // ---- เมืองพม่าเรืองแดง + ขอบลุกไฟ ตอน "มากกว่าเราอีก" ----
      tl.fromTo(".gl", { opacity: 0, scale: 0.4, svgOrigin: "0 0" }, { opacity: 1, scale: 1.5, duration: 0.5, ease: "power2.out", immediateRender: false }, K.self + 0.2);
      tl.to(".gl", { scale: 2.1, duration: 0.35, yoyo: true, repeat: 10, ease: "sine.inOut", svgOrigin: "0 0" }, K.self + 0.7);
      tl.fromTo("#fire", { opacity: 0 }, { opacity: 1, duration: 0.4, immediateRender: false }, K.more - 0.1);
      tl.to("#fire", { opacity: 0.6, duration: 0.11, yoyo: true, repeat: 24, ease: "none" }, K.more + 0.3);
      var ems = document.querySelectorAll(".em");
      for (var e = 0; e < ems.length; e++) tl.fromTo(ems[e], { opacity: 0, y: 0, x: 0 }, { opacity: 1, y: -700 - (e % 5) * 120, x: ((e * 37) % 80) - 40, duration: 2.2 + (e % 4) * 0.3, ease: "power1.out", immediateRender: false }, K.more - 0.1 + (e % 9) * 0.12);

      // ---- "ห้าครั้ง!" ตรา 5 ดวงรัวๆ + จอสั่น ----
      for (var s = 1; s <= 5; s++) {
        var t = K.five - 0.04 + (s - 1) * 0.13;
        tl.set("#st" + s + "w", { opacity: 1 }, t);
        tl.fromTo("#st" + s, { scale: 2.3, opacity: 0, svgOrigin: "0 0" }, { scale: 1, opacity: 1, duration: 0.14, ease: "power3.in", immediateRender: false }, t);
        tl.fromTo("#mapwrap", { x: 0, y: 0 }, { x: (s % 2 ? 14 : -14), y: (s % 2 ? -8 : 8), duration: 0.04, yoyo: true, repeat: 1, immediateRender: false }, t + 0.13);
      }
      tl.set("#t0", { opacity: 0 }, K.but - 0.05);
      tl.fromTo("#t1", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)", immediateRender: false }, K.but);
      tl.set("#t1", { opacity: 0 }, K.five - 0.05);
      tl.fromTo("#t2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, K.five);
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.end); tl.fromTo("#big", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.end + 0.02);
      tl.fromTo("#root", { x: 0 }, { x: 18, duration: 0.05, yoyo: true, repeat: 5, immediateRender: false }, K.end + 0.32);
      tl.to("#big .n", { scale: 1.06, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut" }, K.end + 0.5);

      // ---- ฉากในกรอบ: น้องกกหน้ากำแพงกรุงที่ไหม้ ----
      tl.to(".fl", { scaleY: 1.18, scaleX: 0.92, transformOrigin: "50% 100%", duration: 0.16, yoyo: true, repeat: 60, ease: "sine.inOut", stagger: 0.05 }, 0);
      tl.to(".sm", { y: -90, x: 30, duration: D.TOTAL, ease: "none", stagger: 0.2 }, 0);
      tl.fromTo("#k0-head", { rotation: -4, transformOrigin: "50% 100%" }, { rotation: 4, duration: 0.6, yoyo: true, repeat: 14, ease: "sine.inOut", immediateRender: false }, 0);
      tl.fromTo("#s0-scroll", { scaleX: 0.15, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 0.6, ease: "back.out(1.6)", immediateRender: false }, 0.25);
      tl.fromTo("#k0-al", { rotation: 0, transformOrigin: "100% 0%" }, { rotation: 115, duration: 0.35, ease: "back.out(2)", immediateRender: false }, K.but);
      tl.fromTo("#s0-ex", { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }, K.more);
      tl.fromTo("#k0j", { y: 0 }, { y: -50, duration: 0.18, yoyo: true, repeat: 3, ease: "power2.out", immediateRender: false }, K.five);
      tl.fromTo("#sc0", { x: 0 }, { x: 10, duration: 0.04, yoyo: true, repeat: 5, immediateRender: false }, K.five + 0.1);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
DATA = dict(CAPS=CAPS, TOTAL=TOTAL, CAM0=CAM0, CAM1=CAM1, K=K)
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAPHTML, "%%S0%%": S0, "%%EMBERS%%": EMBERS, "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที", K)
