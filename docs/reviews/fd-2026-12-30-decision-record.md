# Founder directives FD-01–04 — Track A decision record and human review packet

**Review-only, not Canon or UFD ledger.** Institutional release BLOCKED. No signature, migration scope, source verification, field mutation, release or deployment is granted here.

## Recorded Founder decisions, kept separate

| Directive | Disposition | Precisely limited scope |
|---|---|---|
| FD-01 | Conditional approval; conditions satisfied and merge executed | PR #19 exact approved head `f1f48b8375222fec78fc1bf23e61bc60d4a401b9`, premerge base `773a159ce9d8c3b93af4f94fc53c5a5d7845d016`. Initially held because automatic Pages publication would follow main merge; separately authorized Pages source separation removed that path. Normal merge completed at `a15196d4728b48b9d8758be20f34e5cf4d9e7f16`. No P2 public deployment or Canon approval granted. |
| FD-02 | Historical evidence ACCEPTED | UAGF-001 Foundations v1.0 PUBLIC RELEASE, §8 p15, SHA-256 `0629410862d7a8474dbfe2e5f5fc9f177f9b56bfe86d174f0fee6589ebc95dac`. The ten original domain descriptions only; not blanket approval of 50 field mutations or Canon ratification. |
| FD-03 | Option A selected | Preserve historical published DOM-FAIRNESS under UFD-001, and keep independent proposed Batch B draft. No status, release or lifecycle changes. |
| FD-04 | Option A selected | Preserve historical published UGR-52 under UFD-007, and keep independent proposed Batch B draft. No status, release or lifecycle changes. Conformance level and mandatory-for-high-risk escalation are separate unresolved decisions. |

### FD-01 gate chronology (record only)

1. The original conditional approval did not authorize P2 public deployment. Pages was serving main / (root); Founder selected keeping Draft #19 while preparing separation.
2. Founder separately authorized switching Pages to `pages-approved` / (root) at exact approved source `773a159ce9d8c3b93af4f94fc53c5a5d7845d016`, not the P2 branch/head. [Authorized Pages deployment run 52662964673](https://github.com/Sathira-Institution/uagf-ckm/actions/runs/52662964673) succeeded 3/3; four served raw files matched the approved source and the official Explorer remained at c376813. This is a deployment of unchanged previously approved content, not P2.
3. Before merge, root verified #19 exact approved head/base and diff fingerprint unchanged, CI 3/3, mergeability and required/active rules checked (no classic rules, active rules empty). The separate Pages source satisfied the no-automatic-P2-publication gate. [Normal #19 merge](https://github.com/Sathira-Institution/uagf-ckm/pull/19) completed successfully at [a15196d](https://github.com/Sathira-Institution/uagf-ckm/commit/a15196d4728b48b9d8758be20f34e5cf4d9e7f16). Post-merge main CI at the exact merge commit passed 3/3: [UAGF CI/CD](https://github.com/Sathira-Institution/uagf-ckm/actions/runs/52663430414), [Explorer verification](https://github.com/Sathira-Institution/uagf-ckm/actions/runs/52663430367), [Validator input regression](https://github.com/Sathira-Institution/uagf-ckm/actions/runs/52663430355). Post-merge live verification remains separately tracked by the release operator.
4. This decision record does not authorize deploying P2 or editing Canon. No code or deployment settings changed in this review PR.

The directive IDs denote the Founder communication recorded here, **not new UFD ledger IDs**. No signed_by/signed_date, no migration_scope, no canonical record edits.

The accepted Foundations PDF was independently re-read: SHA-256 matched precisely, 386385 bytes; page 15 is explicitly normative and all 10 generator DOMAIN_CANON values occur in the page text verbatim after whitespace normalization. §8.1 pp16–18 is informative, not the source used. DOM-FAIRNESS is the later eleventh domain and not covered by this acceptance. Its historical provenance is WP-002 §3 Option A / D-01. No evidence establishes the generator's prior D-06 verification claim dated 2026-08-18 from FD-02. The acceptance is a new historical-evidence disposition, not a retroactive verification event.

## Exact 148-field queue

Use [field decisions](fd-2026-12-30-field-queue.json). It carries the typed before and diagnostic after, exact object path and JSON pointer from the reviewed P0 register; all 148 differences remain unapproved. This is an annotation to the previous [source evidence register](source-evidence-2026-12-29.md), not replacement of that review or executable migration scope.

- **94 protected lifecycle:** 90 ordinary field differences await individual prospective treatment; FD-03/04 preserve history and independent drafts for four further differences (two fields each). The 94 remain visible; no approval to transform either state.
- **50 original-domain fields:** ten concern statements match the source accepted by FD-02; ten source-document attributions have a concrete candidate; ten batch transitions need separate review; ten evidence dispositions must not be removed automatically; ten unsupported D-06 assertions should not be accepted. All still need individually scoped prospective approval.
- **4 UNESCO metadata/evidence:** two version fields must be paired only after source version encoding is agreed (official adoption date 2021-11-23, not replay's 2021-11-24); one pending evidence disposition remains; jurisdiction unknown retained pending separate decision.

FD-03 and FD-04 exact review rows: domains/DOM-FAIRNESS.yaml and requirements/UGR-52.yaml, each /status published → proposed, /ckm_release 2.0.0-alpha → **absent**. Historic UFD references preserved. Under Option A neither difference is authorized for application. Do not edit history, restore XD-7, suppress failure, or broaden allowlists. UGR-52 statement/historical activation must not imply approval of draft non-statement fields or high-risk escalation.

## Six locator-mismatch proposals (not accepted)

All occurrences and original locators remain visible; propose a quarantined or corrected relation only after human review and specific Founder decision. The reviewed text evidence was recorded in #17; the original EUR-Lex 2024 Official Journal text and Thai 2019 Royal Gazette are the sources, not current consolidated substitutions.

| Exact occurrence (zero-based) | Recorded locator | Candidate disposition |
|---|---|---|
| UGR-27 /edges/derives_from/1 | Article 3(66) | Exact candidate replacement Article 3(60), definition only; Article 3(66) is general-purpose AI system. Preserve separate Article 50(4) duty and exceptions review. [OJ p50](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=50). |
| UGR-60 /edges/derives_from/1 | Article 10 | No equivalent replacement in AI Act established. [Article 10(5)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AL_202401689#page=58) is a limited high-risk provider exception for special-category processing in bias detection/correction. Candidate separate GDPR Article 6 source, subject to jurisdiction, roles and exceptions; not an added source record. [Original GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/). |
| UGR-20 /edges/derives_from/2 | Thai PDPA §23 | Collection notice, not all AI dataset quality; prospective quarantine/reclassify. Thai personal-data accuracy §35 is a narrower potential research lead, not replacement or universal quality mandate. |
| UGR-22 /edges/derives_from/0 | Thai PDPA §23 | Notice, not data classification. §26 sensitive-data rule is a separate narrow review lead, not universal classification mandate. Prospective quarantine/reclassify. |
| UGR-62 /edges/derives_from/0 | Thai PDPA §23 | Notice, not general DPIA. Prospective quarantine/reclassify; research applicable Thai binding source or identify UAGF voluntary assessment. GDPR Article 35 is a new EU source lead for high-risk DPIA, not Thai authority. |
| UGR-64 /edges/derives_from/0 | Thai PDPA §23 | Notice, not general pre-deployment PIA. Prospective quarantine/reclassify; distinguish UGR-62 risk-triggered DPIA from general PIA policy. |

[Thai Royal Gazette 2019 text, government-hosted](https://www.dit.go.th/media/csfpmuih/20260910153851_8894.pdf#page=11): re-opened the 44-page Gazette PDF, section 23 begins on PDF page 11 (printed p62), continues p12. The official source confirms collection notice. Original source inspection and candidate locator judgments do not establish applicability or equivalence. All old verification states remain pending.

## Human reviewer brief — 90 exact occurrences

Use [source reviewer queue](fd-2026-12-30-human-review-queue.json). Order: P0-1 six mismatches; P0-2 56 other original-text observations (62 total); P0-3 28 unresolved exact-source access/edition cases. There are 22 missing locators and two unresolved versions. No human reviewer assigned or human review claimed.

| Instrument / proposed independent reviewer role | Count | First wave |
|---|---:|---:|
| EU AI Act / legal applicability | 29 | 2 |
| Thai PDPA / Thai privacy law | 11 | 4 |
| NIST AI RMF 1.0 / governance | 16 | 0 |
| OECD 2019 / historical source | 5 | 0 |
| UNESCO / historical source | 1 | 0 |
| ISO/IEC 42001 / licensed AIMS standard reviewer | 27 | blocked |
| C2PA / content provenance technical reviewer | 1 | blocked |

Founder must name reviewers and confirm independence and competence; do not infer appointment from contributor names or AI-agent roles. For each row, fill reviewer identity/role and date, exact historical edition and official locator, independently read source, original UGR statement and responsible actor/deployer/provider/controller scope, applicability/exception analysis, mapping judgment (supported/partial/rejected/not assessed), proposed relation, evidence hash or stable URL, and a signed or otherwise documented reviewer result. Return exact occurrence and proposal to Founder; do not write verification or ratification until an actual authorized D-06 process. An AI-generated review is not a professional human review or compliance certification.

### ISO/IEC 42001 lawful acquisition options (27 occurrences)

[ISO official catalogue](https://www.iso.org/standard/42001) and [IEC official store](https://webstore.iec.ch/en/publication/90574) identify edition 1, December 2023. Catalogue identity does not establish normative text access. Authorized alternatives: obtain a licensed copy through ISO/IEC or a national member; use an entitled institutional subscription/reviewer in accordance with its license; ask a qualified reviewer to inspect their licensed source and return clause locator and independently paraphrased limited mapping findings. [Thai TISI catalogue](https://service.tisi.go.th/license/web/index.php?ifdr=159&r=site/viewnac) lists มตช. 42001-2567 referencing ISO/IEC 42001:2023; verify exact edition/equivalence and licensing before using it, and do not relabel the source automatically. No actual purchase, third-party contact, normative ISO text inspection or redistribution performed. 27 occurrences remain blocked pending licensed access.

### C2PA historical edition (one occurrence)

UGR-26 /edges/derives_from/1 and REF-C2PA are both unversioned; locator absent. The UGR creation date is 2026-06-28. Official [C2PA 2.3](https://spec.c2pa.org/specifications/specifications/2.3/specs/C2PA_Specification.html) version history records December 2025; [2.4](https://spec.c2pa.org/specifications/specifications/2.4/specs/C2PA_Specification.html) records April 2026. Both precede the UGR. Both editions' §18.15.4.5 describes digital source type metadata and §18.15.4.7 Example 8 illustrates generative image provenance. This is a **candidate historical evidence lead**; the intended edition is not established. The mechanism can support technical machine-readable marking, but it does not prove a universal legal duty or all human-readable labeling. Require original author/source evidence or explicit prospective edition selection, authenticated exact locator/edition, relation scope and independent review. Do not adopt 2.4 or current 2.5 simply because newer. The committed unversioned edge remains pending, so the exact original-source coverage remains 62/90, not 63.

## QA and reproducibility

The exact register in the prior Review Pack was used, with pinned 148-field SHA-256 `61837b9791d929423c2f5e743cba8efec9bf442d6abbd778b0e4321738f50c8a` and ordered 90-edge SHA-256 `46d9455f87640a6d6b0d2c92215badb6fa3042f5dbb0bc3aaf0ed83c31ea55fe`. Main `773a159ce9d8c3b93af4f94fc53c5a5d7845d016` is unchanged in migration inputs, Canon, ledger, staging, baseline, and review generator compared with #17 head `4750fe3edc34d7b79f2f0aa00b43ca4ea4dc040c`. The prior fresh E2E failure and authorized mode block therefore remain unresolved; no fresh PASS asserted.

The previous Merge-and-Decision Pack was also inspected: all seven archived file hashes matched its SHA256SUMS and both individual decision packets contain the same four typed differences. Re-ran the review pipeline below at isolated checkout `773a159`, with an allowed temporary directory; exit 0, 90 edges, 148 fields, both fingerprints exactly matched, institutional release BLOCKED. The read-only sandbox without a writable temporary directory returned exit 1 from both stages; do not mistake that for a changed comparison.

```bash
set -o pipefail
python review_bc.py | python review_source_register.py > /tmp/uagf-source-register.json
```

Use a disposable checkout with dependencies and a new temporary output path. Compare the exact field/edge fingerprints against this packet before reuse. If either stage fails or the fingerprints differ, stop and refresh the queue. Neither queue supplies executable scope or changes the status of any canonical artifact.
