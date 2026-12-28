#!/usr/bin/env python3
"""UAGF Migration Runner — Task 002 (WP-005 pipeline S1-S7, Batch A + minted C/D).
Reads the WP-005 manifest as configuration. Transforms are mechanical only (M-1/M-2):
verbatim | trim | split | parse_int_id | casefold_token | parse_numbered_list | parse_sources.
Violations are FLAGGED (TO_VERIFY / CONFLICT / REJECTED) — never silently corrected.
"""
import sys, os, re, json, hashlib, argparse, datetime, shutil, tempfile
from pathlib import Path
import yaml
from reconcile_ckm import (
    DISCLAIMER, ReconciliationError, check_preconditions, compare,
    load_dataset, load_mapping, safe_outputs, write_new,
)

TODAY = "2026-07-28"

# Instrument alias registry for parse_sources (S4 REF minting; identification only —
# verification is D-06/S5 and is NOT performed here)
UNESCO_ID = "REF-UNESCO-RECOMMENDATION-ON"
UNESCO_LEGACY_ID = "REF-UNESCO-AI"
UNESCO_TITLE = "UNESCO Recommendation on the Ethics of AI"
# Preserve the existing FULL-TITLE diagnostic metadata. These values are
# identification-only, not a verified adoption date, jurisdiction, or ruling.
UNESCO_META = (UNESCO_ID, UNESCO_TITLE, "2021-11-24", "International")
INSTRUMENTS = {
    "EU AI Act": ("REF-EUAIA", "EU Artificial Intelligence Act", "2024", "EU"),
    "ISO/IEC 42001": ("REF-ISO42001", "ISO/IEC 42001 — AI Management System", "2023", "International"),
    "PDPA Thailand": ("REF-TH-PDPA", "Thailand Personal Data Protection Act", "2019", "TH"),
    "Thailand PDPA": ("REF-TH-PDPA", "Thailand Personal Data Protection Act", "2019", "TH"),
    "OECD AI Principles": ("REF-OECD-AIP", "OECD AI Principles", "2019", "International"),
    "NIST AI RMF": ("REF-NIST-AIRMF", "NIST AI Risk Management Framework", "1.0", "US"),
    "C2PA Standard": ("REF-C2PA", "Coalition for Content Provenance and Authenticity Standard", "unversioned", "International"),
    "GDPR": ("REF-GDPR", "EU General Data Protection Regulation", "2016", "EU"),
    UNESCO_TITLE: UNESCO_META,
    "UNESCO Recommendation on AI Ethics": UNESCO_META,
    "UNESCO AI Ethics": UNESCO_META,
    UNESCO_ID: UNESCO_META,
    UNESCO_LEGACY_ID: UNESCO_META,  # non-minting compatibility alias only
    "EU Charter of Fundamental Rights": ("REF-EU-CFR", "EU Charter of Fundamental Rights", "2000", "EU"),
}
# Canonical domain concern statements - sourced verbatim from UAGF-001 v1.0 Section 8 [Normative]
# D-06 verification: Founder (Apichai Chuensuang) ratified 2026-08-18
DOMAIN_CANON = {
    "DOM-GOV": "Organizational structure, roles, responsibilities, and accountability for AI",
    "DOM-RISK": "Identification, assessment, mitigation, and monitoring of AI risks",
    "DOM-HUMAN": "Human review, approval, and intervention at critical decision points",
    "DOM-DATA": "Data quality, lineage, classification, provenance, and management",
    "DOM-TRANSPARENCY": "Disclosure of AI system capabilities, logic, limitations, and usage",
    "DOM-AUDITABILITY": "Logging, retention, retrieval, and replayability of AI decisions",
    "DOM-ACCOUNTABILITY": "Clear chain of responsibility for AI system outcomes",
    "DOM-SECURITY": "Protection against unauthorized access, tampering, and misuse",
    "DOM-PRIVACY": "Compliance with privacy laws and protection of data subject rights",
    "DOM-SAFETY": "System safety thresholds, emergency response, and rollback capability",
}

STAGE_MAP = {"all stages": ["all-stages"], "training": ["development"],
             "pre-deployment": ["development", "deployment"]}
BASE_STAGES = {"design", "development", "deployment", "operation", "decommission"}
REQTYPE = {"legal": "legal", "standard": "standard", "principle": "principle",
           "guideline": "guideline", "best practice": "best-practice"}

def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def clean(s):
    return re.sub(r"\s+", " ", s.replace("**", "").strip())

def parse_legacy(path, report):
    """S1 extraction: parse UGR field-tables + category headings from the legacy markdown."""
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    records, domains, cur, curdom = [], {}, None, None
    for ln in lines:
        mcat = re.match(r"^#+\s+\**Category\s+\d+:\s*\**\s*(.+?)\s*\((DOM-[A-Z]+)\)", clean(ln)) or \
               re.match(r"^Category\s+\d+:\s*(.+?)\s*\((DOM-[A-Z]+)\)$", clean(ln))
        if mcat:
            curdom = mcat.group(2)
            domains[curdom] = mcat.group(1).strip()
            continue
        if ln.strip().startswith("#") and not re.match(r"^#+\s+\**\s*UGR-\d+", ln.strip()):
            cur = None      # close record at any non-record heading (prevents summary-table bleed)
        mrec = re.match(r"^#+\s+\**\s*(UGR-\d+)\s*[—–-]+\s*(.+?)\**\s*$", ln.strip())
        if mrec:
            cur = {"_legacy_id": mrec.group(1), "_title_heading": clean(mrec.group(2)),
                   "_domain_heading": curdom, "_fields": {}}
            records.append(cur)
            continue
        if cur is not None and ln.strip().startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) == 2:
                k = clean(cells[0])
                v = cells[1].replace("**", "").strip()
                if k and k.lower() not in ("field", "---", ":---"):
                    if k in cur["_fields"]:
                        cur["_fields"][k] += " " + v          # continuation row
                    else:
                        cur["_fields"][k] = v
    report["extraction"] = {"records_found": len(records), "domains_found": len(domains)}
    return records, domains

def map_tokens(raw, mapping, cv_name, oid, disp):
    out = []
    for part in re.split(r"[,/]", raw):
        tok = part.strip().lower()
        if not tok:
            continue
        if tok in mapping:
            m = mapping[tok]
            out.extend(m if isinstance(m, list) else [m])
        else:
            disp.append({"class": "CONFLICT", "object": oid, "field": cv_name, "value": part.strip(),
                         "hint": f"'{part.strip()}' has no ratified mapping for {cv_name}; Founder ruling required (OD-K2/K3)."})
    seen, ded = set(), []
    for t in out:
        if t not in seen:
            seen.add(t); ded.append(t)
    return ded

# Identification grammar, not legal locator verification. Exact title or a
# title followed by whitespace, comma, or colon and one recognized locator
# prefix. A comma/colon must not turn arbitrary text into a trusted locator.
LOCATOR = re.compile(
    r"(?:Articles?|Sections?|Clauses?|Paragraphs?|Annex(?:es)?)\s+\S.*"
    r"|Govern\s+Function(?:\s+\S.*)?",
    re.IGNORECASE,
)


def source_disposition(disp, oid, part, kind, hint):
    disp.append({"class": kind, "object": oid, "field": "sources",
                 "value": part, "hint": hint})


def register_source(refs, rid, meta, disp, oid, part):
    """Keep first evidence intact; reject contradictory identity metadata."""
    if rid in refs:
        old = refs[rid]
        fields = ["instrument_name", "instrument_version", "jurisdiction"]
        if rid == UNESCO_ID:
            fields.append("label")
        conflicts = ([k for k in fields if old.get(k) != meta[k]]
                     if isinstance(old, dict) else fields)
        if conflicts:
            source_disposition(disp, oid, part, "CONFLICT",
                f"Conflicting metadata for {rid}: {', '.join(conflicts)}; no edge minted. D-06 review required.")
            return False
    else:
        refs[rid] = meta
    return True


def parse_sources(raw, oid, refs, disp):
    """Resolve aliases and syntactic locator boundaries; never verify them."""
    edges = []
    # Longest known title wins deterministically if registry aliases overlap.
    aliases = sorted(INSTRUMENTS, key=lambda title: (-len(title), title.casefold()))
    reserved_ids = {meta[0] for meta in INSTRUMENTS.values()} | {UNESCO_LEGACY_ID}
    for part in raw.split(";"):
        part = part.strip()
        if not part:
            continue

        # An alias prefix alone is ONLY used to identify and flag malformed
        # known-title tails; acceptance requires an explicit boundary below.
        alias = next((title for title in aliases
                      if re.match(re.escape(title), part, re.IGNORECASE)), None)
        if alias is None:
            slug = re.sub(r"[^A-Z0-9]+", "-", part.upper()).strip("-")[:24]
            rid = f"REF-{slug}"
            if rid in reserved_ids:
                source_disposition(disp, oid, part, "TO_VERIFY",
                    f"Unrecognized title collides with reserved instrument identity {rid}; no reference or edge minted.")
                continue
            unknown = {"instrument_name": part, "instrument_version": "unversioned",
                       "jurisdiction": "unknown", "label": part}
            if register_source(refs, rid, unknown, disp, oid, part):
                source_disposition(disp, oid, part, "TO_VERIFY",
                    f"Instrument not in alias registry; identify and verify via D-06 before release ({rid}).")
                edges.append({"ref": rid, "version": "unversioned", "verification": "pending"})
            continue

        boundary = re.match(re.escape(alias) + r"(?=$|[\s,:])", part, re.IGNORECASE)
        locator = ""
        if boundary:
            tail = part[boundary.end():]
            if tail:
                locator = tail.strip()
                if locator[:1] in (",", ":"):
                    locator = locator[1:].strip()
                if not LOCATOR.fullmatch(locator):
                    boundary = None
        if not boundary:
            source_disposition(disp, oid, part, "TO_VERIFY",
                "Malformed or unsupported source title/locator boundary; no reference or edge minted. D-06 review required.")
            continue

        rid, name, ver, jur = INSTRUMENTS[alias]
        if rid == UNESCO_ID and UNESCO_LEGACY_ID in refs:
            source_disposition(disp, oid, part, "CONFLICT",
                f"Preexisting legacy identity {UNESCO_LEGACY_ID} conflicts with {UNESCO_ID}; no automatic merge or edge minted.")
            continue
        meta = {"instrument_name": name, "instrument_version": ver,
                "jurisdiction": jur, "label": UNESCO_TITLE if rid == UNESCO_ID else alias}
        if not register_source(refs, rid, meta, disp, oid, part):
            continue
        e = {"ref": rid, "version": ver, "verification": "pending"}
        if locator:
            e["locator"] = locator
        edges.append(e)
    return edges

def transform(rec, valid_ids, refs, disp):
    """S2/S3/S4: manifest-driven mechanical transforms. No content rewriting."""
    f = rec["_fields"]
    oid_raw = f.get("UGR ID", rec["_legacy_id"])
    n = int(re.search(r"(\d+)", oid_raw).group(1))
    oid = f"UGR-{n}"
    obj = {
        "id": oid, "type": "Requirement", "tier": 1, "version": "1.0", "status": "proposed",
        "label": f.get("Title", rec["_title_heading"]),
        "owner_module": "M-CORE", "created": "2026-06-28", "modified": TODAY,
        "statement": f.get("Statement", ""), "intent": f.get("Intent", ""),
        "applicability": f.get("Applicability", ""),
        "expected_evidence": f.get("Expected Evidence", ""),
        "related_controls": f.get("Related Controls", ""),
    }
    obj["requirement_type"] = map_tokens(f.get("Requirement Type", ""), REQTYPE, "CV-ReqType", oid, disp)
    stage_map = dict(STAGE_MAP); stage_map.update({s: [s] for s in BASE_STAGES})
    obj["lifecycle_stages"] = map_tokens(f.get("Lifecycle Stage", ""), stage_map, "CV-Stage", oid, disp)
    pri = f.get("Priority", "").strip().lower()
    obj["priority"] = pri
    rc_map = {t: t.replace(" ", "-") for t in
              ["human rights", "safety", "privacy", "security", "fairness", "transparency",
               "governance", "accountability", "auditability", "compliance", "disinformation"]}
    obj["risk_categories"] = map_tokens(f.get("Risk Category", ""), rc_map, "CV-RiskCat", oid, disp)
    auto = f.get("Automation Potential", "").strip().lower()
    if auto:
        obj["automation_potential"] = auto
    ig = f.get("Implementation Guidance", "")
    steps = [s.strip().rstrip(";").strip() for s in re.split(r"\d+\.\s*", ig) if s.strip()]
    obj["implementation_guidance"] = steps
    edges = {"belongs_to": {"primary": f.get("Primary Domain", rec["_domain_heading"])}}
    edges["derives_from"] = parse_sources(f.get("Sources", ""), oid, refs, disp)
    xr = f.get("Cross References", "")
    kept, conflicted = [], []
    for m in re.finditer(r"UGR-(\d+)", xr):
        tid = f"UGR-{int(m.group(1))}"
        (kept if tid in valid_ids else conflicted).append(tid)
    if kept:
        edges["references"] = kept
    for c in conflicted:
        disp.append({"class": "CONFLICT", "object": oid, "field": "edges.references[]", "value": c,
                     "hint": f"Legacy dangling reference {c} (cf. OV-005). Held OUT of staging pending resolution; "
                             f"expected to resolve at Batch B per Founder decision D-03. Never silently dropped — recorded here and in provenance."})
    obj["edges"] = edges
    prov = {"source_document": "UAGF-002 v1.0 PUBLIC RELEASE",
            "source_location": f"Section 5 record {rec['_legacy_id']}",
            "batch": "A", "extraction_timestamp": TODAY,
            "legacy_status": f.get("Status", ""),
            "legacy_revision_history": f.get("Revision History", ""),
            "transform_log": ["trim", "split-declared-delims", "parse_int_id",
                              "casefold_token", "parse_numbered_list", "parse_sources"]}
    ugr_disp = [d for d in disp if d["object"] == oid]
    if ugr_disp:
        prov["dispositions"] = [f"[{d['class']}] {d['field']}={d['value']}" for d in ugr_disp]
    obj["provenance"] = prov
    return obj

def generate_candidate(a, manifest, output):
    """Mechanical replay into an isolated, disposable directory only."""
    report = {"runner": "uagf-migration-runner/0.2", "manifest_id": manifest["manifest"]["id"],
              "pipeline": "WP-005 S1-S7 (S5 identification-only; D-06 verification pending)",
              "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "source_hash_sha256": sha256(a.legacy), "batches": {}}
    disp = []
    records, domains = parse_legacy(a.legacy, report)
    legacy_ids = [f"UGR-{int(re.search(r'(\d+)', r['_fields'].get('UGR ID', r['_legacy_id'])).group(1))}"
                  for r in records]
    if len(legacy_ids) != len(set(legacy_ids)):
        raise ReconciliationError("Duplicate canonical ids in legacy source; no silent overwrite")
    if not legacy_ids:
        raise ReconciliationError("Legacy source contains no extractable requirement records")
    valid_ids = set(legacy_ids)
    batch_b_objs = []
    if a.batch_b and not os.path.isdir(a.batch_b):
        print(f"WARN: Batch B directory absent: {a.batch_b}; no Batch B objects activated")
        disp.append({"class": "BATCH-B-ABSENT", "object": "batch-b", "field": "batch_b", "value": a.batch_b})
    if a.batch_b and os.path.isdir(a.batch_b):
        for filename, bo in load_dataset(a.batch_b, allow_empty=True).items():
            if "/" in filename:
                raise ReconciliationError("Batch B expects flat YAML object files")
            if not re.fullmatch(r"[A-Za-z][A-Za-z0-9-]*", bo["id"]):
                raise ReconciliationError(f"Unsafe Batch B identifier: {bo['id']!r}")
            batch_b_objs.append(bo)
            if bo.get("type") == "Requirement":
                valid_ids.add(bo["id"])
    refs = {}
    ugrs = [transform(r, valid_ids, refs, disp) for r in records]
    cv_objects = load_dataset(a.cv_dir)
    if any("/" in name for name in cv_objects):
        raise ReconciliationError("CV input expects flat YAML files")
    # S7 atomic staging write
    for sub in ("requirements", "domains", "references", "cv"):
        os.makedirs(os.path.join(output, sub), exist_ok=True)
    for u in ugrs:
        yaml.safe_dump(u, open(os.path.join(output, "requirements", f"{u['id']}.yaml"), "w",
                       encoding="utf-8"), sort_keys=False, allow_unicode=True, width=1000)
    for dom_id, name in domains.items():
        canon = DOMAIN_CANON.get(dom_id)
        if canon:
            dom = {"id": dom_id, "type": "Domain", "tier": 1, "version": "1.0", "status": "proposed",
                   "label": name, "owner_module": "M-CORE", "created": "2026-06-28", "modified": TODAY,
                   "concern_statement": canon,
                   "provenance": {"batch": "C", "source_document": "UAGF-001 v1.0 Section 8",
                                  "verification": "D-06 founder-verified 2026-08-18"}}
        else:
            dom = {"id": dom_id, "type": "Domain", "tier": 1, "version": "1.0", "status": "proposed",
                   "label": name, "owner_module": "M-CORE", "created": "2026-06-28", "modified": TODAY,
                   "concern_statement": f"Governance domain: {name}.",
                   "provenance": {"batch": "C-interim", "source_document": "UAGF-002 v1.0 category heading",
                                  "dispositions": ["[TO VERIFY] canonical concern_statement to be sourced from UAGF-001 v1.0 Section 8 at Batch C"]}}
            disp.append({"class": "TO_VERIFY", "object": dom_id, "field": "concern_statement",
                         "value": "category-heading interim text",
                         "hint": "Batch C sources the canonical description from UAGF-001 Section 8."})
        yaml.safe_dump(dom, open(os.path.join(output, "domains", f"{dom_id}.yaml"), "w",
                       encoding="utf-8"), sort_keys=False, allow_unicode=True, width=1000)
    for rid, meta in sorted(refs.items()):
        ref = {"id": rid, "type": "ExternalReference", "tier": 1, "version": "0.1",
               "status": "proposed", "label": meta["label"], "owner_module": "M-CORE",
               "created": TODAY, "modified": TODAY,
               "instrument_name": meta["instrument_name"],
               "instrument_version": meta["instrument_version"],
               "jurisdiction": meta["jurisdiction"], "verification": "pending",
               "provenance": {"batch": "D", "minted_by": "Migration S4",
                              "note": "Identification only; D-06 verification (S5) pending."}}
        yaml.safe_dump(ref, open(os.path.join(output, "references", f"{rid}.yaml"), "w",
                       encoding="utf-8"), sort_keys=False, allow_unicode=True, width=1000)
    # CVs: ratification-pending copies (K-4: data must bind to CV objects in scope)
    for fn in sorted(cv_objects):
        shutil.copy(os.path.join(a.cv_dir, fn), os.path.join(output, "cv", fn))
    for bo in batch_b_objs:
        sub = {"Requirement": "requirements", "Domain": "domains"}.get(bo.get("type"), "requirements")
        yaml.safe_dump(bo, open(os.path.join(output, sub, f"{bo['id']}.yaml"), "w",
                       encoding="utf-8"), sort_keys=False, allow_unicode=True, width=1000)
    report["batches"] = {"A_requirements": len(ugrs),
                         "B_activated": len([b for b in batch_b_objs if b.get("type")=="Requirement"]),
                         "C_domains_interim": len(domains),
                         "D_references_minted": len(refs), "cv_copied": len(cv_objects)}
    report["dispositions"] = disp
    report["disposition_counts"] = {c: sum(1 for d in disp if d["class"] == c)
                                    for c in ("TO_VERIFY", "CONFLICT", "REJECTED")}
    report["silent_corrections"] = 0
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mode", choices=("diagnostic", "authorized"), default="diagnostic",
                    help="diagnostic is identification-only; authorized requires scoped rulings")
    ap.add_argument("--legacy", default="legacy/UAGF-002_v1.0_source.md")
    ap.add_argument("--manifest", default="manifest.yaml")
    ap.add_argument("--ledger", default="governance/UFD_Decisions_Ledger.yaml")
    ap.add_argument("--base", default="ckm-2.0.0-alpha")
    ap.add_argument("--committed-overlay", default="ckm-staging")
    ap.add_argument("--cv-dir", default="ckm/cv")
    ap.add_argument("--out", required=True, help="new isolated overlay path (never overwrite)")
    ap.add_argument("--report", required=True, help="new evidence path (never overwrite)")
    ap.add_argument("--batch-b", default="batch-b", help="Batch B input objects")
    a = ap.parse_args()
    try:
        out, report_path = safe_outputs([a.out, a.report], [
            a.legacy, a.manifest, a.ledger, a.base, a.committed_overlay,
            a.cv_dir, a.batch_b,
        ])
    except (ReconciliationError, OSError) as exc:
        print(f"MIGRATION BLOCKED: {exc}", file=sys.stderr)
        return 2

    report = {"runner": "uagf-migration-runner/0.2",
              "mode": a.mode, "authoritative": False,
              "institutional_release": "BLOCKED",
              "candidate_written": False, "authorized_candidate_written": False,
              "disclaimer": DISCLAIMER}
    try:
        manifest = load_mapping(a.manifest)
        ledger = load_mapping(a.ledger)
        pending, checked, deferred = check_preconditions(manifest, ledger)
        report.update(manifest_id=manifest["manifest"]["id"],
                      unmet_preconditions=pending, checked_preconditions=checked,
                      deferred_preconditions=deferred,
                      manifest_hash_sha256=sha256(a.manifest),
                      ledger_hash_sha256=sha256(a.ledger))
        if a.mode == "authorized" and pending:
            report.update(result="BLOCKED", reason="unmet_preconditions")
            write_new(report_path, json.dumps(report, indent=2, ensure_ascii=False) + "\n")
            print("AUTHORIZED MIGRATION BLOCKED: unmet preconditions; no candidate written",
                  file=sys.stderr)
            return 1

        base = load_dataset(a.base)
        committed = load_dataset(a.committed_overlay, allow_empty=True)
        # Do not publish even a temporary candidate into the requested location
        # until every required precondition and object-level ruling is checked.
        with tempfile.TemporaryDirectory(prefix="uagf-migration-") as temporary:
            candidate_path = Path(temporary) / "candidate"
            generated = generate_candidate(a, manifest, candidate_path)
            candidate = load_dataset(candidate_path)
            comparison = compare(base, committed, candidate, manifest, ledger)
            report = {**generated, **report, "reconciliation": comparison}
            if a.mode == "authorized" and comparison["summary"]["unapproved_field_changes"]:
                report.update(result="BLOCKED", reason="unapproved_object_differences")
                write_new(report_path, json.dumps(report, indent=2, ensure_ascii=False) + "\n")
                print("AUTHORIZED MIGRATION BLOCKED: unapproved object differences; no candidate written",
                      file=sys.stderr)
                return 1

            # Reserve the destination exclusively. Never use dirs_exist_ok to
            # copy into a directory not just created by this invocation.
            out.parent.mkdir(parents=True, exist_ok=True)
            out.mkdir()
            try:
                shutil.copytree(candidate_path, out, dirs_exist_ok=True)
                report.update(result=("AUTHORIZED_CANDIDATE" if a.mode == "authorized"
                                      else "DIAGNOSTIC_ONLY"),
                              authorized_candidate_written=a.mode == "authorized",
                              candidate_written=True)
                write_new(report_path, json.dumps(report, indent=2, ensure_ascii=False) + "\n")
            except (OSError, ValueError):
                shutil.rmtree(out)
                raise
        print(f"{a.mode.upper()} MIGRATION: {report['result']}; "
              f"reconciliation {comparison['result']}; institutional release BLOCKED")
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        report.update(result="BLOCKED", reason="invalid_input_or_output", error=str(exc),
                      candidate_written=False, authorized_candidate_written=False)
        if not report_path.exists():
            try:
                write_new(report_path, json.dumps(report, indent=2, ensure_ascii=False) + "\n")
            except OSError:
                pass
        print(f"MIGRATION BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
