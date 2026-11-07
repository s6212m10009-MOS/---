from pathlib import Path
H = Path(__file__).resolve().parent.parent
p = H / "make_sfx.py"
s = p.read_text(encoding="utf-8")
new = (H / "_parts" / "sfx_events.py").read_text(encoding="utf-8")
a = s.index("# ฮุกรถ EV"); b = s.index("out = out[: int(SR * TOTAL)]")
s = s[:a] + new + s[b:]
s = s.replace("for i in range(1, 12)]", "for i in range(1, len(L))]")
s = s.replace("ตอน 081", "ตอน 086")
# เสียงลมช่วงฮุก -> ปิด (มีเสียงคนเชียร์แทน)
s = s.replace("out = out + bed / np.abs(bed).max() * 0.22", "out = out + bed / np.abs(bed).max() * 0.0")
s = s.replace("bright = np.clip((t - SC[11]) / 3.0, 0, 1)", "bright = np.clip((t - SC[-1]) / 3.0, 0, 1)")
p.write_text(s, encoding="utf-8")
print("ok")
