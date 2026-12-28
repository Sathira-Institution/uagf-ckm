"""Option A removes an unused allowance without accepting lifecycle changes."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]


def workspace(tmp_path):
    for name in ("tests", "ckm-staging", "ckm-2.0.0-alpha", "governance",
                 "generated/baseline"):
        shutil.copytree(ROOT / name, tmp_path / name,
                        ignore=shutil.ignore_patterns("__pycache__"))
    for name in ("validate_ckm.py", "render_ckm.py", "strict_yaml.py", "manifest.yaml"):
        shutil.copy2(ROOT / name, tmp_path / name)
    (tmp_path / "reports").mkdir()
    shutil.copy2(ROOT / "reports/migration_report.json",
                 tmp_path / "reports/migration_report.json")
    return tmp_path


def run_at(work, date):
    year, month, day = map(int, date.split("-"))
    code = f"""import datetime, runpy, sys
class Clock(datetime.datetime):
    @classmethod
    def now(cls, tz=None):
        return cls({year}, {month}, {day}, 12, tzinfo=tz)
datetime.datetime = Clock
sys.argv = ['tests/run_e2e.py', '--out-summary', 'reports/check.json']
runpy.run_path('tests/run_e2e.py', run_name='__main__')
"""
    result = subprocess.run([sys.executable, "-c", code], cwd=work,
                            capture_output=True, text=True)
    return result, json.loads((work / "reports/check.json").read_text())


@pytest.mark.parametrize("date", ["2026-12-31", "2027-01-01"])
def test_committed_view_passes_across_former_expiry(tmp_path, date):
    work = workspace(tmp_path)
    manifest = yaml.safe_load((work / "manifest.yaml").read_text())
    assert all(entry["id"] != "XD-7" and
               entry["kind"] != "batch_b_lifecycle_reconciliation"
               for entry in manifest["expected_differences"])
    result, report = run_at(work, date)
    assert result.returncode == 0, result.stdout + result.stderr
    assert report["overall_result"] == "PASS"


def test_lifecycle_difference_is_not_silently_allowed(tmp_path):
    work = workspace(tmp_path)
    target = work / "ckm-staging/domains/DOM-FAIRNESS.yaml"
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "batch-b/DOM-FAIRNESS.yaml", target)
    result, report = run_at(work, "2027-01-01")
    assert result.returncode == 1
    assert report["overall_result"] == "FAIL"
    assert report["gates"]["validation"]["result"] == "PASS"
    comparison = report["profiles"]["registry-jsonld"]["baseline_comparison"]
    assert comparison["status"] == "DIFFER"
    assert any('"status": "proposed"' in line
               for line in comparison["undeclared_diffs"])
