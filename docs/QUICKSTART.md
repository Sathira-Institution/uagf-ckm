# UAGF Quickstart Card / การ์ดเริ่มต้นใช้งาน

**Alpha · Historical review only · Institutional release BLOCKED**
Interactive Explorer is temporarily paused for accuracy review. Explorer แบบโต้ตอบพักชั่วคราวเพื่อตรวจความถูกต้อง ([แจ้งสถานะ / Notice](https://explorer.sathira.institute/) · [Pages mirror](https://uagf.sathira.institute/explorer/)).

## ไม่ต้องติดตั้ง / No installation

เปิด [ระเบียนเดิม UGR-15](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-15.yaml) ดูชื่อ ที่มา และสถานะ `pending` (ยังไม่ยืนยัน) ข้อความเดิมไม่ใช่หน้าที่กฎหมายที่รับรองแล้ว

Open the [pinned historical UGR-15 record](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-15.yaml), look for its recorded title, sources and pending status. Historical wording is not verified legal duty.

## ตรวจในเครื่อง / Local technical check

**ใช้ได้กับ main ที่ตรวจแล้ว:** [คำสั่งปัจจุบัน](../README.md#2-validate-the-alpha-snapshot) · [ตัวอย่างสร้างมุมมองข้อมูลเดิม](../README.md#3-render-one-requirement).
**Available on the tested main revision:** [manual commands](../README.md#2-validate-the-alpha-snapshot) · [historical render](../README.md#3-render-one-requirement).

**คำสั่งย่อที่เสนอ (WP02 Draft):** ยังไม่ใช่คำสั่งที่เปิดใช้บน main รุ่นข้างต้น ต้องรออนุมัติและตรวจ SHA ก่อน
**Proposed convenience commands ([WP02 Draft #24](https://github.com/Sathira-Institution/uagf-ckm/pull/24), exact [`b024fd4`](https://github.com/Sathira-Institution/uagf-ckm/commit/b024fd4e0f897c23a97ec5ae1a9986630b1628dd)):** not available on the reviewed main revision. Use only after exact dependency approval and integration.

Prerequisites / สิ่งที่ต้องมี: Git, Python 3.12 + venv, GNU Make, POSIX shell, pip network access and `mktemp`.

```bash
make help
make setup
make check
make demo
```

- `help`: show tasks / แสดงคำสั่ง
- `setup`: create `.venv` and install dependencies / ติดตั้งที่จำเป็น
- `check`: check Alpha and decision ledger; fresh `validation.json` / ตรวจชุดเดิมและทะเบียนคำตัดสิน เก็บรายงานแยก
- `demo`: check and render historical UGR-15; new output directory with `UGR-15.txt`, `UGR-15.txt.loss-manifest.json`, `UGR-15-demo.md` and validation report / สร้างมุมมองเดิม รายงานสิ่งที่ไม่แสดง และตัวอย่างประกอบ

[ตัวอย่างที่สร้างจากเครื่องมือจริง / Renderer-generated example](https://github.com/Sathira-Institution/uagf-ckm/blob/b024fd4e0f897c23a97ec5ae1a9986630b1628dd/docs/examples/UGR-15-demo.md) · [Loss manifest](https://github.com/Sathira-Institution/uagf-ckm/blob/b024fd4e0f897c23a97ec5ae1a9986630b1628dd/docs/examples/UGR-15.txt.loss-manifest.json) — Founder review only, historical Draft, not a verified lesson or live public demo. จะลิงก์จาก main ได้หลัง WP02 ผ่านอนุมัติและรวมแยกต่างหาก.

**อ่านผลคู่กับข้อจำกัด / Read the result with its limits:** expected snapshot result `PASS | objects: 57 | errors: 0` is a technical check only. All 90 source mappings remain pending. ผลผ่านไม่ยืนยันว่าข้อกฎหมายใช้บังคับหรือปฏิบัติครบแล้ว และไม่อนุญาตให้เผยแพร่

[รายละเอียดเพิ่มเติม / Operator guide](GUIDE.md) · [Authority & Semantic Contract](authority-contract.md) · [แจ้งข้อสังเกต / Feedback](https://github.com/Sathira-Institution/uagf-ckm/issues)

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.
