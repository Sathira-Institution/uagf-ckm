# Beginner-first Explorer — Track B draft review

**Status:** editorial UI candidate, not ratified content, not deployed.
**Base:** existing P2 candidate `f1f48b8375222fec78fc1bf23e61bc60d4a401b9` (Draft #19).
**Input:** unchanged pinned CKM 2.0.0-alpha snapshot `38c1c20372c020e31137cefdb7e6bdb1d361a7e5`. Institutional release remains BLOCKED.

## Before → candidate

| Observed before (source + exact P1/P2 QA) | Proposed staged experience |
|---|---|
| Bare Explorer defaults directly to UGR-015; no landing explanation or suggested journey. | Bare URL opens Start here, answering the three Founder questions: what is UAGF, what problem does it address, how to begin. |
| Power-user search, filters, graph and source index are available; beginners must infer sequence. | Four clearly described paths: Learn (everyday example), Build (existing draft profiles), Practice (existing synthetic exercises), Explore (existing search/graph). |
| Practice is a fixture under each requirement's evidence tab. | One-click practice entry opens the existing evidence walkthrough directly, including the manual steps, source status and limitations. |
| Status labels exist at record level; authority distinctions require interpretation. | Home offers a plain status strip plus separate meanings of Draft, Published Historical Snapshot, Pending Verification, Ratified Content and BLOCKED authority; ratified authority contract is a precisely linked example, not ratification of pending source mappings. |
| Existing #UGR links, bilingual labels, export and feedback verified in previous P2 CI. | Keep these on the same records; no account or installation for public exploration. Feedback draft remains optional and no submission is automatic. |

No new schema, module, requirements, domain, profile membership or fixture. Navigation and translations are editorial only. The Thai summaries are learning aids. Explore links to the same existing CKM view and source provenance; all mappings remain pending. No AI compliance or applicability determination is claimed.

## Automated candidate verification

From the clean candidate checkout, with requirements.txt installed:

```sh
python validate_ckm.py ckm-2.0.0-alpha --require-ledger governance/UFD_Decisions_Ledger.yaml
python tools/build_explorer.py --check
python -m unittest discover -s tests -p test_explorer.py
node --check explorer/app.js
node --check tests/explorer_beginner_smoke.cjs
python tools/package_explorer.py --ref HEAD --out /tmp/uagf-beginner.zip
unzip /tmp/uagf-beginner.zip -d /tmp/uagf-beginner-static
python -m http.server 8765 --bind 127.0.0.1 --directory /tmp/uagf-beginner-static
```

In a separate terminal with Node Playwright and Chromium available:

```sh
npm install --no-save --no-package-lock playwright@1.62.1
npx playwright install chromium
node tests/explorer_beginner_smoke.cjs http://127.0.0.1:8765/ "$(git rev-parse HEAD)"
```

The existing CI workflow runs the previous P1 and P2 checks and the new beginner workflow in isolated signed-out Chromium contexts, using the exact package revision. New automated checks: bare home, three questions, four links, four distinct statuses, language toggle, focus outline and Enter navigation, Learn → original UGR and source panel, Build → selected profile with original requirement, Practice → direct synthetic fixture and optional feedback form, Explore → full search/graph, explicit old deep link, no JavaScript errors, no outbound requests, no horizontal overflow sampled at 1440×900 / 340×720 / 390×844 CSS px.

See the PR's exact-head CI for actual results. Automated browser contexts are desktop/mobile **emulation**, not physical devices, and do not measure user comprehension, usability time or screen-reader speech output. The static five-file packaging and strict host-byte comparator are unchanged. No production deployment or DNS change is part of this work.

## Real-user acceptance protocol (pending; not performed)

Recruit a modest opt-in sample of newcomers (e.g. 3–5 students/interns/general users who have not been briefed on UAGF), plus at least one developer or governance practitioner for the expert path. Run on an authorized candidate preview, not the production domain unless release is independently approved. Ask no participant to provide real personal/system data. Record anonymous participant code, broad role, device/OS/browser, preferred language, task durations and unprompted outcomes. No public issue submission or recordings without consent.

| Target | Task and evidence |
|---|---|
| Understand within 60 seconds | Open bare home. Ask in their own words: what is UAGF, what problem does it help solve, and how to start. Record correct/incorrect/incomplete for each; verify nobody mistakes it for certification. Start stopwatch at page load. |
| Start within 3 minutes without expert | Fresh page; ask participant to choose a path and open one requirement unaided. Record elapsed time, selected path, any confusion or assistance; do not count a prompted success as unaided. |
| Find original evidence | From Learn or Explore, open UGR-015; locate original pinned record and source link. Ask participant to distinguish historical publication and pending mapping verification. Record URL reached and exact status explanation. |
| One synthetic exercise | From Practice, select UGR-015, 017 or 071. Read fixture, identify one expected observation and describe one negative variant. Record chosen exercise and observation. The exercise is not a compliance verdict. |
| Optional feedback | If participant wants to report a problem, prepare a fake issue draft locally and stop before opening/submitting externally. Verify they understand vulnerability reporting is private. |
| Expert path | Use Explore search and filter, graph/list, pending source trail, export/copy link; use Build profile as optional shortlist without treating it as exhaustive. Record any regression. |
| Physical device and assistive tech | Test actual Android with TalkBack and iOS with VoiceOver (record model/OS/browser/version and whether signed out), navigate home headings/links, language control, original UGR, practice focus and feedback dialog. Record spoken names/order, focus and any keyboard/touch obstacle. Desktop keyboard-only and one real desktop screen reader should also be sampled. |

### Suggested real-user result record

```text
participant_code / role / language:
device, OS, browser, screen reader/version if any:
candidate full build SHA:
60-second three-question responses + time:
first unassisted start action + time; assistance:
historical/pending status understood? original link reached?
synthetic exercise ID + expected observation + negative variant:
optional feedback draft only (not submitted); outcome:
observed obstacles / severity / suggested fix:
```

Report actual counts and timings, not inferred success rates. A candidate may pass CI before any real-user test. Real-device, real screen-reader, human timing and comprehension remain **PENDING** until independently observed with the candidate exact revision. No accessibility-conformance claim.

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.
