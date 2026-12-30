"""Regression checks for the derived Explorer artifact, independent of the release gates."""
import json
import hashlib
import io
import zipfile
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.package_explorer import ASSETS, package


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

    def test_authority_and_source_navigation(self):
        snap = self.snapshot
        self.assertEqual("BLOCKED", snap["institutional_release"])
        self.assertEqual(64, len(snap["manifest_sha256"]))
        self.assertEqual((33, 45, 12), tuple(snap["coverage"][k] for k in ("activated", "target_informational", "gap")))
        self.assertEqual("informational_only", snap["coverage"]["target_authority"])
        self.assertEqual("published", self.records["UGR-15"]["status"])
        self.assertEqual(set(snap["sources"]), set(snap["source_details"]))
        for ref in snap["source_details"].values():
            self.assertEqual("pending", ref["verification"])
            self.assertEqual("published", ref["status"])
            self.assertEqual("not_established", ref["official_navigation"]["mapping_verification"])
            self.assertTrue(ref["official_navigation"]["url"].startswith("https://"))
        self.assertEqual("current_text_edition_review", snap["source_details"]["REF-OECD-AIP"]["official_navigation"]["kind"])
        self.assertEqual("unversioned", snap["source_details"]["REF-C2PA"]["instrument_version"])

    def test_illustrative_profile_views_are_pinned_and_noncanonical(self):
        source = (ROOT / "explorer" / "app.js").read_text(encoding="utf-8")
        profiles = json.JSONDecoder().raw_decode(source.split("const profiles = ", 1)[1])[0]
        self.assertEqual({"agent", "generative"}, set(profiles))
        self.assertEqual(15, len(profiles["agent"]["members"]))
        self.assertEqual(21, len(profiles["generative"]["members"]))
        self.assertTrue(profiles["agent"]["members"].keys() & profiles["generative"]["members"].keys())
        for profile in profiles.values():
            self.assertEqual("illustrative_draft", profile["status"])
            self.assertEqual(self.snapshot["revision"], profile["snapshot_revision"])
            self.assertEqual("0.1", profile["revision"])
            self.assertTrue(profile["members"].keys() <= self.records.keys())
            self.assertNotEqual(set(profile["members"]), set(self.records))
            for texts in [profile["name"], profile["scope"], profile["criteria"], *profile["members"].values()]:
                self.assertEqual(2, len(texts))
                self.assertTrue(all(isinstance(t, str) and t.strip() for t in texts))
        self.assertNotIn("profiles", self.snapshot)

    def test_synthetic_exercises_are_separate_and_manual(self):
        source = (ROOT / "explorer" / "app.js").read_text(encoding="utf-8")
        exercises = json.JSONDecoder().raw_decode(source.split("const syntheticExercises = ", 1)[1])[0]
        self.assertEqual({"UGR-15", "UGR-17", "UGR-71"}, set(exercises))
        self.assertNotIn("syntheticExercises", self.snapshot)
        for exercise in exercises.values():
            self.assertEqual({"task", "input", "steps", "expected", "limits"}, set(exercise))
            self.assertIn("-SYN-", exercise["input"]["exercise"])
            self.assertGreaterEqual(len(exercise["steps"]), 4)
            self.assertTrue(all(len(pair) == 2 and all(pair)
                                for pair in [exercise["task"], exercise["expected"], exercise["limits"], *exercise["steps"]]))

    def test_reader_guidance_projection_matches_pinned_review(self):
        # Exact text-only editorial projection from #20 (not source ratification).
        app = (ROOT / "explorer" / "app.js").read_text(encoding="utf-8")
        notes = json.JSONDecoder().raw_decode(app.split("const readerGuidance = ", 1)[1])[0]
        self.assertEqual(set(self.records), set(notes))
        self.assertTrue(all(len(pair) == 2 and all(pair) for pair in notes.values()))
        digest = hashlib.sha256(json.dumps(notes, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
        self.assertEqual("f683df2e550de8c04dadd41de2d20b87b42ded36aa3fc52cf4d5086dabafea5d", digest)
        self.assertIn("e29c3d2142e0a951361144b8040ce95164296103", app)
        self.assertIn("888dcf712c6e03dc36ba68d1602055df71f69027213c1ddb5dd41c1e8c4fd01d", app)
        self.assertNotIn("readerGuidance", self.snapshot)

    def test_deterministic_bundle(self):
        assets = {n: (ROOT / "explorer" / n).read_bytes() for n in ASSETS}
        ref = "1" * 40
        data = package(ref, assets)
        self.assertEqual(data, package(ref, assets))
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            manifest = json.loads(archive.read("build-manifest.json"))
            self.assertEqual(ref, manifest["application_build_revision"])
            self.assertEqual(self.snapshot["revision"], manifest["snapshot_revision"])
            self.assertEqual("BLOCKED", manifest["institutional_release"])
            self.assertEqual(set(ASSETS), set(manifest["assets_sha256"]))
            for name, digest in manifest["assets_sha256"].items():
                self.assertEqual(digest, hashlib.sha256(archive.read(name)).hexdigest())
            self.assertIn(b'<meta name="uagf-build-revision" content="' + ref.encode(), archive.read("index.html"))
            self.assertEqual(assets["snapshot.js"], archive.read("snapshot.js"))
            for name in ("style.css", "snapshot.js", "app.js"):
                self.assertIn((name + "?v=" + ref + '"').encode(), archive.read("index.html"))
        self.assertNotEqual(data, package("2" * 40, assets))
        with self.assertRaises(ValueError):
            package("not-a-sha", assets)
