"""Build the read-only Explorer projection from the pinned Alpha snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from strict_yaml import load_yaml_file

REVISION = "38c1c20372c020e31137cefdb7e6bdb1d361a7e5"
RELEASE = "2.0.0-alpha"
MANIFEST = "ab50409c2104b171247e98de2a2a78d8a02cc05ac295200d8422b181614ded03"
FOLDER = ROOT / ("ckm-" + RELEASE)
OUTPUT = ROOT / "explorer" / "snapshot.js"
FIELDS = ("id", "label", "version", "status", "priority", "statement", "intent", "applicability",
          "expected_evidence", "implementation_guidance", "related_controls",
          "lifecycle_stages", "edges", "risk_categories", "requirement_type")


# Editorial navigation aids, distinct from the pending CKM derivations.
# Links checked against issuing institutions on 2026-12-29. No clause-level
# verification or edition resolution is inferred from the existence of a link.
OFFICIAL_LINKS = {
    "REF-EUAIA": ("https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng", "regulation_text"),
    "REF-ISO42001": ("https://www.iso.org/standard/42001", "catalogue_only"),
    "REF-NIST-AIRMF": ("https://doi.org/10.6028/NIST.AI.100-1", "versioned_document"),
    "REF-OECD-AIP": ("https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0449", "current_text_edition_review"),
    "REF-TH-PDPA": ("https://www.ratchakitcha.soc.go.th/DATA/PDF/2562/A/069/T_0052.PDF", "gazette_text"),
    "REF-C2PA": ("https://spec.c2pa.org/", "edition_selection_pending"),
    "REF-UNESCO-RECOMMENDATION-ON": ("https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence", "edition_selection_pending"),
}
SOURCE_FIELDS = ("id", "instrument_name", "instrument_version", "jurisdiction",
                 "status", "verification", "provenance")


def check(condition, message):
    if not condition:
        raise ValueError(message)


def project():
    manifest = (FOLDER / "release_manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() == MANIFEST, "Review the new manifest before updating pins")
    files = json.loads(manifest)["files"]
    check(set(files) == {p.relative_to(FOLDER).as_posix() for p in FOLDER.rglob("*.yaml")}, "Inventory mismatch")
    rows = {}
    for path, digest in files.items():
        fp = FOLDER / path
        check(hashlib.sha256(fp.read_bytes()).hexdigest() == digest, f"Digest mismatch at {path}")
        record = load_yaml_file(fp)
        key = record["id"]
        check(key == fp.stem and key not in rows, f"Unexpected ID in {path}")
        rows[key] = record
    domains = {k: v["label"] for k, v in rows.items() if v["type"] == "Domain"}
    sources = {k: v["label"] for k, v in rows.items() if v["type"] == "ExternalReference"}
    reqs = [{k: r[k] for k in FIELDS} for r in rows.values() if r["type"] == "Requirement"]
    reqs.sort(key=lambda v: int(v["id"][4:]))
    ids = {r["id"] for r in reqs}
    count = 0
    for req in reqs:
        edges = req["edges"]
        check(edges["belongs_to"]["primary"] in domains, "Unknown domain")
        check(set(edges["references"]) <= ids, "Unknown linked requirement")
        for link in edges["derives_from"]:
            check(link["ref"] in sources and link["verification"] == "pending",
                  "Review source and verification labels before updating the UI")
            count += 1
    check((len(rows), len(ids), len(domains), len(sources), count) == (57, 33, 11, 7, 90),
          "Unexpected Alpha scope")
    # Source authority metadata stays verbatim; official links are editorial.
    check(set(sources) == set(OFFICIAL_LINKS), "Review the source navigation inventory")
    source_details = {
        key: {
            **{k: rows[key][k] for k in SOURCE_FIELDS},
            "official_navigation": {"url": OFFICIAL_LINKS[key][0],
                                    "kind": OFFICIAL_LINKS[key][1],
                                    "checked_on": "2026-12-29",
                                    "mapping_verification": "not_established"}
        }
        for key in sources
    }
    coverage = {"activated": len(ids), "target_informational": 45,
                "gap": 45 - len(ids), "target_authority": "informational_only",
                "source": "manifest.yaml#L182-L184"}
    return dict(revision=REVISION, release=RELEASE, manifest_sha256=MANIFEST,
                institutional_release="BLOCKED", coverage=coverage, domains=domains,
                sources=sources, source_details=source_details, requirements=reqs)


# Review-only projection, deliberately outside the CKM. Updating this digest
# requires an explicit review of a new register; it is not a trust decision.
REVIEW_REGISTER_SHA256 = "888dcf712c6e03dc36ba68d1602055df71f69027213c1ddb5dd41c1e8c4fd01d"
REVIEW_REGISTER_COMMIT = "e29c3d2142e0a951361144b8040ce95164296103"
REVIEW_REGISTER_PATH = ROOT / "docs/reviews/accuracy-gate-2026-12-30.json"
PROJECTION_BEGIN = "// BEGIN GENERATED REVIEW PROJECTION (review-only, not CKM)"
PROJECTION_END = "// END GENERATED REVIEW PROJECTION"


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def typed(record, key):
    return {"present": True, "value": record[key]} if key in record else {"present": False}


def review_projection(snapshot, register_bytes):
    check(hashlib.sha256(register_bytes).hexdigest() == REVIEW_REGISTER_SHA256,
          "Review register digest differs from independent pinned evidence")
    review = json.loads(register_bytes)
    check(review["snapshot_commit"] == snapshot["revision"] == REVISION and
          snapshot["manifest_sha256"] == MANIFEST and review["authoritative"] is False and
          review["status"] == "review_only" and review["human_reviews_completed"] == 0 and
          review["verification_promotions"] == 0 and review["legal_equivalence_confirmed"] == 0,
          "Review identity/authority mismatch")
    requirements = {r["id"]: r for r in snapshot["requirements"]}
    reference = snapshot["source_details"]
    req = {}
    edges = {}
    for row in review["requirements"]:
        rid = row["id"]
        check(rid in requirements and rid not in req, "Unexpected requirement review row")
        r = requirements[rid]
        check(row["statement"] == typed(r, "statement") and
              row["applicability"] == typed(r, "applicability") and
              row["historical_status"] == typed(r, "status") and
              row["mapping_count"] == row["mapping_pending_count"] == len(r["edges"]["derives_from"]) and
              row["may_present_as_verified_legal_duty"] is False and
              row["legal_applicability"] == "not_assessed",
              "Requirement review does not match historical record: " + rid)
        req[rid] = {k: row[k] for k in (
            "id", "statement", "applicability", "historical_status", "review_disposition",
            "scope_risk_flags", "reader_guidance_en", "reader_guidance_th",
            "legal_applicability", "may_present_as_verified_legal_duty", "human_review_status")}
    for row in review["mappings"]:
        rid = row["id"]
        pointer = row["pointer"]
        index = int(pointer.split("/")[-1])
        check(pointer == "/edges/derives_from/" + str(index) and index >= 0,
              "Exact occurrence pointer required")
        edge = requirements[rid]["edges"]["derives_from"][index]
        ref = reference[edge["ref"]]
        key = rid + ":" + str(index)
        check(key not in edges and row["ref"] == edge["ref"] and
              row["historical_version"] == typed(edge, "version") and
              row["historical_reference_version"] == typed(ref, "instrument_version") and
              row["historical_locator"] == typed(edge, "locator") and
              row["historical_edge_verification"] == edge["verification"] == "pending" and
              row["historical_reference_verification"] == ref["verification"] == "pending" and
              row["source_mapping_status"] == "pending" and
              row["may_present_as_verified_support"] is False and
              row["legal_applicability"] == "not_assessed",
              "Review occurrence does not match exact historic edge: " + key)
        edges[key] = {k: row[k] for k in (
            "id", "pointer", "ref", "historical_version", "historical_reference_version",
            "historical_locator", "historical_edge_verification", "historical_reference_verification",
            "display_disposition", "reader_guidance_en", "reader_guidance_th",
            "source_read_status", "source_review_state", "source_review_scope", "observation_url",
            "candidate_locator_or_edition", "candidate_scope_only", "source_mapping_status",
            "human_review_status", "may_present_as_verified_support", "legal_applicability")}
    expected = {r["id"] + ":" + str(i) for r in requirements.values()
                for i, _ in enumerate(r["edges"]["derives_from"])}
    check(set(req) == set(requirements) and set(edges) == expected and
          len(req) == 33 and len(edges) == 90, "Incomplete review projection")
    return {"snapshot_revision": REVISION, "snapshot_manifest_sha256": MANIFEST,
            "snapshot_payload_sha256": hashlib.sha256(compact(snapshot).encode()).hexdigest(),
            "register_sha256": REVIEW_REGISTER_SHA256, "register_commit": REVIEW_REGISTER_COMMIT,
            "status": "review_only", "requirements": req, "occurrences": edges}


def review_block(snapshot):
    projection = compact(review_projection(snapshot, REVIEW_REGISTER_PATH.read_bytes()))
    digest = hashlib.sha256(projection.encode()).hexdigest()
    return (PROJECTION_BEGIN + "\nconst reviewProjection = " + projection +
            ";\nconst reviewProjectionDigest = " + json.dumps(digest) + ";\n" + PROJECTION_END)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Check the committed projection without writing")
    args = cli.parse_args()
    snapshot = project()
    payload = compact(snapshot)
    output = "// Derived from the pinned CKM by tools/build_explorer.py. Do not edit.\nconst SNAPSHOT = " + payload + ";\n"
    if args.check:
        check(OUTPUT.read_bytes() == output.encode(), "Explorer projection needs rebuilding")
    else:
        OUTPUT.write_bytes(output.encode())
    app = ROOT / "explorer" / "app.js"
    app_text = app.read_text(encoding="utf-8")
    # Existing release tools can still validate the historical snapshot before
    # this presentation layer is introduced; this candidate always has markers.
    check(app_text.count(PROJECTION_BEGIN) == app_text.count(PROJECTION_END) == 1,
          "Missing independent review projection markers")
    start = app_text.index(PROJECTION_BEGIN)
    end = app_text.index(PROJECTION_END) + len(PROJECTION_END)
    expected = review_block(snapshot)
    if args.check:
        check(app_text[start:end] == expected, "Review projection needs regeneration")
    else:
        app.write_text(app_text[:start] + expected + app_text[end:], encoding="utf-8")
    print("Explorer review projection • 33 exact requirements, 90 exact historical occurrences; pending, no verification")
    print("Explorer snapshot • 57 files checked, 33 requirements, 11 domains, 7 sources, 90 pending mappings")


if __name__ == "__main__":
    main()
