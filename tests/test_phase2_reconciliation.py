"""Phase 2: source-object evidence is independent of rendered verification."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_ID = "MIG-2026-001"
RELEASE = ROOT / "ckm-2.0.0-alpha"
COMMITTED = ROOT / "ckm-staging"
PROTECTED = ("ckm-2.0.0-alpha", "ckm-staging", "ckm", "batch-b", "legacy",
             "generated/baseline", "governance", "manifest.yaml", "SECURITY.md",
             "reports/migration_report.json")


def snapshot():
    files = []
    for rel in PROTECTED:
        p = ROOT / rel
        files.extend(p.rglob("*") if p.is_dir() else [p])
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in files if p.is_file()}


def run(script, *args, cwd=ROOT):
    return subprocess.run([sys.executable, str(ROOT / script), *map(str, args)],
                          cwd=cwd, capture_output=True, text=True)


def read(path):
    return json.loads(path.read_text())


def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True))
    return path


def manifest_and_ledger(tmp_path, *, pending=False):
    """Synthetic signed scope records; not actual Founder decisions."""
    manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text())
    scopes = []
    for key, item in manifest["manifest"]["preconditions"].items():
        if item["required_for"] in {f"S{i}" for i in range(1, 8)}:
            item["status"] = "ratified"
            item["ruling"] = "UFD-TEST"
            scopes.append({"manifest_id": MANIFEST_ID, "precondition": key,
                           "stage": item["required_for"]})
    if pending:
        manifest["manifest"]["preconditions"]["OD-K2"] = {
            "required_for": "S3", "status": "pending"}
    ledger = {"decisions": {"UFD-TEST": {
        "id": "UFD-TEST", "status": "ratified", "ratification": "RATIFIED",
        "signed_by": "Synthetic test signer", "signed_date": "2026-01-01",
        "precondition_scope": scopes, "migration_scope": [],
    }}}
    return dump(tmp_path / "manifest.yaml", manifest), dump(tmp_path / "ledger.yaml", ledger)


def migration(tmp, mode="diagnostic", manifest=ROOT / "manifest.yaml",
              ledger=ROOT / "governance/UFD_Decisions_Ledger.yaml", **kwargs):
    out, report = tmp / "candidate", tmp / "migration.json"
    extra = [a for k, v in kwargs.items() for a in ("--" + k.replace("_", "-"), str(v))]
    result = run("migrate_ckm.py", "--mode", mode, "--manifest", manifest,
                 "--ledger", ledger, "--out", out, "--report", report, *extra)
    return result, out, report


def reconciliation(candidate, out, **kwargs):
    extra = [a for k, v in kwargs.items() for a in ("--" + k.replace("_", "-"), str(v))]
    return run("reconcile_ckm.py", "--candidate", candidate,
               "--json-out", out / "reconciliation.json",
               "--markdown-out", out / "reconciliation.md", *extra)


@pytest.fixture
def real_replay(tmp_path):
    result, candidate, report = migration(tmp_path)
    assert result.returncode == 0, result.stderr
    return candidate, report


def e2e(tmp_path, overlay, migration_report):
    # The runner writes ancillary reports relative to its working directory.
    work = tmp_path / "e2e-work"
    work.mkdir()
    (work / "reports").mkdir()
    for module in ("validate_ckm.py", "render_ckm.py", "strict_yaml.py",
                   "manifest.yaml"):
        shutil.copy2(ROOT / module, work / module)
    # The E2E runner resolves these relative inputs as well.
    shutil.copytree(RELEASE, work / RELEASE.name)
    shutil.copytree(ROOT / "governance", work / "governance")
    return run("tests/run_e2e.py", "--ckm", overlay,
               "--release-base", work / RELEASE.name,
               "--ledger", work / "governance/UFD_Decisions_Ledger.yaml",
               "--migration-report", migration_report,
               "--baseline-dir", ROOT / "generated/baseline",
               "--out-summary", work / "reports/summary.json", cwd=work)


def object_by_id(report, oid):
    return next(o for o in report["changes"] if o["id"] == oid)


def test_unapproved_full_replay_reports_every_authority_drift(tmp_path, real_replay):
    before = snapshot()
    candidate, migration_report = real_replay
    observed = read(migration_report)
    assert observed["mode"] == "diagnostic"
    assert observed["authoritative"] is False
    assert observed["institutional_release"] == "BLOCKED"
    result = reconciliation(candidate, tmp_path)
    assert result.returncode == 1, result.stderr
    report = read(tmp_path / "reconciliation.json")
    assert report["result"] == "FAIL"
    assert report["summary"]["objects_changed"] == 33
    assert report["summary"]["before_count"] == report["summary"]["after_count"] == 57
    assert report["summary"]["protected_field_changes"] == 94
    for oid in ("DOM-FAIRNESS", "UGR-52"):
        x = object_by_id(report, oid)
        assert x["individual_review_required"]
        assert x["recorded_decision_refs"]["before"]
        assert any(d["classification"] == "authority_lifecycle_regression" and
                   d["field"] == "/status" and d["before"]["value"] == "published" and
                   d["after"]["value"] == "proposed" and
                   d["scoped_decision_ref"] is None for d in x["fields"])
    assert "DOM-FAIRNESS" in (tmp_path / "reconciliation.md").read_text()
    # Rendering itself must still fail; nothing in reconciliation changes it.
    result = e2e(tmp_path, candidate, migration_report)
    assert result.returncode == 1
    assert read(tmp_path / "e2e-work/reports/summary.json")["overall_result"] == "FAIL"
    assert snapshot() == before


def test_green_renderer_does_not_hide_source_metadata_drift(tmp_path, real_replay):
    before = snapshot()
    candidate, report = real_replay
    scoped = tmp_path / "scoped"
    for p in COMMITTED.rglob("*.yaml"):
        rel = p.relative_to(COMMITTED)
        target = scoped / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(candidate / rel, target)
    assert len(list(scoped.rglob("*.yaml"))) == 25
    result = e2e(tmp_path, scoped, report)
    assert result.returncode == 0, result.stderr
    rendered = read(tmp_path / "e2e-work/reports/summary.json")
    assert rendered["overall_result"] == "PASS"
    comparison = reconciliation(scoped, tmp_path)
    assert comparison.returncode == 1
    data = read(tmp_path / "reconciliation.json")
    assert data["result"] == "FAIL"
    assert data["summary"]["objects_changed"] == 1
    ref = object_by_id(data, "REF-UNESCO-RECOMMENDATION-ON")
    assert {diff["field"] for diff in ref["fields"]} == {"/instrument_version", "/jurisdiction"}
    assert {diff["classification"] for diff in ref["fields"]} == {"source_metadata_drift"}
    assert "2021-11-24" in (tmp_path / "reconciliation.md").read_text()
    assert snapshot() == before


def test_authorized_pending_precondition_writes_no_overlay(tmp_path):
    before = snapshot()
    manifest, ledger = manifest_and_ledger(tmp_path, pending=True)
    result, out, report = migration(tmp_path, "authorized", manifest, ledger)
    assert result.returncode != 0
    assert not out.exists()
    data = read(report)
    assert data["mode"] == "authorized"
    assert data["result"] == "BLOCKED"
    assert data["institutional_release"] == "BLOCKED"
    assert any(x["precondition"] == "OD-K2" and x["stage"] == "S3"
               for x in data["unmet_preconditions"])
    assert snapshot() == before


def test_diagnostic_handles_same_pending_manifest_without_authorization(tmp_path):
    before = snapshot()
    manifest, ledger = manifest_and_ledger(tmp_path, pending=True)
    result, out, report = migration(tmp_path, "diagnostic", manifest, ledger)
    assert result.returncode == 0
    data = read(report)
    assert data["mode"] == "diagnostic" and not data["authoritative"]
    assert data["institutional_release"] == "BLOCKED"
    assert any(x["precondition"] == "OD-K2" for x in data["unmet_preconditions"])
    assert len(list(out.rglob("*.yaml"))) == 57
    assert snapshot() == before


def test_authorized_gate_blocks_unscoped_protected_field_stripping(tmp_path):
    before = snapshot()
    manifest, ledger = manifest_and_ledger(tmp_path)
    result, out, report = migration(tmp_path, "authorized", manifest, ledger)
    assert result.returncode != 0
    assert not out.exists()
    data = read(report)
    assert data["result"] == "BLOCKED"
    assert data["unmet_preconditions"] == []
    cv = object_by_id(data["reconciliation"], "CV-Auto")
    for field in {"/status", "/ckm_release", "/ratified_by"}:
        diff = next(d for d in cv["fields"] if d["field"] == field)
        assert diff["protected"] and diff["scoped_decision_ref"] is None
    assert snapshot() == before


@pytest.mark.parametrize("mode", ["diagnostic", "authorized"])
def test_existing_output_is_never_overwritten(tmp_path, mode):
    before = snapshot()
    target = tmp_path / "existing"
    target.mkdir()
    sentinel = target / "sentinel"
    sentinel.write_text("preserve")
    report = tmp_path / "attempt.json"
    result = run("migrate_ckm.py", "--mode", mode, "--out", target, "--report", report)
    assert result.returncode != 0
    assert sentinel.read_text() == "preserve" and list(target.iterdir()) == [sentinel]
    assert snapshot() == before


def test_report_is_deterministic_and_does_not_overwrite_or_mutate_inputs(tmp_path, real_replay):
    before = snapshot()
    candidate, _ = real_replay
    first, second = tmp_path / "first", tmp_path / "second"
    for target in (first, second):
        assert reconciliation(candidate, target).returncode == 1
    for name in ("reconciliation.json", "reconciliation.md"):
        assert (first / name).read_bytes() == (second / name).read_bytes()
    data = (first / "reconciliation.json").read_bytes()
    assert reconciliation(candidate, first).returncode == 2
    assert (first / "reconciliation.json").read_bytes() == data
    assert snapshot() == before


@pytest.mark.parametrize("kind", ["absent_entry", "missing_ruling", "pending_direct_ledger",
                                 "unscoped_ruling", "wrong_stage"])
def test_authorized_preconditions_reject_contradiction_and_omission(tmp_path, kind):
    mf, lf = manifest_and_ledger(tmp_path)
    manifest = yaml.safe_load(mf.read_text())
    ledger = yaml.safe_load(lf.read_text())
    conditions = manifest["manifest"]["preconditions"]
    if kind == "absent_entry":
        del conditions["OD-K2"]
    elif kind == "missing_ruling":
        del conditions["OD-K2"]["ruling"]
    elif kind == "pending_direct_ledger":
        ledger["decisions"]["OD-K2"] = {"id": "OD-K2", "status": "pending",
                                       "ratification": "PENDING-FOUNDER-COUNTERSIGN"}
    elif kind == "unscoped_ruling":
        ledger["decisions"]["UFD-TEST"]["precondition_scope"] = []
    elif kind == "wrong_stage":
        conditions["OD-K2"]["required_for"] = "S9"
    dump(mf, manifest)
    dump(lf, ledger)
    result, out, report = migration(tmp_path, "authorized", mf, lf)
    assert result.returncode != 0 and not out.exists()
    assert any(x["precondition"] == "OD-K2" for x in read(report)["unmet_preconditions"])


def test_scope_requires_exact_nonpending_field_ruling(tmp_path):
    from reconcile_ckm import compare

    path = "domains/DOM-TEST.yaml"
    before = {"id": "DOM-TEST", "type": "Domain", "status": "published",
              "ckm_release": "2.0.0-alpha", "ratified_by": "UFD-TEST"}
    after = {**before, "status": "proposed"}
    manifest, ledger = manifest_and_ledger(tmp_path)
    m, l = yaml.safe_load(manifest.read_text()), yaml.safe_load(ledger.read_text())
    scope = {"manifest_id": MANIFEST_ID, "path": path, "id": "DOM-TEST",
             "field": "/status", "before": {"present": True, "value": "published"},
             "after": {"present": True, "value": "proposed"}}
    record = l["decisions"]["UFD-TEST"]

    for altered in ({**scope, "path": "domains/*"}, {**scope, "field": "/ckm_release"},
                    {**scope, "after": {"present": False}}, {**scope, "id": "DOM-OTHER"},
                    {**scope, "manifest_id": "WRONG"}):
        record["migration_scope"] = [altered]
        r = compare({path: before}, {}, {path: after}, m, l)
        assert r["summary"]["unapproved_field_changes"] == 1
    record["migration_scope"] = [scope]
    r = compare({path: before}, {}, {path: after}, m, l)
    assert r["summary"]["unapproved_field_changes"] == 0
    assert r["result"] == "FAIL"  # comparison != identity, even with a valid scope
    assert r["changes"][0]["fields"][0]["scoped_decision_ref"] == "UFD-TEST"
    record["status"] = "pending"
    r = compare({path: before}, {}, {path: after}, m, l)
    assert r["summary"]["unapproved_field_changes"] == 1


def test_removed_overlay_only_object_exposes_protected_fields(tmp_path):
    from reconcile_ckm import compare

    path = "domains/DOM-TEST.yaml"
    obj = {"id": "DOM-TEST", "type": "Domain", "status": "published",
           "ckm_release": "2.0.0-alpha", "ratified_by": "UFD-TEST"}
    mf, lf = manifest_and_ledger(tmp_path)
    r = compare({}, {path: obj}, {}, yaml.safe_load(mf.read_text()), yaml.safe_load(lf.read_text()))
    fields = object_by_id(r, "DOM-TEST")["fields"]
    for field in ("/status", "/ckm_release", "/ratified_by"):
        diff = next(d for d in fields if d["field"] == field)
        assert diff["protected"] and not diff["after"]["present"]


def test_nested_type_and_presence_changes_are_not_equated(tmp_path):
    from reconcile_ckm import compare
    path = "domains/DOM-TEST.yaml"
    obj = {"id": "DOM-TEST", "type": "Domain", "status": "proposed",
           "provenance": {"source": [True, None], "a/b": {"~key": None}}}
    other = {"id": "DOM-TEST", "type": "Domain", "status": "proposed",
             "provenance": {"source": [1], "a/b": {}}}
    mf, lf = manifest_and_ledger(tmp_path)
    r = compare({path: obj}, {}, {path: other}, yaml.safe_load(mf.read_text()), yaml.safe_load(lf.read_text()))
    fields = {d["field"]:d for d in r["changes"][0]["fields"]}
    assert fields["/provenance/source/0"]["before"]["value"] is True
    assert fields["/provenance/source/0"]["after"]["value"] == 1
    assert fields["/provenance/source/1"]["before"] == {"present": True, "value": None}
    assert fields["/provenance/source/1"]["after"] == {"present": False}
    assert fields["/provenance/a~1b/~0key"]["after"] == {"present": False}


def test_output_under_protected_tree_or_symlink_alias_is_rejected(tmp_path):
    before = snapshot()
    alias = tmp_path / "alias"
    alias.symlink_to(RELEASE, target_is_directory=True)
    for target in [RELEASE / "new_candidate", alias / "new_candidate"]:
        result = run("migrate_ckm.py", "--mode", "diagnostic", "--out", target,
                     "--report", tmp_path / "refused.json")
        assert result.returncode != 0 and not target.exists()
    assert snapshot() == before


def test_actual_manifest_and_ledger_disagreement_blocks_authorized(tmp_path):
    before = snapshot()
    result, out, report = migration(tmp_path, "authorized")
    assert result.returncode != 0 and not out.exists()
    data = read(report)
    unmet = {x["precondition"] for x in data["unmet_preconditions"]}
    ledger = yaml.safe_load((ROOT / "governance/UFD_Decisions_Ledger.yaml").read_text())
    if ledger["decisions"].get("UFD-008", {}).get("status") == "ratified":
        # A future genuine scoped countersign resolves S1/S3 preconditions only.
        # Object differences still lack scope, so authorized output is blocked.
        assert not unmet
        assert {"OD-K1", "OD-K2", "OD-K3"} == {x["precondition"] for x in data["checked_preconditions"]}
        assert data["reason"] == "unapproved_object_differences"
        assert data["reconciliation"]["summary"]["protected_field_changes"] == 94
    else:
        assert {"OD-K1", "OD-K2", "OD-K3"} <= unmet
    assert data["institutional_release"] == "BLOCKED" and not data["authorized_candidate_written"]
    assert snapshot() == before


def test_synthetic_exact_candidate_is_written_but_never_release(tmp_path):
    # Fully isolated synthetic dataset. No real release object or ledger is used
    # as candidate or authorization evidence.
    manifest, ledger = manifest_and_ledger(tmp_path)
    legacy = tmp_path / "legacy.md"
    legacy.write_text("# Category 1: Governance (DOM-GOV)\n"
                      "## UGR-1 — Synthetic requirement\n"
                      "| Field | Value |\n| UGR ID | UGR-1 |\n")
    cv = tmp_path / "cv"
    dump(cv / "CV-TEST.yaml", {"id": "CV-TEST", "type": "ControlledVocabulary",
                              "status": "proposed"})
    batch = tmp_path / "batch"
    batch.mkdir()
    base = tmp_path / "synthetic-base"
    dump(base / "cv/CV-TEST.yaml", {"id": "CV-TEST", "type": "ControlledVocabulary",
                                    "status": "proposed"})
    committed = tmp_path / "empty-overlay"
    committed.mkdir()
    diagnostic = tmp_path / "diagnostic"
    result, candidate, report = migration(diagnostic, "diagnostic", manifest, ledger,
                                           base=base, committed_overlay=committed,
                                           legacy=legacy, cv_dir=cv, batch_b=batch)
    assert result.returncode == 0, result.stderr
    assert read(report)["result"] == "DIAGNOSTIC_ONLY"
    # Independent synthetic fixture for the identical-candidate case.
    expected = tmp_path / "expected-synthetic"
    shutil.copytree(candidate, expected)
    authorized = tmp_path / "authorized-evidence"
    result, output, report = migration(authorized, "authorized", manifest, ledger,
                                        base=expected, committed_overlay=committed,
                                        legacy=legacy, cv_dir=cv, batch_b=batch)
    assert result.returncode == 0, result.stderr
    data = read(report)
    assert data["reconciliation"]["result"] == "PASS"
    assert data["result"] == "AUTHORIZED_CANDIDATE"
    assert data["authorized_candidate_written"]
    assert data["institutional_release"] == "BLOCKED" and not data["authoritative"]
    assert {p.relative_to(output) for p in output.rglob("*.yaml")} == {
        p.relative_to(expected) for p in expected.rglob("*.yaml")}

    # Exercise explicit field authorization on synthetic data only. A ratified
    # precondition by itself cannot authorize authority-field removal.
    cv_path = "cv/CV-TEST.yaml"
    old = {"id": "CV-TEST", "type": "ControlledVocabulary", "status": "published",
           "ckm_release": "2.0.0-alpha", "ratified_by": "UFD-TEST"}
    dump(expected / cv_path, old)
    kwargs = dict(base=expected, committed_overlay=committed, legacy=legacy,
                  cv_dir=cv, batch_b=batch)
    result, output, report = migration(tmp_path / "unauthorized-drift",
                                        "authorized", manifest, ledger, **kwargs)
    assert result.returncode == 1 and not output.exists()
    assert read(report)["reason"] == "unapproved_object_differences"

    # Exact scopes explicitly enumerate the before/after of all three changes.
    l = yaml.safe_load(ledger.read_text())
    l["decisions"]["UFD-TEST"]["migration_scope"] = [
        {"manifest_id": MANIFEST_ID, "path": cv_path, "id": "CV-TEST",
         "field": "/" + f, "before": {"present": True, "value": old[f]},
         "after": ({"present": True, "value": "proposed"} if f == "status"
                   else {"present": False})}
        for f in ("status", "ckm_release", "ratified_by")
    ]
    scoped_ledger = dump(tmp_path / "scoped-ledger.yaml", l)
    result, output, report = migration(tmp_path / "authorized-drift",
                                        "authorized", manifest, scoped_ledger, **kwargs)
    assert result.returncode == 0, result.stderr
    data = read(report)
    assert data["reconciliation"]["result"] == "FAIL"  # not equal to committed view
    assert data["reconciliation"]["summary"]["protected_field_changes"] == 3
    assert data["reconciliation"]["summary"]["unapproved_field_changes"] == 0
    assert all(f["scoped_decision_ref"] == "UFD-TEST"
               for f in data["reconciliation"]["changes"][0]["fields"])
    assert data["institutional_release"] == "BLOCKED"
    assert yaml.safe_load((expected / cv_path).read_text()) == old
    assert yaml.safe_load((output / cv_path).read_text())["status"] == "proposed"


def test_reconciliation_refuses_duplicate_ids_and_unsupported_yaml(tmp_path):
    for data in ({"id": "CV-Auto", "type": "ControlledVocabulary", "status": "proposed"},
                 {"id": "REF-TEST", "type": "ExternalReference",
                  "status": "proposed", "jurisdiction": {1: "invalid-key"}}):
        # CV-Auto already exists in the actual release at a different path.
        candidate = tmp_path / data["id"]
        dump(candidate / "other.yaml", data)
        result = reconciliation(candidate, tmp_path / ("report-" + data["id"]))
        assert result.returncode == 2 and "BLOCKED" in result.stderr
        assert not (tmp_path / ("report-" + data["id"]) / "reconciliation.json").exists()


def test_report_cannot_overwrite_existing_file_even_if_out_is_new(tmp_path):
    before = snapshot()
    report = tmp_path / "existing.json"
    report.write_text("preserve me")
    out = tmp_path / "new"
    result = run("migrate_ckm.py", "--mode", "diagnostic", "--out", out, "--report", report)
    assert result.returncode != 0 and not out.exists()
    assert report.read_text() == "preserve me"
    assert snapshot() == before
