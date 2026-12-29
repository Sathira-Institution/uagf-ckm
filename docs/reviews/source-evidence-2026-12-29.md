# UAGF Block B/C — source and individual decision register (review only)

**Status:** non-authoritative, all source mappings pending, institutional release blocked.  
**Reviewed baseline:** `40ee311c80a2bfa01d53dbee85e6f7a7ececa67a` (existing PR #17). The 29 December source observations below supplement [the Block B/C review](block-bc-2026-12-29.md). They are not new ledger entries, verified mappings, legal advice, or approved canonical field changes.

## Generate the queue

From a disposable checkout with the repository dependencies installed:

```sh
set -o pipefail
python review_bc.py | python review_source_register.py > /tmp/uagf-source-register.json
python -m pytest -q tests/test_review_source_register.py
```

The existing review performs its mechanical replay into a temporary directory. The added reader consumes that report on stdin and emits JSON to stdout; it cannot write a candidate, alter the repository, accept source mappings, or clear the reconciliation failure. Keep the output outside the checkout. A successful generation means inventory and data-shape checks passed, not that any mapping or decision passed.

The reader pins the complete ordered 90-occurrence source inventory and sorted 148 typed field differences using separate SHA-256 fingerprints. It rejects stale input, changed verification or decision state, and an unblocked/reclassified release. Fingerprints identify the data used for this review, not the authenticity of an instrument. Each source row has a unique record path and zero-based JSON pointer, observed locator/version, official instrument URL, applicability caution and review state. Each field decision row preserves typed before/after and recorded decision references. No unapproved field is suppressed.

## Source review status

| State | Occurrences | Meaning |
| --- | ---: | --- |
| Partial support | 6 | Source text observed; proposed mapping scope still needs independent review. |
| Locator mismatch | 3 | Existing pointer conflicts with or does not establish the asserted concept. |
| Candidate missing locator | 2 | Proposed locator for a currently missing one; not accepted. |
| Candidate edition | 1 | Edition hypothesis, still no specific locator. |
| Licensed text required | 27 | ISO/IEC 42001:2023 public catalogue only; exact normative clauses not read. |
| Historical edition required | 5 | OECD/LEGAL/0449 was adopted in 2019 and amended in 2024. Isolate the 2019 text rather than silently substituting the current instrument. |
| Edition required | 1 | C2PA specification edition unresolved. |
| Not reviewed | 45 | Inventory only; no source-text finding. |
| **Total** | **90** | **All 90 edge verification fields and referenced-source verification fields remain pending.** |

There remain 22 missing locators and two unresolved version occurrences (UNESCO and C2PA). The official instrument identity links are not proof of historical edition or mapping. Reading a source is distinct from establishing the relation, its jurisdiction, the responsible actor, applicability and exceptions. Never treat a voluntary framework or recommendation as law, nor a standard's catalogue as evidence of the normative clause.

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

The earlier raw comparison remains 148 changed fields in 33 objects, 94 protected, 44 source metadata, 10 substantive. The fresh JSON-LD E2E remains 64 diff lines (32 status replacements), not 148 lines. These are different measurements. Source register findings do not change either result or permit institutional release.
