---
name: breakboard-dev
description: แก้ไข เพิ่มฟีเจอร์ ทดสอบ และ deploy เว็บ Breakboard (ระบบจัดการกระดานจุ่มของร้าน) ใช้เมื่อเจ้าของร้านขอเพิ่ม/แก้ระบบในเว็บ หรือขอให้ขึ้น GitHub / Render
---

# พัฒนาเว็บ Breakboard

- Repo: https://github.com/pannatron/breakboard (branch `main`)
- เว็บจริง: https://breakboard.onrender.com (Render, region Singapore, deploy แบบกดเอง)

## Stack

- Next.js 16 (App Router), React 19, Tailwind v4, TypeScript
- ฐานข้อมูล: Postgres (Neon) ผ่าน `DATABASE_URL` บนเว็บจริง, PGlite ในเครื่อง
- Schema อยู่ใน `lib/schema.ts` เป็น SQL แบบรันซ้ำได้ (`IF NOT EXISTS`) รันตอนเซิร์ฟเวอร์เริ่ม
- ล็อกอินแอดมินด้วย `ADMIN_PASSWORD` (`proxy.ts`)
- ภาษา: UI เป็นภาษาไทย คำแปลอังกฤษอยู่ใน `lib/i18n-en.ts` ข้อความไทยใหม่ทุกข้อความต้องเพิ่มคำแปลด้วย

## หน้าสำคัญ

- `/` หน้าแรก: ปุ่ม "🎨 ทำโปสเตอร์" (สร้างกระดานร่าง) และ "+ สร้างกระดาน"
- `/boards/[id]` หน้าขาย คีย์จุ่ม รางวัล สรุปยอด
- `/boards/[id]/poster` หน้าทำโปสเตอร์ 6 ธีม 4 ขนาด ค้นรูปการ์ดจากฐานข้อมูล
- `/r/[token]` ลิงก์ให้ลูกค้าดูยอดตัวเอง

## กับดักที่เจอมาแล้ว

- **Neon รัน SQL ทีละคำสั่ง** (`splitSql` ใน `lib/db.ts`) บรรทัดคอมเมนต์ `--` ต้องถูกตัดออกก่อนแยกคำสั่ง ไม่งั้นคำสั่งที่ตามหลังคอมเมนต์จะไม่ถูกรัน (เคยทำให้เกิด "relation card_photos does not exist")
- ทดสอบในเครื่องใช้ PGlite ซึ่งรัน SQL ทั้งก้อน จึงไม่เจอปัญหาข้อบน ต้องทดสอบ `splitSql` แยกด้วย
- `ALTER TABLE` ของตารางไหนต้องอยู่หลัง `CREATE TABLE` ของตารางนั้น (ฐานข้อมูลใหม่จะพัง)
- การ export รูปโปสเตอร์ใช้ html-to-image ต้องใช้ฟอนต์ที่โฮสต์เอง (@fontsource) ไม่งั้นฟอนต์ไม่ติดในรูป

## ก่อนส่งงานทุกครั้ง

1. `npx tsc --noEmit`
2. `npm run build`
3. ทดสอบหน้าที่แก้ด้วย Playwright (ทั้งฐานข้อมูลใหม่และฐานข้อมูลที่มีข้อมูลเก่า)
4. ถ้าแก้ schema ให้ลองรันผ่าน `splitSql` แล้วตรวจว่าทุกคำสั่งอยู่ครบ

## ขึ้น GitHub

ถ้า AI push เองไม่ได้ ให้ทำ patch (`git format-patch -1 --stdout > ชื่อ.patch`) แล้วให้เจ้าของร้านรันสคริปต์ `.command` บน Mac ซึ่งจะ `git pull`, `git apply`, `git commit`, `git push origin HEAD:main`
GitHub ใช้ Personal Access Token แทนรหัสผ่าน ให้เจ้าของร้านใส่เองใน Terminal เท่านั้น

## Deploy บน Render

1. เข้า dashboard.render.com → My project → service `breakboard`
2. Manual Deploy → Deploy latest commit
3. รอสถานะ "Deploy succeeded" (ประมาณ 1 นาที) แล้วเปิดเว็บตรวจหน้าที่แก้
