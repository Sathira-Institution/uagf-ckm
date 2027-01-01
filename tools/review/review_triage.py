"""Read-only historical attribution for the reviewed Universal CKM inputs."""
import hashlib
import json
from collections import Counter

# Reproduction and comparison direction are documented in the Block B/C review.
# These pin observed deltas, never migration authority or a source snapshot.
INPUTS = "deb1f6a1550c820a3f53de821fb2c0125f47945cc0b717c5b80cbfbb34af1c55"
DELTAS = {
    "preexisting_layer_gap": "bda16cd4bc0202d81f49f7f1d242d8b1ac4d4fd89ce482be0defb703592d0a90",
    "generator_15520e3": "fc4c300f5329572bca180b0fda68352bf02bb7920a73fdedf4ac3726698fc92c",
}
ACTIONS = {
    "/status": ("separate_lifecycle", "draft_status"),
    "/ckm_release": ("separate_lifecycle", "release_membership"),
    "/ratified_by": ("separate_lifecycle", "ratification_reference"),
    "/concern_statement": ("retain_intent", "domain_definition"),
    "/provenance/batch": ("retain_intent", "domain_batch"),
    "/provenance/source_document": ("correct", "edition_locator"),
    "/provenance/verification": ("correct", "unsubstantiated_verification"),
    "/provenance/dispositions/0": ("correct", "lost_pending_evidence"),
    "/instrument_version": ("correct", "instrument_date"),
    "/edges/derives_from/2/version": ("correct", "instrument_date"),
    "/jurisdiction": ("defer", "descriptive_scope"),
}


def digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def annotate(review):
    """Annotate an in-memory report only after matching both typed field sets."""
    if (digest(review["input_semantic_sha256"]) != INPUTS or
            review["comparison"] != "FAIL" or review["authoritative"] or
            review["institutional_release"] != "BLOCKED" or
            review["summary"]["unapproved_field_changes"] != len(review["fields"])):
        raise ValueError("Review inputs or authority changed. Reassess the historical evidence.")
    groups = {key: [] for key in DELTAS}
    annotations = []
    seen = set()
    for row in review["fields"]:
        key = row["path"], row["field"]
        if (key in seen or row["field"] not in ACTIONS or
                row["scoped_decision_ref"] is not None or row["matching_scoped_rulings"]):
            raise ValueError("Duplicate, unknown or scoped change in historical triage")
        seen.add(key)
        origin = "preexisting_layer_gap" if row["protected"] else "generator_15520e3"
        groups[origin].append([row[k] for k in ("path", "id", "field", "before", "after")])
        action, reason = ACTIONS[row["field"]]
        annotations.append({"origin": origin, "action": action, "reason": reason,
                            "individual_review": row["id"] in {"UGR-52", "DOM-FAIRNESS"}})
    if any(digest(sorted(rows)) != DELTAS[k] for k, rows in groups.items()):
        raise ValueError("Typed changes no longer match the historical experiment")
    for row, note in zip(review["fields"], annotations, strict=True):
        row["triage"] = note
    review["triage_summary"] = {
        "purpose": "review_only",
        "by_origin": {k: len(rows) for k, rows in groups.items()},
        "by_action": dict(Counter(note["action"] for note in annotations)),
        "delta_sha256": DELTAS.copy(),
    }
