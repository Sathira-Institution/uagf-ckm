# UAGF Explorer

[Explorer accuracy-review notice / พักใช้งานเพื่อตรวจความถูกต้อง](https://explorer.sathira.institute/) · [Pages notice](https://uagf.sathira.institute/explorer/)

The public interactive Alpha is temporarily paused. The following instructions describe the historical local prototype for technical review only, not an available public service. Start with UGR-015, follow the connected cards, or use the list. The sidebar filters the index. A record can point to requirements outside the current filters. The graph follows outgoing references only. A reference does not imply equivalence or inheritance. Use the browser Back button to retrace your path. Each link identifies one record, independent of search filters.

The English statement is the snapshot text. Thai labels, the UGR-15 reading aid and review cautions are editorial aids. The Explorer has no write path to the CKM. The UI and JSON downloads are for exploration only.

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.

## Scope and provenance

This static prototype uses [the Alpha snapshot at 38c1c20](https://github.com/Sathira-Institution/uagf-ckm/tree/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha). It reads neither the staging overlay nor diagnostic replay output. The historical static prototype requires no external API or credentials. Maintainers may inspect the local `explorer/index.html` for technical review; do not share hosted interactive links while the public Explorer is paused.

The build reads 57 manifest-listed YAML files. Its projection includes 33 requirements, 11 domain labels, 7 source labels, 81 outgoing requirement links and 90 pending source mappings. Missing locators and unresolved editions remain visible. UGR-27 has two distinct EU references. The prototype retains both even when the source identifier is the same.

The projection uses an explicit field allowlist in [the builder](../tools/build_explorer.py). It includes the historical requirement lifecycle and version, source record lifecycle, instrument edition, jurisdiction, pending verification and source provenance, kept distinct from institutional release authority (BLOCKED). It excludes requirement provenance details, decision references, conformance levels, automation potential, ownership, controlled vocabularies and other non-selected fields. The record export includes the selected English record, source metadata, snapshot and application revisions (application revision null for unpackaged source), manifest digest, institutional release authority, informational coverage, domain label, license, source URL and disclaimer. Consult the linked original record for full data. This application is separate from the four renderer profiles and their baselines.

## Maintainer checks

From the repository root with the [documented Python environment](GUIDE.md#alpha-verification-without-make) and Node.js for syntax checks, run

```bash
python validate_ckm.py ckm-2.0.0-alpha --require-ledger governance/UFD_Decisions_Ledger.yaml
python tools/build_explorer.py --check
python -m unittest discover -s tests -p test_explorer.py
node --check explorer/app.js
node --check explorer/snapshot.js
```

Run `python tools/build_explorer.py` to reproduce snapshot.js from the pinned inputs. Never edit that file by hand. The pin identifies exact bytes. It provides no independent authentication or institutional approval. When changing the snapshot, review the source revision, manifest digest, field selection, counts, translations, pending states and editorial cautions together. Rebuild and compare before updating the hosted copy.

The public preview is a separate deployment of the four static files under explorer/. A GitHub merge does not redeploy it.

## Review navigation and evidence

The source panel exposes official issuer navigation links as editorial aids, not clause-level verification. The OECD link leads to the current text, not a confirmed 2019 historical edition; ISO exposes catalogue metadata only; C2PA and UNESCO edition selection remains pending. The original gazette and EU regulation are linked directly; NIST uses its 1.0 DOI. All 90 recorded source mapping occurrences retain pending status and each missing locator or unresolved edition remains visible. The reverse source index groups requirements by recorded derives_from edges; it is not an equivalence crosswalk.

The UGR-15, UGR-17 and UGR-71 evidence walkthroughs are illustrative examples, not ratified controls, confirmed sufficient evidence or compliance assessments. Coverage (33 of an informational target of 45, gap 12) comes from the reviewed manifest success criteria; no additional requirements or activation are authorized by showing this count.

## Reproducible deployment handoff

The Explorer CI verification workflow runs the pinned-data validation and local regression/syntax checks. The CI artifact is a static ZIP generated reproducibly for the checkout commit, without deploying:

```bash
python tools/package_explorer.py --ref HEAD --out explorer-review.zip
```

Unpack and deploy exactly those five files from the reviewed artifact, including build-manifest.json, only after publication authorization. Packaging injects the exact application source commit in index.html; the page separately shows the snapshot revision and digest. Unpackaged source displays its application revision as unverified. The manifest records each of the four static output byte hashes and does not represent an independently signed release or authorization. The public preview is not automatically updated by a GitHub merge. After a permitted deployment compare all five hosted bytes and review signed-out/mobile behavior before changing the official URL:

```bash
python tools/package_explorer.py --ref FULL_APPROVED_COMMIT --verify-url https://approved-host.example/
```

The current Sites host is known to inject a script into served HTML. Record the source-before-hosting hash and separately compare the served assets; strict verification must report the HTML mismatch instead of asserting that all served bytes are identical. Investigate and document the exact transformation before considering a deployment verified. No DNS or hosting change is performed by these commands.

The packaged HTML adds the full application revision as a query parameter on its CSS and JavaScript URLs, and share links retain that cache key. The verifier compares the corresponding versioned asset URLs. This avoids mixing cached assets across releases; it does not promise that the host retains historical builds. Verify the actual displayed revision, not the query string alone.

## PTP accessibility and public surface QA

See [the PTP review and reproducible verification record](reviews/explorer-ptp-2026-12-30.md) for deployed build identity, browser observations, accessibility smoke limits, contrast fixes, exact hosted mismatch and release blockers. The public custom-domain website is separate from the repository/project README and is not redeployed by a merge. The CI browser smoke runs the reviewed ZIP on isolated localhost with pinned Playwright Chromium; a successful CI result does not prove the public host, an actual mobile device or assistive screen reader has been tested.

## Illustrative P2 draft views

The separate stacked P2 proposal adds AI Agent and Generative AI shortlists, synthetic rehearsal fixtures and a feedback-draft form. Read [the P2 review handoff](reviews/explorer-p2-draft.md) for selection rules, evidence limits, reproduction and issue routing. This is an editorial proposal, not ratified governance content or an authorized deployment.

## Beginner-first candidate (separate Draft)

The proposed Start here, Learn, Build and Practice paths make the existing Alpha knowledge accessible to newcomers while preserving Explore, direct requirement links and the same pinned CKM. See [beginner UX review and real-user acceptance plan](reviews/explorer-beginner-draft.md). This candidate is not authorization to publish, approve a mapping, or certify compliance.

## Phase 2 closure and accuracy boundary (Draft)

See [Phase 2 candidate review](reviews/explorer-phase2-closure.md): plain-language journeys, historical-only display, pinned bilingual review cautions, navigation/accessibility fixes and exact-head regression. Content/source approval and publication authority remain separate.

### Historical review integrity (candidate)

The beginner Draft binds the existing 33 requirements and 90 historical source occurrences to a separately pinned review register. Exact text and source references remain historical, pending records, not legal duties or verified supporting evidence. Open the historical disclosure intentionally to inspect raw wording; illustrative paths and examples are questions only. JSON retains the original selected fields and adds a separate `editorial_review` scope/limitations envelope. Integrity mismatch blocks educational display, source rendering and export. See [Phase 2 closure notes](reviews/explorer-phase2-closure.md); this is not substantive review acceptance or publication authority. Offline browser use requires Web Crypto for integrity and session storage for language persistence across document reloads; external issuer and GitHub links require connectivity.
