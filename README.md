# UAGF — Universal AI Governance Knowledge Infrastructure

**Understand AI governance topics, trace their origins, and review evidence.**
**เข้าใจหัวข้อกำกับดูแล AI ย้อนดูที่มา และทบทวนหลักฐาน**

An open, evidence-based, vendor-neutral public-good initiative by [Sathira Institution](https://sathira.institute).

**Start here / เริ่มที่นี่:** [Quickstart Card (ไทย · English)](docs/QUICKSTART.md) · [Project website](https://uagf.sathira.institute/)

[![Status: Alpha](https://img.shields.io/badge/Status-2.0.0--alpha-orange)](#project-status)
[![Knowledge license: CC BY 4.0](https://img.shields.io/badge/Knowledge-CC%20BY%204.0-blue.svg)](./LICENSE)

> **Alpha · Institutional release BLOCKED.** The public interactive Explorer is temporarily paused for accuracy review. See the [notice](https://explorer.sathira.institute/) or [Pages mirror](https://uagf.sathira.institute/explorer/). Historical records and local technical checks remain available. See the [public-surface QA and deployment limits](docs/reviews/explorer-ptp-2026-12-30.md).
>
> **Alpha · ยังไม่เปิดเผยแพร่ระดับสถาบัน** Explorer แบบโต้ตอบพักชั่วคราวเพื่อตรวจความถูกต้อง แต่ยังเปิดดูระเบียนเดิมและตรวจทางเทคนิคในเครื่องได้

## 1. What is UAGF? / UAGF คืออะไร?

UAGF is an open knowledge infrastructure for organizing AI governance topics, recorded sources and evidence needs in one traceable format (CKM). It helps reviewers find context; it does not replace laws or standards.

UAGF เป็นโครงสร้างพื้นฐานองค์ความรู้แบบเปิด ช่วยจัดหัวข้อกำกับดูแล AI ที่มา และหลักฐานที่ควรพิจารณาไว้ในรูปแบบที่ตรวจย้อนกลับได้ (CKM) ไม่ได้ใช้แทนกฎหมายหรือมาตรฐานต้นฉบับ

## 2. What problem does it solve? / แก้ปัญหาอะไร?

Related governance questions often occur across different documents, but their roles, scope and requirements may differ. Instead of losing context or copying evidence repeatedly, record its identity and version once, then relate it to each relevant review question.

ข้อพิจารณาด้านการกำกับดูแลอาจปรากฏในหลายเอกสาร แต่บทบาท ขอบเขต และเงื่อนไขต่างกันได้ การบันทึกหลักฐานพร้อมระบุรุ่นและที่มาช่วยให้ทบทวนซ้ำโดยไม่ต้องคัดลอกหลักฐานทุกครั้ง

**Example (fictional):** An organization has a review log recording who examined an AI action, when, the decision and the result. A reviewer considering the EU AI Act, ISO/IEC 42001 and Thailand's PDPA may refer to that log where relevant. For each question, independently check applicability, relevance, sufficiency, currency and permission; obtain additional evidence as needed. This is not a mapping to particular clauses or a claim that one log satisfies all three.

**ตัวอย่างสมมติ:** องค์กรมีบันทึกว่าใครทบทวนการกระทำของ AI เมื่อใด ตัดสินใจอย่างไร และเกิดผลอะไร ผู้ทบทวนที่พิจารณา EU AI Act, ISO/IEC 42001 และ PDPA ของไทยอาจใช้บันทึกเดิมประกอบคำถามที่เกี่ยวข้องได้ แต่ต้องประเมินขอบเขต ความเกี่ยวข้อง ความเพียงพอ ความเป็นปัจจุบัน และสิทธิ์ใช้ข้อมูลแยกแต่ละกรณี พร้อมหาหลักฐานเพิ่มเมื่อจำเป็น ไม่ได้อ้างว่าบันทึกเดียวตอบครบทั้งสามฉบับ

## 3. How do I start? / เริ่มใช้งานอย่างไร?

- **No installation / ไม่ต้องติดตั้ง:** open the [fictional zero-install example](docs/examples/zero-install-example.md) or follow the [Thai/English Quickstart Card](docs/QUICKSTART.md) to read a sample and its limitations directly on GitHub.
- **Local technical check / ตรวจในเครื่อง:** the card gives the tested Make commands and manual fallback on the reviewed main revision. Dependencies are required. / มีคำสั่ง Make และวิธีรันด้วยตนเองที่ทดสอบแล้ว ต้องติดตั้ง dependencies ก่อน
- **Feedback / แจ้งข้อสังเกต:** [report an issue](https://github.com/Sathira-Institution/uagf-ckm/issues) with the topic ID, source edition and locator if relevant. Do not include personal, confidential or security-sensitive data.

## Project status

**Historical ≠ source verified.** Alpha contains 57 objects (33 requirements, 11 domains, 7 source records, 6 controlled vocabularies). All 90 source mappings are pending. A historical lifecycle value such as `status: published` does not mean its source mapping is verified. A technical PASS neither validates legal applicability nor authorizes release.

**ข้อมูลเดิม ≠ การยืนยันแหล่งอ้างอิง** Alpha มี 57 ระเบียน การเชื่อมโยงแหล่งอ้างอิงทั้ง 90 รายการยังรอตรวจสอบ สถานะระเบียน `status: published` ไม่ใช่ผลยืนยันแหล่งอ้างอิง ผลผ่านทางเทคนิคไม่ได้รับรองหน้าที่ตามกฎหมายหรืออนุมัติการเผยแพร่

- [Review-only accuracy register](docs/reviews/accuracy-gate-2026-12-30.md) and [five Golden Example review packs](docs/reviews/golden-examples-review.md): documented review, not independent human verification.
- [Reconciliation and authority checks](docs/reconciliation-and-authority-gate.md): committed view passes scoped checks; fresh migration remains blocked.
- [Authority & Semantic Contract](docs/authority-contract.md) · [Decision ledger](governance/UFD_Decisions_Ledger.yaml) · [Release notes](RELEASE.md) · [Alpha manifest](ckm-2.0.0-alpha/release_manifest.json): decisions apply only within their expressly recorded scope.

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.

## Getting started

Operator navigation (for existing links and reproducibility):

### 1. Explore on GitHub

[Historical requirements](./ckm-2.0.0-alpha/requirements/) · [Domains](./ckm-2.0.0-alpha/domains/) · [Source records](./ckm-2.0.0-alpha/references/) · [Controlled vocabularies](./ckm-2.0.0-alpha/cv/)

### 2. Validate the Alpha snapshot

[Manual commands and expected result](docs/GUIDE.md#newcomer-standalone-alpha-verification).

### 3. Render one requirement

[Historical rendering commands and loss manifest](docs/GUIDE.md#newcomer-historical-render).

### 4. What the runner checks

[Implemented scope and limitations](docs/GUIDE.md#what-the-end-to-end-runner-checks).

## Contributing

[Contribution guidelines](./CONTRIBUTING.md) · [Private security disclosure](./SECURITY.md)

## License

UAGF knowledge content is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [repository license](./LICENSE). Third-party materials remain subject to their respective licenses and rights.
