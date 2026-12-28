# XD-7 — เอกสารประกอบการตัดสินใจของ Founder

สถานะ: **ข้อเสนอเพื่อพิจารณาเท่านั้น — ยังไม่ได้อนุมัติหรือบันทึก decision**

วันที่: 28 ธันวาคม 2026 (Asia/Bangkok)

ฐานข้อมูล: main `368ac15f76db33ee33fc2c44671863f79fa8283f`; PR #11 head `40d268a72d2a1c4b33f77db4d81d9c7b7f2e89e5` ไม่แก้ manifest หรือ Canon

## ต้องตัดสินอะไร

XD-7 เป็นข้อยกเว้นสำหรับความต่าง lifecycle ของ DOM-FAIRNESS และ UGR-52 ระหว่าง release-published กับ Batch-B-proposed กำหนด expires = 2026-12-31 ใน manifest.yaml ไม่ใช่การอนุมัติเผยแพร่ทั้ง CKM

Runner เปรียบเทียบวันที่ UTC แบบ `today > expires` ดังนั้นยังใช้ได้ตลอดวันที่ 31 ธันวาคม UTC และจะหยุดตั้งแต่ **1 มกราคม 2027 เวลา 07:00 น. ประเทศไทย** หาก manifest ยังมีรายการนี้ แม้ run นั้นไม่ได้ใช้ข้อยกเว้นจริงก็ตาม

## ข้อเท็จจริงที่ตรวจแล้ว

| รายการ | DOM-FAIRNESS | UGR-52 |
|---|---|---|
| release snapshot | published | published |
| batch-b | proposed | proposed |
| ratified_by ในทั้งสองสำเนา | UFD-001 | UFD-007 |
| JSON-LD baseline | published | published |
| committed ckm-staging | ไม่มี object นี้ จึงใช้ release base | ไม่มี object นี้ จึงใช้ release base |

เมื่อเทียบ release กับ batch-b ของแต่ละ object พบต่างเพียง `status` และ `ckm_release` ซึ่งไม่มีใน batch-b เนื้อหาอื่นตรงกัน แต่การมี ratified_by เดียวกันยังไม่ตัดสินเองว่า published หรือ proposed คือ lifecycle ที่ควรใช้อยู่ในปัจจุบัน ต้องพิจารณาขอบเขต decision และกระบวนการเผยแพร่

หลักฐานใน repo: [manifest](../../manifest.yaml), [ledger](../../governance/UFD_Decisions_Ledger.yaml), [release domain](../../ckm-2.0.0-alpha/domains/DOM-FAIRNESS.yaml), [release requirement](../../ckm-2.0.0-alpha/requirements/UGR-52.yaml), [Batch-B domain](../../batch-b/DOM-FAIRNESS.yaml), [Batch-B requirement](../../batch-b/UGR-52.yaml)

## ผลทดลองในสำเนาแยก

ใช้ runner เดิม โดยจำลองเวลาของ process เฉพาะการทดลอง ไม่เปลี่ยนเวลาระบบหรือไฟล์ต้นทาง:

| เงื่อนไข | ผล |
|---|---|
| 2026-12-30 UTC, manifest เดิม | exit 0 |
| 2026-12-31 UTC, manifest เดิม | exit 0 |
| 2027-01-01 UTC, manifest เดิม | exit 1 เนื่องจาก expiry |
| ถอด XD-7 ในสำเนาแยก แล้วตรวจ committed view | exit 0 |
| fresh replay ตาม PR #11 พร้อม manifest เดิม | FAIL, JSON-LD 60 diff lines |

ผลถอด XD-7 พิสูจน์เพียงว่า committed view ปัจจุบันไม่ต้องพึ่ง exception นี้ ไม่ได้พิสูจน์ว่า fresh replay หรือสถานะ governance ทั้งหมดถูกต้อง และไม่ได้เปลี่ยน manifest จริงใน PR นี้

## ทางเลือกที่เสนอ

| ทางเลือก | การเปลี่ยนที่ขออนุมัติ | ผลและข้อจำกัด |
|---|---|---|
| **A — แนะนำสำหรับรอบนี้: ถอน exception ออกจากเส้นทาง committed verification** | บันทึก decision ว่าไม่ใช้ XD-7 ต่อ แล้วลบรายการ XD-7 ใน PR ถัดไป พร้อมอัปเดต open item/คำอธิบายให้ตรง | แก้การหยุดตาม expiry โดยไม่เลื่อนวัน ไม่เปลี่ยน lifecycle, baseline หรือ ratification ของ object; fresh migration ยังคงเป็น diagnostic ที่ไม่ผ่านและต้องสะสางแยก |
| B — ตัดสิน lifecycle ของสอง object แล้วปิด XD-7 | Founder ระบุสถานะที่ต้องการของแต่ละ object พร้อมเหตุผล/ขอบเขต/แหล่ง decision; engineer ทำ reconciliation ใน candidate รุ่นใหม่ | ปิดประเด็นเชิงเนื้อหาได้มากกว่า แต่ยังไม่แก้ความต่าง lifecycle ของอีก 30 รายการจาก fresh replay โดยอัตโนมัติ; ห้ามแก้ historical release เงียบ ๆ |
| C — ต่ออายุข้อยกเว้นแบบจำกัดเวลา | Founder ระบุวัน UTC ใหม่ เหตุผล เจ้าของงาน และวันทบทวน; คง scope เฉพาะสอง object | ได้เวลาสะสางเพิ่ม แต่เป็นการเลื่อนภาระ ไม่ได้แก้ divergence; ไม่มี default date และห้าม tooling ต่ออายุเอง |

คำแนะนำ A มีขอบเขตเป็นการถอนการยกเว้น ไม่ใช่อนุมัติ public release หากต้องการให้ fresh replay กลายเป็นเส้นทางหลัก ต้องมีแผน reconciliation เพิ่มต่างหาก

## ข้อความสำหรับ Founder ใช้พิจารณา (ยังไม่ลงนาม)

> เลือกทางเลือก: [A / B / C]
>
> Scope: XD-7, DOM-FAIRNESS และ UGR-52 เท่านั้น
>
> อนุญาตให้เปลี่ยน: [ระบุ manifest exception / candidate lifecycle / expiry]
>
> เหตุผลและหลักฐาน: [ระบุ]
>
> ถ้าเลือก B: DOM-FAIRNESS = [สถานะ], UGR-52 = [สถานะ], decision scope = [ระบุ]
>
> ถ้าเลือก C: expires = [YYYY-MM-DD UTC], owner = [ชื่อ], review-by = [วันที่]
>
> ไม่อนุมัติ blanket ratification, การแก้ baseline เพื่อซ่อน failure, การเปลี่ยน normative statement หรือการอ้าง compliance certification
>
> ผู้ตัดสิน/วันที่: [Founder ระบุเอง]

ไม่สร้าง UFD ID ใหม่หรือเติม signed_by/signed_date จนกว่าจะได้รับการตัดสินจริงและตรวจลำดับ ID ที่ใช้ได้

## เกณฑ์ตรวจหลังได้รับ decision

- ตรวจว่าขอบเขตและไฟล์ที่เปลี่ยนตรงกับทางเลือกที่อนุมัติ
- committed-view E2E ผ่าน และไม่มีการแก้ baseline โดยไม่ได้ review
- ทดสอบก่อน/ตรง/หลัง expiry หรือยืนยันว่าไม่มี exception ที่หมดอายุค้างอยู่
- แสดง fresh replay failure ตามจริง; อย่าอ้างว่าปิดทั้ง migration problem
- เก็บ diff และ decision reference; ไม่เขียนทับ historical snapshot เพื่อทำให้สถานะดูตรงกัน
- รัน validator regression และ preparation regression อีกครั้งบน revision ที่จะ merge

UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.
