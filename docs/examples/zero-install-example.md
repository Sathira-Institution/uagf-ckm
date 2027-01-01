# UAGF in three steps / เข้าใจ UAGF ใน 3 ขั้นตอน

**Synthetic illustration · Draft for review only · Not Canon · Institutional release BLOCKED**  
**ข้อมูลสมมติเพื่ออธิบายกลไก · ฉบับร่างเพื่อทบทวน · ไม่ใช่ Canon · ยังไม่อนุมัติการเผยแพร่อย่างเป็นทางการ**

You can read this page without installing anything. No account, server or command is required to understand the example.  
อ่านตัวอย่างนี้ได้ทันที ไม่ต้องติดตั้ง Python หรือรันคำสั่ง

A fictional shop wants a person to review an AI-generated customer-service draft before sending it. The following is an invented internal practice, not a quotation from any law or standard.

ร้านค้าสมมติต้องการให้คนตรวจข้อความตอบลูกค้าที่ AI ร่างขึ้นก่อนส่ง ตัวอย่างนี้เป็นวิธีทำงานภายในที่สมมติขึ้น ไม่ได้คัดมาจากกฎหมายหรือมาตรฐานใด

## 1. Read the source / อ่านข้อมูลต้นทาง

The complete example keeps the practice together with the reason, the scope and what evidence to look for.

| Field / ข้อมูล | Fictional source / ข้อมูลสมมติ |
| --- | --- |
| Practice / วิธีทำงาน | A person reviews the AI draft before sending. / ให้คนตรวจร่างจาก AI ก่อนส่ง |
| Why / เหตุผล | A draft can contain errors. / ร่างอาจมีข้อผิดพลาด |
| Scope / ขอบเขต | Customer-service drafts at this fictional shop only. / เฉพาะร่างข้อความตอบลูกค้าของร้านสมมตินี้ |
| Expected evidence / หลักฐานที่ควรมี | A dated review note with the draft version and decision. / บันทึกวันที่ตรวจ รุ่นของร่าง และผลการตัดสินใจ |
| Source verification / การตรวจสอบแหล่งอ้างอิง | Not applicable: invented example; no external mapping claimed. / ไม่เกี่ยวข้อง เป็นข้อมูลสมมติ ไม่ได้อ้างความเชื่อมโยงกับแหล่งภายนอก |

## 2. See a shorter view / ดูมุมมองแบบย่อ

A renderer makes a selected view from a richer source record. In this illustrative short view, no new obligation is introduced.

Renderer สร้างมุมมองที่เลือกจากข้อมูลต้นทางที่มีรายละเอียดมากกว่า ในตัวอย่างแบบย่อนี้ไม่ได้สร้างหน้าที่หรือข้อกำหนดใหม่

| Field / ข้อมูล | Illustrative compact view / มุมมองย่อสมมติ |
| --- | --- |
| Practice / วิธีทำงาน | A person reviews the AI draft before sending. / ให้คนตรวจร่างจาก AI ก่อนส่ง |
| Why / เหตุผล | A draft can contain errors. / ร่างอาจมีข้อผิดพลาด |
| Scope / ขอบเขต | Customer-service drafts at this fictional shop only. / เฉพาะร่างข้อความตอบลูกค้าของร้านสมมตินี้ |

## 3. Check what is missing / ตรวจสิ่งที่ไม่แสดง

A loss manifest declares which details a compact view compresses or omits. It does not verify the underlying claims or erase those details from the source.

Loss Manifest ระบุว่ามุมมองย่อมีข้อมูลใดถูกย่อหรือละไว้ ไม่ได้ยืนยันว่าข้อความถูกต้องหรือลบรายละเอียดจากต้นทาง

| Example loss manifest / ตัวอย่างรายการที่ไม่แสดง | Meaning / ความหมาย |
| --- | --- |
| Expected evidence / หลักฐานที่ควรมี | Omitted from the short view only; read step 1 for it. / ละเฉพาะจากมุมมองย่อ กลับไปอ่านขั้นที่ 1 |
| Source verification / การตรวจสอบแหล่งอ้างอิง | Not applicable in this synthetic illustration; absence from the short view is not verification. / ไม่เกี่ยวข้องในตัวอย่างสมมตินี้ การไม่แสดงในมุมมองย่อไม่ได้แปลว่าผ่านการตรวจสอบ |

**Try it / ลองคิด:** If you wanted to check whether someone reviewed the correct draft version, which view would you consult? / หากต้องการตรวจว่าคนตรวจร่างรุ่นที่ถูกต้องแล้วหรือไม่ ต้องดูข้อมูลส่วนไหน?

Answer: return to step 1 and check actual evidence, not just the short view. / คำตอบ: กลับไปดูขั้นที่ 1 แล้วตรวจหลักฐานจริง ไม่ใช่ดูเฉพาะมุมมองย่อ

## Compare with the actual technical output / เปรียบเทียบกับผลลัพธ์ทางเทคนิคจริง

The three steps above are hand-written, illustrative material, not outputs of the UAGF renderer. For a separate historical Alpha technical example, see the [UGR-15 render](UGR-15-demo.md) and [actual loss manifest](UGR-15.txt.loss-manifest.json) in this draft. Those outputs preserve historical wording and all three source mappings remain pending; they are not approved teaching content or verified legal duties. In the actual loss manifest, `expected_evidence` is among the fields listed as compressed. Return to the [pinned source record](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-15.yaml) to recover full details.

ทั้งสามขั้นข้างต้นเป็นตัวอย่างที่เขียนขึ้นเพื่ออธิบายแนวคิด ไม่ใช่ผลลัพธ์จาก Renderer จริง ส่วนลิงก์ UGR-15 และ Loss Manifest เป็นผลลัพธ์ทางเทคนิคจากชุด Alpha เดิมในฉบับร่างนี้ การเชื่อมโยงแหล่งอ้างอิงทั้งสามยัง Pending ไม่ใช่บทเรียนที่ได้รับอนุมัติหรือหน้าที่ตามกฎหมายที่ยืนยันแล้ว ใน Loss Manifest จริงมี `expected_evidence` อยู่ในรายการที่ถูกย่อ จึงต้องย้อนกลับไปดูระเบียนต้นทางที่ตรึงรุ่นไว้เพื่ออ่านข้อมูลเต็ม

UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.
