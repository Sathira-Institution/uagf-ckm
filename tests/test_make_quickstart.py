"""Exercise the public Make entry points in disposable copies, not mocks."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
LEDGER = Path("governance/UFD_Decisions_Ledger.yaml")
UGR = Path("ckm-2.0.0-alpha/requirements/UGR-15.yaml")
EXAMPLE = Path("docs/examples")
INPUTS = (
    "Makefile", "requirements.txt", "validate_ckm.py", "render_ckm.py",
    "strict_yaml.py", "ckm-2.0.0-alpha", "governance", "ckm-staging",
    "generated", "reports",
)


def hashes(root):
    return {
        str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in root.rglob("*") if p.is_file()
        and ".venv" not in p.relative_to(root).parts
    }


class MakeQuickstart(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="uagf-make-fixture-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in INPUTS:
            source = ROOT / name
            dest = self.root / name
            if source.is_dir():
                shutil.copytree(source, dest)
            else:
                shutil.copy2(source, dest)
        # CI runs make setup, then calls this file with that venv. Preserve
        # its environment when running the real Make recipes in copied inputs.
        venv = Path(sys.prefix)
        if (venv / "pyvenv.cfg").is_file():
            (self.root / ".venv").symlink_to(venv, target_is_directory=True)
        else:
            python = self.root / ".venv/bin/python"
            python.parent.mkdir(parents=True)
            python.symlink_to(Path(sys.executable).absolute())

    def remove_setup(self):
        venv = self.root / ".venv"
        if venv.is_symlink():
            venv.unlink()
        else:
            shutil.rmtree(venv)

    def run_make(self, *args, expected=0):
        before = hashes(self.root)
        proc = subprocess.run(
            ["make", *args], cwd=self.root, capture_output=True, text=True,
            timeout=60,
        )
        self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)
        self.assertEqual(hashes(self.root), before, "input or tracked output changed")
        out = re.search(r"(?:Check output: |Demo output directory: )(/tmp/uagf-(?:check|demo)\.[^\s/]+)", proc.stdout)
        work = Path(out.group(1)) if out else None
        if work:
            self.addCleanup(shutil.rmtree, work, True)
        return proc, work

    def test_default_help_without_setup(self):
        self.remove_setup()
        first, _ = self.run_make()
        explicit, _ = self.run_make("help")
        self.assertEqual(first.stdout, explicit.stdout)
        for target in ("setup", "check", "demo"):
            self.assertIn("make " + target, first.stdout)
        self.assertIn("not compliance certification", first.stdout)

    def test_requires_setup(self):
        self.remove_setup()
        for target in ("check", "demo"):
            with self.subTest(target=target):
                proc, work = self.run_make(target, expected=2)
                self.assertIn("Run make setup first.", proc.stderr)
                self.assertIsNone(work)

    def test_check_fixed_alpha_and_ledger(self):
        proc, work = self.run_make("check", "CKM_DIR=ckm-staging")
        report = json.loads((work / "validation.json").read_text())
        self.assertEqual(report["result"], "PASS")
        self.assertEqual(report["objects_loaded"], 57)
        self.assertEqual(report["error_count"], 0)
        self.assertEqual(Path(report["dataset"]), self.root / "ckm-2.0.0-alpha")
        self.assertIn("Ledger loaded:", proc.stderr)
        self.assertIn("not source or release-hash verification", proc.stdout)

    def test_demo_isolated_and_deterministic(self):
        first, work1 = self.run_make("demo", "CKM_DIR=ckm-staging", "RELEASE=wrong")
        second, work2 = self.run_make("demo")
        self.assertNotEqual(work1, work2)
        filenames = ("UGR-15.txt", "UGR-15.txt.loss-manifest.json", "UGR-15-demo.md")
        for filename in filenames:
            self.assertEqual((work1 / filename).read_bytes(), (work2 / filename).read_bytes())
            self.assertGreater((work1 / filename).stat().st_size, 0)
        raw = (work1 / "UGR-15.txt").read_bytes()
        loss = json.loads((work1 / filenames[1]).read_text())
        self.assertIn(b"UGR-015", raw)
        self.assertIn(b"pending-verification", raw)
        self.assertEqual(loss["stamp"]["scope"], "object:UGR-15")
        self.assertEqual(loss["stamp"]["ckm_release"], "2.0.0-alpha")
        self.assertEqual(loss["stamp"]["profile"], "registry-ai-context")
        self.assertEqual([i["object"] for i in loss["loss"]["items"]], ["UGR-15"])
        md = (work1 / filenames[2]).read_bytes()
        self.assertIn(b"\x60\x60\x60text\n" + raw + b"\n\x60\x60\x60\n", md)
        self.assertIn(b"Draft for review only", md)
        self.assertIn(b"pending verification", md)
        self.assertEqual(md, (ROOT / EXAMPLE / filenames[2]).read_bytes())
        self.assertEqual((work1 / filenames[1]).read_bytes(), (ROOT / EXAMPLE / filenames[1]).read_bytes())
        self.assertIn("Read:", first.stdout)
        self.assertIn("Loss manifest:", second.stdout)

    def test_missing_and_malformed_ledger_fail_before_render(self):
        ledger = self.root / LEDGER
        ledger.unlink()
        for case in ("missing", "malformed"):
            if case == "malformed":
                ledger.write_text("decisions: [invalid\n")
            for target in ("check", "demo"):
                with self.subTest(case=case, target=target):
                    proc, work = self.run_make(target, expected=2)
                    self.assertIn("[CRITICAL]", proc.stderr)
                    self.assertIn("Error 2", proc.stderr)
                    self.assertFalse((work / "UGR-15.txt").exists())
                    self.assertFalse((work / "UGR-15-demo.md").exists())
                    self.assertFalse((work / "validation.json").exists())

    def test_invalid_ratification_fails_before_render(self):
        ugr = self.root / UGR
        old = ugr.read_text()
        changed = old.replace("ratified_by: UFD-007", "ratified_by: UFD-NONEXISTENT")
        self.assertNotEqual(old, changed)
        ugr.write_text(changed)
        for target in ("check", "demo"):
            with self.subTest(target=target):
                proc, work = self.run_make(target, expected=2)
                self.assertIn("[K-8]", proc.stderr)
                self.assertIn("Error 1", proc.stderr)
                self.assertEqual(json.loads((work / "validation.json").read_text())["result"], "FAIL")
                self.assertFalse((work / "UGR-15.txt").exists())

    def test_missing_ugr15_fails_demo(self):
        (self.root / UGR).unlink()
        proc, work = self.run_make("demo", expected=2)
        self.assertIn("Error 1", proc.stderr)
        self.assertFalse((work / "UGR-15-demo.md").exists())
        self.assertFalse((work / "UGR-15.txt").exists())
        self.assertFalse((work / "UGR-15.txt.loss-manifest.json").exists())
        report = json.loads((work / "validation.json").read_text())
        self.assertEqual(report["result"], "FAIL")


if __name__ == "__main__":
    unittest.main(verbosity=2)
