"""The review is evidence only and must expose even small source gaps."""
import json

import pytest

from review_bc import ROOT, layer_review, load_mapping, source_edges, sources
from test_phase2_reconciliation import run, snapshot


def test_current_review_is_complete_and_does_not_change_protected_inputs():
    before = snapshot()
    result = run("review_bc.py")
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert snapshot() == before
    assert report["institutional_release"] == "BLOCKED" and not report["authoritative"]
    assert report["comparison"] == "FAIL"
    fields = report["fields"]
    assert len({(f["path"], f["field"]) for f in fields}) == len(fields) == 148
    assert len({f["path"] for f in fields}) == 33
    assert report["fields_by_topic"] == dict(individual_review=4, lifecycle=90,
                                             domain_evidence=50, disclosure_evidence=4)
    assert all(f["scoped_decision_ref"] is None for f in fields)
    for oid, decision in [("DOM-FAIRNESS", "UFD-001"), ("UGR-52", "UFD-007")]:
        changes = {f["field"]: f for f in fields if f["id"] == oid}
        assert set(changes) == {"/status", "/ckm_release"}
        assert changes["/status"]["recorded_decision_refs"] == dict(before=decision, after=decision)
        assert changes["/status"]["before"]["value"] == "published"
        assert changes["/status"]["after"]["value"] == "proposed"
        assert changes["/ckm_release"]["after"] == {"present": False}
    edges = report["committed_edges"]
    assert len({(e["path"], e["pointer"]) for e in edges}) == len(edges) == 90
    assert len({e["ref"] for e in edges}) == 7
    assert report["missing_locators"] == 22
    assert report["unresolved_versions"] == 2
    assert report["version_mismatches"] == 0
    assert {e["id"] for e in edges if e["version_unresolved"]} == {"UGR-25", "UGR-26"}
    layers = report["layer_review"]
    staging = layers["alpha_to_committed"]
    assert staging["summary"]["objects_changed"] == 25
    assert staging["summary"]["field_changes"] == staging["summary"]["protected_field_changes"] == 73
    assert layers["alpha_to_replay"]["summary"]["field_changes"] == 221
    for oid in ("UGR-30", "UGR-31"):
        change = next(c for c in staging["changes"] if c["id"] == oid)
        assert {f["field"] for f in change["fields"]} == {"/ckm_release", "/status"}
        assert not any(f["id"] == oid for f in fields)
    assert all(e["edge_verification"] == e["ref_verification"] == "pending" for e in edges)
    assert all(s["comparison"] == "placeholder" for s in report["snapshot_review"])


def test_repeated_references_preserve_occurrences_and_conflicting_versions():
    edge = {"ref": "REF-A", "version": "1", "locator": "   "}
    view = {"ref": {"id": "REF-A", "type": "ExternalReference", "instrument_version": "1"},
            "req": {"id": "UGR-1", "type": "Requirement", "edges": {
                "derives_from": [edge, dict(edge, version="2", locator="Article 5")]}}}
    first, second = source_edges(view)
    assert first["pointer"] != second["pointer"]
    assert not first["has_locator"] and first["version_matches"]
    assert second["has_locator"] and not second["version_matches"]
    assert second["edge_verification"] is None
    del view["ref"]
    with pytest.raises(ValueError, match="Unknown reference"):
        source_edges(view)


def test_empty_view_cannot_report_clean_inventory():
    with pytest.raises(ValueError):
        source_edges({})


def test_layer_review_reports_reversions_without_adding_comparison_counts():
    record = {"id": "UGR-1", "type": "Requirement", "status": "published"}
    base = {"a.yaml": record}
    overlay = {"a.yaml": dict(record, status="proposed")}
    layers = layer_review(base, overlay, base, {"manifest": {"id": "example"}}, {"decisions": {}})
    assert layers["alpha_to_committed"]["comparison"] == "FAIL"
    assert layers["alpha_to_replay"]["comparison"] == "PASS"
    assert layers["alpha_to_replay"]["changes"] == []


@pytest.mark.parametrize("version", ["", None, "  ", 2024])
def test_missing_or_untyped_version_cannot_look_like_a_match(version):
    edge = {"ref": "REF-A", "version": version}
    view = {"ref": {"id": "REF-A", "type": "ExternalReference", "instrument_version": version},
            "req": {"id": "UGR-1", "type": "Requirement", "edges": {"derives_from": [edge]}}}
    with pytest.raises(ValueError, match="version"):
        source_edges(view)


def test_declared_digest_cannot_authenticate_missing_artifacts():
    manifest = load_mapping(ROOT / "manifest.yaml")
    for row in manifest["sources"]:
        row["content_hash"] = "0" * 64
    rows = sources(manifest, b"changed")
    assert sorted(r["comparison"] for r in rows) == ["artifact_not_checked"] * 2 + ["mismatch"]
    manifest["sources"].pop()
    with pytest.raises(ValueError):
        sources(manifest, b"changed")
