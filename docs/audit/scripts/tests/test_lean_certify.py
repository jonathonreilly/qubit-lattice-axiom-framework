"""Tests for the text handling in lean_certify.py (no Lean needed)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import lean_certify as lc  # noqa: E402


class ForbiddenConstructTest(unittest.TestCase):
    def test_sorry_in_proof_is_found(self):
        self.assertEqual(lc.forbidden_constructs("theorem t : True := by\n  sorry\n"), ["2:sorry"])

    def test_comments_and_strings_are_ignored(self):
        src = (
            "-- sorry\n/- axiom /- nested sorry -/ still comment -/\n"
            'def s : String := "sorry axiom"\ntheorem t : True := trivial\n'
        )
        self.assertEqual(lc.forbidden_constructs(src), [])

    def test_identifiers_containing_a_word_are_not_flagged(self):
        src = "theorem my_axiom_free : True := trivial\n#print axioms my_axiom_free\n"
        self.assertEqual(lc.forbidden_constructs(src), [])

    def test_code_running_commands_are_found(self):
        src = "#eval 1\nrun_cmd pure ()\nset_option debug.skipKernelTC true\naxiom a : False\n"
        found = lc.forbidden_constructs(src)
        for hit in ["1:#eval", "2:run_cmd", "3:skipKernelTC", "4:axiom"]:
            self.assertIn(hit, found)

    def test_native_decide_and_implemented_by_are_found(self):
        src = "@[implemented_by f] def g := 1\ntheorem t : 2 = 2 := by native_decide\n"
        self.assertEqual(lc.forbidden_constructs(src), ["1:implemented_by", "2:native_decide"])


class CheckFileTest(unittest.TestCase):
    def test_imports_are_hoisted_and_bodies_kept_in_order(self):
        a = "import Mathlib.Tactic.Ring\n\ntheorem A.x : True := trivial\n"
        b = "import Mathlib.Tactic.Ring\nimport Mathlib.Tactic.Linarith\ntheorem B.y : True := trivial\n"
        text, refused = lc.build_check_file([("a.lean", a), ("b.lean", b)])
        self.assertEqual(refused, [])
        head = text.split("\n\n", 1)[0].splitlines()
        self.assertEqual(head, ["import Mathlib.Tactic.Ring", "import Mathlib.Tactic.Linarith"])
        self.assertLess(text.index("A.x"), text.index("B.y"))
        self.assertNotIn("LEAN_CERTIFY", text)

    def test_meta_file_imports_only_the_compiled_module_and_lean(self):
        meta = lc.meta_block("n0", "B.y", "B.model")
        self.assertEqual(meta.splitlines()[:2], ["import LeanCertifyCheck", "import Lean"])
        self.assertIn("LEAN_CERTIFY_n0", meta)

    def test_module_name_does_not_depend_on_the_run(self):
        # Lean puts the module name into generated declaration names; a
        # per-run name made an honest replay disagree (pilot replay, 2026-12-14).
        a = lc.meta_block("n0", "B.y", "B.model")
        b = lc.meta_block("n1", "B.y", "B.model")
        self.assertEqual(a.replace("n0", ""), b.replace("n1", ""))
        self.assertNotIn("n0", a.splitlines()[0])

    def test_project_import_is_refused(self):
        _, refused = lc.build_check_file([("a.lean", "import MassThreshold\n")])
        self.assertEqual(refused, ["a.lean:MassThreshold"])

    def test_bad_declaration_name_is_refused(self):
        with self.assertRaises(SystemExit):
            lc.meta_block("n0", 'X.y"); evil', "X.m")


class PinTest(unittest.TestCase):
    def test_pin_names_this_version_of_the_tool(self):
        import hashlib
        import json
        root = Path(__file__).resolve().parents[4]
        pin = json.loads((root / "docs/audit/data/certification_pin.json").read_text())
        tool = (root / "docs/audit/scripts/lean_certify.py").read_bytes()
        self.assertEqual(pin["lean_certify_sha256"], hashlib.sha256(tool).hexdigest(),
                         "lean_certify.py changed: set a new lean_certify_sha256 in the pin")


class ParseOutputTest(unittest.TestCase):
    def test_exactly_one_marker_line_is_required(self):
        good = 'noise\nLEAN_CERTIFY_abc {"declaration": "X.y"}\n'
        self.assertEqual(lc.parse_output(good, "abc"), {"declaration": "X.y"})
        self.assertIsNone(lc.parse_output(good + good, "abc"))
        self.assertIsNone(lc.parse_output(good, "other"))
        self.assertIsNone(lc.parse_output("LEAN_CERTIFY_abc {not json\n", "abc"))


if __name__ == "__main__":
    unittest.main()
