"""Read-only review of Block B replay differences and Block C source evidence."""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

from reconcile_ckm import compare, load_dataset, load_mapping, merged_view

ROOT = Path(__file__).resolve().parent
SOURCE_IDS = {"SRC-UAGF-002-v1.0", "SRC-WP-002-v0.1-D02", "SRC-UAGF-001-v1.0"}


def sources(manifest, legacy_bytes):
    """Report the one observable snapshot separately from any approved digest."""
    records = manifest["sources"]
    if len(records) != len(SOURCE_IDS) or {r["id"] for r in records} != SOURCE_IDS:
        raise ValueError("Unexpected or missing MIG-2026-001 source IDs")
    rows = []
    for item in records:
        observed = None
        if item["id"] == "SRC-UAGF-002-v1.0":
            observed = hashlib.sha256(legacy_bytes).hexdigest()
        declared = item["content_hash"]
        if declared == "<sha256-at-snapshot>":
            result = "placeholder"
        elif observed is None:
            result = "artifact_not_checked"
        else:
            result = "byte_match" if declared == observed else "mismatch"
        rows.append({"id": item["id"], "artifact": item["artifact"],
                     "declared": declared, "observed": observed, "comparison": result})
    return rows


def _version(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Empty or invalid instrument version")
    return value


def source_edges(view):
    """Keep occurrence order and missing locators, including repeated references."""
    refs = {o["id"]: o for o in view.values() if o["type"] == "ExternalReference"}
    rows = []
    for path, obj in sorted(view.items()):
        if obj["type"] != "Requirement":
            continue
        edges = obj["edges"]["derives_from"]
        if not isinstance(edges, list) or not edges:
            raise ValueError(f"Missing derivations in {path}")
        for index, edge in enumerate(edges):
            if not isinstance(edge, dict):
                raise ValueError(f"Invalid derivation in {path} at {index}")
            ref = refs.get(edge["ref"])
            if not ref:
                raise ValueError(f"Unknown reference in {path}: {edge['ref']}")
            locator = edge.get("locator")
            if locator is not None and not isinstance(locator, str):
                raise ValueError(f"Invalid locator in {path}")
            versions = (_version(edge["version"]), _version(ref["instrument_version"]))
            unresolved = any(v.strip().casefold() in {"unknown", "unversioned"}
                             for v in versions)
            rows.append({
                "id": obj["id"], "path": path, "pointer": f"/edges/derives_from/{index}",
                "ref": edge["ref"], "version": edge["version"],
                "ref_version": ref["instrument_version"],
                "version_matches": versions[0] == versions[1],
                "version_unresolved": unresolved,
                "locator": locator, "has_locator": bool(locator and locator.strip()),
                "edge_verification": edge.get("verification"),
                "ref_verification": ref.get("verification"),
            })
    if not rows:
        raise ValueError("No requirement source edges")
    return rows


def layer_review(base, overlay, fresh, manifest, ledger):
    """Compare each effective view with Alpha independently, even for reversions."""
    result = {}
    for label, layer in (("alpha_to_committed", overlay), ("alpha_to_replay", fresh)):
        diff = compare(base, {}, layer, manifest, ledger)
        result[label] = {
            "comparison": diff["result"], "summary": diff["summary"],
            "changes": [
                {key: change[key] for key in ("path", "id", "change_kind", "fields")}
                for change in diff["changes"]
            ],
        }
    return result


def topic(change, field):
    if change["individual_review_required"]:
        return "individual_review"
    if field["protected"]:
        return "lifecycle"
    if change["type"] == "Domain":
        return "domain_evidence"
    if change["id"] in {"UGR-25", "REF-UNESCO-RECOMMENDATION-ON"}:
        return "disclosure_evidence"
    return "other_review"


def build(foundations=None, *, triage=False, sandbox=False, lifecycle=False, policy=False):
    lifecycle = lifecycle or policy
    sandbox = sandbox or lifecycle
    manifest = load_mapping(ROOT / "manifest.yaml")
    ledger = load_mapping(ROOT / "governance/UFD_Decisions_Ledger.yaml")
    if manifest["manifest"]["id"] != "MIG-2026-001":
        raise ValueError("Unexpected migration manifest")
    source_rows = sources(manifest, (ROOT / "legacy/UAGF-002_v1.0_source.md").read_bytes())
    base = load_dataset(ROOT / "ckm-2.0.0-alpha")
    overlay = load_dataset(ROOT / "ckm-staging")
    view = merged_view(base, overlay)
    edges = source_edges(view)
    with tempfile.TemporaryDirectory() as work:
        report = Path(work) / "report.json"
        subprocess.run([sys.executable, "-B", "migrate_ckm.py", "--mode", "diagnostic",
                        "--out", str(Path(work) / "candidate"), "--report", str(report)],
                       cwd=ROOT, check=True, stdout=sys.stderr)
        replay = json.loads(report.read_text(encoding="utf-8"))
        fresh = load_dataset(Path(work) / "candidate")
    if replay["source_hash_sha256"] != next(r["observed"] for r in source_rows if r["observed"]):
        raise ValueError("Legacy input changed during review")
    diff = compare(base, overlay, fresh, manifest, ledger)
    if diff != replay["reconciliation"]:
        raise ValueError("Inconsistent replay inputs or comparison")
    fields = []
    for change in diff["changes"]:
        for field in change["fields"]:
            fields.append({
                "id": change["id"], "path": change["path"], "topic": topic(change, field),
                "committed_layer": "staging" if change["path"] in overlay else
                                   "alpha" if change["path"] in base else "absent",
                "recorded_decision_refs": change["recorded_decision_refs"], **field,
            })
    review = {
        "manifest_id": replay["manifest_id"], "authoritative": False,
        "institutional_release": "BLOCKED", "mode": "review_only",
        "comparison": diff["result"], "summary": diff["summary"],
        "input_semantic_sha256": diff["input_semantic_sha256"],
        "fields_by_topic": dict(Counter(f["topic"] for f in fields)),
        "fields": fields, "snapshot_review": source_rows,
        "layer_review": layer_review(base, overlay, fresh, manifest, ledger),
        "edge_count": len(edges), "missing_locators": sum(not e["has_locator"] for e in edges),
        "unresolved_versions": sum(e["version_unresolved"] for e in edges),
        "version_mismatches": sum(not e["version_matches"] for e in edges),
        "committed_edges": edges,
    }
    if foundations is not None:
        from tools.review.review_foundations import compare_source

        artifact = next(s["artifact"] for s in source_rows if s["id"] == "SRC-UAGF-001-v1.0")
        review["foundations_review"] = compare_source(foundations.read_bytes(), artifact, view,
                                                       merged_view(base, fresh))
    if triage or sandbox:
        from tools.review.review_triage import annotate

        annotate(review)
    if sandbox:
        from tools.review.review_sandbox import experiment

        review["sandbox"] = experiment(review, base, overlay, fresh, manifest, ledger, source_edges)
    if lifecycle:
        from tools.review.review_lifecycle import reconcile_lifecycle

        review["lifecycle_review"] = reconcile_lifecycle(
            review, ROOT / "ckm-2.0.0-alpha", base, overlay, ledger)
    if policy:
        from tools.review.review_policy import rehearse

        review["policy_trial"] = rehearse(review, base, overlay, fresh, manifest, ledger, source_edges)
    return review


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--foundations", type=Path, help="Local UAGF-001 v1.0 HTML export")
    parser.add_argument("--triage", action="store_true",
                        help="Annotate only the reviewed historical field sets")
    parser.add_argument("--sandbox", action="store_true",
                        help="Run a pinned in-memory trial with lifecycle changes held separately")
    parser.add_argument("--lifecycle", action="store_true",
                        help="Verify the Alpha inventory and reconcile all 32 held records")
    parser.add_argument("--policy-trial", action="store_true",
                        help="Rehearse the A-G recommendations in memory without changing the original review")
    args = parser.parse_args()
    try:
        result = build(args.foundations, triage=args.triage, sandbox=args.sandbox,
                       lifecycle=args.lifecycle, policy=args.policy_trial)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Review unavailable: {exc}")
