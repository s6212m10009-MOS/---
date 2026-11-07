"""ตอน 077 เมืองล่มในคืนเดียว EP1 — ทดลองเรนเดอร์ "ฮุก" (ประโยคที่ 1) ก่อน
แผนที่ดาวเทียมภาคเหนือ z9 ย้อมเป็นแผนที่โบราณ (ซีเปียอมมรกต ยามค่ำ หมอก) + เมืองโยนกจมเป็นหนองน้ำ + พญานาคเลื้อยวน
+ ฉากในกรอบเล็ก: น้องกกชุดล้านนาโบราณริมหนองน้ำ ยอดวัดโผล่น้ำ หัวพญานาคโผล่
python build_hook.py -> video/index.html (ต้องมี video/timing_gm.json, video/audio_gm/00.json จาก make_voice_el.py --n 1)"""
import json, re, math as _m
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = HERE / "video"
T = json.loads((V / "timing_gm.json").read_text(encoding="utf-8"))
TOTAL, L, TEMPO = T["total"], T["lines"], T.get("tempo", 1.0)
INK, SKIN, SEAL, GOLD, PAPER = "#1c1a0c", "#ffd9b0", "#b3261e", "#e8b23a", "#e9e2bd"
SHAN, MON = "#2e8b57", "#2c5fb3"
NAGA, NAGA_D, NAGA_B = "#1f9a63", "#0b4a2e", "#c8f0a8"
exec((HERE / "_helpers_chars.py").read_text(encoding="utf-8"))

# ---------- เวลาคำสำคัญ ----------
CH = json.loads((V / "audio_gm" / "00.json").read_text(encoding="utf-8"))
TXT = L[0]["text"]; assert len(CH) == len(TXT), (len(CH), len(TXT))
def W(word): i = TXT.find(word); assert i >= 0, word; return round(L[0]["start"] + CH[i]["t"] / TEMPO, 2)
K = dict(sink=W("จมหาย"), night=W("ในคืนเดียว"), who=W("และคนที่"), notman=W("ไม่ใช่คน"), naga=W("พญานาค"))
K["end"] = round(L[0]["start"] + (CH[-1]["t"] + CH[-1]["d"]) / TEMPO, 2)

# ---------- ซับ ----------
HI = r"(จมหาย\S*|คืนเดียว\S*|พญานาค!?|ไม่ใช่คน)"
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
    CAPS.append([re.sub(HI, r"<y>\1</y>", s), round(t0 if k else 0, 2), round(t1 if k + 1 < len(chunks) else TOTAL, 2)])

# ---------- ฉากในกรอบ: ริมหนองน้ำยามค่ำ ยอดวัดโผล่น้ำ น้องกกชุดล้านนา ----------
def lanna_kid(p, x, y, s, face="o", extra="", left=""):
    return chibi(p, x, y, s, top="#1f2a44", pants="#1f2a44", style="long", hat="turban", belt="#c0392b", face=face, extra=extra, left=left)
stars = "".join(f'<circle class="tw" cx="{(k * 151) % 1080}" cy="{160 + (k * 67) % 360}" r="{2 + k % 3}" fill="#fff8d8"/>' for k in range(26))
ripples = "".join(f'<ellipse class="rp" cx="700" cy="842" rx="{60 + k * 70}" ry="{12 + k * 14}" fill="none" stroke="#bfeee0" stroke-width="4" opacity=".0"/>' for k in range(4))
# หลังคาวัดล้านนา (ช่อฟ้า ปั้นลม) + ยอดเจดีย์ โผล่พ้นน้ำ
roof = ('<g id="s0-roof"><path d="M560,850 L640,760 L760,760 L840,850Z" fill="#7a3a1a" stroke="' + INK + '" stroke-width="6"/>'
        '<path d="M600,770 L700,690 L800,770Z" fill="#8e4a20" stroke="' + INK + '" stroke-width="6"/>'
        '<path d="M700,690 q-6,-40 10,-62" stroke="#e8b23a" stroke-width="9" fill="none" stroke-linecap="round"/>'
        '<path d="M560,850 q-26,-24 -14,-54 M840,850 q26,-24 14,-54" stroke="#e8b23a" stroke-width="8" fill="none" stroke-linecap="round"/>'
        '<path d="M900,850 L900,760 Q920,720 930,640 L936,560 L942,640 Q952,720 972,760 L972,850Z" fill="#c9a24a" stroke="' + INK + '" stroke-width="6"/></g>')
# หัวพญานาค (หงอน เกล็ด เขี้ยว ตาเรืองทอง)
naga_head = ('<g transform="translate(-90,0)"><g id="s0-naga"><path d="M820,1020 C800,900 860,800 930,760 C990,730 1050,760 1060,820 L1080,1020Z" fill="' + NAGA + '" stroke="' + INK + '" stroke-width="7"/>'
             '<path d="M850,1020 C840,920 880,840 930,800" stroke="' + NAGA_B + '" stroke-width="22" fill="none" opacity=".8"/>'
             '<path d="M880,780 q-30,-90 20,-150 q0,60 30,70 q10,-70 60,-90 q-16,60 10,90 q40,-50 90,-40 q-50,40 -50,90" fill="#e8b23a" stroke="' + INK + '" stroke-width="6"/>'
             '<path d="M900,800 Q870,760 840,770 Q800,790 830,820 Q860,830 900,820Z" fill="' + NAGA + '" stroke="' + INK + '" stroke-width="6"/>'
             '<path d="M842,812 l8,22 l8,-20 M866,818 l6,18 l8,-18" fill="#fff" stroke="' + INK + '" stroke-width="3"/>'
             '<g id="s0-eye"><ellipse cx="930" cy="790" rx="20" ry="14" fill="#ffe066" stroke="' + INK + '" stroke-width="5"/><ellipse cx="932" cy="790" rx="5" ry="12" fill="#14202e"/></g>'
             + "".join(f'<path d="M{960 + (k % 3) * 30},{860 + (k // 3) * 46} q14,-18 28,0" stroke="{NAGA_D}" stroke-width="5" fill="none"/>' for k in range(9))
             + '</g></g>')
S0 = ('<defs><linearGradient id="sky0" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06141a"/><stop offset=".6" stop-color="#0f3a3a"/><stop offset="1" stop-color="#2f6a5a"/></linearGradient>'
      '<linearGradient id="wat0" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f5a5a"/><stop offset="1" stop-color="#0a2a2e"/></linearGradient>'
      '<radialGradient id="moonG"><stop offset="0" stop-color="#fff8d8"/><stop offset=".6" stop-color="#fff2b0" stop-opacity=".5"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></radialGradient></defs>'
      '<rect y="100" width="1080" height="1000" fill="url(#sky0)"/>' + stars
      + '<circle cx="220" cy="300" r="140" fill="url(#moonG)"/><circle cx="220" cy="300" r="56" fill="#fff6d0"/>'
      # ดอยไกลๆ
      + '<path d="M0,700 L160,560 L300,650 L480,520 L660,640 L820,540 L1080,680 L1080,760 L0,760Z" fill="#0b2626" opacity=".9"/>'
      + '<rect x="0" y="740" width="1080" height="360" fill="url(#wat0)"/>'
      + '<path d="M80,800 q100,10 200,0 M420,900 q120,12 240,0 M120,960 q160,10 300,0" stroke="#7fd6c0" stroke-width="4" fill="none" opacity=".45"/>'
      + roof + ripples + naga_head
      + '<path d="M0,900 Q200,860 420,920 L420,1100 L0,1100Z" fill="#2a3a1a" stroke="' + INK + '" stroke-width="6"/>'
      + '<g id="k0j">' + lanna_kid("k0", 220, 1000, 1.3) + '</g>'
      + '<g id="s0-ex" opacity="0"><text x="360" y="560" font-size="150" font-weight="800" fill="#ffd23f" stroke="#08201a" stroke-width="10" paint-order="stroke">!!</text></g>')

# ---------- แผนที่ ----------
TX0, TY0, TZ, TW, TH = map(int, (V / "assets" / "north-map-origin.txt").read_text().split())
MAPW, MAPH = TW * 256, TH * 256
def P(lon, lat):
    n = 2 ** TZ
    tx = (lon + 180) / 360 * n; ty = (1 - _m.asinh(_m.tan(_m.radians(lat))) / _m.pi) / 2 * n
    return round((tx - TX0) * 256), round((ty - TY0) * 256)
def pth(pts): return "M" + " L".join(f"{x},{y}" for x, y in (P(*q) for q in pts))
def ink(i, pts, col, w, op=1, dash=""):
    return f'<path class="ln" id="{i}" data-w="{w}" d="{pth(pts)}" pathLength="1" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round" {f"stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def pin(i, lon, lat, inner):
    x, y = P(lon, lat)
    return f'<g class="pin" id="{i}" data-x="{x}" data-y="{y}">{inner}</g>'
def city(txt, dx=0, dy=-34, fs=34):
    return (f'<circle r="8" fill="{INK}"/><circle r="14" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<text x="{dx}" y="{dy}" text-anchor="middle" font-size="{fs}" font-weight="600" fill="{INK}" stroke="{PAPER}" stroke-width="7" paint-order="stroke">{txt}</text>')

YONOK = (99.97, 20.20)   # ตำแหน่งในตำนาน (แถบหนองหล่ม แม่จัน–เชียงแสน) ใช้เป็นสัญลักษณ์
MEKONG = [(99.95, 20.62), (100.03, 20.45), (100.08, 20.36), (100.10, 20.27), (100.18, 20.20), (100.30, 20.21), (100.41, 20.27), (100.55, 20.20), (100.70, 20.05)]
KOK = [(99.45, 19.98), (99.65, 19.95), (99.83, 19.92), (99.97, 19.98), (100.08, 20.06), (100.18, 20.17)]
GRID = "".join(ink(f"g{k}", [(lon / 2, 18.6), (lon / 2, 21.9)], INK, 1.5, .35, "0.004 0.006") for k, lon in enumerate(range(197, 204))) + \
       "".join(ink(f"h{k}", [(98.4, lat / 2), (101.6, lat / 2)], INK, 1.5, .35, "0.004 0.006") for k, lat in enumerate(range(38, 44)))
RIVERS = ink("rvM", MEKONG, "#1d4a6a", 7, .7) + ink("rvK", KOK, "#1d4a6a", 5, .6)
# เมืองโบราณ: กำแพงสองชั้น + คูน้ำ + วัดเล็กๆ (ขนาดคงที่บนจอ)
def stup(x, y, s=1):
    return f'<path transform="translate({x},{y}) scale({s})" d="M-16,0 L-16,-18 Q-16,-30 -6,-34 L0,-64 L6,-34 Q16,-30 16,-18 L16,0Z" fill="#c9a24a" stroke="{INK}" stroke-width="3"/>'
CITY_IN = (f'<g id="cityG"><circle r="150" fill="#d9c08a" stroke="{INK}" stroke-width="6"/>'
           f'<circle r="168" fill="none" stroke="#1d4a6a" stroke-width="10" opacity=".8"/>'
           f'<circle r="132" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"/>'
           + "".join(f'<rect x="{(k % 5) * 44 - 100}" y="{(k // 5) * 40 - 70}" width="24" height="18" fill="#8a5a2a" stroke="{INK}" stroke-width="2"/>' for k in range(20) if k not in (7, 12))
           + stup(-10, 40, 1.3) + stup(50, -10, .9) + stup(-70, 10, .9) +
           f'<text y="-188" text-anchor="middle" font-size="44" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="9" paint-order="stroke">เวียงโยนก</text></g>')
LAKE = ('<g id="lakeG" opacity="0"><path d="M-190,-20 C-200,-120 -60,-170 40,-150 C160,-130 210,-40 190,40 C170,140 40,180 -60,160 C-160,140 -180,70 -190,-20Z" fill="url(#lakeF)" stroke="#0f3a4a" stroke-width="6"/>'
        + "".join(f'<ellipse class="mrp" rx="{60 + k * 45}" ry="{30 + k * 22}" fill="none" stroke="#d8fff0" stroke-width="5" opacity="0"/>' for k in range(4))
        + f'<text y="230" text-anchor="middle" font-size="40" font-weight="800" fill="{INK}" stroke="{PAPER}" stroke-width="9" paint-order="stroke">หนองน้ำ</text></g>')
# พญานาคเลื้อยวน (สไปรัล) รอบหนองน้ำ ขนาดคงที่บนจอ
pts = []
for k in range(121):
    a = -_m.pi / 2 + k / 120 * 1.8 * 2 * _m.pi
    r = 330 - k / 120 * 80
    pts.append((r * _m.cos(a), r * _m.sin(a) * 0.86))
NPATH = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
hx, hy = pts[-1]; ang = _m.degrees(_m.atan2(pts[-1][1] - pts[-3][1], pts[-1][0] - pts[-3][0]))
NAGA_MAP = (f'<g id="nagaG"><path id="nbO" d="{NPATH}" pathLength="1" fill="none" stroke="{INK}" stroke-width="54" stroke-linecap="round"/>'
            f'<path id="nb" d="{NPATH}" pathLength="1" fill="none" stroke="{NAGA}" stroke-width="42" stroke-linecap="round"/>'
            f'<path id="nbS" d="{NPATH}" pathLength="1" fill="none" stroke="#e8b23a" stroke-width="10" stroke-linecap="round" stroke-dasharray="0.006 0.01" opacity=".95"/>'
            f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({ang:.0f})"><g id="nhead">'
            f'<path d="M-20,-34 Q60,-60 104,-14 Q118,0 104,14 Q60,60 -20,34Z" fill="{NAGA}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-10,-30 q-10,-60 34,-84 q-4,40 20,50 q10,-44 50,-52 q-14,40 6,60" fill="#e8b23a" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="52" cy="-14" r="11" fill="#ffe066" stroke="{INK}" stroke-width="4"/><ellipse cx="54" cy="-14" rx="3" ry="8" fill="#14202e"/>'
            f'<circle class="eyeglow" cx="52" cy="-14" r="34" fill="url(#eyeG)" opacity="0"/>'
            f'<path d="M100,-4 l18,-8 M100,4 l18,8" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/></g></g></g>')
DEFS = ('<defs><radialGradient id="lakeF" cx=".45" cy=".4"><stop offset="0" stop-color="#3f8f8a"/><stop offset=".7" stop-color="#1f5a6a"/><stop offset="1" stop-color="#123a4a"/></radialGradient>'
        '<radialGradient id="eyeG"><stop offset="0" stop-color="#fff6a0" stop-opacity="1"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="auraG"><stop offset="0" stop-color="#7dffb0" stop-opacity=".55"/><stop offset=".6" stop-color="#2fd07a" stop-opacity=".2"/><stop offset="1" stop-color="#2fd07a" stop-opacity="0"/></radialGradient></defs>')
CITIES = (pin("cCR", 99.83, 19.91, city("เชียงราย", -130, 12, 32))
          + pin("lblM", 100.62, 20.36, f'<text text-anchor="middle" font-size="30" font-weight="600" fill="#123a5a" font-style="italic" stroke="{PAPER}" stroke-width="6" paint-order="stroke" transform="rotate(-18)">แม่น้ำโขง</text>'))
YON = pin("yon", *YONOK, f'<circle id="aura" r="420" fill="url(#auraG)" opacity="0"/>{LAKE}{CITY_IN}{NAGA_MAP}')
MAPHTML = (f'<div id="mapplane" style="width:{MAPW}px;height:{MAPH}px"><img src="assets/north-map.jpg" width="{MAPW}" height="{MAPH}"/>'
           f'<svg id="ov" width="{MAPW}" height="{MAPH}" viewBox="0 0 {MAPW} {MAPH}" style="position:absolute;left:0;top:0;font-family:Kanit,sans-serif">'
           f'{DEFS}{GRID}{RIVERS}{CITIES}{YON}</svg></div>')

CAM0 = [*P(YONOK[0] + 0.02, YONOK[1] - 0.06), 1.55]
CAM1 = [*P(YONOK[0] + 0.02, YONOK[1] - 0.05), 1.15]
MIST = "".join(f'<div class="mi" style="left:{-200 + (k * 233) % 1200}px;top:{300 + (k * 197) % 900}px;width:{520 + k % 3 * 160}px;height:{180 + k % 2 * 80}px"></div>' for k in range(8))
TAGS = ["เมืองทั้งเมือง <r>จมในคืนเดียว</r>", '<span class="band">ไม่ใช่คน…</span>', "ผู้สร้าง = <g>พญานาค!</g>"]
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
      :root { --ink: #10140a; --red: #ff4a2e; --gold: #ffcf4a; --naga: #5dff9e; }
      body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0c1a12; font-family: "Kanit", sans-serif; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #0c1a12; }
      #mapwrap { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; background: #a9a06a; }
      #mapplane { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
      #mapplane img { display: block; filter: sepia(.85) saturate(1.15) contrast(1.15) brightness(1.3) hue-rotate(22deg); }
      #paper { position: absolute; inset: 0; pointer-events: none; mix-blend-mode: multiply;
               background: radial-gradient(ellipse 75% 60% at 50% 40%, rgba(233,226,189,.1) 0%, rgba(150,170,110,.45) 62%, rgba(8,30,20,.97) 100%); }
      #night { position: absolute; inset: 0; pointer-events: none; mix-blend-mode: multiply; background: rgba(90,140,120,.28); }
      #grain { position: absolute; inset: 0; pointer-events: none; mix-blend-mode: multiply; opacity: .5; }
      #burnt { position: absolute; inset: 0; pointer-events: none; box-shadow: inset 0 0 90px 30px #04120a, inset 0 0 220px 40px rgba(10,40,25,.7); }
      .mi { position: absolute; border-radius: 50%; background: radial-gradient(ellipse, rgba(220,255,235,.33), rgba(220,255,235,0) 70%); pointer-events: none; }
      #flash { position: absolute; inset: 0; background: #e8fff4; opacity: 0; pointer-events: none; z-index: 33; mix-blend-mode: screen; }
      .sc { position: absolute; left: 220px; top: 1240px; font-family: "Kanit", sans-serif; overflow: hidden; border: 10px solid #2a3a1a; border-radius: 26px; margin: -10px 0 0 -10px;
            background: #06141a; z-index: 20; box-shadow: 0 0 0 5px #e8b23a, 0 0 0 9px #0a2014, 0 16px 44px rgba(0,0,0,.7); }
      #vig { position: absolute; inset: 0; pointer-events: none; background: linear-gradient(180deg, rgba(6,20,14,.85) 0%, rgba(6,20,14,.25) 15%, rgba(6,20,14,0) 28%, rgba(6,20,14,0) 50%, rgba(6,20,14,.5) 64%, rgba(6,20,14,.8) 100%); }
      #brand { position: absolute; left: 60px; top: 96px; z-index: 40; font-size: 30px; font-weight: 600; color: var(--gold); text-shadow: 0 2px 6px rgba(0,0,0,.9); }
      #topic { position: absolute; right: 60px; top: 90px; z-index: 40; font-size: 28px; font-weight: 600; color: #f2f7ea; border: 2px solid var(--gold); border-radius: 6px; padding: 4px 14px; background: rgba(6,20,14,.78); }
      #epbar { position: absolute; right: 60px; top: 146px; z-index: 40; display: flex; gap: 8px; }
      #epbar i { display: block; width: 46px; height: 10px; border-radius: 5px; background: rgba(255,255,255,.25); border: 2px solid rgba(6,20,14,.8); }
      #epbar i.on { background: var(--gold); }
      #tagwrap { position: absolute; left: 0; top: 190px; width: 1080px; height: 120px; display: grid; place-items: center; z-index: 30; }
      .tag { grid-area: 1 / 1; font-size: 70px; font-weight: 800; color: #f6fff2; text-align: center; -webkit-text-stroke: 12px var(--ink); paint-order: stroke fill; }
      .tag r { color: var(--red); } .tag g { color: var(--naga); }
      .band { display: inline-block; background: #04100a99; padding: 0 40px; border-top: 4px solid var(--gold); border-bottom: 4px solid var(--gold); color: var(--gold); font-size: 92px; -webkit-text-stroke: 12px #04100a; }
      #big { position: absolute; left: 0; top: 470px; width: 1080px; text-align: center; z-index: 35; opacity: 0; }
      #big .e { display: inline-block; font-size: 54px; font-weight: 800; color: #04100a; background: var(--gold); border-radius: 10px; padding: 0 26px; }
      #big .n { font-size: 150px; font-weight: 800; line-height: 1.15; color: var(--naga); -webkit-text-stroke: 14px #04100a; paint-order: stroke fill; text-shadow: 0 0 40px #19c46a, 0 0 100px #0b8a4a; }
      #big .s { font-size: 64px; font-weight: 800; color: #f6fff2; -webkit-text-stroke: 12px #04100a; paint-order: stroke fill; margin-top: -6px; }
      #compass { position: absolute; left: 892px; top: 1290px; z-index: 15; opacity: .85; }
      .caps { position: absolute; left: 0; top: 1060px; width: 1080px; height: 170px; z-index: 50; }
      .cap { position: absolute; left: 50px; top: 0; width: 980px; text-align: center; opacity: 0; font-size: 64px; font-weight: 800; line-height: 1.25; color: #f6fff2; -webkit-text-stroke: 12px var(--ink); paint-order: stroke fill; text-wrap: balance; }
      .cap y { color: var(--gold); }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="%%TOTAL%%">
      <div id="mapwrap">%%MAP%%
        <div id="night"></div>
        <div id="paper"></div>
        <svg id="grain" width="1080" height="1920"><filter id="nz"><feTurbulence type="fractalNoise" baseFrequency=".9 .7" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .42  0 0 0 0 .25  0 0 0 -1.4 1.05"/></filter><rect width="1080" height="1920" filter="url(#nz)"/>
          <filter id="st"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .3  0 0 0 0 .32  0 0 0 0 .15  0 0 0 -2.2 1.2"/></filter><rect width="1080" height="1920" filter="url(#st)" opacity=".7"/></svg>
        <div id="burnt"></div>
        <div id="mist">%%MIST%%</div>
      </div>
      <svg id="compass" width="160" height="160" viewBox="-80 -80 160 160"><circle r="70" fill="rgba(233,226,189,.55)" stroke="#10140a" stroke-width="3"/><circle r="56" fill="none" stroke="#10140a" stroke-width="1.5" stroke-dasharray="3 4"/>
        <path d="M0,-66 L12,0 L0,66 L-12,0Z" fill="#10140a"/><path d="M-66,0 L0,-12 L66,0 L0,12Z" fill="#5a6a2a"/><path d="M0,-66 L12,0 L-12,0Z" fill="#b3261e"/><text y="-48" text-anchor="middle" font-size="22" font-weight="800" fill="#fff3e0" font-family="Kanit">N</text></svg>
      <svg class="sc" id="sc0" viewBox="0 140 1080 869" width="640" height="515">%%S0%%</svg>
      <div id="vig"></div>
      <div id="flash"></div>
      <div id="dim" style="position:absolute;inset:0;background:radial-gradient(ellipse 60% 30% at 50% 36%, rgba(4,16,10,.88), rgba(4,16,10,0));opacity:0;z-index:34"></div>
      <div id="big"><div class="e">EP1</div><div class="n">พญานาค</div><div class="s">สร้างเมือง</div></div>
      <div id="brand">เล่าไม่รู้บ้าง...รู้บ้าง</div><div id="topic">ตำนาน · เมืองล่ม EP1/3</div><div id="epbar"><i class="on"></i><i></i><i></i></div>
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

      // ---- กล้อง ----
      var plane = document.getElementById("mapplane"), CY = 640, cam = { fx: D.CAM0[0], fy: D.CAM0[1], s: D.CAM0[2] };
      function applyCam() {
        plane.style.transform = "translate(" + (540 - cam.fx * cam.s) + "px," + (CY - cam.fy * cam.s) + "px) scale(" + cam.s + ")";
        var pins = document.querySelectorAll(".pin"); for (var q = 0; q < pins.length; q++) { var el = pins[q]; el.setAttribute("transform", "translate(" + el.dataset.x + "," + el.dataset.y + ") scale(" + (1 / cam.s).toFixed(4) + ")"); }
        var lns = document.querySelectorAll(".ln"); for (var q2 = 0; q2 < lns.length; q2++) lns[q2].setAttribute("stroke-width", (lns[q2].dataset.w / cam.s).toFixed(2));
      }
      applyCam();
      tl.to(cam, { s: D.CAM0[2] * 1.08, duration: K.notman, ease: "none", onUpdate: applyCam }, 0);
      tl.to(cam, { fx: D.CAM1[0], fy: D.CAM1[1], s: D.CAM1[2], duration: 0.7, ease: "power3.inOut", onUpdate: applyCam }, K.notman);
      tl.to(cam, { s: D.CAM1[2] * 1.06, duration: D.TOTAL - K.notman - 0.7, ease: "none", onUpdate: applyCam }, K.notman + 0.7);
      document.querySelectorAll(".mi").forEach(function (m, i) { tl.to(m, { x: (i % 2 ? 140 : -140), duration: D.TOTAL, ease: "none" }, 0); });

      // ---- เมืองจม (ตอน "จมหาย") ----
      tl.to("#cityG", { scale: 0.86, duration: K.sink, ease: "none", svgOrigin: "0 0" }, 0);
      tl.fromTo("#lakeG", { opacity: 0, scale: 0.3, svgOrigin: "0 0" }, { opacity: 1, scale: 1, duration: 0.9, ease: "power2.out", immediateRender: false }, K.sink);
      tl.to("#cityG", { opacity: 0, scale: 0.55, y: 30, duration: 0.9, ease: "power2.in", svgOrigin: "0 0" }, K.sink);
      tl.fromTo(".mrp", { opacity: 0.9, scale: 0.4, svgOrigin: "0 0" }, { opacity: 0, scale: 1.6, duration: 1.4, ease: "power1.out", stagger: 0.3, immediateRender: false }, K.sink + 0.2);
      tl.fromTo("#mapwrap", { x: 0 }, { x: 12, duration: 0.05, yoyo: true, repeat: 7, immediateRender: false }, K.sink);
      tl.fromTo("#t0", { scale: 1 }, { scale: 1.15, duration: 0.15, yoyo: true, repeat: 1, immediateRender: false }, K.night);

      // ---- "ไม่ใช่คน" -> พญานาคเลื้อยวน ----
      tl.set("#t0", { opacity: 0 }, K.notman - 0.05);
      tl.fromTo("#t1", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)", immediateRender: false }, K.notman);
      tl.set(["#nb", "#nbO", "#nbS"], { strokeDasharray: "1 1", strokeDashoffset: 1 }, 0);
      tl.set("#nbS", { strokeDasharray: "0.006 0.01" }, 0);
      tl.set("#nbS", { opacity: 0 }, 0);
      tl.set("#nhead", { opacity: 0 }, 0);
      tl.to(["#nb", "#nbO"], { strokeDashoffset: 0, duration: K.naga - K.notman + 0.35, ease: "power2.inOut" }, K.notman + 0.1);
      tl.set("#nbS", { opacity: 0.95 }, K.naga + 0.45);
      tl.fromTo("#nhead", { opacity: 0, scale: 0.2, svgOrigin: "0 0" }, { opacity: 1, scale: 1.25, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }, K.naga + 0.35);
      tl.to("#nhead", { scale: 1.1, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut", svgOrigin: "0 0" }, K.naga + 0.7);
      tl.fromTo(".eyeglow", { opacity: 0 }, { opacity: 1, duration: 0.2, yoyo: true, repeat: 7, immediateRender: false }, K.naga + 0.4);
      tl.fromTo("#aura", { opacity: 0, scale: 0.5, svgOrigin: "0 0" }, { opacity: 1, scale: 1.1, duration: 0.6, ease: "power2.out", immediateRender: false }, K.naga);
      tl.set("#t1", { opacity: 0 }, K.naga - 0.05);
      tl.fromTo("#t2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, K.naga);
      tl.fromTo("#flash", { opacity: 0 }, { opacity: 0.85, duration: 0.06, yoyo: true, repeat: 3, immediateRender: false }, K.naga - 0.02);
      tl.fromTo("#mapwrap", { x: 0, y: 0 }, { x: 16, y: -8, duration: 0.04, yoyo: true, repeat: 9, immediateRender: false }, K.naga + 0.05);
      // ---- ปิดฮุก: การ์ดชื่อตอน ----
      tl.fromTo("#dim", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, K.end + 0.45);
      tl.fromTo("#big", { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.in", immediateRender: false }, K.end + 0.47);
      tl.fromTo("#root", { x: 0 }, { x: 16, duration: 0.05, yoyo: true, repeat: 5, immediateRender: false }, K.end + 0.77);

      // ---- ฉากในกรอบ ----
      tl.to(".tw", { opacity: 0.3, duration: 0.5, yoyo: true, repeat: 16, ease: "sine.inOut", stagger: 0.07 }, 0);
      tl.fromTo("#k0-head", { rotation: -4, transformOrigin: "50% 100%" }, { rotation: 4, duration: 0.6, yoyo: true, repeat: 6, ease: "sine.inOut", immediateRender: false }, 0);
      tl.fromTo("#k0-ar", { rotation: 0, transformOrigin: "0% 0%" }, { rotation: -100, duration: 0.35, ease: "back.out(2)", immediateRender: false }, 0.3);
      tl.fromTo("#s0-roof", { y: -60 }, { y: 70, duration: K.night + 0.6, ease: "power1.in", immediateRender: false }, 0);
      tl.fromTo(".rp", { opacity: 0.9, scale: 0.4, transformOrigin: "700px 842px" }, { opacity: 0, scale: 1.4, duration: 1.2, ease: "power1.out", stagger: 0.25, repeat: 2, immediateRender: false }, K.sink);
      tl.fromTo("#s0-naga", { y: 360 }, { y: 0, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }, K.naga - 0.05);
      tl.set("#s0-naga", { y: 360 }, 0);
      tl.fromTo("#s0-eye", { scale: 1 }, { scale: 1.3, transformOrigin: "840px 790px", duration: 0.2, yoyo: true, repeat: 7, immediateRender: false }, K.naga + 0.4);
      tl.to("#k0-ar", { rotation: 0, duration: 0.2 }, K.naga);
      tl.fromTo("#s0-ex", { opacity: 0, scale: 0.4, transformOrigin: "420px 520px" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }, K.naga + 0.1);
      tl.fromTo("#k0j", { y: 0 }, { y: -50, duration: 0.18, yoyo: true, repeat: 3, ease: "power2.out", immediateRender: false }, K.naga + 0.05);
      tl.fromTo("#sc0", { x: 0 }, { x: 10, duration: 0.04, yoyo: true, repeat: 5, immediateRender: false }, K.naga + 0.1);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
DATA = dict(CAPS=CAPS, TOTAL=TOTAL, CAM0=CAM0, CAM1=CAM1, K=K)
for k, v in {"%%TOTAL%%": f"{TOTAL}", "%%MAP%%": MAPHTML, "%%S0%%": S0, "%%MIST%%": MIST, "%%TAGS%%": tags_html, "%%DATA%%": json.dumps(DATA, ensure_ascii=False)}.items():
    HTML = HTML.replace(k, v)
(V / "index.html").write_text(HTML, encoding="utf-8")
print("เขียน video/index.html", TOTAL, "วินาที", K)
