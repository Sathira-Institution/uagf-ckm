# UAGF Quickstart Card / การ์ดเริ่มต้นใช้งาน

**Alpha · Review only · Institutional release BLOCKED.** [Explorer notice / แจ้งสถานะ](https://explorer.sathira.institute/) · [Pages mirror](https://uagf.sathira.institute/explorer/). Interactive Explorer is paused for accuracy review / Explorer แบบโต้ตอบพักชั่วคราวเพื่อตรวจความถูกต้อง

UAGF organizes AI governance topics, sources and evidence so reviewers can trace what is recorded and what still needs checking. / UAGF ช่วยจัดหัวข้อกำกับดูแล AI ที่มา และหลักฐานให้ตรวจย้อนกลับได้ พร้อมแยกสิ่งที่ยังต้องตรวจ

## 1. อ่านตัวอย่าง / Read an example — no installation

- [Fictional example / ตัวอย่างสมมติ](https://github.com/Sathira-Institution/uagf-ckm/blob/3185121d7204595c2305ee501ce59f60bb55eb10/docs/examples/zero-install-example.md) shows source data → compact view → loss report. It is hand-written to explain the mechanism, not actual renderer output or a legal duty. / แสดงข้อมูลต้นทาง → ผลย่อ → รายงานส่วนที่ละไว้ เป็นตัวอย่างเขียนเพื่ออธิบายกลไก ไม่ใช่ผลจาก Renderer จริงหรือบทเรียนข้อกฎหมาย (**WP02 Draft / รออนุมัติ**)
- Optional historical inspection: [UGR-15 YAML / ระเบียนเดิม](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-15.yaml). Find the lifecycle value `status: published` and three source links under `edges → derives_from`: each is `verification: pending`; OECD has no recorded locator. / ดูสถานะระเบียนเดิม `status: published` และสถานะตรวจแหล่งอ้างอิง 3 รายการ `verification: pending` ใต้ `edges → derives_from` (OECD ไม่มีเลขข้ออ้างอิงบันทึกไว้) ทั้งหมดนี้ยังไม่ยืนยันหน้าที่ตามกฎหมาย

## 2. ตรวจในเครื่อง / Try locally — installation required

**Available on the reviewed main revision / ใช้ได้กับ main รุ่นที่ตรวจแล้ว:** [manual commands / คำสั่งปัจจุบัน](GUIDE.md#newcomer-standalone-alpha-verification) · [historical render / ตัวอย่างสร้างมุมมองเดิม](GUIDE.md#newcomer-historical-render).

**Proposed only / คำสั่งที่เสนอเท่านั้น:** [WP02 Draft #24](https://github.com/Sathira-Institution/uagf-ckm/pull/24) · [exact revision](https://github.com/Sathira-Institution/uagf-ckm/commit/3185121d7204595c2305ee501ce59f60bb55eb10). These Make shortcuts are not available on reviewed main; use only after separately approved integration and retest. / ยังไม่เปิดใช้บน main รุ่นที่ตรวจ ต้องรออนุมัติและตรวจรุ่นที่รวมแล้ว

Run from the repository root after checking out the approved integrated revision. / รันจากโฟลเดอร์หลักของ repository หลังเลือกรุ่นที่อนุมัติและรวมแล้ว

Prerequisites / สิ่งที่ต้องมี: Git, Python 3.12 + venv, GNU Make, POSIX shell, network access for pip, `mktemp`.

```bash
make setup
make check
make demo
```

Setup installs dependencies; check validates Alpha and its ledger; demo renders historical UGR-15 and a loss manifest into fresh output paths. / ติดตั้ง dependencies → ตรวจชุด Alpha และทะเบียนคำตัดสิน → สร้างผลจากข้อมูลเดิมพร้อมรายงานสิ่งที่ละไว้ในพื้นที่ใหม่

[Historical renderer output / ตัวอย่างจากเครื่องมือจริง](https://github.com/Sathira-Institution/uagf-ckm/blob/3185121d7204595c2305ee501ce59f60bb55eb10/docs/examples/UGR-15-demo.md) · [Loss manifest](https://github.com/Sathira-Institution/uagf-ckm/blob/3185121d7204595c2305ee501ce59f60bb55eb10/docs/examples/UGR-15.txt.loss-manifest.json) — Draft review only / รอทบทวน ไม่ใช่บทเรียนที่รับรอง

## 3. อ่านผลให้ถูก / Understand the limits

`PASS | objects: 57 | errors: 0` indicates a technical check only; all 90 source mappings remain pending. A compact view can omit fields: see its loss manifest and original record. / PASS เป็นผลตรวจทางเทคนิค การเชื่อมโยงทั้ง 90 รายการยังรอตรวจ มุมมองย่ออาจละบางข้อมูล ให้ดูรายงานสิ่งที่ละไว้และระเบียนต้นฉบับควบคู่กัน

[Operator guide / รายละเอียด](GUIDE.md) · [Authority & Semantic Contract](authority-contract.md) · [Feedback / แจ้งข้อสังเกต](https://github.com/Sathira-Institution/uagf-ckm/issues) (no personal or confidential data / ไม่ส่งข้อมูลส่วนตัวหรือความลับ)

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.
