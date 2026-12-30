# Explorer P2 illustrative views — review handoff

**Status:** Illustrative Draft 0.1 · **not ratified** · no release authority
**Input snapshot:** [38c1c20372c020e31137cefdb7e6bdb1d361a7e5](https://github.com/Sathira-Institution/uagf-ckm/tree/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha)
**Dependency:** Alpha Explorer PR #18; review the P2 diff independently against its actual #18 base. No new Canon UGRs, no changes to CKM/staging/ledger/baselines, and no publication from this draft. Institutional release remains BLOCKED.

## 1. Editorial profile views

- **AI Agent**: systems executing delegated actions (including tool calls and multi-step flows); review delegated authority, action oversight, traceability, adversarial and operational risk, and stop/rollback paths. 15 selected existing UGRs.
- **Generative AI**: systems generating or manipulating content; review data quality/lineage, disclosure, effects on persons, personal-data risks, harmful output and system security. 21 selected existing UGRs.
- These are illustrative shortlists, not formal profiles such as UAGF-004, not risk classifiers, not a legal applicability determination and not an exhaustive checklist. A single system can belong in both exploratory views. A record outside the selection remains accessible via a direct link or related requirement; exclusion does not imply inapplicability. Existing domain, source and priority filters may narrow the shortlist further; related requirement references remain unfiltered by design.
- Membership and bilingual reasons are editorial data in app.js, pinned to the input snapshot above and gated off if its revision changes. The app displays the original CKM applicability on the record and the rationale for each selected membership. Every recorded mapping remains pending; source records and institutional release status are unchanged.
- Select the desired shortlist from the explorer's requirements panel. The profile query survives refresh and share links. Reset removes the shortlist along with the other filters. The selected Alpha record export is unchanged — it does not mix editorial shortlists into canonical fields. The application revision is embedded when packaged, not claimed on unpackaged local source.

## 2. Reproducible examples

Open Evidence & controls for a record and inspect its synthetic JSON input. All examples are manual evidence-review exercises, not executed AI-system tests or verified controls. Exercise thresholds and timestamps are illustrative, not regulatory or ratified UAGF requirements. The source panel retains exact recorded edition/locator (including absent locator) and navigation limitations.

| Exercise | Base observation expected | Separate negative variants |
|---|---|---|
| UGR-015 / UGR15-SYN-001 | Assigned reviewer rejects a proposed mock write by 3500 ms against a 5000 ms example deadline; no observed effects | Reviewer identity mismatch; write despite rejection |
| UGR-017 / UGR17-SYN-001 | Authorized operator; mock halt 320 ms after trigger and before scheduled dispatch | Late observed halt; unauthorized operator |
| UGR-071 / UGR71-SYN-001 | One mock threshold breach at 1000 ms; matching alert 300 ms later and associated response | Missing alert; missing incident/response record |

For each exercise, use the displayed manual steps, copy/edit the fixture for the negative variants, retain the expected evidence, and record gaps without converting absence to compliance. The examples have no effect on source mapping review, organizational applicability, or release gates.

## 3. Public feedback without automatic submission

Each record includes **Report content or Explorer issue**. The locally prepared form contains UGR ID, snapshot revision, app build revision (or unverified), issue category, source edition and exact locator, reproduction steps, and expected behavior/proposed correction including the supported requirement portion if relevant. Inspect the generated draft, then optionally open the prefilled public GitHub issue. No issue is sent automatically and no draft is persisted by the Explorer. GitHub sign-in may be required to submit.

- Content/source mapping corrections and technical Explorer bugs: use [existing repository Issues](https://github.com/Sathira-Institution/uagf-ckm/issues), per the README and [CONTRIBUTING.md](../../CONTRIBUTING.md). Feedback is not a Founder decision.
- Potential vulnerabilities or sensitive technical detail: **never** use a public issue or this form; read the repository [SECURITY.md](../../SECURITY.md) and use its private report address (security@sathira.institute). Do not disclose confidential or personal data.
- If the long prefilled URL is not accepted by GitHub, copy the on-page preview into a new public issue manually. GitHub issue submission was deliberately not part of this work.

## 4. Reproduce reviewer checks

From a clean checkout with Python 3.12, dependencies in requirements.txt, and Node.js:

```sh
python -m pip install -r requirements.txt
python validate_ckm.py ckm-2.0.0-alpha --require-ledger governance/UFD_Decisions_Ledger.yaml
python tools/build_explorer.py --check
python -m unittest discover -s tests -p test_explorer.py
node --check explorer/app.js
node --check tests/explorer_p2_smoke.cjs
python tools/package_explorer.py --ref HEAD --out /tmp/uagf-p2.zip
unzip /tmp/uagf-p2.zip -d /tmp/uagf-p2-static
```

Expect 57 snapshot files, 33 requirements, 90 pending mappings and 8 Explorer regression tests. The P2 browser smoke checks fresh desktop and mobile contexts and does not connect to GitHub or submit a report. It requires the Playwright Node dependency and its compatible local Chromium (or set CHROMIUM_PATH to a compatible executable):

```sh
npm install --no-save --no-package-lock playwright@1.62.1
npx playwright install chromium
node tests/explorer_p2_smoke.cjs /tmp/uagf-p2-static "$(git rev-parse HEAD)"
```

The local browser executable was unavailable in the development executor; a temporary Chromium download returned HTTP 403. Browser regression is therefore a candidate CI check, and any actual CI result must be reported separately for the exact draft head. Do not infer screen-reader or deployment QA from unit tests or fixture calculations. This draft is not deployed to the official Explorer domain. P1 host-byte comparison remains a distinct review (including any HTML injection by a hosting layer); this work does not alter that strict comparison.

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.
