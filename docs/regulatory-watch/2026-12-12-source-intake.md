# Regulatory watch intake — 12 December 2026

**Research only · provisional mappings · not a source of UAGF authority.** This note
does not change the CKM, the source registry, evidence requirements, conformance
scoring, or public technical preview approval. It records a comparison against
`368ac15f76db33ee33fc2c44671863f79fa8283f`. Review scope is limited to source
identity, applicability and selected claims/principles, not equivalence.

## UK AI Security Institute: frontier AI technical best practices

The [issuer's announcement](https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices)
and [government notice](https://www.gov.uk/government/news/uk-drives-global-conversation-on-ai-safety-as-aisi-sets-out-best-practice)
link three voluntary drafts. Each PDF cover identifies it as version 1.0,
published for discussion on 10 December 2026; that is not a legal effective date.
The labels below are local note keys, not official document numbers. SHA-256
values identify the retrieved PDF bytes, not issuer signatures.

| Local key and official PDF | Pages and SHA-256 |
| --- | --- |
| AISI-MON — [Technical Best Practice for Monitoring of Frontier AI Systems](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e7d6b797ca98761b3_Technical_Best_Practice_for_Monitoring_of_Frontier_AI_Systems.pdf) | 54 pp. · `afec2d236c3f3b290e8962c7676b6ddb6b32ce1e1b3905700ceb9d0cb514ef4b` |
| AISI-RDA — [Technical Best Practice for Transparency into AI R&D Automation](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e77a06ee974ed4f01_Technical_Best_Practice_for_Transparency_into_AI_RD_Automation.pdf) | 16 pp. · `f0824e0ac2f0a03c919dc1fb4aab890e5f87430723b16712a9a7af32e28fff4a` |
| AISI-RISK — [Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e162c7ab68174a9b1_Technical_Best_Practice_for_Risk_Documentation_of_High_Stakes_Frontier_AI_Activities.pdf) | 23 pp. · `fe3b837717917a8ca077f5ef554fda81f3d6cdf56261f866ae2b9692f062b42d` |

| Scope and source locator | Provisional relationship | Candidate evidence / boundary |
| --- | --- | --- |
| AISI-MON, scope p. 4; Claims 4, 5, 6 and 9 (pp. 23, 31, 34, 46) | Partial overlap: [UGR-71](../../ckm-2.0.0-alpha/requirements/UGR-71.yaml) covers operational monitoring; [UGR-15](../../ckm-2.0.0-alpha/requirements/UGR-15.yaml) covers oversight; [UGR-17](../../ckm-2.0.0-alpha/requirements/UGR-17.yaml) covers intervention. | Compare coverage and missed events, human-review response and end-to-end intervention timing against a predeclared risk-based target. Keep independent assessment and scope limitations. A log or policy alone does not prove effectiveness. Do not generalize this internal frontier-development scope to all deployments. |
| AISI-RDA, scope p. 4; Principles 1–3 (pp. 9, 13, 15) | Risk-management relationship to [UGR-5](../../ckm-2.0.0-alpha/requirements/UGR-5.yaml); no equivalent in the reviewed alpha for the specific R&D reporting and external audit scope. | Research a separate candidate for measures of R&D automation and human contribution, versioned measurement method, audience-appropriate disclosures and independent checking. This draft does not set an acceptable automation threshold. |
| AISI-RISK, scope p. 4; Principles 1–6 (pp. 9, 12, 15, 17, 18, 20) | Partial overlap with [UGR-5](../../ckm-2.0.0-alpha/requirements/UGR-5.yaml), [UGR-16](../../ckm-2.0.0-alpha/requirements/UGR-16.yaml), [UGR-45](../../ckm-2.0.0-alpha/requirements/UGR-45.yaml) and [UGR-72](../../ckm-2.0.0-alpha/requirements/UGR-72.yaml). | Study a versioned risk assessment, independent review, named risk acceptance and records of pauses/reassessment when the basis changes. Applies to decisions about high-stakes internal activities; does not prescribe a universal acceptable level of risk. |

**Disposition:** research for UAGF-003/006/007/008 first. Consider a UAGF-004
frontier profile only if scope or evidence types demonstrate a real gap. No
direct changes to UAGF-001 or published expected-evidence fields are proposed here.
A later admitted mapping must preserve version, locator, review identity, tested
applicability and mapping strength as separate fields. Never infer normative
equivalence or certification.

## Reconciliation queue (not new alerts)

Checked against the tracked repository at the stated base; this is not a claim
about an off-repository inventory. No tracked record was found for the three AISI
drafts, ISO/IEC TS 42119-3, IEEE P8000.1 or ISO/IEC TS 22443. For NIST, the alpha
already contains [REF-NIST-AIRMF](../../ckm-2.0.0-alpha/references/REF-NIST-AIRMF.yaml)
for instrument version 1.0 with verification pending. Do not replace it with a
different instrument version or draft.

| Issuer source | State verified on 12 December 2026 | Proposed handling |
| --- | --- | --- |
| [NIST SP 2400-101 IPD](https://doi.org/10.6028/NIST.SP.2400-101.ipd) · [NIST notice](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks) | **Super Intelligence Risk Management Framework (SI RMF) 2.0**, initial public draft dated 9 December 2026. This is not a final supersession of AI RMF 1.0. | Separate draft/version candidate; compare to 1.0 in research before any crosswalk change. |
| [ISO/IEC TS 42119-3:2026](https://www.iso.org/standard/85072.html) | Published Technical Specification; ISO lifecycle records 2 December 2026. Official catalogue/abstract reviewed, not full clauses. | Reconcile with inventory; UAGF-003/008 V&V candidate only until clause verification. |
| [IEEE P8000.1 working group](https://sagroups.ieee.org/8000/) | Working group reports the first recirculation ballot closed on 1 December 2026 with 97% approval. No final publication established. | Watch; do not promote a ballot result as a published source. |
| [ISO/IEC TS 22443 project](https://www.iso.org/standard/87119.html) | Catalogue lists **under publication**, stage 60.00; December 2026 is shown, not a confirmed publication day. | Watch for 60.60 and a published edition before clause-level intake. |
