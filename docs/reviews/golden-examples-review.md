# WP-04: five Golden Example review packs (Draft only)

**Not a new Canon object, publication, verified mapping or legal determination. Institutional release BLOCKED.** These are review-ready examples, not fully verified gold-standard requirements.

Main inspection `d3a68632be35febd242834411042763007fbb935`; pinned historical Alpha `38c1c20372c020e31137cefdb7e6bdb1d361a7e5`; correction register and 44-proposal assessment from [Draft #22](https://github.com/Sathira-Institution/uagf-ckm/pull/22) at `9c9df2900d4a0204e7f6610c9ad205a14a88e30a`. Exact five blobs matched main and pinned revisions; no written canonical update. 5/5 reviewed, 0/5 fully verified, 5/5 partially supported statements, four include unavailable ISO evidence. 14/14 occurrences classified, 9 partial, 4 unavailable (ISO), 1 human judgment (UNESCO intended historical edition); all pending; zero independent human reviews and approvals. No new locator applied. Source inspection is bound to historical editions, not an as-of-today applicability opinion. Original NIST, OECD, UNESCO and Thai Gazette direct read; original EU OJ indexed primary excerpts corroborate prior review, but direct full-text URL showed JS challenge. ISO catalogue identity only; no normative text or purchase. Bilingual prose is scope-aligned explanatory paraphrase, not official translation or canonical replacement.

## How to read these packs

Compare historical wording, source occurrence, scoped explanation, evidence example and decision. Every example is synthetic and a proposed test plan, not actual tested control performance or compliance. Independent reviewers' identities and dates are absent. Founder may authorize candidate review, assign human reviewer and later vote on exact fields; not ratify from this packet. Source verification, correction application and release require distinct decisions.

## UGR-5 — AI Risk Management System

[Exact historical record](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-5.yaml) · Git blob `8b1a14df8fd4d4a8c053399478bea86b6328aae1` · status published historical, relation pending.

**Historical statement:** The organization must establish, implement, and maintain a risk management system for AI systems that identifies, analyzes, evaluates, treats, and monitors AI-related risks throughout the AI system lifecycle.

**Historical scope:** Organizations deploying high-risk AI systems; all organizations with AI systems

Statement: Partial support; scope: Requires independent human judgment. Not a verified legal equivalent.

### Scope and source evidence

Art9(1)–(4): documented continuous iterative lifecycle process, reasonably foreseeable risk, intended use/misuse and post-market evidence, risk treatment including acceptable residual risk. Scope limited to risks reasonably mitigable through design/development or adequate technical information; Art16(a) provider duty. Article 9(9) integrates existing sector risk management where applicable; Art9(8) considers under-18 and other vulnerable groups where appropriate. NIST January 2023 AI100-1 GOVERN broad organizational policy; MAP contextual identification, MEASURE evaluation, MANAGE prioritization/treatment (not GOVERN alone); voluntary and tailored, not identical EU duty. ISO Clause 6.1 unavailable. Historical all-organization and high-risk deployer text conflates actor scope.

- `/edges/derives_from/0` REF-EUAIA (European Parliament and Council of the European Union; historic edition 2024; locator Article 9): **Partial support**. [Primary source](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=56) Article 9(1)-(4). High-risk providers must apply a lifecycle risk management process covering foreseeable risk and treatment. Covered high-risk systems; risks reasonably mitigable by design or technical information. Keep contextual statutory limits; broader organization-wide control remains separate policy relation.
- `/edges/derives_from/1` REF-ISO42001 (International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC); historic edition 2023; locator Clause 6.1): **Evidence unavailable**. [Instrument identity only](https://www.iso.org/standard/42001) Exact normative text unavailable. No substantive original clause reviewed. No substantive scope or exceptions assessed; source-text evidence unavailable. Acquire an authorized ISO/IEC 42001:2023 normative copy; inspect the recorded clause and independently assess a specific relation.
- `/edges/derives_from/2` REF-NIST-AIRMF (National Institute of Standards and Technology (NIST); historic edition 1.0; locator Govern Function): **Partial support**. [Primary source](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf#page=27) GOVERN 1.1-1.5 plus MAP/MEASURE/MANAGE. Governance establishes risk processes; mapping, evaluation and treatment require the other functions. Voluntary AI RMF; all functions selected based on context. Refine broad locator and distinguish framework guidance from statutory duty.

### Bilingual candidate explanation (not approved)
EN: The original EU Article 9 requires a risk management process for covered high-risk AI systems, not every organization. NIST AI RMF 1.0 offers voluntary risk-management outcomes. Organization-wide assessment and monitoring frequency are proposed governance choices, not a universal statutory rule.

TH: มาตรา 9 ฉบับต้นฉบับกำหนดกระบวนการบริหารความเสี่ยงสำหรับระบบ AI ความเสี่ยงสูงที่เข้าข่าย ไม่ใช่ทุกองค์กร NIST AI RMF 1.0 เป็นกรอบผลลัพธ์โดยสมัครใจ การประเมินทั้งองค์กรและความถี่ติดตามเป็นทางเลือกในการกำกับดูแล ไม่ใช่กฎหมายสากล

### Evidence and practice
Historical expected evidence: Risk assessment methodology document, completed risk assessments, risk treatment plans, risk monitoring records, risk review meeting minutes

Historical guidance: Define AI risk assessment methodology; Conduct risk assessments for all AI systems; Document risk treatment plans; Monitor risks continuously; Review and update assessments regularly. These are UAGF control examples and require judgment, not a source-mandated checklist.

Synthetic case: Synthetic document classifier can route sensitive files wrongly. Record risk, affected people, treatment and owner; compare false-route rate under representative conditions before/after mock access restrictions. Residual risk acceptance must be explicit rather than inferred from a risk table.

Proposed evaluation: Check each hazard’s evidence, mitigation, test coverage, residual risk and accountable decision; confirm change-triggered review and intended misuse cases; a completed risk register proves process presence only.

### Decision requested
Clarify UAGF organization-wide core policy versus applicable EU high-risk provider duty; retain exact historical statement pending separate decision; authorize contextual NIST cross-function locator review and obtain licensed ISO 6.1.

Suggested reviewer competence: AI risk management specialist + EU AI law; identity unassigned, independent review not performed. Mutation and verification remain unauthorized.

## UGR-15 — Human Oversight for High-Risk AI

[Exact historical record](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-15.yaml) · Git blob `d6f0d549ce9ff2aa4f4db55e3d0264702007ae2e` · status published historical, relation pending.

**Historical statement:** High-risk AI systems must be designed and operated in a way that enables effective human oversight, including the ability for humans to intervene, override, or stop the system when necessary.

**Historical scope:** Organizations deploying high-risk AI systems

Statement: Partial support; scope: Partial support. Not a verified legal equivalent.

### Scope and source evidence

Article 14(1)–(4) provider design, risk/autonomy/context proportionality, understanding limitations and automation bias, interpreting outputs, ability to disregard/override/reverse and safely interrupt; Article 26(2) separately deployer assignment and support [OJ p68](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=68). Art14(5), Annex III 1(a) biometric identification two-person confirmation, with specific proportionality exception for law enforcement, migration, border control or asylum under applicable law. OECD C/MIN(2019)3/FINAL §1.2(b) voluntary context safeguards, not mandatory stop or universal manual approval. ISO Clause 8 wording not inspected. Historical intent's blanket prevention of full automation is broader than the specific sources.

- `/edges/derives_from/0` REF-EUAIA (European Parliament and Council of the European Union; historic edition 2024; locator Article 14): **Partial support**. [Primary source](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=61) Article 14(1)-(4), especially (4)(d)-(e). The article addresses effective human oversight, overriding output and interrupting a high-risk system safely. Not all consequential decisions require universal manual approval. EU high-risk oversight; provider design versus deployer assignment; risk-proportionate and special biometric cases. Refine locator and check the distinction between provider design and deployer oversight; separate UAGF evidence examples.
- `/edges/derives_from/1` REF-ISO42001 (International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC); historic edition 2023; locator Clause 8): **Evidence unavailable**. [Instrument identity only](https://www.iso.org/standard/42001) Exact normative text unavailable. No substantive original clause reviewed. No substantive scope or exceptions assessed; source-text evidence unavailable. Acquire an authorized ISO/IEC 42001:2023 normative copy; inspect the recorded clause and independently assess a specific relation.
- `/edges/derives_from/2` REF-OECD-AIP (Organisation for Economic Co-operation and Development (OECD) Council; historic edition 2019; locator absent): **Partial support**. [Primary source](https://one.oecd.org/document/C/MIN%282019%293/FINAL/en/pdf#page=4) 2019 §1.2(b). Human determination safeguards should be context-appropriate. OECD AI actors, respective roles and context; recommendation. Do not infer EU high-risk duty or generic stop control; use voluntary principle scope.

### Bilingual candidate explanation (not approved)
EN: For a covered high-risk system, review provider design for effective human oversight and deployer assignment of competent, trained and empowered people. Intervention, override and safe stop are risk- and context-dependent; this does not mean that every consequential decision universally requires prior human approval.

TH: สำหรับระบบ AI ความเสี่ยงสูงที่เข้าข่าย ให้แยกการออกแบบเพื่อการกำกับโดยมนุษย์ของผู้ให้บริการออกจากการแต่งตั้งผู้กำกับที่มีความสามารถ ผ่านการฝึกอบรม และมีอำนาจของผู้ใช้งาน การแทรกแซง ยกเลิกผล และหยุดอย่างปลอดภัยขึ้นอยู่กับความเสี่ยงและบริบท ไม่ใช่ข้อบังคับสากลว่าทุกการตัดสินใจสำคัญต้องได้รับอนุมัติล่วงหน้าจากมนุษย์

### Evidence and practice
Historical expected evidence: Human oversight design documentation, approval workflow definitions, human review logs, override records

Historical guidance: Identify decision points requiring human review; Define approval workflows; Assign responsible human authorities; Log all review decisions; Maintain audit trail. These are UAGF control examples and require judgment, not a source-mandated checklist.

Synthetic case: Synthetic benefits-screening system, with reviewer authorized to reject a recommendation; present an ambiguous case, force escalation, observe whether output can be overridden before final decision and record intervention time, action, and safe state. Approval forms alone do not prove effective intervention.

Proposed evaluation: Inspect role/competence records; run predeclared adverse output and no-response scenarios; verify omission, override and escalation fail safe; retain before/after output, timestamps, version and limitations; no actual results supplied.

### Decision requested
Retain historical text; approve only independent review of scoped provider/deployer interpretation and candidate OECD missing locator §1.2(b) (separate COR row), seek licensed Clause 8. Decide separately whether UAGF requires broader manual approval beyond legal duties.

Suggested reviewer competence: EU AI law + human factors and oversight engineer; identity unassigned, independent review not performed. Mutation and verification remain unauthorized.


### Priority handoff — UGR-15 (1 January 2027)

**Review only.** One candidate example for the *original 2024* EU regulation, not an applicability determination for current law or a verified UGR. Independent human review, Founder approval and ISO evidence remain outstanding. Preserve the historical record and all 14 pending occurrences across this pack.

#### Exact source checks for reviewer / จุดตรวจต้นฉบับ

The [original EU Official Journal PDF, CELEX 32024R1689](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689), EN, 144 pages, published 12 July 2024, was directly accessible for this supplement (HTML still returned a JavaScript challenge). The following facts were checked against the original text. Page numbers are one-based PDF and printed OJ pages. No byte hash was obtained or substituted for a manifest placeholder. Independently check these paraphrases before accepting them.

| ID | Narrow claim | Primary locator | Limit |
|---|---|---|---|
| HO-1 | Providers must ensure covered high-risk AI enables effective oversight. Measures depend on risk, autonomy and context, and may be provider-built and/or identified for deployer implementation. | [Art.14(1)–(3), p.60](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=60); [Art.16(a), p.62](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=62) | Establish classification, territorial scope and applicable edition separately. |
| HO-2 | Appropriate, proportionate capabilities include understanding limitations, monitoring, recognizing automation bias, interpreting outputs, rejecting/reversing outputs and intervening or stopping safely. | [Art.14(4)(a)–(c), p.60](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=60); [(d)–(e), p.61](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=61) | No universal UI, timing or manual approval rule. |
| HO-3 | The deployer assigns people with adequate competence, training, authority and support. | [Art.26(1)–(3), pp.67–68](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=68) | Distinct from provider design duty. |
| HO-4 | Separate two-person confirmation applies to identification results of Annex III 1(a) systems, with the specified disproportionality exception under Union/national law for law enforcement, migration, border control or asylum. | [Art.14(5), p.61](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=61) | Special case, outside this example; no blanket rule. |
| HO-5 | The 2019 OECD recommendation encourages context-appropriate safeguards, including human determination, by AI actors according to their roles. | [C/MIN(2019)3/FINAL, §1.2(b), p.4](https://one.oecd.org/document/C/MIN%282019%293/FINAL/en/pdf#page=4) (adopted 22 May 2019) | Voluntary recommendation, not equivalent to a statutory stop obligation. |

**Candidate explanation / ข้อความเพื่อทบทวน** (not a replacement of historical wording)

EN: Under the original 2024 EU AI Act, covered high-risk systems must enable effective human oversight. Providers identify proportionate safeguards; deployers assign competent, trained and empowered people with support. Where appropriate, people can disregard or override outputs and intervene or stop safely. Not every decision requires manual approval.

TH: ตาม EU AI Act ฉบับต้นฉบับปี 2024 ระบบ AI ความเสี่ยงสูงที่เข้าข่ายต้องรองรับการกำกับโดยมนุษย์อย่างมีประสิทธิผล ผู้ให้บริการระบุมาตรการที่ได้สัดส่วนกับความเสี่ยง ระดับความเป็นอิสระ และบริบท ส่วนผู้ใช้งานระบบแต่งตั้งบุคคลที่มีความสามารถ ผ่านการฝึกอบรม มีอำนาจ และได้รับการสนับสนุน เมื่อเหมาะสม บุคคลนั้นสามารถไม่ใช้หรือเปลี่ยนผลลัพธ์ แทรกแซง หรือหยุดระบบได้อย่างปลอดภัย ไม่ใช่กฎว่ามนุษย์ต้องอนุมัติทุกการตัดสินใจในทุกกรณี

#### One worked example / ตัวอย่างสมมติ

Assume a fictitious benefits-screening AI is high-risk and in scope solely for this exercise. Recommendation R-01 might wrongly deny a benefit. The provider designs a review/override mechanism and safe stop. The deployer assigns an empowered, trained reviewer. The organization chooses to hold ambiguous recommendations before final dispatch: this is a **local illustrative control**, not a universal statutory rule.

| Layer | Example | Evidence to request |
|---|---|---|
| Requirement | Effective human oversight (HO-1–3) | Scope and risk decision |
| Control | Reviewer can reject a recommendation, halt processing safely, and hold a case if no reviewer responds | System/version-specific design and instructions; reviewer role, competence, authority and support |
| Evidence | Test result tied to the chosen control | Same recommendation ID, system version, relevant events, observed outcome and test conditions |

**Fictional records only** (not observed results, real human feedback, or compliance proof):

| Evidence presented | What it can establish for this example |
|---|---|
| R-01 override request precedes effective HOLD; no dispatch within the declared observation window; same version and ID | Supports this one limited test if evidence is authentic and complete. |
| R-01 override requested; no effect or final-state evidence | Insufficient evidence of effective intervention. |
| Override observed for R-02, offered as proof for R-01 | Wrong case; insufficient for R-01. |
| R-01 dispatched before override took effect despite signed approval form | Fails the chosen hold-before-dispatch policy. |

Actual test coverage needs adverse cases, authorized and unauthorized roles, no-response scenarios, causal event ordering and residual-risk assessment. Not executed here. No private data or real AI system.

#### Unresolved edges and human review / สิ่งที่ยังต้องตรวจ

- `/edges/derives_from/0` REF-EUAIA 2024, recorded Article 14: remains pending. Art.26 is contextual evidence, not a locator edit.
- `/edges/derives_from/1` REF-ISO42001 2023, recorded Clause 8: exact normative text unavailable. [ISO catalogue](https://www.iso.org/standard/42001) confirms identity only. Obtain permitted human access and review before any disposition; no license purchase, contact, AI ingestion or reproduction of protected text here.
- `/edges/derives_from/2` REF-OECD-AIP 2019, recorded locator absent: [COR-025](https://github.com/Sathira-Institution/uagf-ckm/blob/9c9df2900d4a0204e7f6610c9ad205a14a88e30a/docs/reviews/knowledge-correction-assessment-2026-12-30.json) proposes 2019 §1.2(b); not applied. Assess locator and substantive mapping separately.
- C2PA is not a recorded source for any of these five requirements. No new C2PA mapping needed. The other four packs retain their existing findings and gaps.

**Return record for independent human reviewers** (EU AI law + oversight/human-factors competence; licensed ISO reviewer separately as needed; reviewer(s) not yet assigned). Confirm independence; document conflicts and evidence limitations. Return permitted reasoning/references, not restricted source text.

- Identity/competence, date, independence/conflict statement: ______
- Exact reviewed PR #23 SHA/tree; source edition/page for each HO-1–5: ______
- HO-1 / HO-2 / HO-3 / HO-4 / HO-5, each: Supported / Needs correction / Insufficient evidence, with reason: ______
- Bilingual scope/role equivalence and example distinction between requirement, control and evidence: ______
- ISO authorized review result or unavailable; COR-025 locator vs substantive support separately: ______
- Recommendation: [ ] accept only scoped educational wording for Founder decision; [ ] revise/re-review; [ ] defer.

**Founder decisions:** authorize independent review scope and assign reviewers; confirm permitted ISO access/cost/usage rights before acquisition; after human reviews, decide exact wording and COR-025 separately. Any future reviewed-alpha status requires approved definition, complete evidence within scope, real human review and explicit approval. No status promotion now. **0/5 fully verified; 0 independent human reviews; 14/14 source occurrences pending; institutional release BLOCKED.** No Canon mutation, merge or publication authorized.

## UGR-25 — AI System Disclosure

[Exact historical record](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-25.yaml) · Git blob `d39dd2cef728e5310e38fe9cbc12829a79a65634` · status published historical, relation pending.

**Historical statement:** Users must be informed when they are interacting with an AI system, including the nature and purpose of the system, in a clear and understandable manner.

**Historical scope:** All organizations with user-facing AI systems

Statement: Partial support; scope: Partial support. Not a verified legal equivalent.

### Scope and source evidence

Art50(1) direct interaction with natural persons, obviousness to a reasonably informed/observant/circumspect person in context; legally authorized detect/prevent/investigate/prosecute crime exception subject to third-party rights safeguards, except systems available for public crime reporting. Art50(5) first interaction/exposure and accessibility; separate synthetic content/provider marking and deployer disclosure in Art50(2)–(4). OECD 2019 §1.3 contextual responsible disclosure and awareness of AI interaction. UNESCO recommendation 23 Nov 2021 ¶38 contextual timely disclosure of AI-assisted products/services and balancing privacy/safety/security; historical edition unversioned, candidate version/locator requires separate COR042–044 decision. Commission OJ C/2026/6005 § on interaction notice and §7 nonbinding candidate guidance only [p12](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AC_202606005#page=12).

- `/edges/derives_from/0` REF-EUAIA (European Parliament and Council of the European Union; historic edition 2024; locator Article 50): **Partial support**. [Primary source](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=82) Article 50(1). Directly interacting AI must inform natural persons, subject to obviousness and specified crime-related exception. Provider of AI intended to interact with natural persons, with express exceptions. Narrow direct-interaction requirement; distinguish general system-purpose transparency guidance from statutory wording.
- `/edges/derives_from/1` REF-OECD-AIP (Organisation for Economic Co-operation and Development (OECD) Council; historic edition 2019; locator absent): **Partial support**. [Primary source](https://one.oecd.org/document/C/MIN%282019%293/FINAL/en/pdf#page=4) 2019 §1.3. Responsible disclosure and information on interactions with AI are recommended, context-sensitive. OECD AI actors and stakeholders; recommendation. Distinguish transparency principle from specific jurisdictional notice obligations.
- `/edges/derives_from/2` REF-UNESCO-RECOMMENDATION-ON (UNESCO General Conference; historic edition unversioned; locator absent): **Requires independent human judgment**. [Primary source](https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence) adoption 2021-11-23; paragraph 38. Official adoption is 23 November 2021; paragraph 38 addresses user disclosure of AI-assisted products/services, timely and context-sensitive. UNESCO recommendation for AI actors and Member States; policy guidance. Decide edition encoding institutionally; propose paired source/edge version plus exact paragraph separately. Not binding law.

### Bilingual candidate explanation (not approved)
EN: For AI intended to interact directly with natural persons, Article 50(1) places a disclosure design obligation on covered providers, subject to obviousness and specified crime-related exceptions. Article 50(5) sets timely clear, distinguishable and accessible presentation. A general explanation of purpose is good governance guidance but not automatically a statutory disclosure detail for every user-facing AI.

TH: สำหรับ AI ที่ตั้งใจโต้ตอบโดยตรงกับบุคคลธรรมดา มาตรา 50(1) กำหนดหน้าที่ด้านการออกแบบเพื่อแจ้งให้ทราบแก่ผู้ให้บริการที่เข้าข่าย มีข้อยกเว้นเมื่อบริบททำให้เห็นชัดและกรณีเกี่ยวกับอาชญากรรมที่กฎหมายอนุญาต มาตรา 50(5) กำหนดให้แจ้งอย่างชัดเจน แยกแยะได้ ทันเวลา และเข้าถึงได้ การอธิบายวัตถุประสงค์โดยทั่วไปเป็นแนวกำกับดูแลที่ดี แต่ไม่ใช่รายละเอียดที่กฎหมายกำหนดอัตโนมัติสำหรับทุกระบบที่ผู้ใช้พบ

### Evidence and practice
Historical expected evidence: Disclosure mechanism implementation records, user awareness verification, disclosure policy documents

Historical guidance: Identify all user-facing AI systems; Design disclosure mechanisms; Implement disclosures; Verify user awareness; Monitor compliance. These are UAGF control examples and require judgment, not a source-mandated checklist.

Synthetic case: Synthetic support chat shows ‘You are chatting with AI’ before the first message, with a plain explanation of purpose and human escalation. Test first-use, screen reader, small screen, language switching and whether the user identifies AI interaction; do not claim actual compliance.

Proposed evaluation: Capture first-interaction state without relying on hidden help text; check visual and screen-reader distinction, user comprehension tasks, known context/exception review and policy-version traceability.

### Decision requested
Keep source edition uncertainty and all mappings pending; separately assess OECD §1.3 candidate locator and UNESCO paired version/locator proposals COR042–044, distinguish Art50 provider role from broad UAGF user notice.

Suggested reviewer competence: EU AI law + accessibility/UX research reviewer; identity unassigned, independent review not performed. Mutation and verification remain unauthorized.

## UGR-50 — AI System Security

[Exact historical record](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-50.yaml) · Git blob `d1eb2426b45a5e4926a659bc92ebf45481cc31ee` · status published historical, relation pending.

**Historical statement:** AI systems must be protected against unauthorized access, manipulation, and misuse through appropriate security controls, including access control, encryption, and monitoring.

**Historical scope:** All organizations with AI systems

Statement: Partial support; scope: Partial support. Not a verified legal equivalent.

### Scope and source evidence

Art15(1),(4),(5) covered high-risk system design maintained through lifecycle, resilience under errors/faults, risk-appropriate protection against unauthorized manipulation, where appropriate AI-specific poisoning/evasion/confidentiality threats. Art16(a) provider duty; context includes separate relevant sector/other cybersecurity law assessed independently. NIST AI RMF MEASURE2.7 evaluates and records security/resilience; MANAGE1.3 prioritizes actions to treat risks (not specific encryption schedule). ISO Annex A (Security) is broad, normative text unavailable; do not infer clause existence or content. UGR52 distinct FD04 untouched.

- `/edges/derives_from/0` REF-EUAIA (European Parliament and Council of the European Union; historic edition 2024; locator Article 15): **Partial support**. [Primary source](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng/pdf#page=61) Article 15(1),(4)-(5). Appropriate cybersecurity/resilience controls are risk-related, including AI-specific threats. High-risk systems; appropriate and risk-proportionate controls. Do not equate every test/control named in UGR with statutory encryption/access-control specification.
- `/edges/derives_from/1` REF-ISO42001 (International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC); historic edition 2023; locator Annex A (Security)): **Evidence unavailable**. [Instrument identity only](https://www.iso.org/standard/42001) Exact normative text unavailable. No substantive original clause reviewed. No substantive scope or exceptions assessed; source-text evidence unavailable. Acquire an authorized ISO/IEC 42001:2023 normative copy; inspect the recorded clause and independently assess a specific relation.
- `/edges/derives_from/2` REF-NIST-AIRMF (National Institute of Standards and Technology (NIST); historic edition 1.0; locator absent): **Partial support**. [Primary source](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf#page=35) MEASURE 2.7; MANAGE 1.3 separately. Security/resilience evaluation and risk treatment are related outcome areas. Voluntary and risk-based controls. Review particular access, encryption and monitoring controls as implementation choices.

### Bilingual candidate explanation (not approved)
EN: Covered high-risk AI systems under original EU Article 15 need appropriate cybersecurity and resilience throughout lifecycle. Access control, encryption, monitoring and test cadence are context-dependent controls chosen against assessed threats; there is no universal Article 15 technology checklist.

TH: ระบบ AI ความเสี่ยงสูงที่เข้าข่ายตามมาตรา 15 ฉบับต้นฉบับต้องมีความมั่นคงปลอดภัยไซเบอร์และความทนทานที่เหมาะสมตลอดวงจรชีวิต การควบคุมสิทธิ์ การเข้ารหัส การเฝ้าระวัง และความถี่การทดสอบเป็นมาตรการตามบริบทและภัยคุกคามที่ประเมิน ไม่ใช่รายการเทคโนโลยีบังคับสากลตามมาตรา 15

### Evidence and practice
Historical expected evidence: Security control implementation records, security assessment results, incident response records, monitoring logs

Historical guidance: Conduct security risk assessments; Implement security controls; Monitor security events; Test security regularly; Respond to incidents. These are UAGF control examples and require judgment, not a source-mandated checklist.

Synthetic case: Synthetic internal classifier has a mock unauthenticated request and changed model artifact. Observe whether authorization denies the request, checksum mismatch is detected, and alert reaches an accountable operator; preserve no real credentials or attacks. Encryption presence is not proof of confidentiality or control effectiveness.

Proposed evaluation: Define threat model and intended boundaries; verify representative authorization failures, integrity tampering in a sandbox, alerts and incident response chain, expected false positives and residual risk; note out-of-scope threats.

### Decision requested
Review documented controls as UAGF choices, not universally mandatory technology; assess missing NIST locator MEASURE2.7 plus MANAGE1.3 separately; procure licensed ISO via approved route only and resolve exact Annex A locator; FD04 unchanged.

Suggested reviewer competence: AI security engineer + EU AI law; identity unassigned, independent review not performed. Mutation and verification remain unauthorized.

## UGR-61 — Data Subject Rights

[Exact historical record](https://github.com/Sathira-Institution/uagf-ckm/blob/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha/requirements/UGR-61.yaml) · Git blob `dc5eb6f52c62718561ce61e180deb755a481196a` · status published historical, relation pending.

**Historical statement:** The organization must support data subject rights in AI systems, including the right to access, correct, delete, restrict processing, object, and data portability, with documented procedures and response timelines.

**Historical scope:** Organizations processing personal data through AI systems

Statement: Partial support; scope: Partial support. Not a verified legal equivalent.

### Scope and source evidence

Official Gazette vol136 part69a 27 May 2019 [DIT hosted PDF pp17–20](https://www.dit.go.th/media/csfpmuih/20260910153851_8894.pdf#page=17), printed pp68–71. §30 access/copy/origin where no consent, refusal limited under statutory conditions incl harm to others' rights; non-refusable requests promptly within 30 days, subject to Committee rule/extension. §31 portability limited machine-readable automated data, consent or §24(3)/other prescribed grounds, technical feasibility, legal/public-interest conditions and protection of others. §32 objection grounds and exceptions differ; direct marketing treated separately. §33 erasure/destruction/anonymization triggered by no longer needed, withdrawn consent without another basis, specified objections or unlawfulness; exemptions include expression, specified research/public health, legal claims and legal duties. §34 restriction in defined circumstances such as accuracy verification, request in lieu of deletion, legal claims or objection assessment. §§35–36 controller data accuracy/currentness/completeness and correction request handling/refusal records. Thai §4 exclusions and §5 territorial scope matter; check current subordinate rules/sector law; §30 deadline cannot be generalized to other rights. ISO Annex A (Privacy) exact wording unresolved.

- `/edges/derives_from/0` REF-TH-PDPA (Kingdom of Thailand (2019 Royal Gazette; DIT is the hosting authority); historic edition 2019; locator Sections 30-36): **Partial support**. [Primary source](https://www.dit.go.th/media/csfpmuih/20260910153851_8894.pdf#page=17) Sections 30-36. These provisions include access, portability, objection, erasure, restriction and correction-related rights, subject to statutory details. Data subjects within the PDPA's applicable territorial and statutory scope; data controllers; each right has conditions and exceptions. No nationality limitation is inferred. Map right-by-right and applicable exceptions/time periods rather than general unconditional access.
- `/edges/derives_from/1` REF-ISO42001 (International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC); historic edition 2023; locator Annex A (Privacy)): **Evidence unavailable**. [Instrument identity only](https://www.iso.org/standard/42001) Exact normative text unavailable. No substantive original clause reviewed. No substantive scope or exceptions assessed; source-text evidence unavailable. Acquire an authorized ISO/IEC 42001:2023 normative copy; inspect the recorded clause and independently assess a specific relation.

### Bilingual candidate explanation (not approved)
EN: The original Thai PDPA provides separate data-subject rights with different triggers, exceptions, actors and deadlines. The data controller generally responds; AI use does not create an unconditional right to delete all model data, automatic portability or one universal deadline. Assess each request in its actual legal context. Applicability depends on territorial and statutory scope, not nationality alone.

TH: พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคลของไทยฉบับต้นฉบับกำหนดสิทธิแต่ละประเภทโดยมีเงื่อนไข ข้อยกเว้น ผู้มีหน้าที่และระยะเวลาต่างกัน โดยทั่วไปผู้ควบคุมข้อมูลเป็นผู้ตอบสนอง การใช้ AI ไม่ได้ทำให้เกิดสิทธิลบข้อมูลทั้งหมดในโมเดลโดยไม่มีเงื่อนไข สิทธิขอโอนข้อมูลโดยอัตโนมัติ หรือระยะเวลาตอบสากล ต้องพิจารณาคำขอแต่ละประเภทตามบริบทกฎหมายจริง การใช้บังคับขึ้นกับขอบเขตทางกฎหมายและอาณาเขต ไม่ใช่สัญชาติเพียงอย่างเดียว

### Evidence and practice
Historical expected evidence: Rights request procedures, request response records, response time monitoring, training records

Historical guidance: Map data subject rights to AI systems; Define response procedures; Implement request mechanisms; Train staff; Monitor response times. These are UAGF control examples and require judgment, not a source-mandated checklist.

Synthetic case: Synthetic person requests access and correction to a fake profile. Confirm identity safely, classify requests separately, invoke an access-reply timer only for the applicable hypothetical §30 rule, document any lawful refusal and check whether corrected values reach affected stores. An erasure request is not automatically proof of model unlearning.

Proposed evaluation: Use fake accounts/records for requests covering each right and exceptions; measure completion per right, record lawful basis/reason, data coverage and limitation, verify downstream use after correction/restriction; never expose another person's data. No actual subjects.

### Decision requested
Review each right with Thai data protection counsel and responsible controller, confirm current subordinate rules and deadlines; clarify ISO Annex A exact locator in licensed copy; preserve historical broad text pending individual decision.

Suggested reviewer competence: Thai PDPA lawyer + privacy/data subject rights engineer; identity unassigned, independent review not performed. Mutation and verification remain unauthorized.

## Gate decision

Keep every historical source occurrence and status. Permit only clearly labeled examples and narrow source facts if separately approved for a specific presentation; never call them verified UGRs or statutory advice. Prior #22 COR classifications and FD01–04 unchanged, including FD04 UGR52. Before calling a Golden Example fully verified, obtain exact missing ISO texts lawfully, resolve UNESCO edition/locator with an authorized decision, independently confirm source/actor/jurisdiction/scope/exceptions, test evidence against a real or correctly identified synthetic context, and obtain scoped approvals. Current result is review-ready, not publication-ready.

[Machine-readable review companion](golden-examples-review.json) contains the same historical values and 14 occurrences. It is not a CKM schema or runtime dependency.

## Phase 3 — applicability and actor checks (1 January 2027; review-only)

Reuses the five packs and the UGR-15 handoff above. Original English EU OJ 2024 text (CELEX 32024R1689, 144 pages; printed/PDF pages coincide) was directly checked for the following additional scope facts. No source hash, current-law applicability ruling, or historical mapping edit.

| Review target | Additional source fact | Consequence for review |
|---|---|---|
| UGR-15 first; also UGR-5 and UGR-50 | [Art.2(1)–(2), p.45](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=45): EU scope can reach third-country actors; Art.2(2) limits direct application to Art.6(1), 102–109 and 112 for Art.6(1) high-risk AI relating to Annex I Section B products; Art.57 is conditional on sector-law integration. | High-risk classification alone cannot establish direct application of Arts.9, 14 or 15. Assess sector law separately; do not infer a complete exemption from oversight or cybersecurity. |
| UGR-15 benefits example | [Art.6(1)–(4), pp.53–54](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=54); [Annex III 5(a), p.127](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=127). Listed benefit eligibility concerns essential public assistance evaluated by or for public authorities. Art.6(3) requires the no-significant-harm condition and a listed task condition for the Annex III derogation; profiling of natural persons overrides that derogation. Art.6(4) requires documented provider assessment and registration. | The worked example assumes scope, not proof that all benefits classifiers are high-risk. Establish intended purpose, authority, effect on decision, profiling, applicable law and records first. |
| UGR-5, UGR-15, UGR-50 | [Art.25(1), p.67](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=67) identifies situations in which another actor assumes provider obligations, including specified rebranding, substantial modification, or changed intended purpose resulting in high-risk classification. | Do not infer provider/deployer duty solely from who originally developed the model. Check actual role and facts. |
| UGR-5 | [Art.9(1)–(5), p.56](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=56): the residual-risk acceptability language is specifically paragraph **5**, not paragraphs 1–4. | Keep recorded locator Article 9; use (1)–(5) for the prior summary's claim that hazard-level and overall residual risk must be acceptable. The historical record remains unchanged. |
| UGR-25 | [Art.26(11), p.69](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=69) separately requires covered Annex III high-risk deployers making/assisting decisions about natural persons to inform those persons of the system use; law-enforcement use refers to Directive (EU) 2016/680 Art.13. [Art.50(1), p.82](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=82) instead addresses provider design for direct interaction, with exceptions. | A back-office benefits decision can involve notice under Art.26(11) without a chatbot or direct interaction. Neither provision automatically proves the other's applicability or a universal purpose-disclosure obligation. Art.26(11) is contextual evidence, not a new mapping proposal. |
| UGR-50 | [Art.15(4)–(5), p.61](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024R1689#page=61) distinguishes resilience and risk-appropriate cybersecurity. | Direct source reading corroborates prior review; no generic encryption/monitoring checklist inferred. |
| UGR-61 | Existing Thai PDPA §§30–36 review already separates rights, conditions, deadlines and territorial scope; no new primary-source finding here. | Retain prior gaps, including licensed ISO Annex A review and independent human judgment. |

**Practical UGR-15 review cue (candidate, Thai/English):** ก่อนตรวจหลักฐานการกำกับโดยมนุษย์ ให้ตรวจว่าระบบเข้าข่ายตามกฎหมายฉบับใด ผู้มีหน้าที่คือใคร และมีข้อยกเว้นหรือกฎหมายเฉพาะภาคส่วนหรือไม่ / Before judging oversight evidence, establish which legal edition and scope apply, the responsible actor, and any exception or sector-specific rule.

For the independent review form already provided, add this decision checkpoint: can the reviewer explain why Arts.9/14/15 apply directly in the example, or must the system classification, role or sector remain unresolved? For UGR-25, ask whether notice comes from a direct-interaction provider obligation, a separate decision-use deployer obligation, or both. Record the exact source, reasons and unresolved facts, not a legal compliance verdict. No new human test completed.

All 14 historical source occurrences remain pending; 0/5 fully verified, 0 independent human reviews. ISO exact normative text remains unavailable (4 occurrences); UNESCO intended edition judgment remains pending. No purchase/contact, Canon mutation, status promotion or release authorization.
