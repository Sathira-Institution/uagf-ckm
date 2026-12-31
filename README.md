# UAGF — Universal AI Governance Knowledge Infrastructure

**Find AI governance topics, trace their sources, and review evidence without confusing a technical check with legal approval.**
**ค้นหัวข้อกำกับดูแล AI ย้อนดูที่มา และตรวจหลักฐาน โดยแยกการตรวจทางเทคนิคออกจากการรับรองตามกฎหมาย**

An open, evidence-based, vendor-neutral public-good initiative by [Sathira Institution](https://sathira.institute).

[![Status: Alpha](https://img.shields.io/badge/Status-2.0.0--alpha-orange)](#project-status)
[![Knowledge license: CC BY 4.0](https://img.shields.io/badge/Knowledge-CC%20BY%204.0-blue.svg)](./LICENSE)

**Start here / เริ่มที่นี่:** [Quickstart Card (ไทย · English)](docs/QUICKSTART.md) · [Project website](https://uagf.sathira.institute/) · [Explorer accuracy notice](https://explorer.sathira.institute/)

> The public interactive Explorer is **temporarily paused for accuracy review**. Both the [Explorer](https://explorer.sathira.institute/) and its [Pages mirror](https://uagf.sathira.institute/explorer/) display a notice. You can still inspect the historical records and reproduce local technical checks. Institutional release remains **BLOCKED**.
> Explorer แบบโต้ตอบสาธารณะพักชั่วคราวเพื่อตรวจความถูกต้อง ยังเปิดดูระเบียนเดิมและทำซ้ำการตรวจทางเทคนิคในเครื่องได้ การเผยแพร่ระดับสถาบันยังถูกระงับ

## 1. What is UAGF? / UAGF คืออะไร?

UAGF is a common way to record AI governance topics, where they came from, and which information a reviewer may need. It connects existing standards, rules and guidance through a shared knowledge model (CKM); it does not replace those sources or create a competing standard.

UAGF คือโครงสร้างพื้นฐานองค์ความรู้แบบเปิดที่จัดเก็บหัวข้อ ที่มา และข้อมูลประกอบการตรวจสอบไว้ในรูปแบบร่วมกัน (CKM) เพื่อให้ตรวจย้อนกลับได้ ไม่ได้สร้างมาตรฐานมาแข่งขันหรือใช้แทนกฎหมายและมาตรฐานต้นฉบับ

## 2. What problem does it solve? / แก้ปัญหาอะไร?

Different documents may use different names, roles, versions and scopes for related topics. Without a traceable record, reviewers can lose context or mistakenly treat similar wording as the same obligation. UAGF organizes that information so people can see the recorded source, edition, scope and review status before drawing conclusions.

เอกสารแต่ละฉบับอาจใช้คำ ชื่อบทบาท รุ่นเอกสาร และขอบเขตไม่เหมือนกัน UAGF ช่วยจัดข้อมูลไว้ให้เห็นว่าบันทึกอ้างถึงอะไร ฉบับไหน อยู่ในขอบเขตใด และยังรอตรวจเรื่องอะไร ลดโอกาสเข้าใจว่าข้อความที่คล้ายกันมีผลเท่ากัน

## 3. How can it reduce duplicate work? / ช่วยลดงานซ้ำซ้อนได้อย่างไร?

**Illustrative example (not a legal mapping):** Imagine an organization keeps one review log for a proposed AI action, recording who reviewed it, the time, a decision, and the observed outcome. Two review tasks might both request that log. Record the artifact once with its identity and version, then reference it in each task. A reviewer still checks that the artifact is relevant, adequate, current and authorized for that specific task, and obtains additional evidence when needed.

**ตัวอย่างสมมติ (ไม่ใช่การเชื่อมโยงข้อกฎหมาย):** หากองค์กรมีบันทึกการทบทวนการกระทำที่ AI เสนอหนึ่งรายการ ระบุผู้ทบทวน เวลา ผลตัดสินใจ และผลที่สังเกตได้ งานทบทวนสองรายการอาจขอดูบันทึกเดียวกัน เราอ้างถึงไฟล์และรุ่นเดิมได้โดยไม่ต้องสร้างสำเนาใหม่ แต่ผู้ทบทวนยังต้องตรวจความเกี่ยวข้อง ความเพียงพอ ความเป็นปัจจุบัน และสิทธิ์ใช้หลักฐานครั้งนั้น รวมถึงหาเอกสารเพิ่มเมื่อจำเป็น

Reusing a record does **not** make the two tasks or source obligations equivalent, prove that either is satisfied, show that evidence is complete, or establish legal compliance. No measured time saving is claimed.

การใช้หลักฐานเดิมร่วมกันไม่ได้ยืนยันว่าข้อกำหนดเทียบเท่ากัน ผ่านการตรวจแล้ว หรือหลักฐานครบถ้วน และยังไม่ได้วัดเวลาที่ประหยัดได้จริง

## 4. How do I start? / เริ่มใช้งานอย่างไร?

- **No installation / ไม่ต้องติดตั้ง:** inspect [one historical topic, UGR-15](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-15.yaml). Treat its wording and citations as historical records, not verified duties.
- **Local technical check / ตรวจทางเทคนิคในเครื่อง:** use the [Quickstart Card](docs/QUICKSTART.md), which separates currently available commands from the proposed Make shortcuts. Read the [operator guide](docs/GUIDE.md) for evidence paths and limitations.
- **Feedback / แจ้งข้อสังเกต:** [report an issue](https://github.com/Sathira-Institution/uagf-ckm/issues) with the recorded topic ID, source edition and locator, where relevant. Do not include personal, confidential or security-sensitive data.

## 5. What can be checked or certified now? / ปัจจุบันตรวจสอบและรับรองอะไรได้บ้าง?

The Alpha validator checks defined machine-readable rules for the supplied snapshot and decision ledger. The renderer produces different views of the same recorded data and reports omitted fields. These are technical checks and traceability aids, **not certification of AI systems, organizations, legal applicability or compliance**.

ตัวตรวจ Alpha ตรวจตามกฎที่กำหนดจากชุดข้อมูลและทะเบียนคำตัดสินที่ส่งเข้าไป ตัวสร้างเอกสารนำข้อมูลเดิมมาแสดงหลายรูปแบบพร้อมรายงานสิ่งที่ไม่ได้แสดง นี่คือการตรวจทางเทคนิคและช่วยตรวจย้อนกลับ ไม่ใช่การรับรองระบบ AI องค์กร หน้าที่ตามกฎหมาย หรือการปฏิบัติตามกฎหมาย

### Know the status before using a record / ดูสถานะก่อนใช้

| Status / สถานะ | Meaning / ความหมาย |
|---|---|
| **Historical / ข้อมูลเดิม** | The released Alpha snapshot records 33 topics, 11 domains, 7 sources and 81 outgoing references. This is what the historical files contain, not a validated legal checklist. / จำนวนและข้อความที่บันทึกไว้ในชุด Alpha เดิม ไม่ได้ยืนยันว่าถูกต้องตามกฎหมาย |
| **Reviewed / มีบันทึกการทบทวน** | The [review-only register](docs/reviews/accuracy-gate-2026-12-30.md) records dispositions for 33 requirements and 90 source occurrences, including six known locator mismatches and 28 exact-source-text access gaps. This is documented review, not independent human approval or source verification. / มีบันทึกข้อสังเกตและข้อจำกัด ยังไม่ใช่การรับรองโดยผู้ทบทวนอิสระ |
| **Pending / ยังไม่ยืนยัน** | All 90 historical mappings remain pending; 22 locators are absent. A reviewed row can still be pending. Source applicability, equivalence and corrections require separate evidence and decisions. / ทั้ง 90 การเชื่อมโยงยังรอตรวจ แม้มีบันทึกทบทวนแล้วก็ตาม ยังสรุปขอบเขตหรือความเทียบเท่าไม่ได้ |
| **Ratified / อนุมัติเฉพาะเรื่องที่ระบุ** | A decision applies only to its expressly recorded scope, such as the ratified [Authority & Semantic Contract](docs/authority-contract.md). It does not automatically ratify the mappings or institutional release. / คำตัดสินมีผลเฉพาะขอบเขตที่บันทึก ไม่ใช่การอนุมัติทุกข้อหรือการเผยแพร่ |

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.

## How it works

**One model. Many views.** The knowledge model records topics, source references and relationships. The validator checks defined rules; the renderer produces human-readable documents, JSON, JSON-LD and a compact AI context. A compact view can omit fields, so inspect its accompanying loss manifest before relying on it.

## Getting started

### 1. Explore on GitHub

Browse the **historical 2.0.0-alpha snapshot** without installing anything.

| Resource | What it contains |
|---|---|
| [33 historical requirement records](./ckm-2.0.0-alpha/requirements/) | Recorded statements, intent, applicability and expected evidence |
| [11 recorded domains](./ckm-2.0.0-alpha/domains/) | Topic headings |
| [7 historical external references](./ckm-2.0.0-alpha/references/) | Recorded source identities; not verified equivalence |
| [6 controlled vocabularies](./ckm-2.0.0-alpha/cv/) | Recorded tokens for priority, risk, lifecycle and other fields |

### 2. Validate the Alpha snapshot

<details>
<summary>Current manual fallback (tested revision) / คำสั่งปัจจุบันที่ทดสอบแล้ว</summary>

Use Git, Python 3.12 with venv, Bash/POSIX tools and network access for package installation. This sequence pins the reviewed current layout; it also works independently of the proposed Make shortcuts. Other Python versions and native Windows shells are unverified.

```bash
git clone https://github.com/Sathira-Institution/uagf-ckm.git
cd uagf-ckm
git checkout d3a68632be35febd242834411042763007fbb935
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python validate_ckm.py ckm-2.0.0-alpha \
  --require-ledger governance/UFD_Decisions_Ledger.yaml
```

Expected final line for these inputs:

```text
RESULT: PASS | objects: 57 | errors: 0
```

Checks defined technical rules on the supplied snapshot and ledger, not external source accuracy or legal compliance. See the [isolated verification guide](docs/GUIDE.md#alpha-verification-without-make).

</details>

### 3. Render one requirement

<details>
<summary>Historical renderer example / ตัวอย่างสร้างมุมมองข้อมูลเดิม</summary>

In the same environment, write the historical AI context and omission report to a fresh temporary directory, not committed outputs.

```bash
out_dir="$(mktemp -d)"
python render_ckm.py --ckm ckm-2.0.0-alpha --ckm-release 2.0.0-alpha \
  --profile registry-ai-context --scope object:UGR-15 \
  --out "$out_dir/UGR-15.txt"
printf 'Files: %s\n' "$out_dir"
cat "$out_dir/UGR-15.txt"
cat "$out_dir/UGR-15.txt.loss-manifest.json"
```

Inspect both files. The output uses `UGR-015`, the zero-padded form of the same recorded ID. “Force: Normative” and “Obligation” are historical record labels, not confirmation of applicable law. The printed source-of-truth URI is a recorded identifier, not a tested public page. The loss manifest lists what the compact view omits.

ข้อความที่ได้เป็นข้อมูลเดิม รายงานสิ่งที่ไม่ได้แสดง (loss manifest) ระบุข้อจำกัดของมุมมองย่อ ไม่ยืนยันหน้าที่ตามกฎหมายหรือความเพียงพอของหลักฐาน

</details>

### 4. What the runner checks

The [end-to-end runner](./tests/run_e2e.py) checks a different view. It overlays `ckm-staging/` on the Alpha snapshot, reads a migration report, and compares three rendered profiles with committed baselines.

Its five summary gates cover validation, the ingested requirement count, invariants, undeclared rendering differences, and reported manual authoring events. A pass does not establish full G1–G11 coverage or verify release file hashes.

For reproducible checks, follow the [isolated verification guide](./docs/GUIDE.md#alpha-verification-without-make) and [replay migration separately](./docs/GUIDE.md#replay-migration-separately-diagnostic).

## Project status

**Alpha — historical records and scoped technical checks available; public interactive Explorer paused; institutional release BLOCKED.**

- All 90 source mappings remain pending verification; a documented review is not approval.
- The committed view passed its scoped checks. A fresh migration still has undeclared JSON-LD differences and is blocked from institutional release. See [reconciliation and authority checks](./docs/reconciliation-and-authority-gate.md).
- The [Alpha manifest](./ckm-2.0.0-alpha/release_manifest.json) records “Universal AI Governance Knowledge Infrastructure” as the canonical name. See the [decision ledger](./governance/UFD_Decisions_Ledger.yaml) and [release notes](./RELEASE.md) for governance decisions and release limits. Historical artifact titles remain preserved.

## Contributing

We welcome corrections, technical reviews, and feedback. For a proposed mapping correction, include the recorded requirement ID, source edition, exact section, supported part and limitations. Do not disclose personal or confidential information in public issues.

[Report an issue](https://github.com/Sathira-Institution/uagf-ckm/issues) · [Contribution guidelines](./CONTRIBUTING.md) · [Report a security concern privately](./SECURITY.md)

## License

UAGF knowledge content is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [repository license](./LICENSE). Third-party materials remain subject to their respective licenses and rights.
