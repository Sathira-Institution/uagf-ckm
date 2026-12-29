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
        "partial_support": 35, "locator_mismatch": 6, "candidate_missing_locator": 20,
        "candidate_edition_and_locator": 1, "licensed_text_required": 27, "edition_required": 1,
    }
    assert report["source_read_counts"] == {"original_text_observed": 62, "exact_text_unavailable": 28}
    assert all(x["review_owner_role"] and x["scope_and_exceptions"]
               and x["ratification_status"] == "pending"
               and x["owner_assignment"] == "proposed_role_unassigned" for x in rows)
    assert all(x["review_owner_role"] and x["review_status"] and x["evidence"]["json_pointer"] == x["field"]
               and x["owner_assignment"] == "proposed_role_unassigned" for x in queue)
    expected_issuers = {
        "REF-EUAIA": "European Parliament and Council of the European Union",
        "REF-TH-PDPA": "Kingdom of Thailand (2019 Royal Gazette; DIT is the hosting authority)",
        "REF-NIST-AIRMF": "National Institute of Standards and Technology (NIST)",
        "REF-ISO42001": "International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC)",
        "REF-OECD-AIP": "Organisation for Economic Co-operation and Development (OECD) Council",
        "REF-UNESCO-RECOMMENDATION-ON": "UNESCO General Conference",
        "REF-C2PA": "Coalition for Content Provenance and Authenticity (C2PA)"
    }
    assert {x["ref"]: x["issuer"] for x in rows} == expected_issuers
    assert all(x["issuer"] == expected_issuers[x["ref"]] for x in rows)
    assert report["review_input_commit"] == report["review_head"] == "6e6493cdc9e9145ac7bd67fc24b8d958c6ec530b"
    assert all(x["evidence"]["review_input_commit"] == report["review_input_commit"] for x in queue)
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
    assert "paragraph 38" in rows[("UGR-25", "/edges/derives_from/2")]["candidate_locator_or_edition"]
    historical = [r for r in rows.values() if r["ref"] == "REF-OECD-AIP"]
    assert len(historical) == 5
    assert all("C/MIN%282019%293/FINAL" in r["observation_url"] for r in historical)
    blocked = [r for r in rows.values() if r["source_read_status"] == "exact_text_unavailable"]
    assert len(blocked) == 28 and {r["ref"] for r in blocked} == {"REF-C2PA", "REF-ISO42001"}
    assert all(r["observation_url"] is None and r["mapping_judgment"] == "not_assessed"
               and r["source_review_status"] == "blocked_missing_source_evidence" for r in blocked)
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
