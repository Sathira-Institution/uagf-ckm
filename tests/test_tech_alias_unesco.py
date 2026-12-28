"""TECH-ALIAS: identification-only, not source verification or authority."""
import hashlib
import json
from pathlib import Path

import pytest
import yaml

from migrate_ckm import parse_legacy, parse_sources
from test_phase2_reconciliation import migration, read, snapshot

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_ID = "REF-UNESCO-RECOMMENDATION-ON"
LEGACY_ID = "REF-UNESCO-AI"
TITLE = "UNESCO Recommendation on the Ethics of AI"
ALIASES = (TITLE, "UNESCO Recommendation on AI Ethics", "UNESCO AI Ethics")
# Preserve the existing full-title diagnostic metadata; adoption date / legal
# jurisdiction / locator verification are separate Founder decisions.
EXPECTED_META = {
    "instrument_name": TITLE,
    "instrument_version": "2021-11-24",
    "jurisdiction": "International",
    "label": TITLE,
}


@pytest.mark.parametrize("alias", (*ALIASES, LEGACY_ID, CANONICAL_ID))
@pytest.mark.parametrize("case", [str, str.lower, str.upper])
def test_unesco_aliases_have_single_stable_identity(alias, case):
    refs, disp = {}, []
    edges = parse_sources(case(alias), "UGR-TEST", refs, disp)
    assert refs == {CANONICAL_ID: EXPECTED_META}
    assert edges == [{"ref": CANONICAL_ID, "version": "2021-11-24", "verification": "pending"}]
    assert disp == []


@pytest.mark.parametrize("aliases", [ALIASES, tuple(reversed(ALIASES))])
def test_semicolon_aliases_converge_independent_of_order(aliases):
    refs, disp = {}, []
    edges = parse_sources("; ".join(aliases), "UGR-TEST", refs, disp)
    assert refs == {CANONICAL_ID: EXPECTED_META}
    assert len(edges) == 3
    assert all(e == {"ref": CANONICAL_ID, "version": "2021-11-24", "verification": "pending"} for e in edges)
    assert disp == []


@pytest.mark.parametrize("suffix,expected", [
    (", Article 50(4)", "Article 50(4)"),
    (": Paragraph 38", "Paragraph 38"),
    (" Section 23", "Section 23"),
    ("\tSections 30-36", "Sections 30-36"),
    (" , Clause 5.3", "Clause 5.3"),
    (" Annex A (Privacy)", "Annex A (Privacy)"),
    (" Govern Function", "Govern Function"),
    (": paragraph 38", "paragraph 38"),
])
def test_explicit_locator_boundary_accepts_identification_only(suffix, expected):
    refs, disp = {}, []
    edges = parse_sources("UNESCO AI Ethics" + suffix, "UGR-TEST", refs, disp)
    assert edges == [{"ref": CANONICAL_ID, "version": "2021-11-24",
                      "verification": "pending", "locator": expected}]
    assert refs == {CANONICAL_ID: EXPECTED_META}
    assert disp == []


@pytest.mark.parametrize("source", [
    "UNESCO AI EthicsX", "UNESCO AI Ethics X", "UNESCO AI Ethics: X",
    "UNESCO AI Ethics,", "UNESCO AI Ethics ArticleX", "UNESCO AI Ethics Paragraph38",
    "UNESCO AI Ethics: 2021", "UNESCO AI Ethics, : Paragraph 38",
    "EU AI ActX", "NIST AI RMF Govern FunctionX",
    # An unrecognized shorthand must not collide with the reserved obsolete ID.
    "UNESCO AI",
])
def test_malformed_known_title_is_flagged_without_mint_or_locator(source):
    refs, disp = {}, []
    edges = parse_sources(source, "UGR-TEST", refs, disp)
    assert edges == [] and refs == {}
    assert len(disp) == 1
    assert disp[0]["class"] == "TO_VERIFY" and disp[0]["value"] == source
    assert disp[0]["field"] == "sources"


@pytest.mark.parametrize("field,value", [
    ("instrument_version", "2021"),
    ("instrument_name", "Different instrument"),
    ("jurisdiction", "unknown"),
])
def test_conflicting_canonical_metadata_is_not_silently_overwritten(field, value):
    old = {**EXPECTED_META, field: value}
    refs, disp = {CANONICAL_ID: old.copy()}, []
    edges = parse_sources("UNESCO AI Ethics", "UGR-TEST", refs, disp)
    assert edges == [] and refs == {CANONICAL_ID: old}
    assert len(disp) == 1 and disp[0]["class"] == "CONFLICT"
    assert CANONICAL_ID in disp[0]["hint"] and field in disp[0]["hint"]


def test_preexisting_legacy_identity_is_not_silently_merged_or_minted():
    old = {**EXPECTED_META, "instrument_version": "2021"}
    refs, disp = {LEGACY_ID: old.copy()}, []
    edges = parse_sources(TITLE, "UGR-TEST", refs, disp)
    assert edges == [] and refs == {LEGACY_ID: old}
    assert len(disp) == 1 and disp[0]["class"] == "CONFLICT"


def test_unknown_source_still_flagged_pending_without_inventing_locator():
    refs, disp = {}, []
    edges = parse_sources("Example Unregistered Instrument", "UGR-TEST", refs, disp)
    assert len(edges) == 1 and edges[0]["verification"] == "pending"
    assert edges[0]["version"] == "unversioned" and "locator" not in edges[0]
    assert len(disp) == 1 and disp[0]["class"] == "TO_VERIFY"


def canonical_sha(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def test_every_legacy_edge_and_batch_b_edge_matches_pinned_prechange_evidence(tmp_path):
    # Golden digests captured BEFORE implementation from technical candidate
    # 9f619bb5c68a7fd27fb51d137f323ae64c5fbfc3, not regenerated after the fix.
    # 84 legacy Markdown-derived edges from 30 UGRs + 6 pass-through Batch B
    # YAML edges from 3 UGRs = 90. Batch B is not re-parsed or modified.
    before = snapshot()
    records, _ = parse_legacy(ROOT / "legacy/UAGF-002_v1.0_source.md", {})
    refs, disp, edges = {}, [], {}
    for rec in records:
        oid = "UGR-" + str(int(rec["_legacy_id"].split("-")[-1]))
        edges[oid] = parse_sources(rec["_fields"].get("Sources", ""), oid, refs, disp)
    assert len(records) == 30 and sum(map(len, edges.values())) == 84
    assert len(refs) == 7 and disp == []
    assert canonical_sha({"edges": edges, "refs": refs, "dispositions": disp}) == (
        "822426f947c12dea43ba37d0605af68fda95e31d27e551c7a2eb2ae50339b111")
    result, output, report = migration(tmp_path, "diagnostic")
    assert result.returncode == 0
    emitted = {}
    for path in (output / "requirements").glob("*.yaml"):
        obj = yaml.safe_load(path.read_text())
        emitted[obj["id"]] = obj["edges"]["derives_from"]
    assert len(emitted) == 33 and sum(map(len, emitted.values())) == 90
    assert canonical_sha(emitted) == "0d6a5ac9a67bbfb919bee069708735ec2ced2f89d4279146e8e93778a607246c"
    assert all(e["verification"] == "pending" for ee in emitted.values() for e in ee)
    assert read(report)["institutional_release"] == "BLOCKED"
    assert snapshot() == before


def test_cli_mints_one_reference_and_records_bad_tail_in_provenance(tmp_path):
    before = snapshot()
    source = tmp_path / "synthetic.md"
    source.write_text("# Category 1: Governance (DOM-GOV)\n"
                      "## UGR-999 — Synthetic parser test\n"
                      "| Field | Value |\n| UGR ID | UGR-999 |\n"
                      "| Sources | " + "; ".join((*ALIASES, "UNESCO AI EthicsX")) + " |\n")
    batch = tmp_path / "empty-batch"
    batch.mkdir()
    result, output, report = migration(tmp_path / "run", "diagnostic",
                                        legacy=source, batch_b=batch)
    assert result.returncode == 0, result.stderr
    assert sorted(p.stem for p in (output / "references").glob("*.yaml")) == [CANONICAL_ID]
    ref = yaml.safe_load((output / "references" / (CANONICAL_ID + ".yaml")).read_text())
    assert ref["instrument_version"] == "2021-11-24" and ref["verification"] == "pending"
    req = yaml.safe_load((output / "requirements" / "UGR-999.yaml").read_text())
    assert len(req["edges"]["derives_from"]) == 3
    assert all(e["ref"] == CANONICAL_ID and "locator" not in e and e["verification"] == "pending"
               for e in req["edges"]["derives_from"])
    assert "[TO_VERIFY] sources=UNESCO AI EthicsX" in req["provenance"]["dispositions"]
    assert read(report)["institutional_release"] == "BLOCKED"
    assert snapshot() == before
