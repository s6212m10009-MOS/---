# จิบิ 3D ตัวเล่าเรื่อง (ใช้ซ้ำได้ทุกตอน)

ตัวอย่างใช้งานจริง: `episodes/lab-chibi-3d/video` (scene.js + index.html) — ทดสอบท่า/สี: `poses.html`

## ใส่ในตอนใหม่
1. ก๊อป `chibi.js` และโฟลเดอร์ `three/` ไปไว้ใน `episodes/<ตอน>/video/`
2. ใน index.html ใส่ canvas โปร่งใสทับฉาก 2D: `<canvas id="three-layer" width="1080" height="1920"></canvas>` (z-index สูงกว่าฉาก ต่ำกว่าซับ)
3. scene.js:

```js
import { createStage, createChibi, bindHyperframes } from "./chibi.js";
const stage = createStage({ canvas: document.getElementById("three-layer"), x: 810, y: 1440, size: 352 });
createChibi(stage, {
  timeline: [{ at: 0, pose: "wave", talk: true }, { at: 3.6, pose: "shock" }, { at: 5.2, pose: "point", talk: true }],
  hops: [[3.6, 0.34, 0.42]],
});
bindHyperframes(stage, TOTAL, (t) => window.__overlay && window.__overlay(t));
```

## ตำแหน่ง/ขนาด
- `x, y` = จุดกึ่งกลางตัวบนจอ (พิกเซล) · `size` = พิกเซลต่อหน่วย (352 ≈ สูง 1/4 จอ, 230 ≈ เล็กลง)
- มุมขวาล่าง `810,1440` · ซ้ายล่าง `270,1440` · กลางล่าง `540,1440`
- หลายตัวในเวทีเดียว: `createChibi(stage, { x: -1.45 })` และ `{ x: 1.45 }` · `flip: true` หันขวา

## ท่า (`pose`)
idle · wave (โบกมือ) · point (ชี้ซ้าย) · shock (ตกใจ มือจับแก้ม) · cards (ชี้ของ ใช้คู่กับ `pokes`) · thumbs (ยกนิ้วโป้ง) · think (มือจับคาง) · sad (เศร้า ก้มหน้า) · cheer (ชูสองมือ)

## ตัวเลือกอื่น
- `talk: true` ในช่วง timeline = ขยับปากเอง · หรือ `talk: (t) => 0..1` จาก envelope เสียงพากย์ (ปากตรงเสียงจริง)
- `hops`, `pokes`, `blinks`, `winks: [[a,b]]`, `happy: [[a,b]]` (ตายิ้มปิด)
- `colors: { skin, hair, hood, hood2, pants, shoe, sock }` = ตัวละครใหม่จากโมเดลเดิม
- `stage.dim = (t) => 0..1` ให้ตัวละครหม่นลงตอนฉากมืด
