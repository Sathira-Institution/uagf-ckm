# Beginner Experience Closure — Phase 2 draft

**Candidate predecessor:** b4b8f6a8a719e74b771ea0a36570e174a15259d3 (PR #21)
**Authority boundary:** editorial UI only; no merge, production release, Pages/DNS change, Canon, historical snapshot, source mapping, staging, ledger, baseline, schema, Module, Profile or Knowledge Object changes. Institutional release and independent Content Accuracy Gate remain BLOCKED.

## Scope 1–7 and before/after

| Founder item | Observed candidate issue / improvement |
|---|---|
| 1–2 Plain TH/EN purpose and accessible home | Earlier home summarized shared questions without explicitly explaining scattered standards/rules/guidance or non-competing role. New home explicitly says it organizes those sources for exploration, not a competing standard or compliance certification; traceability does not establish equivalence or correct citation. |
| 3 Mobile paths | Four paths remain the same; 44px labeled jump control moves focus to the start-path heading, so a small screen can reach them without scrolling through the whole explanation. |
| 4 Reader-safe status | Existing status labels retained and plain-language warning explains citations may be incorrect or incomplete. Original English historical statement, applicability, expected evidence, controls, guidance, graph cross-references/search catalog are labeled historical/not endorsed. All listed source edges are historical only, not supporting evidence or equivalence. |
| 5 TH explanatory notes | UGR-015, UGR-017 and UGR-071 have Thai learning questions marked **not an official translation**, not a new requirement or approval. Original English text stays byte-for-byte identical at the field level. |
| 6 Navigation/keyboard | Synchronize TH/EN and selected profile from URL on navigation; reset stale domain/source/priority/search on a new guided-to-Explore path, retain explicit profile links; mobile drawer Escape restores opener (including after redraw), Tab wraps in drawer. Existing deep links, browser Back/Forward, feedback draft, profile/synthetic fixtures and export still covered. |
| 7 Candidate regression | Previous P1/P2/Beginner scripts preserved; new Phase 2 test exhaustively checks historical display plus mobile route/back/focus. Exact-head results must be read from CI, not inferred from test definitions. |

## Non-authoritative source-review projection and no support claims

The UI uses the unchanged pinned historical snapshot `38c1c20372c020e31137cefdb7e6bdb1d361a7e5`. The source review draft is independent of this PR:

- [Review evidence #20, e29c3d2142e0a951361144b8040ce95164296103](https://github.com/Sathira-Institution/uagf-ckm/blob/e29c3d2142e0a951361144b8040ce95164296103/docs/reviews/accuracy-gate-2026-12-30.json), file SHA-256 `888dcf712c6e03dc36ba68d1602055df71f69027213c1ddb5dd41c1e8c4fd01d`.
- Before embedding, checked all 33 original statement and applicability values against current snapshot exactly; all 33 review `may_present_as_verified_legal_duty` and all 90 mapping `may_present_as_verified_support` false. UI carries only existing `id → [reader_guidance_en, reader_guidance_th]` text projection, not a duplicate review queue. It does not fetch the other draft at runtime or promote statuses. Text projection canonical sorted compact UTF-8 JSON SHA-256 `f683df2e550de8c04dadd41de2d20b87b42ded36aa3fc52cf4d5086dabafea5d`; fail closed to generic historical warning if revision or ID no longer matches.
- Explicit warning before raw historical UGR-36 five-year minimum (unsupported general legal duty); record-specific notes for UGR-26 dual-marking scope, UGR-35 universal logging, UGR-62/064 and others are exact from non-authoritative review. All raw fields and citations remain inspectable; no presumed replacement, no silent correction.
- Six known historical locator mismatches (UGR-20 /2, UGR-22 /0, UGR-27 /1, UGR-60 /1, UGR-62 /0, UGR-64 /0) get explicit do-not-rely labels. 27 ISO and one unresolved C2PA source text unavailable; 22 missing locators remain visible (overlapping groups). All 90 historical citations explicitly have no verified support, including those with observed source text.
- Same fail-closed labels on source tab, reverse index, synthetic exercise references; official issuer navigation is a checking aid only. JSON export preserves raw selected fields exactly and uses explicit historical/unverified-support view/disclaimer labels, no change to export shape or canonical data.

The projected guidance is not independent human source verification or ratification. The UI does not assert the Content Accuracy Gate passed. Review 62 observed originals versus 28 unavailable originals, all 90 pending, independently resolve legal applicability/equivalence, and record proper Founder decisions before any publication gate. Institutional release remains BLOCKED.

## Candidate QA and closure limits

Use existing Python and Node steps in [beginner draft review](explorer-beginner-draft.md). Explorer CI runs P1/2 and Beginner checks, plus `tests/explorer_phase2_smoke.cjs` against exact packaged localhost build (not production). New smoke checks all 33 statement views and reader notes, all 90 detail citations and 90 reverse citations, six mismatch flags, 28 unavailable exact-source flags, 22 missing locators, three synthetic source sets, Thai learning notes, raw JSON export, mobile route Back/Forward, language/profile/filter reset, jump/focus and keyboard drawer trap/escape. A successful test establishes what the candidate renders, not whether all legal/source statements are true.

Real-user 60-second understanding, 3-minute unaided start, physical Android/iOS/TalkBack/VoiceOver, real screen-reader speech, full accessibility conformance and any deployed URL QA remain pending. Follow the existing participant protocol. No false claim of user acceptance. Tech exit may be recorded on passing exact-head regressions; human experience/accuracy and publication gates must remain independently blocked until evidence exists.

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.
