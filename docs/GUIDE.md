# UAGF Operator & Auditor Guide (v2.0.0-alpha)

> **Status:** v2.0.0-alpha — validated pipeline, pending institutional release.
> **Audience:** compliance officers, auditors, developers, governance architects.
> **Rule of this repo:** Edit the CKM. Validate the CKM. Render the CKM. Never edit a derived artifact.

---

## ⚠️ Alpha Disclosure (Reality First)

This is an alpha release. The automated pipeline is fully operational and fail-closed;
the following governance items are explicitly pending Founder decision and block the
institutional release (but not the technical pipeline):

- **Batch B activation:** 12 of 15 approved UGRs remain inactive in staging.
- **D-06 verification:** `derives_from` source verification pending.
- **Ledger ratification:** partial (UFD-001/007 ratified 2026-08-28; OD-K2/K3/OD-13 pending).
- **Source hashes:** placeholders in `sources[]` until snapshot freeze.

---

## Alpha verification without make

Verified runtime: **Python 3.12** (3.12.14 on the verification host). Other Python
versions are unverified. Install Python 3.12 with venv support before starting.
Run this Bash sequence from the repository root. It is a separate developer
verification flow. The newcomer Make targets (`make help`, `make setup`,
`make check` and `make demo`) are a narrower convenience path: help
prints instructions, setup creates `.venv`, check validates only the
Alpha snapshot with the decision ledger, and demo additionally renders UGR-15
and a loss manifest into a fresh temporary directory. Neither checks source
mapping accuracy or release hashes. The draft Markdown example is a historical
render with pending source mappings, not approved educational or legal content.

The older `make test` target runs isolated technical-staging preparation and the
committed-overlay E2E runner's five implemented summary gates, without replaying
migration or supplying the E2E ledger argument. It writes reports in the
checkout. The older `make render` target also writes in the checkout. Neither is a
substitute for the isolated sequence below.

The runner writes some reports relative to its working directory even when
`--out-summary` is supplied. Copy only its required inputs and scripts to a fresh
temporary workspace first. The source checkout and its committed baselines stay
untouched. This first check uses the checked-in overlay and migration report.
It is not a replay of migration from the legacy source. Keep the printed workspace
path if you need to preserve the evidence.

```bash
set -e
export PYTHONDONTWRITEBYTECODE=1
export UAGF_VERIFY="$(mktemp -d /tmp/uagf-alpha-verify.XXXXXX)"
python3.12 -m venv "$UAGF_VERIFY/venv"
source "$UAGF_VERIFY/venv/bin/activate"
python --version
python -m pip install -r requirements.txt
python - <<'PYSETUP'
import os
import shutil
from pathlib import Path
work = Path(os.environ["UAGF_VERIFY"]) / "work"
work.mkdir()
for name in ("migrate_ckm.py", "validate_ckm.py", "render_ckm.py", "strict_yaml.py",
             "manifest.yaml", "reconcile_ckm.py", "tests", "legacy", "batch-b", "ckm",
             "ckm-2.0.0-alpha", "ckm-staging", "governance"):
    source = Path(name)
    if source.is_dir():
        shutil.copytree(source, work / name)
    else:
        shutil.copy2(source, work / name)
shutil.copytree("generated/baseline", work / "generated/baseline")
(work / "reports").mkdir()
shutil.copy2("reports/migration_report.json", work / "reports/migration_report.json")
print(work)
PYSETUP
cd "$UAGF_VERIFY/work"
python validate_ckm.py ckm-2.0.0-alpha --require-ledger governance/UFD_Decisions_Ledger.yaml -o reports/release_validation.json
python tests/run_e2e.py --ckm ckm-staging --release-base ckm-2.0.0-alpha --ledger governance/UFD_Decisions_Ledger.yaml --migration-report reports/migration_report.json --baseline-dir generated/baseline --out-summary reports/e2e_summary.json
python render_ckm.py --ckm ckm-2.0.0-alpha --ckm-release 2.0.0-alpha --profile registry-doc --out generated/UAGF-002_registry-doc.md
python render_ckm.py --ckm ckm-2.0.0-alpha --ckm-release 2.0.0-alpha --profile registry-json --out generated/UAGF-002_registry.json
python render_ckm.py --ckm ckm-2.0.0-alpha --ckm-release 2.0.0-alpha --profile registry-jsonld --out generated/UAGF-002_registry.jsonld
python render_ckm.py --ckm ckm-2.0.0-alpha --ckm-release 2.0.0-alpha --profile registry-ai-context --scope object:UGR-15 --out generated/UGR-15_ai-context.txt
```

All paths after `cd` are under `$UAGF_VERIFY/work`, outside the source checkout:

- `ckm-2.0.0-alpha/`: copied release data, validated first and used for the four
  standalone renders. These renders describe the release, not the merged view.
- `ckm-staging/`: copied, committed overlay. E2E validates and renders a temporary
  merged view of release plus overlay; staging wins on conflicts.
- `generated/`: new supported-profile renders and adjacent `*.loss-manifest.json`
  files, plus copied committed baselines in `generated/baseline/`.
- `reports/`: release validation, the copied migration input report, merged validation, E2E summary, and
  `e2e_tmp/` render pairs. The E2E merged dataset is temporary and removed by the runner.

There is no `--profile all`; each supported profile needs its own invocation.
E2E reads the explicitly supplied migration evidence; it does not invoke migration.
CI runs strict YAML regression tests with `python -m pytest -q tests/test_strict_yaml.py`
and writes the fresh migration report separately from the checked-in report used
by the committed-view E2E check. Pytest is not needed for the sequence above.

### Replay migration separately (diagnostic)

In the same temporary verification workspace, replay into a **new** overlay and
give E2E the report from that invocation. Do not substitute either diagnostic
output for the committed overlay or baselines.

```bash
python migrate_ckm.py --mode diagnostic --legacy legacy/UAGF-002_v1.0_source.md --manifest manifest.yaml --batch-b batch-b --out ckm-staging-fresh --report reports/fresh_migration_report.json
python tests/run_e2e.py --ckm ckm-staging-fresh --release-base ckm-2.0.0-alpha --ledger governance/UFD_Decisions_Ledger.yaml --migration-report reports/fresh_migration_report.json --baseline-dir generated/baseline --out-summary reports/fresh_migration_e2e.json
```

At base `368ac15`, the committed overlay contains 25 objects; a fresh migration
generates 57. The fresh overlay takes precedence on matching paths, so it can
replace fields from the release base that the committed overlay leaves intact.
The fresh-view E2E comparison fails against the committed JSON-LD baseline.
The rendered comparison is not a full source-object comparison: domain concern
statements, authority fields and external-reference metadata can differ even
where a rendered profile does not report those fields. The committed-view PASS
does not establish equivalence to fresh migration. Preserve the failure without
overwriting baselines, promoting records or broadening a governance exception.
See the [overlay semantics](validation-merge-semantics.md).

Phase 2 adds a separate [object reconciliation and authority gate](reconciliation-and-authority-gate.md).
The diagnostic migration writes only a new candidate and a new evidence report;
it explicitly reports unmet preconditions, remains non-authoritative, and does not
treat an exit-zero transformation as release approval. Compare field-level
source differences independently of the rendered E2E result:

```bash
python reconcile_ckm.py --candidate ckm-staging-fresh --json-out reports/reconciliation.json --markdown-out reports/reconciliation.md
# Exit 1 indicates source drift; inspect both reports. Do not override it.
```

The authorized candidate path is separate and fails closed on unmet stage
rulings or unapproved object differences. It does not authorize institutional
release. See the linked guide before using it. Output paths must be new.



UAGF provides verification infrastructure. Verification is not compliance certification.
Organizational applicability and legal compliance remain the responsibility of the user
and their qualified advisors.

A PASS is bounded by the [implemented runner checks](../README.md#4-what-the-runner-checks); it does not
establish full G1–G11 coverage, release hash verification, red/green fixture
execution, or rejection of arbitrary generated-file edits. Authority remains with
the [authority contract](authority-contract.md) and Founder decisions. F-414 remains
a carried residual; its original disposition text is unavailable, and no closure
is inferred from these commands.

---

## 🧭 Repository Map

| Path | Purpose | Who touches it |
|---|---|---|
| `ckm/` | Canonical Knowledge Model — single source of truth | Engineering / Founder |
| `legacy/` | Raw source material (migration input) | Migration tooling |
| `ckm-staging/` | Candidate objects awaiting activation | Pipeline (automated) |
| `ckm-2.0.0-alpha/` | Immutable release snapshot | Read-only |
| `governance/` | UFD Decisions Ledger — human ratifications | **Founder only** |
| `reports/` | Evidence artifacts (validation, migration, e2e) | Auditors / QA |
| `generated/` | Derived outputs + baselines — never edit manually | Pipeline (automated) |
| `docs/` | Human documentation (this file) | Documentation owner |

---

## 🔍 How to Read the Evidence (Audit Guide)

Inspect the fresh JSON evidence in `$UAGF_VERIFY/work/reports/` together with the
inputs and command results; committed reports are historical evidence.

### 1. `migration_report.json`
- `"silent_corrections": 0` — must be zero; the system never auto-fixes.
- `"dispositions"` — conflicts held for Founder decision (recorded, never dropped).

### 2. `merged_validation.json`
- `"result": "PASS"`, `"error_count": 0` — any invariant violation halts the pipeline.
- `"objects_loaded": 57` — expected dataset (33 Req + 11 Dom + 7 Ref + 6 CV).

### 3. `e2e_summary.json`
- `"overall_result": "PASS"` — all implemented summary gates pass and profile renders are deterministic.
- `profiles.<profile>.baseline_comparison.status` — `IDENTICAL` means a baseline match;
  `DIFFER_DECLARED_ONLY` permits differences declared in the manifest. Undeclared
  differences fail. Baseline creation is not an established comparison.

### 4. `*.loss-manifest.json`
- Declares what each profile omits/compresses and why.
- `"statement_integrity": "byte-equal"` — normative text is never truncated or paraphrased.

---

## ⚖️ Handling Conflicts (The Human Layer)

If `migration_report.json` shows a `CONFLICT` (e.g., dangling reference):

1. **Do not** edit JSON/YAML manually to hide it.
2. Open a **CONFLICT Disposition** issue (template provided).
3. Await **Founder ratification** in `governance/UFD_Decisions_Ledger.yaml`.
4. Re-run the pipeline; the conflict resolves through authority, not silence.

For Founder-only rulings (mappings, activations), use the **Governance Ruling Request** template.

---

## ❓ FAQ

**Q: Why can't I edit files in `generated/`?**
A: They are derived artifacts; the next pipeline run overwrites them. Edit `ckm/` instead.

**Q: Why does CI fail with a K-8/V-7 violation after I approved a requirement?**
A: Status `approved` requires a `ratified_by` Founder decision reference.
Automation cannot fabricate authority.

**Q: What does "deterministic rendering" guarantee?**
A: Identical CKM + identical profile = byte-identical output, every time.
The E2E runner checks two renders for each of its three profiles and compares
existing baselines. A standalone renderer invocation does not run these checks.


## Technical staging preparation

`cut_release.py` copies only the current working directory's `ckm-staging/`
recursively. It does not merge the release base, run validation, or establish
completeness. The checked-in overlay has 18 requirements and 7 references, with
no domains or CVs. Do not substitute its output for the complete release base.

For intentional technical preparation, use a separate workspace containing a
copy of staging and no existing destination, then invoke the script by absolute
path with `--acknowledge-technical-only`. This flag acknowledges the warning;
it grants no authorization. The legacy `make release` caller intentionally
fails without acknowledgment. No release or publish workflow supplies it.

The retained `ckm-2.0.0-alpha/`, `release_manifest.json`, `ckm_release`, and `cut`
names are compatibility identifiers, not evidence of approval or completeness.
The manifest's `preparation_scope` states technical-only authority and
`dataset_scope` states overlay-only coverage. There is no generated
`ratified_by`; source object status and authority metadata are preserved without
verification, and only the version tag is assigned. Consumers must not require
or infer blanket ratification. The renderer reads only `cut` from this manifest;
it neither checks hashes nor propagates the scope fields. Rendering this overlay
cannot establish a complete or authorized registry.

The tool generates SHA-256 hashes for copied files, excluding its own manifest.
It does not independently verify hashes. Existing-destination refusal provides
overwrite protection, not immutable storage. The normal checkout already has
the destination and must not be cleared to run preparation.

Run `python tests/run_release_preparation.py` for isolated preparation regression
checks; CI runs this separately from the existing migration and E2E checks.
Institutional publication still needs explicit scoped Founder ledger approval,
a complete dataset established through the authorized release process, and the
remaining institutional release controls. Technical preparation supplies none
of those decisions.


---

## Newcomer standalone Alpha verification

Use Git, Python 3.12 with venv, Bash/POSIX tools and network access for package installation. This sequence pins the reviewed current layout; it also works independently of the integrated Make shortcuts. Other Python versions and native Windows shells are unverified.

```bash
git clone https://github.com/Sathira-Institution/uagf-ckm.git
cd uagf-ckm
git checkout 130747c637b2166a197c08c0ee74247ce0884f8d
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python validate_ckm.py ckm-2.0.0-alpha \
  --require-ledger governance/UFD_Decisions_Ledger.yaml
```

Expected final line for these inputs:

```text
RESULT: PASS | objects: 57 | errors: 0
```

Checks defined technical rules on the supplied snapshot and ledger, not external source accuracy or legal compliance. See the [isolated verification guide](#alpha-verification-without-make).

## Newcomer historical render

In the same environment, write the historical AI context and omission report to a fresh temporary directory, not committed outputs.

```bash
out_dir="$(mktemp -d)"
python render_ckm.py --ckm ckm-2.0.0-alpha --ckm-release 2.0.0-alpha \
  --profile registry-ai-context --scope object:UGR-15 \
  --out "$out_dir/UGR-15.txt"
printf 'Files: %s\n' "$out_dir"
cat "$out_dir/UGR-15.txt"
cat "$out_dir/UGR-15.txt.loss-manifest.json"
```

Inspect both files. The output uses `UGR-015`, the zero-padded form of the same recorded ID. “Force: Normative” and “Obligation” are historical record labels, not confirmation of applicable law. The printed source-of-truth URI is a recorded identifier, not a tested public page. The loss manifest lists what the compact view omits.

ข้อความที่ได้เป็นข้อมูลเดิม รายงานสิ่งที่ไม่ได้แสดง (loss manifest) ระบุข้อจำกัดของมุมมองย่อ ไม่ยืนยันหน้าที่ตามกฎหมายหรือความเพียงพอของหลักฐาน

## What the end-to-end runner checks

The [end-to-end runner](../tests/run_e2e.py) checks a different view. It overlays `ckm-staging/` on the Alpha snapshot, reads a migration report, and compares three rendered profiles with committed baselines.

Its five summary gates cover validation, the ingested requirement count, invariants, undeclared rendering differences, and reported manual authoring events. A pass does not establish full G1–G11 coverage or verify release file hashes.

For reproducible checks, follow the [isolated verification guide](#alpha-verification-without-make) and [replay migration separately](#replay-migration-separately-diagnostic).
