"""The review is evidence only and must expose even small source gaps."""
import json

import pytest

from review_bc import ROOT, load_mapping, source_edges, sources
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


def test_declared_digest_cannot_authenticate_missing_artifacts():
    manifest = load_mapping(ROOT / "manifest.yaml")
    for row in manifest["sources"]:
        row["content_hash"] = "0" * 64
    rows = sources(manifest, b"changed")
    assert sorted(r["comparison"] for r in rows) == ["artifact_not_checked"] * 2 + ["mismatch"]
    manifest["sources"].pop()
    with pytest.raises(ValueError):
        sources(manifest, b"changed")
