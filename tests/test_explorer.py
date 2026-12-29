"""Regression checks for the derived Explorer artifact, independent of the release gates."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ExplorerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = (ROOT / "explorer" / "snapshot.js").read_text(encoding="utf-8")
        cls.snapshot = json.loads(raw.split("const SNAPSHOT = ", 1)[1].strip().removesuffix(";"))
        cls.records = {r["id"]: r for r in cls.snapshot["requirements"]}

    def test_pinned_snapshot(self):
        subprocess.run([sys.executable, str(ROOT / "tools" / "build_explorer.py"), "--check"],
                       cwd=ROOT, check=True)

    def test_human_oversight(self):
        r = self.records["UGR-15"]
        self.assertEqual("critical", r["priority"])
        self.assertEqual(["UGR-4", "UGR-16", "UGR-17", "UGR-45"], r["edges"]["references"])
        self.assertEqual("DOM-HUMAN", r["edges"]["belongs_to"]["primary"])

    def test_all_relationships_resolve(self):
        targets = [target for r in self.records.values() for target in r["edges"]["references"]]
        self.assertEqual(81, len(targets))
        self.assertFalse(set(targets) - self.records.keys())

    def test_keep_mapping_occurrences_and_uncertainty(self):
        mappings = [edge for r in self.records.values() for edge in r["edges"]["derives_from"]]
        self.assertEqual(90, len(mappings))
        self.assertTrue(all(m["verification"] == "pending" for m in mappings))
        self.assertEqual(22, sum(not m.get("locator") for m in mappings))
        self.assertEqual(2, sum(m["version"] == "unversioned" for m in mappings))
        eu = [m for m in self.records["UGR-27"]["edges"]["derives_from"] if m["ref"] == "REF-EUAIA"]
        self.assertEqual(2, len(eu))
        self.assertNotEqual(eu[0]["locator"], eu[1]["locator"])
