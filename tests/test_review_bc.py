"""The review is evidence only and must expose even small source gaps."""
import json

import pytest

from review_bc import ROOT, layer_review, load_mapping, source_edges, sources
from test_phase2_reconciliation import run, snapshot


def test_current_review_is_complete_and_does_not_change_protected_inputs():
    before = snapshot()
    result = run("review_bc.py")
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert snapshot() == before
    assert report["institutional_release"] == "BLOCKED" and not report["authoritative"]
    assert report["comparison"] == "FAIL"
    fields = report["fields"]
    assert len({(f["path"], f["field"]) for f in fields}) == len(fields) == 148
    assert len({f["path"] for f in fields}) == 33
    assert report["fields_by_topic"] == dict(individual_review=4, lifecycle=90,
                                             domain_evidence=50, disclosure_evidence=4)
    assert all(f["scoped_decision_ref"] is None for f in fields)
    for oid, decision in [("DOM-FAIRNESS", "UFD-001"), ("UGR-52", "UFD-007")]:
        changes = {f["field"]: f for f in fields if f["id"] == oid}
        assert set(changes) == {"/status", "/ckm_release"}
        assert changes["/status"]["recorded_decision_refs"] == dict(before=decision, after=decision)
        assert changes["/status"]["before"]["value"] == "published"
        assert changes["/status"]["after"]["value"] == "proposed"
        assert changes["/ckm_release"]["after"] == {"present": False}
    edges = report["committed_edges"]
    assert len({(e["path"], e["pointer"]) for e in edges}) == len(edges) == 90
    assert len({e["ref"] for e in edges}) == 7
    assert report["missing_locators"] == 22
    assert report["unresolved_versions"] == 2
    assert report["version_mismatches"] == 0
    assert {e["id"] for e in edges if e["version_unresolved"]} == {"UGR-25", "UGR-26"}
    layers = report["layer_review"]
    staging = layers["alpha_to_committed"]
    assert staging["summary"]["objects_changed"] == 25
    assert staging["summary"]["field_changes"] == staging["summary"]["protected_field_changes"] == 73
    assert layers["alpha_to_replay"]["summary"]["field_changes"] == 221
    for oid in ("UGR-30", "UGR-31"):
        change = next(c for c in staging["changes"] if c["id"] == oid)
        assert {f["field"] for f in change["fields"]} == {"/ckm_release", "/status"}
        assert not any(f["id"] == oid for f in fields)
    assert all(e["edge_verification"] == e["ref_verification"] == "pending" for e in edges)
    assert all(s["comparison"] == "placeholder" for s in report["snapshot_review"])


def test_repeated_references_preserve_occurrences_and_conflicting_versions():
    edge = {"ref": "REF-A", "version": "1", "locator": "   "}
    view = {"ref": {"id": "REF-A", "type": "ExternalReference", "instrument_version": "1"},
            "req": {"id": "UGR-1", "type": "Requirement", "edges": {
                "derives_from": [edge, dict(edge, version="2", locator="Article 5")]}}}
    first, second = source_edges(view)
    assert first["pointer"] != second["pointer"]
    assert not first["has_locator"] and first["version_matches"]
    assert second["has_locator"] and not second["version_matches"]
    assert second["edge_verification"] is None
    del view["ref"]
    with pytest.raises(ValueError, match="Unknown reference"):
        source_edges(view)


def test_empty_view_cannot_report_clean_inventory():
    with pytest.raises(ValueError):
        source_edges({})


def test_layer_review_reports_reversions_without_adding_comparison_counts():
    record = {"id": "UGR-1", "type": "Requirement", "status": "published"}
    base = {"a.yaml": record}
    overlay = {"a.yaml": dict(record, status="proposed")}
    layers = layer_review(base, overlay, base, {"manifest": {"id": "example"}}, {"decisions": {}})
    assert layers["alpha_to_committed"]["comparison"] == "FAIL"
    assert layers["alpha_to_replay"]["comparison"] == "PASS"
    assert layers["alpha_to_replay"]["changes"] == []


@pytest.mark.parametrize("version", ["", None, "  ", 2024])
def test_missing_or_untyped_version_cannot_look_like_a_match(version):
    edge = {"ref": "REF-A", "version": version}
    view = {"ref": {"id": "REF-A", "type": "ExternalReference", "instrument_version": version},
            "req": {"id": "UGR-1", "type": "Requirement", "edges": {"derives_from": [edge]}}}
    with pytest.raises(ValueError, match="version"):
        source_edges(view)


def test_declared_digest_cannot_authenticate_missing_artifacts():
    manifest = load_mapping(ROOT / "manifest.yaml")
    for row in manifest["sources"]:
        row["content_hash"] = "0" * 64
    rows = sources(manifest, b"changed")
    assert sorted(r["comparison"] for r in rows) == ["artifact_not_checked"] * 2 + ["mismatch"]
    manifest["sources"].pop()
    with pytest.raises(ValueError):
        sources(manifest, b"changed")


def foundations_html(section=5):
    from html import escape
    from migrate_ckm import DOMAIN_CANON

    rows = "".join(f"<tr><td><strong>{k}</strong></td><td>A &amp; B</td>"
                   f"<td>{escape(v)}</td></tr>" for k, v in DOMAIN_CANON.items())
    return ('<table><tr><td>Document Code</td><td>UAGF-001</td></tr>'
            '<tr><td>Version</td><td>1.0</td></tr></table>'
            f'<h2>{section}. The 10 AI Governance Domains <span>Normative</span></h2>'
            '<table><tr><th>Code</th><th>Domain</th><th>Description</th></tr>'
            + rows + '</table>')


def test_local_foundations_evidence_separates_locator_from_description(tmp_path):
    source = tmp_path / "external.txt"
    raw = foundations_html().encode()
    source.write_bytes(raw)
    result = run("review_bc.py", "--foundations", str(source))
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    evidence = report["foundations_review"]
    assert evidence["observed_section"] == 5 and evidence["manifest_section"] == 8
    assert not evidence["section_matches_manifest"]
    assert len(evidence["domains"]) == 10
    assert all(row["matches_replay"] and row["matches_generator"]
               and not row["matches_committed"] and not row["label_matches_committed"]
               and row["source_label"] == "A & B" for row in evidence["domains"])
    assert source.read_bytes() == raw and report["comparison"] == "FAIL"
    assert report["institutional_release"] == "BLOCKED" and not report["authoritative"]
    assert report["summary"]["unapproved_field_changes"] == 148
    assert all(s["comparison"] == "placeholder" for s in report["snapshot_review"])


@pytest.mark.parametrize("old,new", [
    ("UAGF-001", "UAGF-002"), ("1.0", "1.1"), ("Normative", "Informative"),
    ("DOM-GOV", "DOM-RISK"), ("DOM-DATA", "DOM-UNKNOWN"), ("Description", "Notes"),
    ("A &amp; B", " "), ("</table>", ""), ("<h2>", "<h2>5. Other</h2><h2>"),
])
def test_foundations_rejects_ambiguous_or_invalid_input(old, new):
    from tools.review.review_foundations import parse_source

    with pytest.raises(ValueError):
        parse_source(foundations_html().replace(old, new).encode())


def test_foundations_requires_one_complete_source():
    from tools.review.review_foundations import parse_source

    raw = foundations_html().encode()
    for invalid in (b"", raw + raw, raw[:raw.rindex(b"<tr>")] + b"</table>"):
        with pytest.raises(ValueError):
            parse_source(invalid)


def test_foundations_does_not_normalize_changed_wording():
    from migrate_ckm import DOMAIN_CANON
    from tools.review.review_foundations import compare_source

    raw = foundations_html(8).replace(DOMAIN_CANON["DOM-GOV"], "Changed.").encode()
    view = {f"domains/{k}.yaml": {"id": k, "label": "A & B", "concern_statement": v}
            for k, v in DOMAIN_CANON.items()}
    result = compare_source(raw, "UAGF-001 Foundations v1.0 §8", view, view)
    assert result["section_matches_manifest"]
    assert [r["id"] for r in result["domains"] if not r["matches_replay"]] == ["DOM-GOV"]
    assert sum(r["matches_generator"] for r in result["domains"]) == 9


@pytest.fixture(scope="module")
def triage_review():
    before = snapshot()
    result = run("review_bc.py", "--triage")
    assert result.returncode == 0, result.stderr
    assert before == snapshot()
    return json.loads(result.stdout)


def test_triage_accounts_for_every_change_without_approving_it(triage_review):
    from collections import Counter
    report = triage_review
    assert report["comparison"] == "FAIL" and report["institutional_release"] == "BLOCKED"
    assert report["summary"]["unapproved_field_changes"] == 148
    assert not report["authoritative"]
    rows = report["fields"]
    assert len({(r["path"], r["field"]) for r in rows}) == len(rows) == 148
    assert all(r["scoped_decision_ref"] is None for r in rows)
    assert Counter(r["triage"]["action"] for r in rows) == {
        "separate_lifecycle": 94, "retain_intent": 20, "correct": 33, "defer": 1}
    assert Counter(r["triage"]["origin"] for r in rows) == {
        "preexisting_layer_gap": 94, "generator_15520e3": 54}
    assert {r["id"] for r in rows if r["triage"]["individual_review"]} == {
        "DOM-FAIRNESS", "UGR-52"}
    assert all(r["protected"] == (r["triage"]["action"] == "separate_lifecycle") for r in rows)
    assert not any(r["triage"]["action"] == "retain_intent" and r["field"] not in {
        "/concern_statement", "/provenance/batch"} for r in rows)


def test_triage_preserves_pending_evidence(triage_review):
    rows = triage_review["fields"]
    assert sum(r["field"] == "/provenance/dispositions/0" and
               r["triage"]["action"] == "correct" for r in rows) == 11
    assert {r["field"] for r in rows if r["triage"]["action"] == "defer"} == {"/jurisdiction"}
    assert {r["id"] for r in rows if r["triage"]["reason"] == "instrument_date"} == {
        "UGR-25", "REF-UNESCO-RECOMMENDATION-ON"}


@pytest.mark.parametrize("fault", ["missing", "duplicate", "wrong_value", "wrong_group",
                                  "new_scope", "new_input", "wrong_pointer", "empty"])
def test_triage_refuses_drift_even_with_same_counts(triage_review, fault):
    from copy import deepcopy
    from tools.review.review_triage import annotate

    review = deepcopy(triage_review)
    rows = review["fields"]
    for row in rows:
        del row["triage"]
    if fault == "missing":
        rows.pop()
    elif fault == "duplicate":
        rows[0] = rows[1]
    elif fault == "wrong_value":
        rows[0]["after"] = {"present": True, "value": None}
    elif fault == "wrong_group":
        rows[0]["protected"] = not rows[0]["protected"]
    elif fault == "new_scope":
        rows[0]["scoped_decision_ref"] = "UFD-008"
    elif fault == "new_input":
        review["input_semantic_sha256"]["ledger"] = "changed"
    elif fault == "wrong_pointer":
        rows[0]["field"] = "/other"
    else:
        rows.clear()
    with pytest.raises(ValueError):
        annotate(review)
    assert all("triage" not in row for row in rows)


@pytest.fixture(scope="module")
def sandbox_review():
    before = snapshot()
    result = run("review_bc.py", "--sandbox")
    assert result.returncode == 0, result.stderr
    assert before == snapshot()
    return json.loads(result.stdout)


def test_sandbox_preserves_the_entire_review_and_lifecycle(sandbox_review, triage_review):
    trial = sandbox_review["sandbox"]
    assert {k: v for k, v in sandbox_review.items() if k != "sandbox"} == triage_review
    assert trial["institutional_release"] == "BLOCKED" and not trial["authoritative"]
    groups = trial["lifecycle"]
    assert len(groups) == 32
    assert {g["id"] for g in groups if g["individual_review"]} == {"UGR-52", "DOM-FAIRNESS"}
    assert sum(len(g["fields"]) for g in groups) == 94
    assert all(g["action"] == "hold" and g["fields"]["/status"]["committed"]["value"] == "published"
               and g["fields"]["/status"]["replay"]["value"] == "proposed" for g in groups)
    residual = trial["committed_to_trial"]
    assert residual["result"] == "FAIL"
    assert residual["summary"]["unapproved_field_changes"] == 147
    assert residual["summary"]["protected_field_changes"] == 94


def test_sandbox_only_changes_exact_correction_set(sandbox_review):
    trial = sandbox_review["sandbox"]
    expected = {(r["path"], r["field"]) for r in sandbox_review["fields"]
                if r["triage"]["action"] == "correct"}
    delta = trial["replay_to_trial"]
    assert delta["summary"]["field_changes"] == len(expected) == 33
    assert delta["summary"]["objects_changed"] == 12
    assert delta["summary"]["protected_field_changes"] == 0
    assert {(o["path"], f["field"]) for o in delta["changes"] for f in o["fields"]} == expected
    for obj in delta["changes"]:
        for field in obj["fields"]:
            assert field["scoped_decision_ref"] is None
            value = field["after"]["value"]
            if field["field"].endswith("version"):
                assert value == "2021-11-23"
            elif field["field"].endswith("/0"):
                assert value.startswith("[TO_VERIFY]")
            elif field["field"].endswith("source_document"):
                assert "pending" in value and "§" not in value
            else:
                assert value == "pending"
    assert trial["pending_edges"] == 90


def test_sandbox_observed_section_is_provisional(tmp_path):
    src = tmp_path / "export.html"
    src.write_text(foundations_html(5))
    result = run("review_bc.py", "--sandbox", "--foundations", src)
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    delta = data["sandbox"]["replay_to_trial"]
    locators = [f["after"]["value"] for c in delta["changes"] for f in c["fields"]
                if f["field"] == "/provenance/source_document"]
    assert len(locators) == 10 and all("§5" in v and "pending" in v for v in locators)
    assert data["comparison"] == "FAIL"
    from migrate_ckm import DOMAIN_CANON
    src.write_text(foundations_html(5).replace(DOMAIN_CANON["DOM-SAFETY"], "Changed"))
    refused = run("review_bc.py", "--sandbox", "--foundations", src)
    assert refused.returncode != 0 and not refused.stdout


@pytest.mark.parametrize("fault", ["added", "omitted", "new_authority", "changed_status",
                                   "wrong_original", "jurisdiction"])
def test_sandbox_rejects_scope_drift(sandbox_review, fault):
    from copy import deepcopy
    from tools.review.review_sandbox import check_scope

    trial = deepcopy(sandbox_review["sandbox"])
    delta = trial["replay_to_trial"]
    residual = trial["committed_to_trial"]
    fields = delta["changes"][0]["fields"]
    if fault == "added":
        fields.append(dict(fields[0], field="/label"))
    elif fault == "omitted":
        fields.pop()
    elif fault == "new_authority":
        fields[0]["scoped_decision_ref"] = "UFD-008"
    elif fault == "changed_status":
        next(f for c in residual["changes"] for f in c["fields"]
             if f["field"] == "/status")["after"]["value"] = "published"
    elif fault == "wrong_original":
        fields[0]["before"] = {"present": False, "value": None}
    else:
        fields[0]["field"] = "/jurisdiction"
    with pytest.raises(ValueError):
        check_scope(sandbox_review["fields"], delta, residual)


@pytest.mark.parametrize("bad", [{"ref": "REF-OTHER"}, {"version": "unversioned"},
                                 {"verification": "verified"}, {"locator": "Paragraph 38"}])
def test_sandbox_refuses_unexpected_unesco_edge_without_mutation(bad):
    from copy import deepcopy
    from reconcile_ckm import load_dataset
    from tools.review.review_sandbox import REQUIREMENT, trial_copy

    # Only the ten domain records and the two UNESCO-related records are needed here.
    from migrate_ckm import DOMAIN_CANON
    data = load_dataset(ROOT / "ckm-2.0.0-alpha")
    for obj in data.values():
        if obj["id"] in DOMAIN_CANON:
            obj["provenance"]["batch"] = "C"
    data["references/REF-UNESCO-RECOMMENDATION-ON.yaml"]["instrument_version"] = "2021-11-24"
    edge = data[REQUIREMENT]["edges"]["derives_from"][2]
    edge["version"] = "2021-11-24"
    edge.update(bad)
    original = deepcopy(data)
    with pytest.raises(ValueError, match="Unexpected UNESCO"):
        trial_copy(data, data)
    assert data == original


def test_sandbox_graph_explains_status_differences_without_masking_them(sandbox_review):
    trial = sandbox_review["sandbox"]
    graph = trial["jsonld_review"]
    assert graph["node_count"] == 57
    assert graph["changed_status_ids"] == sorted(g["id"] for g in trial["lifecycle"])
    assert graph["replay_equals_trial"] is True
    assert trial["committed_to_trial"]["summary"]["field_changes"] == 147


@pytest.mark.parametrize("fault", ["extra", "missing", "wrong_status"])
def test_sandbox_fails_on_unexplained_graph_change(fault):
    from tools.review.review_sandbox import graph_review
    before = {"d": {"type": "Domain", "id": "DOM-X", "status": "published"}}
    replay = {"d": dict(before["d"], status="proposed")}
    if fault == "extra":
        replay["d"]["label"] = "Altered"
    elif fault == "missing":
        replay.clear()
    else:
        replay["d"]["status"] = "deprecated"
    with pytest.raises(ValueError):
        graph_review(before, replay, replay, [{"id": "DOM-X"}])


@pytest.fixture(scope="module")
def lifecycle_report():
    before = snapshot()
    result = run("review_bc.py", "--lifecycle")
    assert result.returncode == 0, result.stderr
    assert snapshot() == before
    return json.loads(result.stdout)


def test_lifecycle_keeps_both_views_and_all_gates(lifecycle_report, sandbox_review):
    report = lifecycle_report
    assert {k: v for k, v in report.items() if k != "lifecycle_review"} == sandbox_review
    plan = report["lifecycle_review"]
    assert plan["checked_alpha_files"] == 57
    assert plan["actions"] == {"preserve_history": 19, "review_sources": 11,
                               "review_fairness": 1, "review_ugr52": 1}
    assert not plan["authoritative"] and plan["institutional_release"] == "BLOCKED"
    rows = plan["records"]
    assert len({r["id"] for r in rows}) == len(rows) == 32
    assert sum(len(r["protected"]) for r in rows) == 94
    assert sum(r["pending_edges"] for r in rows) == 41
    assert sum(r["missing_locators"] for r in rows) == 12
    assert all(r["proposed_transition"] is None for r in rows)
    assert all(r["history"]["status"] == "published" and
               r["draft"]["status"] == "proposed" and
               "ckm_release" not in r["draft"] for r in rows)
    assert all(r["history"]["ckm_release"] == "2.0.0-alpha" for r in rows)
    assert all(not r["other_replay_fields"] and not r["other_trial_fields"]
               for r in rows if r["action"] != "review_sources")
    mapping = {r["id"]: r for r in rows}
    for oid, ref in [("DOM-FAIRNESS", "UFD-001"), ("UGR-52", "UFD-007")]:
        row = mapping[oid]
        assert row["history"]["ratified_by"] == row["draft"]["ratified_by"] == ref
        assert row["individual_review"] and len(row["protected"]) == 2
    assert len(mapping["UGR-25"]["other_replay_fields"]) == 2
    assert mapping["UGR-25"]["other_trial_fields"] == ["/edges/derives_from/2/version"]
    assert "UGR-30" not in mapping and "UGR-31" not in mapping


@pytest.mark.parametrize("fault", ["duplicate", "missing", "wrong_ref", "overlay", "lost_flag",
                                   "wrong_pair", "trial_drift", "missing_ruling", "rescope"])
def test_lifecycle_rejects_broken_chain(sandbox_review, fault):
    from copy import deepcopy
    from reconcile_ckm import load_dataset
    from tools.review.review_lifecycle import reconcile_lifecycle
    report = deepcopy(sandbox_review)
    rows = report["sandbox"]["lifecycle"]
    entry = next(r for r in rows if r["id"] == "DOM-FAIRNESS")
    root = ROOT / "ckm-2.0.0-alpha"
    base = load_dataset(root)
    overlay = load_dataset(ROOT / "ckm-staging")
    ledger = load_mapping(ROOT / "governance/UFD_Decisions_Ledger.yaml")
    if fault == "duplicate":
        rows[-1] = rows[0]
    elif fault == "missing":
        rows.pop()
    elif fault == "wrong_ref":
        entry["recorded_decision_refs"]["after"] = "UFD-007"
    elif fault == "overlay":
        overlay[entry["path"]] = base[entry["path"]]
    elif fault == "lost_flag":
        entry["individual_review"] = False
    elif fault == "wrong_pair":
        entry["fields"]["/status"]["replay"]["value"] = "published"
    elif fault == "trial_drift":
        report["sandbox"]["committed_to_trial"]["changes"].pop()
    elif fault == "missing_ruling":
        del ledger["decisions"]["UFD-001"]["signed_by"]
    else:
        ledger["decisions"]["UFD-008"]["migration_scope"] = [{"extra": True}]
    with pytest.raises(ValueError):
        reconcile_lifecycle(report, root, base, overlay, ledger)


@pytest.mark.parametrize("relative", ["release_manifest.json", "domains/DOM-GOV.yaml"])
def test_lifecycle_rejects_altered_archive(tmp_path, relative):
    import shutil
    from reconcile_ckm import load_dataset
    from tools.review.review_lifecycle import verify_archive
    root = tmp_path / "archive"
    shutil.copytree(ROOT / "ckm-2.0.0-alpha", root)
    base = load_dataset(root)
    path = root / relative
    path.write_bytes(path.read_bytes() + b"\n")
    with pytest.raises(ValueError):
        verify_archive(root, base)


def test_policy_trial_preserves_prior_evidence_and_held_fields(lifecycle_report):
    before = snapshot()
    result = run("review_bc.py", "--policy-trial")
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    policy = report.pop("policy_trial")
    assert report == lifecycle_report and before == snapshot()
    assert policy["institutional_release"] == "BLOCKED" and not policy["authoritative"]
    assert policy["committed_to_policy"]["result"] == "FAIL"
    assert policy["committed_to_policy"]["summary"]["unapproved_field_changes"] == 146
    assert policy["committed_to_policy"]["summary"]["protected_field_changes"] == 94
    assert policy["sandbox_to_policy"]["summary"]["field_changes"] == 1
    assert policy["checks"]["A"] == 19 and policy["checks"]["B"] == 10
    assert policy["checks"]["C"] == "2021-11-23" and policy["checks"]["D"] == "unknown"
    assert policy["checks"]["E"] == "UFD-001" and policy["checks"]["F"] == "UFD-007"
    assert policy["checks"]["G"] == "recommended"
    assert policy["pending_edges"] == 90 and policy["missing_locators"] == 22


@pytest.fixture(scope="module")
def policy_inputs():
    from tempfile import TemporaryDirectory
    from reconcile_ckm import load_dataset, merged_view
    from tools.review.review_sandbox import trial_copy
    with TemporaryDirectory() as work:
        result = run("migrate_ckm.py", "--mode", "diagnostic", "--out", work + "/raw",
                     "--report", work + "/report.json")
        assert result.returncode == 0
        raw = load_dataset(work + "/raw")
    committed = merged_view(load_dataset(ROOT / "ckm-2.0.0-alpha"), load_dataset(ROOT / "ckm-staging"))
    return trial_copy(raw, committed), committed


@pytest.mark.parametrize("fault", ["history", "domain", "date", "jurisdiction", "fairness",
                                    "activation", "escalation", "extra", "verification"])
def test_policy_rejects_unintended_change(lifecycle_report, policy_inputs, fault):
    from copy import deepcopy
    from tools.review.review_policy import check_policy, policy_copy
    from tools.review.review_sandbox import REF
    original, committed = policy_inputs
    copy = deepcopy(original)
    policy = policy_copy(original, committed)
    assert original == copy
    if fault == "history":
        policy["cv/CV-Auto.yaml"]["status"] = "published"
    elif fault == "domain":
        policy["domains/DOM-GOV.yaml"]["provenance"]["verification"] = "verified"
    elif fault == "date":
        policy["requirements/UGR-25.yaml"]["edges"]["derives_from"][2]["version"] = "2021-11-24"
    elif fault == "jurisdiction":
        policy[f"references/{REF}.yaml"]["jurisdiction"] = "International"
    elif fault == "fairness":
        del policy["domains/DOM-FAIRNESS.yaml"]["ratified_by"]
    elif fault == "activation":
        del policy["requirements/UGR-52.yaml"]["ratified_by"]
    elif fault == "escalation":
        policy["requirements/UGR-52.yaml"]["conformance_level"] = "mandatory"
    elif fault == "extra":
        policy["requirements/UGR-27.yaml"]["label"] = "Changed"
    else:
        policy["requirements/UGR-52.yaml"]["edges"]["derives_from"][0]["verification"] = "verified"
    with pytest.raises(ValueError):
        check_policy(lifecycle_report, committed, original, policy, source_edges)
