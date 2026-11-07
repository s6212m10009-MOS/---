from pathlib import Path
H = Path(__file__).resolve().parent.parent
p = H / "build.py"
s = p.read_text(encoding="utf-8")
new = (H / "_parts" / "scenes.py").read_text(encoding="utf-8")
a = s.index("ICON = ["); b = s.index("SCENES_NS = ")
s = s[:a] + new + "\n" + s[b:]
s = s.replace("ตอน 081 (ของ 7 อย่างในรถ EV)", "ตอน 086 (ของ 7 อย่างไปคอนเสิร์ต)")
p.write_text(s, encoding="utf-8")
t = (H / "make_sfx.py").read_text(encoding="utf-8")
print("ok")
