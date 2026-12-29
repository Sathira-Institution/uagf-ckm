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
FIELDS = ("id", "label", "priority", "statement", "intent", "applicability",
          "expected_evidence", "implementation_guidance", "related_controls",
          "lifecycle_stages", "edges", "risk_categories", "requirement_type")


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
    return dict(revision=REVISION, release=RELEASE, domains=domains, sources=sources, requirements=reqs)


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
