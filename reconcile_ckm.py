#!/usr/bin/env python3
"""Read-only CKM object reconciliation; never a release authorization."""
from __future__ import annotations

import argparse
from collections import Counter
import datetime as dt
import hashlib
import json
import math
import os
from pathlib import Path
import stat
import sys

from strict_yaml import load_yaml_file

SCHEMA_VERSION = "uagf-object-reconciliation/1"
DISCLAIMER = ("UAGF provides verification infrastructure. Verification is not compliance "
              "certification. Organizational applicability and legal compliance remain "
              "the responsibility of the user and their qualified advisors.")
INDIVIDUAL_REVIEW = {"DOM-FAIRNESS", "UGR-52"}
AUTHORITY_FIELDS = {"status", "ckm_release", "ratified_by"}
SOURCE_FIELDS = {"provenance", "instrument_name", "instrument_version",
                 "jurisdiction", "verification", "source", "source_document",
                 "source_location"}
# Prevent a caller from erasing a known requirement simply by omitting it.
REQUIRED_PRECONDITIONS = {"OD-K1": "S1", "OD-K2": "S3", "OD-K3": "S3"}
EXECUTED_STAGES = {f"S{i}" for i in range(1, 8)}
PROJECT_ROOT = Path(__file__).resolve().parent


class ReconciliationError(ValueError):
    """Invalid or unsafe input/output; cannot issue a successful result."""


def _canonical(value, at="$", active=None):
    """Validate the JSON-compatible CKM data model, without coercion/loss."""
    active = set() if active is None else active
    if type(value) in (str, int, bool, type(None)):
        return value
    if type(value) is float:
        if not math.isfinite(value):
            raise ReconciliationError(f"Non-finite number at {at}")
        return value
    if type(value) not in (dict, list):
        raise ReconciliationError(f"Unsupported YAML value {type(value).__name__} at {at}")
    if id(value) in active:
        raise ReconciliationError(f"Cyclic YAML alias at {at}")
    active.add(id(value))
    try:
        if isinstance(value, dict):
            if any(type(k) is not str for k in value):
                raise ReconciliationError(f"Non-string mapping key at {at}")
            return {k: _canonical(value[k], f"{at}/{k}", active) for k in sorted(value)}
        return [_canonical(v, f"{at}/{i}", active) for i, v in enumerate(value)]
    finally:
        active.remove(id(value))


def _json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def _equal(a, b):
    # JSON distinguishes booleans from numbers; Python equality does not.
    return _json(a) == _json(b)


def load_mapping(path):
    path = Path(path)
    try:
        if not stat.S_ISREG(path.lstat().st_mode):
            raise ReconciliationError(f"Expected regular YAML file: {path}")
        data = _canonical(load_yaml_file(path), str(path))
    except (OSError, ValueError, RecursionError) as exc:
        raise ReconciliationError(f"Cannot read {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ReconciliationError(f"Expected YAML mapping: {path}")
    return data


def _index_unique(objects, label):
    seen = {}
    for path, obj in objects.items():
        oid = obj.get("id")
        if not isinstance(oid, str) or not oid:
            raise ReconciliationError(f"Missing or invalid object id in {label}: {path}")
        if not isinstance(obj.get("type"), str) or not obj["type"]:
            raise ReconciliationError(f"Missing or invalid object type in {label}: {path}")
        if oid in seen:
            raise ReconciliationError(f"Duplicate id {oid} at {seen[oid]} and {path} in {label}")
        seen[oid] = path
    return objects


def load_dataset(root, *, allow_empty=False):
    """Read exactly regular YAML files with strict parsing and complete traversal."""
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ReconciliationError(f"Expected existing dataset directory: {root}")

    def failed(exc):
        raise ReconciliationError(f"Cannot read dataset {root}: {exc}")

    result = {}
    for folder, dirs, files in os.walk(root, onerror=failed, followlinks=False):
        dirs.sort()
        for name in dirs:
            if (Path(folder) / name).is_symlink():
                raise ReconciliationError(f"Symlink in dataset: {Path(folder) / name}")
        for name in sorted(files):
            path = Path(folder) / name
            if path.suffix.lower() not in {".yaml", ".yml"}:
                continue
            relative = path.relative_to(root).as_posix()
            result[relative] = load_mapping(path)
    if not result and not allow_empty:
        raise ReconciliationError(f"No YAML objects in {root}")
    return _index_unique(result, str(root))


def merged_view(base, overlay):
    # Same path precedence as the E2E merged temp directory, no physical writes.
    return _index_unique({**base, **overlay}, "merged view")


def _overlap(a, b):
    return a == b or a.is_relative_to(b) or b.is_relative_to(a)


def safe_outputs(paths, inputs=()):
    """Resolve new, non-overlapping destinations before any external write."""
    targets = []
    forbidden = [Path(p).resolve() for p in inputs]
    for root in {PROJECT_ROOT, Path.cwd().resolve()}:
        forbidden.extend(root / n for n in (
            ".git", ".github", "ckm", "ckm-staging", "ckm-2.0.0-alpha",
            "batch-b", "legacy", "governance", "generated", "registry",
            "docs", "tests", "manifest.yaml", "SECURITY.md",
        ))
        # Protect other existing release snapshots, not unrelated new scratch names.
        forbidden.extend(p.resolve() for p in root.glob("ckm-[0-9]*") if p.is_dir())
    for raw in paths:
        raw = Path(raw)
        if raw.exists() or raw.is_symlink():
            raise ReconciliationError(f"Output already exists; will not overwrite: {raw}")
        path = raw.resolve()
        if any(_overlap(path, p) for p in forbidden + targets):
            raise ReconciliationError(f"Output overlaps a protected/input/output path: {raw}")
        targets.append(path)
    return targets


def write_new(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation, no clobber even if the destination appears after checks.
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.write(text)


def _ref_entry(ledger, reference):
    entries = ledger.get("decisions", {})
    if not isinstance(entries, dict) or not isinstance(reference, str) or not reference:
        return None
    entry = entries.get(reference)
    if not isinstance(entry, dict) or entry.get("id") != reference:
        return None
    if entry.get("status") != "ratified" or entry.get("ratification") != "RATIFIED":
        return None
    signer = entry.get("signed_by")
    if (not isinstance(signer, str) or not signer.strip()
            or (signer.strip().startswith("<") and signer.strip().endswith(">"))):
        return None
    date = entry.get("signed_date")
    try:
        if not isinstance(date, str) or dt.date.fromisoformat(date).isoformat() != date:
            return None
    except ValueError:
        return None
    return entry


def _manifest_info(manifest):
    info = manifest.get("manifest")
    if not isinstance(info, dict) or not isinstance(info.get("id"), str) or not info["id"]:
        raise ReconciliationError("Manifest id required")
    return info


def check_preconditions(manifest, ledger):
    """Check required S1-S7 rulings against explicit scopes in ratified ledger records.

    This validates recorded authority, not authenticity of a signature or release.
    S8/S9 are not executed and never become authorized here.
    """
    info = _manifest_info(manifest)
    entries = info.get("preconditions", {})
    if not isinstance(entries, dict):
        raise ReconciliationError("manifest.preconditions must be a mapping")
    ledger_entries = ledger.get("decisions")
    if not isinstance(ledger_entries, dict):
        raise ReconciliationError("ledger.decisions must be a mapping")
    pending, checked, deferred = [], [], []
    keys = sorted(set(REQUIRED_PRECONDITIONS) | set(entries))
    for key in keys:
        entry = entries.get(key)
        expected_stage = REQUIRED_PRECONDITIONS.get(key)
        stage = entry.get("required_for") if isinstance(entry, dict) else expected_stage
        item = {"precondition": key, "stage": expected_stage or stage,
                "ruling": entry.get("ruling") if isinstance(entry, dict) else None}
        reasons = []
        if expected_stage and stage != expected_stage:
            reasons.append("required_stage_missing_or_changed")
        if (not expected_stage and isinstance(stage, str)
                and (stage in {"S8", "S9"} or (key == "OD-13" and stage == "S8/S9"))):
            deferred.append({**item, "reason": "stage_not_executed"})
            continue
        if not isinstance(stage, str) or stage not in EXECUTED_STAGES:
            reasons.append("missing_or_unknown_stage")
        if not isinstance(entry, dict) or entry.get("status") != "ratified":
            reasons.append("manifest_ruling_missing_or_not_ratified")
        # A direct pending record remains conflicting unless a ratified,
        # exact-scoped successor explicitly supersedes that exact record AND
        # the historical pending record links to that successor. The draft
        # backlink alone conveys no approval. Never delete historical evidence.
        ruling = _ref_entry(ledger, item["ruling"])
        scope = {"manifest_id": info["id"], "precondition": key, "stage": stage}
        scopes = ruling.get("precondition_scope") if ruling else None
        scoped = isinstance(scopes, list) and any(_equal(s, scope) for s in scopes)
        if key in ledger_entries and _ref_entry(ledger, key) is None:
            direct = ledger_entries[key]
            supersedes = ruling.get("supersedes_pending_records") if ruling else None
            superseded = (
                scoped and isinstance(direct, dict) and direct.get("id") == key
                and direct.get("status") == "pending"
                and direct.get("ratification") == "PENDING-FOUNDER-COUNTERSIGN"
                and direct.get("superseded_by_draft") == item["ruling"]
                and isinstance(supersedes, list) and key in supersedes
            )
            if not superseded:
                reasons.append("direct_ledger_record_not_ratified")
        if ruling is None:
            reasons.append("ruling_missing_or_not_ratified_in_ledger")
        else:
            if not scoped:
                reasons.append("ruling_has_no_exact_precondition_scope")
        if reasons:
            pending.append({**item, "reasons": reasons})
        else:
            checked.append(item)
    return pending, checked, deferred


_MISSING = object()


def _presence(value):
    return {"present": False} if value is _MISSING else {"present": True, "value": value}


def _parts(before, after, path=""):
    """JSON pointers, explicit absence, sorted mappings, ordered lists."""
    if before is not _MISSING and after is not _MISSING and _equal(before, after):
        return
    if ((isinstance(before, dict) and isinstance(after, dict))
            or (before is _MISSING and isinstance(after, dict) and after)
            or (after is _MISSING and isinstance(before, dict) and before)):
        b = before if before is not _MISSING else {}
        a = after if after is not _MISSING else {}
        for key in sorted(set(b) | set(a)):
            escaped = key.replace("~", "~0").replace("/", "~1")
            yield from _parts(b.get(key, _MISSING), a.get(key, _MISSING),
                              f"{path}/{escaped}")
    elif ((isinstance(before, list) and isinstance(after, list))
          or (before is _MISSING and isinstance(after, list) and after)
          or (after is _MISSING and isinstance(before, list) and before)):
        b = before if before is not _MISSING else []
        a = after if after is not _MISSING else []
        for i in range(max(len(b), len(a))):
            yield from _parts(b[i] if i < len(b) else _MISSING,
                              a[i] if i < len(a) else _MISSING, f"{path}/{i}")
    else:
        # For added/removed/replaced containers, retain the whole value so no
        # nested fields disappear from the evidence.
        yield path, _presence(before), _presence(after)


def _scope_refs(ledger, exact):
    entries = ledger.get("decisions", {})
    if not isinstance(entries, dict):
        raise ReconciliationError("ledger.decisions must be a mapping")
    refs = []
    for ref in sorted(entries):
        record = _ref_entry(ledger, ref)
        if record is None:
            continue
        scopes = record.get("migration_scope")
        if isinstance(scopes, list) and any(_equal(s, exact) for s in scopes):
            refs.append(ref)
    return refs


def _classify(pointer, before, after, oid):
    field = pointer.split("/")[1] if pointer else ""
    protected = field in AUTHORITY_FIELDS or (
        not pointer and any(isinstance(obj, dict) and any(k in obj for k in AUTHORITY_FIELDS)
                            for obj in (before, after)))
    if protected:
        classification = "authority_lifecycle_regression"
    elif not pointer:
        classification = "object_membership_change"
    elif field in SOURCE_FIELDS or pointer.startswith("/edges/derives_from"):
        classification = "source_metadata_drift"
    else:
        classification = "substantive_content_change"
    tags = ["exception_individual_review"] if oid in INDIVIDUAL_REVIEW else []
    return classification, protected, tags


def compare(base, committed, candidate, manifest, ledger):
    """Deterministic source comparison. Never applies a change."""
    manifest_id = _manifest_info(manifest)["id"]
    before_view = merged_view(base, committed)
    after_view = merged_view(base, candidate)
    objects = []
    stats = Counter()
    for path in sorted(set(before_view) | set(after_view)):
        b = before_view.get(path)
        a = after_view.get(path)
        old = b or {}
        new = a or {}
        oid = old.get("id") if b is not None else new["id"]
        fields = []
        for pointer, before, after in _parts(
                b if b is not None else _MISSING, a if a is not None else _MISSING):
            classification, protected, tags = _classify(pointer, b, a, oid)
            exact = {"manifest_id": manifest_id, "path": path, "id": oid,
                     "field": pointer, "before": before, "after": after}
            refs = _scope_refs(ledger, exact)
            # Conflicting multiple exact rulings are not a single scoped decision.
            scope_ref = refs[0] if len(refs) == 1 else None
            # Changing a reference must not introduce an unratified authority.
            if pointer == "/ratified_by" and after["present"] and _ref_entry(
                    ledger, after["value"]) is None:
                scope_ref = None
            if (pointer == "/status" and after.get("value") in
                    ("approved", "published", "deprecated", "superseded")
                    and _ref_entry(ledger, new.get("ratified_by")) is None):
                scope_ref = None
            fields.append({"field": pointer, "before": before, "after": after,
                           "classification": classification, "tags": tags,
                           "protected": protected, "scoped_decision_ref": scope_ref,
                           "matching_scoped_rulings": refs})
            stats["field_changes"] += 1
            stats["protected_field_changes"] += int(protected)
            stats["unapproved_field_changes"] += int(scope_ref is None)
            stats[classification] += 1
        if fields:
            change_kind = "added" if b is None else "removed" if a is None else "modified"
            stats["objects_" + change_kind] += 1
            objects.append({"path": path, "id": oid, "type": old.get("type", new.get("type")),
                            "change_kind": change_kind,
                            "before_id": old.get("id"), "after_id": new.get("id"),
                            "before_type": old.get("type"), "after_type": new.get("type"),
                            "individual_review_required": bool({old.get("id"), new.get("id")}
                                                                & INDIVIDUAL_REVIEW),
                            "recorded_decision_refs": {"before": old.get("ratified_by"),
                                                       "after": new.get("ratified_by")},
                            "source_provenance": {
                                "before": old.get("provenance"), "after": new.get("provenance"),
                                "before_derives_from": (old.get("edges") or {}).get("derives_from")
                                if isinstance(old.get("edges"), dict) else None,
                                "after_derives_from": (new.get("edges") or {}).get("derives_from")
                                if isinstance(new.get("edges"), dict) else None,
                            }, "fields": fields})
    summary = {"before_count": len(before_view), "after_count": len(after_view),
               "objects_changed": len(objects),
               **{key: stats[key] for key in (
                   "objects_added", "objects_removed", "objects_modified",
                   "field_changes", "protected_field_changes", "unapproved_field_changes",
                   "authority_lifecycle_regression", "source_metadata_drift",
                   "substantive_content_change", "object_membership_change")}}
    return {"schema": SCHEMA_VERSION, "manifest_id": manifest_id,
            "mode": "diagnostic", "authoritative": False,
            "result": "FAIL" if objects else "PASS",
            "institutional_release": "BLOCKED", "summary": summary,
            "input_semantic_sha256": {
                name: hashlib.sha256(_json(value).encode("utf-8")).hexdigest()
                for name, value in (("release_base", base), ("committed_overlay", committed),
                                    ("fresh_candidate", candidate), ("manifest", manifest),
                                    ("ledger", ledger))
            },
            "changes": objects, "disclaimer": DISCLAIMER}


def markdown(report):
    lines = ["# CKM object reconciliation", "", "Identification-only; non-authoritative.",
             f"**Comparison:** {report['result']} | **Institutional release:** BLOCKED",
             "", "## Summary", ""]
    lines += [f"- {key}: {value}" for key, value in report["summary"].items()]
    lines += ["", "## Semantic input fingerprints", ""]
    lines += [f"- {key}: `{value}`" for key, value in report["input_semantic_sha256"].items()]
    for obj in report["changes"]:
        lines += ["", f"## {obj['id']} ({obj['type']}) — {obj['path']}", "",
                  f"Change kind: {obj['change_kind']}; individual review required: {obj['individual_review_required']}",
                  "", "Recorded decision references and source provenance (not approval):",
                  "", "~~~~json",
                  json.dumps({"recorded_decision_refs": obj["recorded_decision_refs"],
                              "source_provenance": obj["source_provenance"]},
                             ensure_ascii=False, sort_keys=True, indent=2), "~~~~", ""]
        for diff in obj["fields"]:
            lines += [f"### {diff['field'] or '(entire object)' }", "",
                      f"Classification: {diff['classification']}; protected: {diff['protected']}; "
                      f"scoped decision: {diff['scoped_decision_ref'] or 'NONE'}",
                      "", "~~~~json", json.dumps(
                          {"before": diff["before"], "after": diff["after"],
                           "tags": diff["tags"]}, ensure_ascii=False, sort_keys=True, indent=2),
                      "~~~~", ""]
    return "\n".join(lines + ["", DISCLAIMER, ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="ckm-2.0.0-alpha")
    parser.add_argument("--committed-overlay", default="ckm-staging")
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--manifest", default="manifest.yaml")
    parser.add_argument("--ledger", default="governance/UFD_Decisions_Ledger.yaml")
    parser.add_argument("--json-out", required=True)
    parser.add_argument("--markdown-out", required=True)
    args = parser.parse_args()
    try:
        jout, mout = safe_outputs([args.json_out, args.markdown_out],
                                  [args.base, args.committed_overlay, args.candidate,
                                   args.manifest, args.ledger])
        result = compare(load_dataset(args.base),
                         load_dataset(args.committed_overlay, allow_empty=True),
                         load_dataset(args.candidate, allow_empty=True),
                         load_mapping(args.manifest), load_mapping(args.ledger))
        write_new(jout, json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
        write_new(mout, markdown(result))
        print(f"RECONCILIATION {result['result']} — non-authoritative; institutional release BLOCKED")
        return 1 if result["result"] == "FAIL" else 0
    except (ReconciliationError, OSError) as exc:
        print(f"RECONCILIATION BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
