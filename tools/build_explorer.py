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


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Check the committed projection without writing")
    args = cli.parse_args()
    payload = json.dumps(project(), ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    output = "// Derived from the pinned CKM by tools/build_explorer.py. Do not edit.\nconst SNAPSHOT = " + payload + ";\n"
    if args.check:
        check(OUTPUT.read_bytes() == output.encode(), "Explorer projection needs rebuilding")
    else:
        OUTPUT.write_bytes(output.encode())
    print("Explorer snapshot • 57 files checked, 33 requirements, 11 domains, 7 sources, 90 pending mappings")


if __name__ == "__main__":
    main()
