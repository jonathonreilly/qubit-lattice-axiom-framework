"""End-to-end tests of apply_certification.py in a temporary git repository:
apply, refusal record, source drift after the packet commit, withdrawal,
suspension and path checks."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS_DIR))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import apply_certification as ac  # noqa: E402
import certification  # noqa: E402
from test_certification import PIN, Repo  # noqa: E402


def _git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(root), *args], check=True,
                          capture_output=True, text=True).stdout.strip()


class ApplyCertificationTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "repo"
        self.root.mkdir()
        self.repo = Repo(self.root)
        self.repo.add("x")
        self.repo.write(str(certification.PIN_REL), json.dumps(PIN))
        _git(self.root, "init", "-q")
        _git(self.root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "add", "-A")
        _git(self.root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "packet")
        self.commit = _git(self.root, "rev-parse", "HEAD")
        # Check records carry the packet commit they were frozen at.
        self.repo.put_check("x", self.repo.check_record("x", packet_commit=self.commit))
        _git(self.root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "add", "-A")
        _git(self.root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "checks")
        draft = json.loads(json.dumps(self.repo.certs["x"]))
        draft["source_commit"] = self.commit
        self.draft = Path(self._tmp.name) / "draft.json"
        self.draft.write_text(json.dumps(draft), encoding="utf-8")
        self.patches = [
            mock.patch.object(ac, "REPO_ROOT", self.root),
            mock.patch.object(ac, "_rows", lambda: self.repo.rows),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self) -> None:
        for p in self.patches:
            p.stop()
        self._tmp.cleanup()

    def record(self) -> dict:
        return json.loads((self.root / certification.CERT_REL / "x.json").read_text())

    def test_apply_writes_a_record_that_validates(self) -> None:
        self.assertEqual(ac.apply(self.draft), 0)
        rec = self.record()
        self.assertEqual(rec["source_commit"], self.commit)
        res = certification.validate_all(self.repo.rows, repo_root=self.root)
        self.assertTrue(res["x"].ok, res["x"].reason)

    def test_refusal_writes_a_refusal_record(self) -> None:
        draft = json.loads(self.draft.read_text())
        draft["certified_scope"] = ""
        self.draft.write_text(json.dumps(draft))
        self.assertEqual(ac.apply(self.draft), 1)
        refusals = list((self.root / certification.CERT_REL / "refusals").glob("x-*.json"))
        self.assertEqual(len(refusals), 1)
        self.assertIn("certificate_scope_missing", refusals[0].read_text())

    def test_source_changed_after_packet_commit_is_refused(self) -> None:
        self.repo.write(self.repo.rows["x"]["note_path"], "# x\nWider.\n")
        _git(self.root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qam", "edit")
        with self.assertRaises(SystemExit) as ctx:
            ac.apply(self.draft)
        self.assertIn("changed after the packet commit", str(ctx.exception))

    def test_dirty_tree_is_refused(self) -> None:
        self.repo.write("stray.txt", "x\n")
        with self.assertRaises(SystemExit) as ctx:
            ac.apply(self.draft)
        self.assertIn("not clean", str(ctx.exception))

    def test_withdrawal_suspends_and_blocks_silent_reissue(self) -> None:
        self.assertEqual(ac.apply(self.draft), 0)
        check = self.repo.write("checks/adverse.md", "x: the definition fixes the conclusion\n")
        self.assertEqual(ac.withdraw("x", check, "definition fixes the conclusion"), 0)
        self.assertTrue(self.record()["withdrawn"])
        self.assertFalse(certification.validate_all(self.repo.rows, repo_root=self.root)["x"].ok)
        with self.assertRaises(SystemExit) as ctx:
            ac.apply(self.draft)
        self.assertIn("suspended", str(ctx.exception))

    def test_withdrawal_paths_are_bounded(self) -> None:
        self.assertEqual(ac.apply(self.draft), 0)
        with self.assertRaises(SystemExit):
            ac.withdraw("../certification_pin", "docs", "r")
        with self.assertRaises(SystemExit):
            ac.withdraw("x", "../../outside.md", "r")
        with self.assertRaises(SystemExit):
            ac.withdraw("x", self.repo.rows["x"]["runner_path"], "r")  # does not name x


if __name__ == "__main__":
    unittest.main()
