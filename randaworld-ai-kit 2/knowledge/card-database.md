# ฐานข้อมูลการ์ด: TCGdex และกับดักที่เจอมาแล้ว

## TCGdex API

- ฐาน: `https://api.tcgdex.net/v2/{lang}` โดย lang = `ja` `en` `th` `zh-tw` `zh-cn`
- ฟรี ไม่ต้องใช้คีย์ เรียกจากเบราว์เซอร์ได้ (CORS เปิด)
- ค้นชื่อ: `/cards?name=ブラッキー&pagination:itemsPerPage=250` (ค้นแบบ "มีคำนี้")
- ค้นชุด+เลข: `/cards?set.id=eq:SV8a&localId=eq:217`
- ค้นตามเลขโปเกเด็กซ์: `/cards?dexId=eq:197`
- รายละเอียดการ์ด: `/cards/SV8a-217` มี rarity, illustrator, dexId, pricing.cardmarket (EUR), pricing.tcgplayer (USD)
- รายชื่อชุด: `/sets` มี id, name, cardCount.official, cardCount.total
- รูป: `{image}/low.webp` (เล็ก) และ `{image}/high.webp` (ใหญ่)

## กับดักที่เจอจริง

1. **ผลค้นหาเรียงตามเลขการ์ด ไม่ใช่วันออก** ต้องเรียงเอง (ดู `setOrder` ใน `reference/breakboard/carddb.ts`)
2. **การ์ดใหม่บางใบไม่มี dexId** เช่น ブラッキーex SV8a-217 (SAR ปี 2024) ถ้าค้นข้ามภาษาด้วยเลขโปเกเด็กซ์อย่างเดียวจะหาไม่เจอ ต้องค้นด้วยชื่อในภาษานั้นซ้ำอีกรอบแล้วรวมผล
3. **rarity ของการ์ดญี่ปุ่นมักเป็น "None"** อย่าใช้กรองระดับ SAR/SR ให้ดูเลขการ์ดเกินจำนวน official ของชุดแทน (เลขเกิน = ใบลับ SR/SAR/AR/UR)
4. **ชื่อมีหรือไม่มีช่องว่าง** "ブラッキー ex" ในฐานข้อมูลเขียน "ブラッキーex" ให้ลองตัดช่องว่างและตัดคำต่อท้าย (ex, V, VMAX, GX)
5. **ชื่อที่ร้านใช้มีคำเกิน** เช่น "Team Japan Pikachu", "Mewtwo LV.42" ให้ลองทั้งประโยคก่อน แล้วลองทีละคำ
6. **การ์ดญี่ปุ่นเก่าไม่มีรูป** ใช้รูปจาก Limitless CDN แทน:
   `https://limitlesstcg.nyc3.cdn.digitaloceanspaces.com/tpc/{SET}/{SET}_{เลขไม่มี 0 นำ}_R_JP_LG.png`
   Limitless บล็อก CORS ต้องดึงผ่านเซิร์ฟเวอร์ของเรา (ดู `reference/breakboard/card-image-proxy.route.ts`)
7. **ชื่อไทย** ฐานข้อมูลไทยใช้ชื่อทางการ ซึ่งมักไม่ตรงกับที่คนไทยเรียก แนะนำให้ค้นด้วยชื่ออังกฤษหรือญี่ปุ่น
8. **ไม่มีวันออกชุดในรายชื่อชุด** ภาษาอังกฤษเรียงตามวันออกอยู่แล้ว ภาษาอื่นให้จัดยุคจากรหัสชุด

## ยุคของการ์ด (ใช้กรองปี)

| ยุค | ปี | รหัสชุดญี่ปุ่น | รหัสชุดอังกฤษ |
|---|---|---|---|
| เมก้า | 2025– | M1S, M1L, M2, M2a, MC, MF, M-P | me01, me02, mep, 30th |
| สการ์เล็ต&ไวโอเล็ต | 2023–25 | SV1S … SV11W, SV-P | sv01 … sv10.5, svp |
| ซอร์ด&ชีลด์ | 2020–22 | S1H … S12a, S-P | swsh1 … swsh12.5 |
| ซัน&มูน | 2017–19 | SM1S … SM12a | sm1 … sm12 |
| XY | 2014–16 | XY1 … XY11, CP1–6 | xy0 … xy12 |
| BW | 2011–13 | BW1 … BW9, EBB | bw1 … bw11 |
| DP / HGSS | 2007–10 | L1a … L3, LL | dp1 … hgss4, col1 |
| ยุคเก่า | ก่อน 2007 | PMCG1–6, neo1–4, E1–5, ADV, PCG | base1 … ex16 |

ชุดยอดนิยม: SV2a = โปเกมอนการ์ด 151, SV4a = Shiny Treasure ex, SV8a = เทราสทัลเฟส ex, S12a = VSTAR Universe, SM12a = TAG TEAM GX All Stars, neo2 = Neo Discovery

## POP (PSA Population)

ข้อมูล POP ไม่มีใน TCGdex ต้องค้นจาก PSA (psacard.com/pop) หรือแหล่งอื่น และบอกวันที่ข้อมูลเสมอ เพราะตัวเลขเพิ่มขึ้นตลอด ถ้าหาไม่ได้ห้ามเดาตัวเลข
