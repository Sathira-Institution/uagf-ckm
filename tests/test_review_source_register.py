"""Check the source queue independently of any mapping approval."""
import copy
import json

import pytest

from review_source_register import register
from test_phase2_reconciliation import run, snapshot


@pytest.fixture(scope="module")
def input_report():
    before = snapshot()
    result = run("review_bc.py")
    assert result.returncode == 0, result.stderr
    assert snapshot() == before
    return json.loads(result.stdout)


def test_source_register_accounts_for_every_occurrence_and_field(input_report):
    report = register(input_report)
    rows = report["source_review_register"]
    queue = report["field_decision_queue"]
    assert report["edge_count"] == report["pending_mappings"] == 90
    assert report["missing_locators"] == 22 and report["unresolved_versions"] == 2
    assert len({(x["path"], x["pointer"]) for x in rows}) == 90
    assert report["review_states"] == {
        "partial_support": 6, "locator_mismatch": 3, "candidate_missing_locator": 2,
        "candidate_edition": 1, "licensed_text_required": 27, "edition_required": 1,
        "historical_edition_required": 5, "not_reviewed": 45,
    }
    assert report["decision_count"] == 148
    assert len({(x["path"], x["field"]) for x in queue}) == 148
    assert sum(x["protected"] for x in queue) == 94
    assert sum(x["recommended_treatment"] == "individual_lifecycle_decision"
               for x in queue) == 4
    assert all(x["edge_verification"] == x["ref_verification"] == "pending"
               and x["mapping_ruling"] == "not_ratified"
               and x["legal_applicability"] == "not_assessed" for x in rows)
    assert all(x["decision"] == "pending_individual_scope" and not x["approved"] for x in queue)
    assert report["institutional_release"] == "BLOCKED" and not report["authoritative"]


def test_occurrences_not_instrument_wide_verdicts(input_report):
    report = register(input_report)
    rows = {(x["id"], x["pointer"]): x for x in report["source_review_register"]}
    assert rows[("UGR-27", "/edges/derives_from/0")]["locator"] == "Article 50(4)"
    wrong = rows[("UGR-27", "/edges/derives_from/1")]
    assert wrong["locator"] == "Article 3(66)" and wrong["candidate_locator_or_edition"] == "Article 3(60)"
    assert wrong["source_review_state"] == "locator_mismatch"
    assert rows[("UGR-71", "/edges/derives_from/2")]["locator"] is None
    assert rows[("UGR-25", "/edges/derives_from/2")]["version_unresolved"] is True
    for oid, decision in (("DOM-FAIRNESS", "UFD-001"), ("UGR-52", "UFD-007")):
        field = next(f for f in report["field_decision_queue"]
                     if f["id"] == oid and f["field"] == "/ckm_release")
        assert field["after"] == {"present": False}
        assert field["recorded_decision_refs"] == {"before": decision, "after": decision}
    assert input_report["committed_edges"][0]["edge_verification"] == "pending"


@pytest.mark.parametrize("mutation", [
    lambda x: x["committed_edges"][0].update(locator="changed"),
    lambda x: x["committed_edges"][0].update(edge_verification="verified"),
    lambda x: x["committed_edges"].reverse(),
    lambda x: x["fields"][0].update(field="/different"),
    lambda x: x["fields"][0].update(scoped_decision_ref="UFD-test"),
    lambda x: x.update(institutional_release="APPROVED"),
    lambda x: next(f for f in x["fields"] if f["id"] == "DOM-FAIRNESS").update(
        recorded_decision_refs={"before": "UFD-test", "after": "UFD-test"}),
])
def test_stale_or_authorized_input_cannot_reuse_review(input_report, mutation):
    changed = copy.deepcopy(input_report)
    mutation(changed)
    with pytest.raises(ValueError):
        register(changed)
