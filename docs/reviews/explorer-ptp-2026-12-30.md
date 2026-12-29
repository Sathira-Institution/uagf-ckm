# Explorer Alpha — PTP public-surface verification (30 Dec 2026, Asia/Bangkok)

Scope: read-only public checks of the deployed Alpha and a non-Canonical review patch in Draft PR #18. No deployment, merge, institutional release, Canon, ledger, lifecycle, source-mapping reclassification or migration/baseline changes. The historical published snapshot status is not current institutional approval.

## Exact observed revisions

- The deployed Explorer at [the public custom domain](https://explorer.sathira.institute/) displayed application build `c376813be38edc5645a8931752a7f25075a3b558`, snapshot `38c1c20372c020e31137cefdb7e6bdb1d361a7e5`, digest `ab50409c2104b171247e98de2a2a78d8a02cc05ac295200d8422b181614ded03`. It displayed Alpha, 33/45 informational coverage, all mappings pending and institutional release BLOCKED. The tested build was the existing Draft #18 head before this patch, not an authorized merge.
- Draft #18 base was main `38c1c20`; the repository root CNAME is `uagf.sathira.institute`. The public project page links to edit main/README.md and lacked the Explorer link before this patch. The README is the applicable source to update; no separate Pages source or institutional home-page edit was authorized/verified. The patch updates the README and Explorer maintainer guide to the public custom domain. Verify project-page rendering after an approved merge; no Pages settings change is included.
- Draft PR #17 is a separate evidence/reconciliation review. Neither draft implies approval of Canon; #18 is presentation-only. Review and decide #17/#18 independently. #18 can be reviewed against its frozen snapshot even while #17 reconciliation remains blocked. If a later approved #17 merge changes data or required checks, re-evaluate #18 before merge; do not silently repin or refresh it. P2 profiles will be a separate draft stacked on #18, reviewed after any #18 approval. A merge of #18 alone does not update the hosted Explorer; a separately approved deployment is required.

## Public browser checks — deployed c376813

Public Chrome tab, no sign-in required or performed, desktop viewport 1363 × 936 CSS px. Observed results:

| Flow | Observation |
|---|---|
| Entry | UGR-015, 33 requirements, Alpha / Published snapshot / Pending mapping / BLOCKED release clearly separated |
| Source index | 7 issuers; EU AI Act 28 linked requirements; UGR-027 retains two distinct pending locators, Article 50(4) and 3(66), and an explicit editorial caution |
| UGR-015 connections | 4 outgoing links in Map/List, graph edges not equivalence |
| Evidence | Illustrative walkthrough visible for UGR-015, UGR-017 and UGR-071 |
| Search & filter | UGR-15 returns 1; Human Oversight 3, plus EU 3, plus Critical 2; reset returns 33 |
| Bilingual | Thai title/menus, original English statement preserved; lang=th and packaged cache revision in navigation URL |
| Deep link | Clicking UGR-027 opens exact record and closes reverse-index dialog |
| Export | Download parsed: application c376813, UGR-27, BLOCKED, 2 pending EU mappings, 33/45 informational gap 12 |
| Copy link | UI displayed “Link copied”; remote clipboard did not expose the payload, so exact clipboard content is not independently verified in this live tab |
| Keyboard | Tab advanced UGR-016 → UGR-017 with visible outline; Enter opened UGR-017 and focused main; About dialog focused Close, Escape closed and restored triggering button |
| Accessibility smoke | Browser accessibility tree shows main, named requirement library/search, nav controls, one H1, named graph links and source/evidence controls. No real NVDA, VoiceOver/TalkBack or speech output was tested |

The cloud browser exposes only its actual 1363×936 viewport in this interaction; a keyboard zoom attempt did not alter CSS viewport dimensions. Neither real signed-out mobile browser nor screen reader/manual WCAG conformance is established. The local Chromium executable was missing (wrapper exists, target binary absent), so the new mobile/keyboard/copy regression is runnable in isolated CI, not asserted as a live mobile pass. Repeat on packaged patch and then on deployed release after authorization. Record exact browser/version and widths, and distinguish local/emulated tests from real mobile device results.

## Accessibility fixes (draft only)

Review of declared CSS colors (relative luminance, WCAG contrast arithmetic, not full rendered-page audit) found representative text ratios: body 14.51:1, statement 8.09, sidebar-muted 5.54, official links 6.16, active record text 7.08, pending 6.00, caution 7.33, authority explanation 5.41. Focus outline is 3.59 on white and 3.08 against the active sidebar. Small hub white label against the light gradient endpoint was 4.47, and the search field boundary 1.42 against white; darkened the hub endpoint and explicit input/control boundaries. The GitHub icon-only header link at 601–840 px hid its text span and the icon is aria-hidden; supplied an explicit accessible name. These fixes do not assert WCAG conformance. The draft revision is not deployed.

## Strict five-file deployment check

Run from the exact approved source revision, independently of UI:

```bash
python tools/package_explorer.py --ref c376813be38edc5645a8931752a7f25075a3b558 --out explorer-c376813.zip
python tools/package_explorer.py --ref c376813be38edc5645a8931752a7f25075a3b558 --verify-url https://explorer.sathira.institute/
```

Reproduced package SHA-256 `438eef3c36ba1fa905d07ae56b0d697ede55e78cdbeb1272881589894c352f49`. Strict verifier exit **1**, only index.html mismatch; three assets + manifest match:

| File | SHA-256 of observed versioned response | Result |
|---|---|---|
| app.js | `2d981a522357f7d20169e8729853fd22d8e8aef8215366c816ca7aeadaf9f59b` | MATCH |
| snapshot.js | `d99dca64bcc8a201cabf325e0722147fdad037962db46ed4a5240fb3762fd912` | MATCH |
| style.css | `c4b18554e3a441abb87bbc12affbf2fb234c4b81ee6dc94664f811025ca0d8ec` | MATCH |
| build-manifest.json | `219ab46070c21a7bd191e93a1fdcf5718618ebc14a7d3325e0ad7a363b8f0828` | MATCH |
| index.html | `142bbf320ce52511c8069ccd5b8bf80d3e4774aa40402fa42e278112d3cdfc67` (one response; varies with injection) | MISMATCH |

Separate byte-diff examination found an appended hosting/Cloudflare script before closing body with request-specific token; the packaged source HTML is not identical to served bytes. The verifier intentionally fails. For release approval, either configure a non-transforming approved host and repeat strict verification or obtain a separate explicit decision after inspecting and recording the exact transformation. Do not waive the mismatch, imply all five match, or modify DNS/hosting in this draft.

## Clean QA reproduction

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python validate_ckm.py ckm-2.0.0-alpha --require-ledger governance/UFD_Decisions_Ledger.yaml
python tools/build_explorer.py --check
python -m unittest discover -s tests -p test_explorer.py
node --check explorer/app.js
node --check explorer/snapshot.js
python tools/package_explorer.py --out explorer-review.zip
python tools/package_explorer.py --out explorer-review-repeat.zip
cmp explorer-review.zip explorer-review-repeat.zip
```

The Explorer verification workflow installs pinned Playwright and Chromium and runs the isolated smoke script against the packaged artifact on localhost in fresh desktop/narrow contexts (1363, 768, 340, 390, 420 CSS px). It covers record navigation, search, source index, pending status, downloads, Thai controls, keyboard focus, layout bounds, accessible GitHub link name and sampled contrast; a synthetic clipboard denial checks manual copy fallback. Use the exact workflow run for the final commit as the source of actual results; do not infer a pass from adding the test definition.

For manual follow-up: compare official custom-domain asset hashes after a separately approved deployment; test at least one actual Android/iOS device with keyboard or touch and TalkBack/VoiceOver on the public URL, verify copy/paste and downloaded JSON, and inspect full contrast/reflow and focus; close any verified defect in a new or updated draft. Retain Alpha/verification limitations throughout.
