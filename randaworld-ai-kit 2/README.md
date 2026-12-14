# Randaworld AI Kit

ชุดความรู้ ขั้นตอนทำงาน และโค้ดตัวอย่างของร้าน Randaworld สำหรับให้ AI ตัวอื่นทำงานแบบเดียวกันได้
(สรุปจากงานจริงที่ทำร่วมกับ Claude: โปสเตอร์กระดานจุ่ม, PDF รายละเอียดการ์ด, สรุปยอดกระดาน, ค้นการ์ด, เว็บ Breakboard)

## ไฟล์นี้ไม่ได้ "เทรน" AI

ไฟล์เหล่านี้ไม่ได้เปลี่ยนตัวโมเดล แต่ AI จะอ่านเป็นคู่มือก่อนเริ่มงาน ผลคือทำงานตามแบบร้านได้ทันที ไม่ต้องสอนใหม่ทุกครั้ง

## ใช้กับ AI แต่ละตัว

| AI | วิธีใช้ |
|---|---|
| Claude Code | เปิดโฟลเดอร์นี้เป็นโปรเจกต์ Claude อ่าน `CLAUDE.md` อัตโนมัติ |
| Claude (แอป / Cowork) | อัปโหลดแต่ละโฟลเดอร์ใน `skills/` เป็น Skill หรือใส่ `AGENTS.md` ใน Project instructions |
| Codex / Cursor / Windsurf / Gemini CLI | เปิดโฟลเดอร์นี้ ตัว AI อ่าน `AGENTS.md` อัตโนมัติ |
| ChatGPT (GPTs / Projects) | อัปโหลด `AGENTS.md`, `knowledge/*`, `skills/*` เป็นไฟล์ความรู้ แล้วสั่งให้อ่าน `AGENTS.md` ก่อน |

## โครงสร้าง

```
AGENTS.md            คู่มือหลัก (อ่านก่อน)
CLAUDE.md            ชี้ไปที่ AGENTS.md
knowledge/           ศัพท์ กฎของร้าน ฐานข้อมูลการ์ด
skills/              ขั้นตอนทำงานแต่ละแบบ (SKILL.md)
scripts/             สคริปต์ทำรูป: render HTML เป็น PNG/PDF, ตัดรูป slab
reference/breakboard สำเนาโค้ดจริง: ธีมโปสเตอร์, layout, ค้นการ์ด, สูตรเงิน
examples/            ผลงานที่ผ่านแล้ว ใช้เป็นมาตรฐาน
```

## อัปเดตยังไง

ทุกครั้งที่สั่ง AI แล้วต้องแก้ซ้ำเรื่องเดิม ให้เพิ่มลงใน `knowledge/shop-preferences.md` 1 บรรทัด ชุดนี้จะเก่งขึ้นเรื่อยๆ

## ห้ามใส่ใน repo นี้

รหัสผ่าน, GitHub token, API key, `DATABASE_URL` จริง ถ้าจะทำ repo เป็น public ให้ตรวจโฟลเดอร์ `examples/` ด้วยว่าไม่มีข้อมูลลูกค้า
