# UAGF Block B/C — source and individual decision register (review only)

**Status:** non-authoritative, all source mappings pending, institutional release blocked.  
**Reviewed baseline:** `40ee311c80a2bfa01d53dbee85e6f7a7ececa67a` (existing PR #17). The 29–30 December source observations below supplement [the Block B/C review](block-bc-2026-12-29.md). They are not new ledger entries, verified mappings, legal advice, or approved canonical field changes.

## Generate the queue

From a disposable checkout with the repository dependencies installed:

```sh
set -o pipefail
git rev-parse HEAD # record the generator commit separately in the run evidence
python review_bc.py | python review_source_register.py > /tmp/uagf-source-register.json
python -m pytest -q tests/test_review_source_register.py
```

The existing review performs its mechanical replay into a temporary directory. The added reader consumes that report on stdin and emits JSON to stdout; it cannot write a candidate, alter the repository, accept source mappings, or clear the reconciliation failure. Keep the output outside the checkout. A successful generation means inventory and data-shape checks passed, not that any mapping or decision passed.

The reader pins the complete ordered 90-occurrence source inventory and sorted 148 typed field differences using separate SHA-256 fingerprints. It rejects stale input, changed verification or decision state, and an unblocked/reclassified release. The output `review_input_commit` (and legacy alias `review_head`) identifies the pinned review input `6e6493c`, not the commit running the generator; record the latter separately with `git rev-parse HEAD` as shown. Fingerprints identify the data used for this review, not the authenticity of an instrument. Issuer labels identify the issuing authority independently of the hosting domain and do not verify the referenced edition. Each source row has a unique record path and zero-based JSON pointer, observed locator/version, official instrument URL, issuer/publishing authority, applicability caution and review state. Each field decision row preserves typed before/after and recorded decision references. No unapproved field is suppressed.

## Source review status

| State | Occurrences | Meaning |
| --- | ---: | --- |
| Partial support | 35 | Original source text observed; the proposed mapping is limited in scope. |
| Locator mismatch | 6 | The recorded locator is a different concept or does not establish the assertion. |
| Candidate missing locator | 20 | Candidate locator from observed original text for a missing occurrence; not accepted. |
| Candidate edition and locator | 1 | UNESCO adoption date and paragraph 38 are candidates; current edition remains unresolved. |
| Licensed text required | 27 | ISO/IEC 42001:2023 official catalogue only; exact normative clauses not inspected. |
| Edition required | 1 | C2PA technical specification edition unresolved; official index is not edition evidence. |
| **Total** | **90** | **62 original-text observations; 28 exact texts unavailable; all 90 mappings remain pending.** |

There remain 22 missing locators and two unresolved version occurrences (UNESCO and C2PA). The official instrument identity links are not proof of historical edition or mapping. The 62 observations cover EU AI Act 2024 (29), Thai PDPA 2019 (11), NIST AI RMF 1.0 (16), OECD 2019 (5), UNESCO 2021 (1). The [2019 OECD adopted text C/MIN(2019)3/FINAL](https://one.oecd.org/document/C/MIN%282019%293/FINAL/en/pdf#page=4) was located and inspected directly; do not substitute the 2024 amended recommendation. The 28 unavailable observations are ISO/IEC 42001 (27) and the unversioned C2PA occurrence (1). Reading a source is distinct from establishing the relation, its jurisdiction, the responsible actor, applicability and exceptions. Never treat a voluntary framework or recommendation as law, nor a standard's catalogue as evidence of the normative clause.

### Priority scope proposals

- UGR-27 second occurrence (/edges/derives_from/1): propose Article 3(60) instead of 3(66) after review of the [2024 Official Journal definition](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=50). Keep the separate Article 50(4) occurrence, with [scope and exceptions](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng#art_50). Do not change statement or canonical edge here.
- UGR-36 first occurrence: distinguish Article 12 logging from [Article 19 retention](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32024R1689#page=64), with the high-risk provider control/other-law conditions and Article 26(6) deployer context. The five-year requirement needs independent support or an explicitly non-statutory policy justification. Thai section 23(3) concerns retention notice, not a five-year minimum.
- UGR-15 and UGR-17: [Article 14(4)(d)-(e)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=61) is a nearer locator for override and safe intervention. An automated command withdrawal or simulated withholding does not demonstrate authorized human action or verified safe state. Keep these as source-review leads.
- UGR-71: [Article 15(1)-(4)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=61) and separate Article 72 provider monitoring are partial leads. [NIST AI RMF 1.0, MEASURE 2.6 and 3.1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf#page=35) supports risk evaluation/monitoring but not universal numeric thresholds. MEASURE 2.7 is a partial UGR-52 lead only.
- UGR-62 and UGR-64: [Thai 2019 Gazette text hosted by DIT, section 23](https://www.dit.go.th/media/csfpmuih/20260910153851_8894.pdf#page=11) concerns notice at collection, not a general impact assessment duty. Find applicable binding source or separate policy controls; no replacement locator is asserted.
- UGR-25 UNESCO occurrence: [UNESCO's adoption record](https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence) gives 23 November 2021. If the institution adopts an adoption-date encoding, propose both source version and matching edge version together, then independently locate supporting text. Do not replace an unresolved edition by inference.

## Block B: scope-by-scope decision packet

Review the 148 exact typed fields in `field_decision_queue` together with the existing raw/policy-trial comparisons; the queue grants no migration scope.

| Next action | Fields | Authority boundary |
| --- | ---: | --- |
| Preserve and review prospective lifecycle | 90 | Preserve history and consider prospective status/release/ratification changes per object. Do not republish or withdraw by implication. |
| Individual lifecycle decision | 4 | DOM-FAIRNESS and UGR-52 must each have their own decision; each has /status and /ckm_release differences. |
| Accepted Foundations source required | 50 | Ten domain concern statements and 40 source metadata fields. Compare an accepted UAGF-001 v1.0 copy, actual section and exact wording; do not claim D-06 without evidence. |
| Review UNESCO edition or evidence | 3 | Two version fields plus unresolved evidence disposition. Align both version fields only after the encoding and edition are decided. |
| Defer jurisdiction choice | 1 | Keep committed UNESCO jurisdiction unknown pending a separate scoped metadata decision. |

For each of DOM-FAIRNESS (historical UFD-001) and UGR-52 (historical UFD-007), the review has a before value of published and Alpha release association; the replay has proposed and an absent association. Neither historical decision authorizes the replay transition. A decision may (A) retain the published historical snapshot and preserve its independent draft (recommended while evidence is unresolved), or (B) authorize precise prospective changes in a separately reviewed candidate. Neither changes historical files. UGR-52 also requires review of the open non-statement and conformance issues; no high-risk escalation is inferred.

The next decision record must name exact object ID, JSON pointer, typed before/after, artifact/edition/locator, evidence hash or reproducible reference, rationale, explicit scope, owner, and a valid decision identifier through the existing process. Leave unresolved fields pending; never broaden the allowlist, restore XD-7 or modify the baseline to obtain a green comparison.

Each queue row now carries a proposed, unassigned owner role, review status, missing evidence/decision, exact typed before/after and citation to its historical Alpha record with the comparison fingerprint and JSON pointer. This is work allocation for review, not assignment of institutional authority. The source queue separately records original-text access, draft mapping judgment, scope/exceptions, proposed owner role, legal applicability not assessed, and ratification pending.

The earlier raw comparison remains 148 changed fields in 33 objects, 94 protected, 44 source metadata, 10 substantive. The fresh JSON-LD E2E remains 64 diff lines (32 status replacements), not 148 lines. These are different measurements. Source register findings do not change either result or permit institutional release.

## Independent baseline reproduction (30 December 2026)

A fresh isolated checkout at `6e6493cdc9e9145ac7bd67fc24b8d958c6ec530b` was tested using Python 3.12.16 and PyYAML 6.0.3 (main `38c1c20`; merge base `0a2f16a`). The table describes observed commands and results, rather than new authority. Output paths below are placeholders for distinct temporary files; keep them outside the checkout. See [the operator guide](../GUIDE.md) for full commands and input isolation.

| Operation | Input / key options | Exit | Result |
| --- | --- | ---: | --- |
| Alpha validation | `validate_ckm.py ckm-2.0.0-alpha --require-ledger governance/UFD_Decisions_Ledger.yaml -o <alpha.json>` | 0 | 57 objects PASS |
| Committed E2E | `run_e2e.py --ckm ckm-staging --release-base ckm-2.0.0-alpha --ledger governance/UFD_Decisions_Ledger.yaml --migration-report reports/migration_report.json --baseline-dir generated/baseline --out-summary <committed.json>` | 0 | 5/5 gates PASS, coverage 33/45 (12 gap) |
| Diagnostic migration | `migrate_ckm.py --mode diagnostic --legacy legacy/UAGF-002_v1.0_source.md --manifest manifest.yaml --batch-b batch-b --out <fresh> --report <fresh-report.json>` | 0 | Mechanical replay created in isolated directory; not approved |
| Fresh E2E | same E2E runner/ledger/base/baselines with `--ckm <fresh> --migration-report <fresh-report.json> --out-summary <fresh-e2e.json>` | 1 | 4/5 gates PASS; undeclared render differences FAIL (64 JSON-LD lines from 32 status changes) |
| Object reconciliation | `reconcile_ckm.py --candidate <fresh> --json-out <reconciliation.json> --markdown-out <reconciliation.md>` | 1 | 148 changed fields/33 modified objects, all unapproved |
| Authorized migration | same migration inputs with `--mode authorized --out <separate-authorized-destination> --report <authorized.json>` | 1 | Blocked due to unapproved object differences; output candidate absent |
| Review | `review_bc.py` | 0 | 90 pending edge occurrences and 148 pending fields |

The complete source queue is generated from the fresh review output, with no changes to the Alpha, CKM, historical manifest, source records, baseline, or ledger. The new review code is deliberately scoped to the same reviewed comparison and refuses reuse after a change in evidence. Technical reproduction is not institutional release approval.
