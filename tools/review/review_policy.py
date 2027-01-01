"""Rehearse the A-G recommendations on a copy. No state transitions or writer."""
from copy import deepcopy

from reconcile_ckm import compare, merged_view, _equal
from tools.review.review_sandbox import ADOPTION, REF, REQUIREMENT, trial_copy, graph_review

REFERENCE = f"references/{REF}.yaml"


def policy_copy(sandbox, committed):
    """Change only the deferred jurisdiction relative to the earlier experiment."""
    if (committed[REFERENCE]["jurisdiction"] != "unknown"
            or sandbox[REFERENCE]["jurisdiction"] != "International"):
        raise ValueError("Unexpected jurisdiction evidence")
    policy = deepcopy(sandbox)
    policy[REFERENCE]["jurisdiction"] = committed[REFERENCE]["jurisdiction"]
    return policy


def check_policy(review, committed, sandbox, policy, source_edges):
    records = review["lifecycle_review"]["records"]
    unchanged = [r for r in records if r["action"] == "preserve_history"]
    if len(unchanged) != 19 or any(r["proposed_transition"] is not None for r in records):
        raise ValueError("A: unexpected transition")
    for row in records:
        path = row["path"]
        for key in ("status", "ratified_by", "ckm_release"):
            if (key in policy[path], policy[path].get(key)) != (key in row["draft"], row["draft"].get(key)):
                raise ValueError("Protected field changed")
    domains = [r["path"] for r in records if r["type"] == "Domain" and not r["individual_review"]]
    if len(domains) != 10 or any(
            policy[p]["label"] != committed[p]["label"] or
            policy[p]["provenance"]["verification"] != "pending" or
            not policy[p]["provenance"].get("dispositions") for p in domains):
        raise ValueError("B: source review must stay open")
    ref = policy[REFERENCE]
    edge = policy[REQUIREMENT]["edges"]["derives_from"][2]
    if (ref["instrument_version"] != ADOPTION or edge["version"] != ADOPTION
            or edge["ref"] != REF or "locator" in edge
            or policy[REQUIREMENT]["provenance"]["dispositions"] !=
            committed[REQUIREMENT]["provenance"]["dispositions"]):
        raise ValueError("C: UNESCO proposal exceeded scope")
    if ref["jurisdiction"] != "unknown":
        raise ValueError("D: unexpected jurisdiction")
    fairness = policy["domains/DOM-FAIRNESS.yaml"]
    security = policy["requirements/UGR-52.yaml"]
    if fairness.get("ratified_by") != "UFD-001" or security.get("ratified_by") != "UFD-007":
        raise ValueError("E/F: missing historical decision")
    if security["conformance_level"] != "recommended" or not security["provenance"]["dispositions"]:
        raise ValueError("G: unexpected escalation or lost review")
    edges = source_edges(policy)
    if len(edges) != 90 or any(e["edge_verification"] != "pending" or
                               e["ref_verification"] != "pending" or not e["version_matches"]
                               for e in edges):
        raise ValueError("Source review changed")
    if not _equal(policy, policy_copy(sandbox, committed)):
        raise ValueError("Collateral change in policy trial")
    return {"A": len(unchanged), "B": len(domains), "C": edge["version"], "D": ref["jurisdiction"],
            "E": fairness["ratified_by"], "F": security["ratified_by"], "G": security["conformance_level"]}


def rehearse(review, base, overlay, fresh, manifest, ledger, source_edges):
    committed = merged_view(base, overlay)
    original = trial_copy(fresh, committed, review.get("foundations_review"))
    if compare(base, overlay, original, manifest, ledger) != review["sandbox"]["committed_to_trial"]:
        raise ValueError("Earlier trial is not reproducible")
    proposal = policy_copy(original, committed)
    checks = check_policy(review, committed, original, proposal, source_edges)
    delta = compare(base, original, proposal, manifest, ledger)
    residual = compare(base, overlay, proposal, manifest, ledger)
    if (delta["summary"]["field_changes"] != 1 or delta["summary"]["protected_field_changes"]
            or residual["summary"]["protected_field_changes"] != 94
            or residual["summary"]["field_changes"] != 146
            or residual["summary"]["unapproved_field_changes"] != 146 or residual["result"] != "FAIL"):
        raise ValueError("Policy evidence or authority changed")
    graph = graph_review(committed, original, proposal, review["sandbox"]["lifecycle"])
    edges = source_edges(proposal)
    return {"checks": checks, "sandbox_to_policy": delta, "committed_to_policy": residual,
            "jsonld_review": graph, "authoritative": False, "institutional_release": "BLOCKED",
            "pending_edges": len(edges), "missing_locators": sum(not e["has_locator"] for e in edges)}
