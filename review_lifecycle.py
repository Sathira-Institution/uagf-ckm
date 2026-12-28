"""Reconcile the historical Alpha, current view, replay and trial without changing state."""
from collections import Counter, defaultdict
import hashlib
import json

from reconcile_ckm import AUTHORITY_FIELDS, _ref_entry, load_mapping

ARCHIVE = "ab50409c2104b171247e98de2a2a78d8a02cc05ac295200d8422b181614ded03"
SPECIAL = {"DOM-FAIRNESS": ("UFD-001", "review_fairness"),
           "UGR-52": ("UFD-007", "review_ugr52")}


def verify_archive(root, base):
    """Pin the recorded inventory and check bytes, independently of YAML semantics."""
    path = root / "release_manifest.json"
    raw = path.read_bytes()
    if path.is_symlink() or hashlib.sha256(raw).hexdigest() != ARCHIVE:
        raise ValueError("Historical Alpha manifest changed")
    archive = json.loads(raw)
    if archive["objects"] != len(base) or set(archive["files"]) != set(base):
        raise ValueError("Historical Alpha membership changed")
    for name, expected in archive["files"].items():
        file = root / name
        if (file.is_symlink() or hashlib.sha256(file.read_bytes()).hexdigest() != expected
                or load_mapping(file) != base[name]):
            raise ValueError(f"Historical Alpha mismatch at {name}")
    return archive


def reconcile_lifecycle(report, root, base, overlay, ledger):
    """Use only the pinned, scoped review and its independent trial comparison."""
    archive = verify_archive(root, base)
    decision = _ref_entry(ledger, "UFD-008")
    sandbox = report["sandbox"]
    residual = sandbox["committed_to_trial"]
    if (not decision or decision.get("migration_scope") != []
            or report["authoritative"] or sandbox["authoritative"]
            or report["comparison"] != "FAIL" or residual["result"] != "FAIL"
            or report["institutional_release"] != "BLOCKED"
            or sandbox["institutional_release"] != "BLOCKED"):
        raise ValueError("Authority changed since the lifecycle review")
    replay = defaultdict(dict)
    for row in report["fields"]:
        replay[row["path"]][row["field"]] = row
    trial = {obj["path"]: obj for obj in residual["changes"]}
    if set(replay) != set(trial) or len(trial) != len(residual["changes"]):
        raise ValueError("Trial membership differs from reviewed objects")
    edges = defaultdict(list)
    for edge in report["committed_edges"]:
        edges[edge["id"]].append(edge)
    records = []
    seen = set()
    for group in sandbox["lifecycle"]:
        path, oid = group["path"], group["id"]
        if (oid in seen or path not in trial or path in overlay or path not in base
                or base[path]["id"] != oid or trial[path]["id"] != oid or group["action"] != "hold"):
            raise ValueError("Ambiguous lifecycle identity or historical origin")
        seen.add(oid)
        obj = base[path]
        individual = oid in SPECIAL
        reference = SPECIAL[oid][0] if individual else "UFD-007"
        entry = _ref_entry(ledger, reference)
        history = {key: obj[key] for key in sorted(AUTHORITY_FIELDS) if key in obj}
        draft = {"status": "proposed"}
        if individual:
            draft["ratified_by"] = reference
        refs = {"before": reference, "after": draft.get("ratified_by")}
        if (not entry or history != {"status": "published", "ckm_release": archive["ckm_release"],
                                     "ratified_by": reference}
                or group["individual_review"] != individual or group["recorded_decision_refs"] != refs
                or trial[path]["recorded_decision_refs"] != refs):
            raise ValueError(f"Unexpected decision evidence for {oid}")
        expected = {"/" + k: {"committed": {"present": True, "value": v},
                               "replay": {"present": True, "value": draft[k]}
                               if k in draft else {"present": False}}
                    for k, v in history.items() if draft.get(k) != v}
        pending = {f["field"]: f for f in trial[path]["fields"]}
        for view in (replay[path], pending):
            pairs = {k: {"committed": f["before"], "replay": f["after"]}
                     for k, f in view.items() if f["protected"]}
            if (pairs != expected or group["fields"] != expected
                    or any(f["scoped_decision_ref"] is not None for f in view.values())):
                raise ValueError(f"Lifecycle evidence changed for {oid}")
        other = sorted(set(replay[path]) - set(expected))
        remaining = sorted(set(pending) - set(expected))
        if individual:
            action = SPECIAL[oid][1]
        elif other or remaining:
            action = "review_sources"
        else:
            action = "preserve_history"
        records.append({
            "id": oid, "label": obj["label"], "path": path, "type": obj["type"],
            "alpha_sha256": archive["files"][path], "history": history, "draft": draft,
            "recorded_signature_date": entry["signed_date"], "individual_review": individual,
            "protected": expected, "other_replay_fields": other, "other_trial_fields": remaining,
            "pending_edges": sum(e["edge_verification"] == "pending" for e in edges[oid]),
            "missing_locators": sum(not e["has_locator"] for e in edges[oid]),
            "action": action, "proposed_transition": None,
        })
    if (len(seen) != 32 or seen != set(sandbox["jsonld_review"]["changed_status_ids"])
            or sum(len(r["protected"]) for r in records) != 94):
        raise ValueError("Incomplete lifecycle coverage")
    return {"records": records, "actions": dict(Counter(r["action"] for r in records)),
            "checked_alpha_files": len(base), "archive_sha256": ARCHIVE,
            "archive_cut": archive["cut"], "authoritative": False, "institutional_release": "BLOCKED"}
