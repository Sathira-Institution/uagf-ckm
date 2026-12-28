"""Regression coverage for dataset loading; no empty or incomplete-input PASS."""
import json
from pathlib import Path
import subprocess
import sys

import pytest

import validate_ckm


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("case", ["missing", "empty", "non_yaml", "file"])
def test_cli_rejects_unavailable_or_empty_dataset(tmp_path, case):
    dataset = tmp_path / "input"
    if case in ("empty", "non_yaml"):
        dataset.mkdir()
    if case == "non_yaml":
        (dataset / "README.md").write_text("No canonical objects here.")
    if case == "file":
        dataset.write_text("id: DOM-TEST\n")
    report_path = tmp_path / "report.json"
    result = subprocess.run(
        [sys.executable, str(ROOT / "validate_ckm.py"), str(dataset),
         "-q", "-o", str(report_path)], capture_output=True, text=True,
    )
    assert result.returncode == 1
    report = json.loads(result.stdout)
    assert report == json.loads(report_path.read_text())
    assert report["result"] == "FAIL"
    assert report["objects_loaded"] == 0
    assert report["error_count"] >= 1
    assert any(f["field"] == "dataset" for f in report["findings"])
    assert "Traceback" not in result.stderr


@pytest.mark.parametrize("contents", ["", "- not-a-mapping\n", "items: [broken\n"])
def test_cli_rejects_files_without_loadable_objects(tmp_path, contents):
    (tmp_path / "invalid.yaml").write_text(contents)
    result = subprocess.run(
        [sys.executable, str(ROOT / "validate_ckm.py"), str(tmp_path), "-q"],
        capture_output=True, text=True,
    )
    assert result.returncode == 1
    report = json.loads(result.stdout)
    assert report["result"] == "FAIL"
    assert report["objects_loaded"] == 0
    assert report["error_count"] >= 1


def test_directory_read_error_is_not_ignored_after_loading_objects(tmp_path, monkeypatch):
    source = ROOT / "ckm-2.0.0-alpha/domains/DOM-HUMAN.yaml"
    (tmp_path / "valid.yaml").write_bytes(source.read_bytes())

    def partial_walk(root, onerror=None):
        yield str(tmp_path), [], ["valid.yaml"]
        error = PermissionError(13, "Permission denied", str(tmp_path / "blocked"))
        if onerror is not None:
            onerror(error)

    monkeypatch.setattr(validate_ckm.os, "walk", partial_walk)
    objects, errors = validate_ckm.load(tmp_path)
    assert len(objects) == 1
    assert any(f["severity"] == "error" and f["field"] == "dataset"
               for f in errors)


def test_file_read_error_does_not_allow_partial_dataset_to_pass(tmp_path, monkeypatch):
    (tmp_path / "blocked.yaml").write_text("id: DOM-TEST\n")

    def deny_read(path):
        raise PermissionError(13, "Permission denied", str(path))

    monkeypatch.setattr(validate_ckm, "load_yaml_file", deny_read)
    objects, errors = validate_ckm.load(tmp_path)
    assert not objects
    assert any(f["severity"] == "error" for f in errors)


def test_release_dataset_still_passes_with_ledger(tmp_path):
    result = subprocess.run(
        [sys.executable, str(ROOT / "validate_ckm.py"),
         str(ROOT / "ckm-2.0.0-alpha"), "--require-ledger",
         str(ROOT / "governance/UFD_Decisions_Ledger.yaml"), "-q"],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["result"] == "PASS"
    assert report["objects_loaded"] == 57
    assert report["error_count"] == 0


@pytest.mark.parametrize("id_yaml", ["[UGR-1]", "{id: UGR-1}", "42", "null", "true"])
def test_cli_reports_malformed_id_without_crashing(tmp_path, id_yaml):
    dataset = tmp_path / "input"
    dataset.mkdir()
    (dataset / "invalid-id.yaml").write_text(
        f"id: {id_yaml}\ntype: Requirement\n"
    )
    source = ROOT / "ckm-2.0.0-alpha/domains/DOM-HUMAN.yaml"
    (dataset / "valid.yaml").write_bytes(source.read_bytes())
    report_path = tmp_path / "report.json"
    result = subprocess.run(
        [sys.executable, str(ROOT / "validate_ckm.py"), str(dataset),
         "-q", "-o", str(report_path)], capture_output=True, text=True,
    )
    assert result.returncode == 1
    assert "Traceback" not in result.stderr
    report = json.loads(result.stdout)
    assert report == json.loads(report_path.read_text())
    assert report["result"] == "FAIL"
    assert report["objects_loaded"] == 1
    assert any(f["severity"] == "error" and f["field"] == "id"
               and f["object"] == "invalid-id.yaml" for f in report["findings"])
