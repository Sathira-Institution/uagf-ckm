# Universal AI Governance Framework (UAGF)

**Connecting AI governance standards, regulations, and policies through a common knowledge model.**

[![Status: Alpha](https://img.shields.io/badge/Status-2.0.0--alpha-orange)](#project-status)
[![Knowledge license: CC BY 4.0](https://img.shields.io/badge/Knowledge-CC%20BY%204.0-blue.svg)](./LICENSE)

An open public-good initiative by [Sathira Institution](https://sathira.institute).

**[Explorer temporarily paused for accuracy review · พักใช้งานเพื่อตรวจความถูกต้อง](https://explorer.sathira.institute/)** · [Pages notice](https://uagf.sathira.institute/explorer/)

The public interactive Alpha is temporarily paused. You can still inspect the historical Alpha records on GitHub without installation. All 90 source mappings remain pending and do not establish verified legal duties. Institutional release remains BLOCKED. See the [public-surface QA and deployment limits](docs/reviews/explorer-ptp-2026-12-30.md).

[Read the UGR-15 source record](./ckm-2.0.0-alpha/requirements/UGR-15.yaml) · [Validate the snapshot](#2-validate-the-alpha-snapshot) · [Read the operator guide](./docs/GUIDE.md)

## What is UAGF?

UAGF helps people and software compare AI governance requirements across sources that use different terms, structures, and scopes. It organizes each requirement in a **Canonical Knowledge Model (CKM)** so you can trace its sources, see where it applies, and identify evidence to review.

The original standards, regulations, and policies retain their authority. UAGF does not create a new standard or provide legal advice.

### Example: Human oversight

When should a human be able to intervene in a high-risk AI system? Open [UGR-15 — Human Oversight for High-Risk AI](./ckm-2.0.0-alpha/requirements/UGR-15.yaml) and look at three fields.

| Field | What you can learn |
|---|---|
| `statement` | What people should be able to do, including overriding or stopping the system |
| `expected_evidence` | What to review, such as approval workflows, human review logs, and override records |
| `edges.derives_from` | Which sources the record cites and whether each mapping has been verified |

UGR-15 lists Article 14 of the EU AI Act as a reference. The mapping is marked **pending**. The citation gives reviewers a place to start. It does not establish that a system meets the article's requirements.

## How it works

**One model. Many views.**

```mermaid
flowchart TD
    A["Standards, regulations and policies"] --> B["Canonical Knowledge Model"]
    B --> C["Validate the model"]
    C --> D["Human-readable documents"]
    C --> E["JSON and JSON-LD"]
    C --> F["AI context"]
```

Use JSON or JSON-LD to build tools such as governance knowledge graphs and source mapping applications. A compact AI context can omit details such as expected evidence. The accompanying loss manifest lists omissions for review.

## Getting started

### 1. Explore on GitHub

Browse the **2.0.0-alpha snapshot** without installing anything.

| Resource | What it contains |
|---|---|
| [33 governance requirements](./ckm-2.0.0-alpha/requirements/) | Statements, intent, applicability, and expected evidence |
| [11 governance domains](./ckm-2.0.0-alpha/domains/) | Topics such as human oversight, privacy, and safety |
| [7 external references](./ckm-2.0.0-alpha/references/) | Source records for instruments such as ISO/IEC 42001, NIST AI RMF, and Thailand's PDPA |
| [6 controlled vocabularies](./ckm-2.0.0-alpha/cv/) | Shared terms for priority, risk, lifecycle stages, and other fields |

### 2. Validate the Alpha snapshot

Use Git, **Python 3.12** with `venv`, and a Bash shell. Other Python versions are unverified.

```bash
git clone https://github.com/Sathira-Institution/uagf-ckm.git
cd uagf-ckm
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python validate_ckm.py ckm-2.0.0-alpha \
  --require-ledger governance/UFD_Decisions_Ledger.yaml
```

For this snapshot, the final line should read

```text
RESULT: PASS | objects: 57 | errors: 0
```

This checks the snapshot against the validator's rules and the supplied decision ledger. External source verification is a separate review.

### 3. Render one requirement

In the same shell, generate a short AI context for UGR-15 in a temporary directory. Compare it with the loss manifest to see what the renderer omitted.

```bash
out_dir="$(mktemp -d)"
python render_ckm.py --ckm ckm-2.0.0-alpha --ckm-release 2.0.0-alpha \
  --profile registry-ai-context --scope object:UGR-15 \
  --out "$out_dir/UGR-15.txt"
cat "$out_dir/UGR-15.txt"
printf '\n'
cat "$out_dir/UGR-15.txt.loss-manifest.json"
```

The output displays `UGR-015`, the zero-padded form of `UGR-15`. Both identify the same requirement.

### 4. What the runner checks

The [end-to-end runner](./tests/run_e2e.py) checks a different view. It overlays `ckm-staging/` on the Alpha snapshot, reads a migration report, and compares three rendered profiles with committed baselines.

Its five summary gates cover validation, the ingested requirement count, invariants, undeclared rendering differences, and reported manual authoring events. A pass does not establish full G1–G11 coverage or verify release file hashes.

For reproducible checks, follow the [isolated verification guide](./docs/GUIDE.md#alpha-verification-without-make) and [replay migration separately](./docs/GUIDE.md#replay-migration-separately-diagnostic).

## Project status

**Alpha — historical records available for inspection and technical review; public interactive Explorer paused.** Institutional release remains BLOCKED.

- All 90 source mappings in the Alpha snapshot are pending verification.
- The committed view passes its scoped checks. A fresh migration still produces undeclared JSON-LD differences. See [reconciliation and authority checks](./docs/reconciliation-and-authority-gate.md).
- The [Alpha manifest](./ckm-2.0.0-alpha/release_manifest.json) records “Universal AI Governance Knowledge Infrastructure” as the canonical name. See the [decision ledger](./governance/UFD_Decisions_Ledger.yaml) and [release notes](./RELEASE.md) for governance decisions and release limits.

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.

Read the [UAGF Authority & Semantic Contract](./docs/authority-contract.md) for the scope of verification.

## Contributing

We welcome corrections, technical reviews, and feedback. For a proposed mapping correction, include the requirement ID, source edition, exact section, and the part of the requirement it supports.

[Report an issue](https://github.com/Sathira-Institution/uagf-ckm/issues) · [Contribution guidelines](./CONTRIBUTING.md) · [Report a security concern privately](./SECURITY.md)

## License

UAGF knowledge content is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [repository license](./LICENSE). Third-party materials remain subject to their respective licenses and rights.

---

*Making AI governance knowledge accessible, interoperable, and reusable for everyone.*
