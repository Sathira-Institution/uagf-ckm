# Phase 2: object reconciliation and migration authority gate (technical candidate)

**Status: technical candidate; institutional release BLOCKED.** The historical
alpha snapshot, committed overlay, Canon, baseline, manifest, UFD ledger and
decision register are immutable inputs for these commands. No exception is
reinstated, and no real lifecycle or source metadata is changed by this tool.

## Operators: two separate modes

In an isolated checkout, with Python 3.12 and repository requirements installed:

```bash
work="$(mktemp -d /tmp/uagf-phase2.XXXXXX)"
python migrate_ckm.py --mode diagnostic --out "$work/fresh" --report "$work/migration.json"
python reconcile_ckm.py --candidate "$work/fresh" \
  --json-out "$work/diff.json" --markdown-out "$work/diff.md"
# Current alpha: exit 1 for object-level source drift. This is expected FAIL.
# Run the fresh E2E separately exactly as documented in GUIDE.md; preserve FAIL.
```

- **Diagnostic** is the safe default if mode is omitted. Exit 0 means an
  identification-only mechanical replay was written to a *new* isolated path,
  not that any ruling passed. The report labels `mode: diagnostic`,
  `authoritative: false`, `institutional_release: BLOCKED`, records unmet
  preconditions, and retains object-difference FAIL. No institutional approval
  is inferred from either rendering or candidate generation.
- **Authorized candidate** must be explicitly requested. With current repository
  manifest and ledger it must return nonzero and must not create the requested
  overlay directory. The evidence report is separate, with explicit unmet
  preconditions and/or unapproved object differences. E.g.:

```bash
python migrate_ckm.py --mode authorized \
  --out "$work/authorized" --report "$work/authorized-report.json"
# Current alpha: exit 1 (BLOCKED); no "$work/authorized" directory.
```

Both require explicit, previously nonexistent, disjoint output and report
paths. Inputs (including supplied base/overlay/manifest/ledger, legacy, Batch B
and CV roots) and protected repository paths are excluded even through resolved
symlinks. Existing destinations are refused, including reports. Authorized mode
checks stage rulings *before* generating a candidate, generates only into a
private temporary directory, checks all object changes before writing any
authorized output, and never overwrites a committed overlay. Exit 1 is a
recorded authority/difference block, exit 2 invalid/unsafe input or I/O failure.
The candidate generator does not execute S8/S9; these are reported as deferred,
including decisions not resolved. An authorized candidate is still
`authoritative: false`, `institutional_release: BLOCKED`; this is not an
institutional release implementation. No existing signing or publication
mechanism is extended.

## Object comparison

The comparison uses the E2E path rule: release base first; overlay files replace
matching relative paths. It does not copy or render those views. It strictly
parses YAML; refuses missing/invalid inputs, duplicate IDs, ambiguous YAML
values/keys, or symlinked dataset directories; treats mappings independently of
key order and list order as meaningful. Non-JSON-compatible YAML data fails
rather than being silently coerced. Non-YAML files are not object records.
Reports are deterministic for the same inputs. Semantic SHA-256 fingerprints
cover the five parsed inputs; these are not authenticated source snapshots.

Each changed object contains relative path, before/after ID and type, change
kind, recorded ratification references, before/after provenance and source
edges, and field changes with JSON Pointer paths. Presence is explicit:
`{"present": false}` differs from `{"present": true, "value": null}`.
Nested field changes are enumerated; a scalar/container type replacement shows
both complete values. Classifications include authority lifecycle regression,
substantive content change, source metadata drift and object membership.
`DOM-FAIRNESS` and `UGR-52` always carry the
`exception_individual_review` tag when changed. A recorded `ratified_by`
reference is **not** a scoped approval. Every field has an explicit
`scoped_decision_ref` (null absent exact valid scope). The report returns
comparison FAIL on any change, even if a decision explicitly scopes that
change. This prevents green render checks from concealing source differences.
No output is written to the input YAML objects.

## Authority contract (engineering interpretation; not a new ruling)

The executed S1–S7 stages require known manifest OD-K1/S1, OD-K2/S3 and
OD-K3/S3 plus any other precondition declared in executed stages. Omitting or
changing a known stage cannot make the gate green. The matching manifest
precondition must be ratified and refer to an actual ratified ledger record.
A direct contradictory/pending decision also blocks, even when the manifest
references a separate ratified record, **unless** the exact direct record is
pending (not rejected), contains a `superseded_by_draft` backlink to the
referenced ruling, and that ruling is ratified, has exact precondition scope,
and explicitly names that record in `supersedes_pending_records`. The
backlink preserves history and is not itself approval. The ledger entry must
contain matching ID, `status: ratified`, `ratification: RATIFIED`, nonempty
non-placeholder `signed_by` and valid ISO `signed_date`. OD-13 with
`required_for: S8/S9` is deferred, not executed or released. General decision text/old ratification references
cannot substitute for exact scope. These are checks against the supplied
trusted ledger, not cryptographic signature validation or evidence of the
signer's real-world authority. The operator must obtain the authentic
Founder-authorized inputs separately. The code does not write the ledger.

To be consumable by this strict technical gate, a future authenticated ruling
would need machine-readable scope. The following describes the shape only
(**illustrative non-authoritative data**, not an actual ruling or authorization):

```yaml
precondition_scope:
  - manifest_id: MIG-EXAMPLE
    precondition: OD-K2
    stage: S3
migration_scope:
  - manifest_id: MIG-EXAMPLE
    path: domains/DOM-EXAMPLE.yaml
    id: DOM-EXAMPLE
    field: /provenance/source_location
    before: {present: true, value: "old-locator"}
    after: {present: true, value: "new-locator"}
```

Exact manifest ID, exact path, exact object ID and JSON Pointer, exact typed
before/after values (including presence) must match a single non-pending scoped
ruling. No wildcards, broad exception, auto-created decision or implied
inheritance. An invalid newly assigned authority reference cannot be accepted
merely because a change scope exists. The authorized mode blocks *all*
unapproved field changes, including protected `status`, `ckm_release` and
`ratified_by`. It never promotes/demotes, fills authority, or substitutes a
baseline to manufacture a PASS; a valid field scope only checks the incoming
candidate and does not modify data to fit it. The UFD-008 draft has prospective exact S1 (OD-K1) and S3
(OD-K2/OD-K3) precondition scopes for MIG-2026-001 but no signature
and an empty `migration_scope`; it cannot authorize any object-field
change. UFD-007's historical OD-K1 ratification is preserved verbatim;
the draft supplies prospective machine-readable scope only. After a genuine
manual countersignature and corresponding manifest status updates, UFD-008
can satisfy these stage preconditions without any separate S1 ruling. It
cannot waive the source-hash hold, resolve individual review cases, authorize
any object-field differences or confer institutional release. Synthetic
signature values are test fixtures only.

## Verification boundary

The tests reproduce the full 57-object replay against the immutable alpha,
and the 25-path probe where renderer E2E PASS conceals reference metadata
drift. They test stage omission, contradictory pending ledger evidence,
protected field removal, scoped matching, deterministic reports, conflicting
or malformed input, and refusal to overwrite protected outputs; check the
historical paths' hashes before/after. Existing committed-view E2E remains
separate. No source metadata, authority, sources or reconciliation decisions
are resolved by the gate.

UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.
