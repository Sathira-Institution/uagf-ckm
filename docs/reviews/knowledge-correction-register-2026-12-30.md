# Knowledge Accuracy & Public Readiness — substantive correction register (review only)

**Institutional release BLOCKED. No Canon, schema, historical snapshot, lifecycle, source verification, signature, or ratification change.** This record supersedes no historical material or FD-01–04. It supplements the merged [accuracy disposition dossier](accuracy-gate-2026-12-30.md), [human-review queue](fd-2026-12-30-human-review-queue.json), and [Founder decision record](fd-2026-12-30-decision-record.md).

The [machine-readable correction register](knowledge-correction-register-2026-12-30.json) contains exact typed historic values, individual proposed dispositions, observations and candidate remedies. It is a review export, not a new CKM knowledge object, schema or public runtime dependency. Exact JSON file SHA-256: `9a65fe464e85a4201e113cfd0f8b0de054744bbcbe6054906db32b462bb50112`.

## Bound corpus and review categories

Pinned Explorer Alpha snapshot `38c1c20372c020e31137cefdb7e6bdb1d361a7e5`; main review checkout `d3a68632be35febd242834411042763007fbb935`. Directly re-read 33 requirement files, seven reference files and eleven domains from the pinned snapshot. Prior #20 requirement/reference blob identity matched 40/40. Main comparison has zero changed files under Alpha; independently checked Alpha tree `0857314407344941dceda100073d1d318a9e5289` at both revisions. Preserved exact prior requirement/occurrence data digests and ordered edge-inventory fingerprint:

- requirement SHA-256 `ad589a8e7b8c744522241997c5084262435182f8ad25e167ee7b0bd15a4676fd`
- occurrence SHA-256 `400aa2b01b16ebd0fa5de4c711dcf46782180ccaf6d8d1b4b1af11de81781fea`
- source inventory SHA-256 `46d9455f87640a6d6b0d2c92215badb6fa3042f5dbb0bc3aaf0ed83c31ea55fe`

Five exact categories from the Completion Program: **1. Evidence-supported within stated scope; 2. Partial support; 3. Incorrect or conflicting; 4. Evidence unavailable; 5. Requires independent human judgment.** Category 1 applies only to the narrow identified source proposition/identity, not the whole requirement, relation, conformance, legal applicability or ratification. Categories 2–5 cannot be presented as fully verified. Each mapping and source-fact classification is independent of the other.

| Review dimension | Count | Categories / outcome |
|---|---:|---|
| Historical UGR statements | 33 | C2 31; C3 2 (UGR-27 incomplete definition and UGR-36 unsupported universal minimum as legal proposition). |
| Historical applicability scopes | 33 | C2 27; C5 6 (ambiguous or actor/condition-dependent scopes requiring decision). |
| Historical expected evidence and implementation guidance | 33 + 33 | C5 each; exact example/control values and specific limitations, not source-mandated evidence or proven outcomes. |
| Historical source occurrence relations | 90 | C2 55, C3 6, C4 28, C5 1; **no fully verified relation**. |
| Narrow original-source observations | 62 | C1 for only the identified factual proposition, reused from prior actual original-text inspection, not accepted mappings. Each row specifies locator, supported fact, unsupported relation, actor/scope/exception and next review action. |
| Exact intended source text unavailable | 28 | 27 ISO normative clause occurrences; one C2PA exact edition/locator unresolved. |
| Historical REF identity | 7 | C1 5 (identified instrument edition/identity; ISO catalogue identity only), C5 2 unresolved versions. |
| Historical domains | 11 | C5 prospective disposition. Ten exact §8 description candidates source-evidence-supported within FD-02, eleventh DOM-FAIRNESS separately preserved under FD-03. |

The 22 absent historical locators overlap the 90 occurrences: 20 candidate locator leads driven by original text, one UNESCO edition+locator, one C2PA unresolved. No independent human reviewer assigned or completed; **90/90 remain pending**, not 90 verified.

## P0 actual correction proposals (44, all unapproved)

The JSON includes exact before and after typed values and source locators, scope limitations, rationale and presentation. Count includes 11 P0 targeted proposals, 10 FD-02 domain concern text candidates, 20 previously missing locator candidates, and three paired UNESCO version/locator candidates. No automatic field application, deletion, scope or release authority follows.

### UGR-36 — historical five years must not be presented as a legal minimum

[Original EU AI Act, Article 19(1)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32024R1689#page=64) concerns high-risk provider automatically generated logs under their control; purpose-appropriate retention at least six months unless other applicable Union/national law provides otherwise. Article 26(6) separately concerns covered deployers; Article 12 concerns logging. [Original Thai PDPA §23(3)](https://www.dit.go.th/media/csfpmuih/20260910153851_8894.pdf#page=11) concerns notice of retention duration/expected period, not a five-year duty. ISO normative text not inspected. **Neither five years nor six months can be a universal minimum inferred from these sources.** Sector law or explicitly justified organization policy may differ; assess applicable retention/erasure requirements.

COR-001 exact statement candidate removes unsupported general duration and separates defined risk/purpose-based retention and applicable legal obligation; preserves tamper-evident integrity/retrieval/replay as UAGF design. This is a proposed normative edit requiring separate scoped Founder decision, not a correction already applied.

Safe learning explanation (synthetic, no outcome claim): “An organization may define a retention policy for a hypothetical AI log. The applicable legal period depends on the system, actor and law. A record of the policy alone does not prove compliance or actual retrieval.”

### UGR-27 — definition, actor and disclosure separate

[2024 Official Journal Article 3](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=50): item 60 concerns deepfake definition; item 66 concerns general-purpose AI system. Article 50(4) is the separate deployer disclosure duty; Article 50(5) concerns information presentation. The historical statement omits objects, places, entities and false-appearance criterion; its “generate or distribute” scope is broader than the cited specific deployer duty. COR-002 exact wrong locator candidate 3(60) instead of 3(66); COR-003 statement and COR-004 scope candidates explicitly separate covered actor, content and exceptions.

**Candidate deepfake learning profile (noncanonical explanation):**

- AI-generated or altered image, sound or video content.
- Resembles existing person, object, place, entity or event; non-binding interpretive guidance also discusses subjects that could plausibly exist.
- False appearance of authenticity or truthfulness; resemblance alone is insufficient. Context and foreseeable audience matter; objective assessment not proof of malicious intent.
- Covered deployer using AI to generate/manipulate qualifying content: separate disclosure. Distinguish provider machine-readable marking in Article 50(2). Purely personal non-professional use, territorial/actor scope, law-authorized criminal-offence exception, and lighter disclosure treatment for evidently creative/artistic/satirical/fictional work require separate assessment; creative work is not a blanket exemption. Accessibility, distinguishability and first exposure are relevant.
- This profile is a proposed educational explanation, not a legal test verdict or approved CKM object. Synthetic examples must be marked illustrative.

**New candidate source, not part of historical 90:** European Commission Guidelines, Official Journal C/2026/6005, publication **12 November 2026**, [official PDF p1](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AC_202606005#page=1). ¶5 explicitly non-binding, definitive interpretation reserved to CJEU. §6.1.1 ¶113–116 pp29–31 explains deepfake criteria; §6.1.2 ¶117 pp31–32 separates human-perceivable disclosure from embedded machine marks; §6.1.3 ¶119–124 pp32–34 discusses adjusted creative-work disclosure; §6.1.4 ¶125 p34 crime-related exception; §7 pp39–40 applicable disclosure presentation. Candidate recorded separately, no source record or historical mapping minted. Earlier July 2026 Commission guidance page is not the formal November OJ publication.

### Other mismatch and broad statement remedies

- UGR-60 Article 10 is not general lawful personal-data basis; [Article 10(5)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AL_202401689#page=58) narrow high-risk provider special-category bias processing conditions. Separate [GDPR Article 6](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) candidate lead only if applicable. 
- Thai §23 four distinct mismatches: UGR-20 data quality, UGR-22 classification, UGR-62 DPIA, UGR-64 PIA. Notice is not these duties. §35 personal-data accuracy and §26 sensitive-data rules are narrower research leads, not universal AI dataset quality/classification; GDPR Article 35 is EU risk-triggered DPIA lead, not Thai law. No alternative Thai binding source establishing the complete duties verified. Five mismatch relation proposals (including UGR-60) show hypothetical future *support-set* quarantine before/after, **not deleting any historical edge or proposing an automatic array edit**.
- UGR-26 historical “Label all synthetic content” guidance: COR-005 distinguishes provider marking and specific deployer disclosure with scope, feasibility and exceptions. C2PA technical provenance not universal human-readable labeling. 
- UGR-35 COR-006 candidate material event logging by purpose/risk/application and privacy, not exhaustive rationale/input/output logs for all systems. 
- Remaining broad historical statements/scopes and illustrative evidence/guidance retain exact original records; machine review gives per-UGR caveats, source supported parts, unsupported scope and review criteria. Preserve rather than silently rewrite; source-backed changes require individual approval.

## P1 evidence access and human review

ISO/IEC 42001:2023 edition 1 December 2023 official [ISO catalogue](https://www.iso.org/standard/42001) and [IEC store](https://webstore.iec.ch/en/publication/90574) identify the instrument; they do not establish normative clause inspection. [Thai TISI มตช.42001-2567 catalogue](https://service.tisi.go.th/license/web/index.php?ifdr=159&r=site/viewnac) lists ISO/IEC 42001:2023 as foreign standard; verify exact equivalence and licence. Lawful routes: existing entitled institutional subscription or reviewer with licensed access; licensed purchase only after approval; qualified reviewer returns permitted paraphrase and exact locator/scope under license. No purchase/contact or redistribution; 27 exact normative clause occurrences remain C4.

C2PA historical edge UGR-26/1 unversioned, locator absent. Official [2.3](https://spec.c2pa.org/specifications/specifications/2.3/specs/C2PA_Specification.html), December 2025 and [2.4](https://spec.c2pa.org/specifications/specifications/2.4/specs/C2PA_Specification.html), April 2026, both predate June 2026 UGR. §18.15.4.5 digital source metadata and §18.15.4.7 example 8 are candidate technical leads. Neither establishes the intended historical edition; no selection. UNESCO [2021 adoption](https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence) 23 November and paragraph 38: conditional paired REF+edge version and locator proposals only; no automatic closure or replacement.

Every human reviewer must independently establish exact historical/current edition, source locator, actor, conditions/exception, applicable jurisdiction, supported and unsupported parts, relation judgment, evidence link/digest, actual reviewer identity/date and competence. Assign by Founder. Do not treat assistant review as independent human verification. FD-03 (DOM-FAIRNESS) and FD-04 (UGR-52) retain published snapshot and independent proposed draft separately. UGR-52 conformance escalation still not approved. FD-02 source digest acceptance does not approve 50 fields.

## Publication gate and reproducibility

Allow only procedural/metadataset facts verified against exact snapshot (counts, historical/pending status), clearly illustrative synthetic examples with no actual outcome or certification claim, and separately identified narrow source observations that do not upgrade the mapping. Withhold Category 2–5 as fully verified and all historical unsupported current legal or equivalence claims. Do not promote wrong/missing locators or inaccessible normative text as support. If exact keyed disposition cannot be bound to historical snapshot and occurrence, generic pending/not-verified notice fails closed; no new schema/knowledge object or hidden rewrite.

Primary review validation: direct exact typed historical before checks all 44 candidate proposals, unique ID+field 44; 33/33 statements/scopes/evidence/guidance, 90/90 edge identity/version/locator/pending, 7 REF identity and 11 domain files. Independent root at d3a68632 reran Alpha 57/57 and committed E2E 5/5; fresh E2E 64 JSON-LD lines, reconciliation 148 unapproved fields/33 objects, authorized exit1 no output, institutional BLOCKED. See previous review instructions for exact command and fingerprint: `set -o pipefail; python review_bc.py | python review_source_register.py` on isolated temp destination. Technical integrity and inventory completeness are not accuracy/authority verification.

No proposal applied. No new source mapping approved. 12 inactive Batch B requirements remain unactivated. Public readiness remains separate from accuracy/legal review completion.

## Work Order — individual assessment of the 44 proposed changes

The [44-proposal assessment](knowledge-correction-assessment-2026-12-30.json) is an overlay on the original correction register at `becce255ef0bec1e97625e9c4344b991c75eb4ce`, not a replacement of its before/after values. All 44 IDs, fields, typed values and source scopes were compared exactly; each row has one requested classification, evidence and limitation, bilingual explanatory scope, recommended individual Founder action and proposed reviewer role. The 90 mapping classification remains separate.

| Proposal classification | Count | IDs / disposition |
|---|---:|---|
| Supported by primary evidence | 11 | COR-002 exact locator (definition only); COR-012–021 exact ten historical Foundations concern descriptions, independently re-read on the accepted PDF digest. No mutation approval. |
| Partially supported | 26 | COR-001, 003–006; COR-022–041 candidate contextual locators; COR-044 UNESCO paragraph 38 candidate. Scope/role and normative wording decisions remain open. |
| Incorrect or misleading | 0 | No new candidate treated as a proven wrong proposition in its explicitly limited proposal scope; historical six locator errors and broad claims remain warnings. |
| Insufficient evidence | 0 | All 44 proposals have some identified source or historical evidence; exact missing ISO/C2PA evidence remains unavailable outside this proposal list. |
| Requires independent human review | 7 | COR-007–011 future relation quarantine, not physical deletion; COR-042–043 intended edition/version convention. |
| **Total** | **44** | **0 approved, 0 human reviews, no verification promotions.** |

Priority decision notes:
- COR-001: removal of unsupported universal five-year legal minimum is justified; replacement wording still includes UAGF control design. Original EU AI Act Article 19(1)/26(6) limited covered actor/logs under control and other-law exceptions; do not replace five years with universal six months. Keep legal duty separate from internal risk-based retention policy.
- COR-002: narrow Art3(60) vs 3(66) locator correction primary-supported. COR-003 candidate wording **imitates** could narrow or imply intentional imitation; recommend use of **resembles** and false appearance to a person, without requiring subjective intent. No change was applied to its original proposal. COR-004 actor scope and exclusions must remain explicit. The non-binding Commission guidance OJ C/2026/6005 (12 Nov 2026) is a separate candidate interpretive source, not historical law.
- COR-007–011: primary evidence supports the negative conclusion that the cited clauses do not establish the asserted general duties. Human reviewer must resolve future support relation representation/authority. The typed absent after is explicitly hypothetical support-set omission, not a canonical deletion script; retain all historical edges and pending status.
- COR-022–041: re-read original NIST AI RMF 1.0 and OECD 2019 sections. Exact relevant sections and corrected multi-page links are given per proposal. Voluntary related risk/trustworthiness context does not establish complete legal or normative equivalence to the UGR. For example MAP2.3/4.1 are limited data-selection/component-risk documentation, not end-to-end lineage, and MANAGE2.4 is disengagement/deactivation rather than a verified rollback guarantee.
- COR-042–044: UNESCO official adoption date and paragraph 38 context-sensitive AI disclosure confirmed, but adoption-date-as-version convention and intended historical edition need separate paired decision. C2PA remains unversioned and 27 licensed ISO normative clauses remain unavailable. Root separately searched authorized Library/Drive metadata/content: no exact normative ISO copy or intended historical C2PA edition found; catalogue and alternative public editions do not close gaps. No purchase/contact.
- The Thai notes are assistant-authored explanatory scope summaries, not certified translations or Thai normative after values. Preserve role, modality, conditions/exceptions, no universal claim. Exact identifiers remain language-neutral. No public teaching content should imply any candidate is approved or law; even primary-supported locator/domain text is a scoped evidence finding only. Synthetic examples and procedural facts are allowed only with explicit no outcome/verification claim.

Official primary original NIST/OECD/UNESCO/Thai Gazette texts were read in this pass; original 2024 EUR-Lex and 2026 Commission OJ indexed primary text corroborated prior direct source inspection (some direct links returned a JavaScript verification barrier). Independently verified accepted Foundations PDF digest and exact text 10/10 through the root. No professional legal verification, third-party independent human review, ratification, Canon mutation or publication approval. The 148-field migration failure, FD-03/04 Option A and all 90 pending mappings remain unchanged.
