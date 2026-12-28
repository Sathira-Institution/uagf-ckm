"""Disposable Block B/C experiment. No candidate writer or authority path."""
from copy import deepcopy
import json

from reconcile_ckm import compare, merged_view
from render_ckm import render_jsonld

REF = "REF-UNESCO-RECOMMENDATION-ON"
REQUIREMENT = "requirements/UGR-25.yaml"
# Adoption-date hypothesis only. See the UNESCO record in the review guide.
ADOPTION = "2021-11-23"


def lifecycle_groups(rows):
    """Pair committed and replay facts without resolving either lifecycle."""
    groups = {}
    for row in rows:
        if not row["protected"]:
            continue
        group = groups.setdefault(row["path"], {
            "id": row["id"], "path": row["path"], "action": "hold",
            "individual_review": row["triage"]["individual_review"],
            "recorded_decision_refs": row["recorded_decision_refs"], "fields": {},
        })
        group["fields"][row["field"]] = {"committed": row["before"], "replay": row["after"]}
    return list(groups.values())


def trial_copy(fresh, committed, evidence=None):
    """Work on a deep copy of the diagnostic replay only."""
    trial = deepcopy(fresh)
    domains = {o["id"]: o for o in trial.values()
               if o["type"] == "Domain" and o["provenance"]["batch"] == "C"}
    if len(domains) != 10:
        raise ValueError("Unexpected domain set")
    locator = "UAGF-001 v1.0 (edition and section pending)"
    if evidence is not None:
        rows = evidence["domains"]
        if (len(rows) != len(domains) or {r["id"] for r in rows} != set(domains)
                or any(not r["matches_generator"] or not r["matches_replay"]
                       or r["description"] != domains[r["id"]]["concern_statement"] for r in rows)):
            raise ValueError("Prototype evidence does not match all ten descriptions")
        locator = f"UAGF-001 v1.0 §{evidence['observed_section']} (prototype only, edition pending)"
    for obj in domains.values():
        obj["provenance"].update(
            source_document=locator, verification="pending",
            dispositions=["[TO_VERIFY] Confirm the current domain wording, source edition and section."])
    ref = trial[f"references/{REF}.yaml"]
    req = trial[REQUIREMENT]
    edge = req["edges"]["derives_from"][2]
    if (ref["id"] != REF or req["id"] != "UGR-25" or edge["ref"] != REF
            or edge["verification"] != "pending" or ref["verification"] != "pending"
            or edge["version"] != "2021-11-24" or ref["instrument_version"] != edge["version"]
            or "locator" in edge):
        raise ValueError("Unexpected UNESCO identity, edition or verification")
    ref["instrument_version"] = edge["version"] = ADOPTION
    req["provenance"]["dispositions"] = deepcopy(committed[REQUIREMENT]["provenance"]["dispositions"])
    return trial


def _fields(diff):
    return {(o["path"], f["field"]): f for o in diff["changes"] for f in o["fields"]}


def check_scope(rows, delta, residual):
    """Reject collateral changes and require the protected comparison to be identical."""
    actual = _fields(delta)
    expected = {(r["path"], r["field"]): r["after"] for r in rows
                if r["triage"]["action"] == "correct"}
    if (len(expected) != 33 or delta["summary"]["field_changes"] != len(expected)
            or {k: f["before"] for k, f in actual.items()} != expected
            or any(f["protected"] or f["scoped_decision_ref"] is not None for f in actual.values())):
        raise ValueError("Trial escaped the 33-field correction set")
    original = {(r["path"], r["field"]): (r["before"], r["after"]) for r in rows if r["protected"]}
    remaining = {k: (f["before"], f["after"]) for k, f in _fields(residual).items() if f["protected"]}
    if len(original) != 94 or original != remaining:
        raise ValueError("Lifecycle evidence changed")
    if (residual["result"] != "FAIL" or residual["summary"]["unapproved_field_changes"]
            != residual["summary"]["field_changes"]):
        raise ValueError("Unexpected authority in sandbox")


def graph_review(committed, replay, trial, groups):
    """Attribute rendered graph changes by ID. The independent E2E gate still runs separately."""
    def graph(view):
        objects = {o["id"]: o for o in view.values()}
        document, _ = render_jsonld(objects, set(objects), {})
        nodes = json.loads(document)["@graph"]
        result = {n["@id"].split("/")[-1]: n for n in nodes}
        if len(result) != len(view) or set(result) != set(objects):
            raise ValueError("Unexpected JSON-LD node set")
        return result

    before, raw, after = map(graph, (committed, replay, trial))
    if raw != after or set(before) != set(after):
        raise ValueError("Unexpected change in rendered trial graph")
    changed = sorted(k for k in before if before[k] != after[k])
    if changed != sorted(g["id"] for g in groups) or any(
            before[k].get("status") != "published" or
            after[k] != dict(before[k], status="proposed") for k in changed):
        raise ValueError("Graph differences extend beyond expected status transitions")
    return {"node_count": len(after), "changed_status_ids": changed, "replay_equals_trial": True}


def experiment(review, base, overlay, fresh, manifest, ledger, source_edges):
    """Called only after the pinned, typed triage has succeeded."""
    trial = trial_copy(fresh, merged_view(base, overlay), review.get("foundations_review"))
    delta = compare(base, fresh, trial, manifest, ledger)
    residual = compare(base, overlay, trial, manifest, ledger)
    check_scope(review["fields"], delta, residual)
    edges = source_edges(merged_view(base, trial))
    if len(edges) != 90 or any(r["edge_verification"] != "pending" or
                               r["ref_verification"] != "pending" or
                               not r["version_matches"] for r in edges):
        raise ValueError("Unexpected source verification or version mismatch")
    groups = lifecycle_groups(review["fields"])
    graph = graph_review(merged_view(base, overlay), merged_view(base, fresh),
                         merged_view(base, trial), groups)
    return {
        "authoritative": False, "institutional_release": "BLOCKED",
        "lifecycle": groups, "jsonld_review": graph,
        "pending_edges": len(edges), "replay_to_trial": delta, "committed_to_trial": residual,
        "deferred": "UNESCO jurisdiction remains a diagnostic value only.",
    }
