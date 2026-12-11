"""Cutover tests for Lean certification as the only source of retained standing.

Each case withholds a promotion that the design (LEAN_CERTIFICATION_DESIGN_2026-12-10.md)
says must be withheld, or grants the one it says must be granted. Files are
written only under a temporary directory.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS_DIR))

import certification  # noqa: E402
import compute_effective_status as ces  # noqa: E402

PIN = {"lean_toolchain": "leanprover/lean4:v4.36.0", "mathlib_commit": "0123abcd"}
FOUNDATION = "minimal_axioms"  # registered in docs/audit/data/axiom_premise_nodes.json


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _answers(**override: str) -> dict:
    out = {q: {"value": "right", "evidence": "fixture"} for q in certification.FAITHFULNESS_QUESTIONS}
    for q, v in override.items():
        out[q] = {"value": v, "evidence": "fixture"}
    return out


class Repo:
    """A temporary repository with one or more certifiable statements."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.rows: dict[str, dict] = {}
        self.certs: dict[str, dict] = {}

    def write(self, rel: str, text: str) -> str:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return rel

    def entry(self, rel: str) -> dict:
        return {"path": rel, "sha256": _sha(self.root / rel)}

    def receipt(self, cid: str, **override) -> None:
        module = f"formalization/{cid}/Main.lean"
        body = {
            "tool": certification.RECEIPT_TOOL,
            "declaration": f"{cid}.main",
            "elaborated_type": f"∀ x : Nat, P_{cid} x",
            "outcome": "accepted",
            "lean_toolchain": PIN["lean_toolchain"],
            "mathlib_commit": PIN["mathlib_commit"],
            "axioms": ["propext"],
            "forbidden_constructs": [],
            "modules": [self.entry(module)],
            "used_declarations": [],
            "accepted_declarations": [f"{cid}.main", f"{cid}.joint"],
        }
        body.update(override)
        self.write(f"formalization/{cid}/receipt.json", json.dumps(body))

    def add(self, cid: str, *, deps=(), criticality="leaf", audit_status="unaudited") -> None:
        note = self.write(f"docs/{cid.upper()}_NOTE.md", f"# {cid}\nClaim of {cid}.\n")
        runner = self.write(f"scripts/{cid}_runner.py", "print('ok')\n")
        self.write(f"formalization/{cid}/Main.lean", f"theorem {cid}.main : True := trivial\n")
        self.receipt(cid)
        self.rows[cid] = {
            "claim_id": cid,
            "note_path": note,
            "runner_path": runner,
            "helper_runner_paths": [],
            "deps": [FOUNDATION, *deps],
            "criticality": criticality,
            "claim_type": "bounded_theorem",
            "audit_status": audit_status,
        }
        self.certs[cid] = {
            "schema_version": certification.SCHEMA_VERSION,
            "claim_id": cid,
            "source_commit": "c0ffee",
            "certified_claim_type": "bounded_theorem",
            "certified_scope": f"For all x, P_{cid} x.",
            "source": {"note": self.entry(note), "runners": [self.entry(runner)]},
            "lean": {
                "declaration": f"{cid}.main",
                "elaborated_type": f"∀ x : Nat, P_{cid} x",
                "lean_toolchain": PIN["lean_toolchain"],
                "mathlib_commit": PIN["mathlib_commit"],
                "modules": [self.entry(f"formalization/{cid}/Main.lean")],
                "receipt": self.entry(f"formalization/{cid}/receipt.json"),
            },
            "premises": {
                "foundations": [FOUNDATION],
                "certified_dependencies": [],
                "context_citations": [],
                "named_hypotheses": [],
            },
            "joint_model": {"declaration": f"{cid}.joint"},
            "provenance": {
                "note_author": {"provider": "anthropic", "lineage": ["author-session"]},
                "formalizer": {"provider": "anthropic", "lineage": ["formalizer-session"]},
            },
            "faithfulness": [
                {
                    "checker": {"provider": "openai", "model": "m", "session": f"chk-{cid}-1", "lineage": []},
                    "packet_commit": "c0ffee",
                    "answers": _answers(),
                }
            ],
            "withdrawn": None,
        }

    def depend(self, consumer: str, dep: str) -> None:
        self.rows[consumer]["deps"].append(dep)
        used = f"{dep}.main"
        self.receipt(consumer, used_declarations=[used])
        cert = self.certs[consumer]
        cert["lean"]["receipt"] = self.entry(f"formalization/{consumer}/receipt.json")
        cert["premises"]["certified_dependencies"].append(
            {"claim_id": dep, "declaration": used, "certificate_digest": certification.record_digest(self.certs[dep])}
        )

    def rebind_receipt(self, cid: str, **override) -> None:
        self.receipt(cid, **override)
        self.certs[cid]["lean"]["receipt"] = self.entry(f"formalization/{cid}/receipt.json")

    def results(self, pin=PIN) -> dict:
        return certification.validate_all(self.rows, certificates=self.certs, pin=pin, repo_root=self.root)

    def effective(self, pin=PIN) -> dict[str, tuple[str, str]]:
        out, _ = ces.compute_effective(self.rows, self.results(pin))
        return {cid: (r["effective_status"], r["effective_status_reason"]) for cid, r in out.items()}


class CertificationTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Repo(Path(self._tmp.name))
        self.repo.add("x")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def assertWithheld(self, cid: str, reason_part: str) -> None:
        status, reason = self.repo.effective()[cid]
        self.assertEqual(status, "unaudited", reason)
        self.assertIn(reason_part, reason)

    # The one case that must be granted.
    def test_valid_certificate_promotes(self) -> None:
        self.assertEqual(self.repo.effective()["x"], ("retained_bounded", "certified"))

    # Legacy routes no longer promote.
    def test_legacy_clean_audit_without_certificate_is_not_authority(self) -> None:
        self.repo.rows["x"]["audit_status"] = "audited_clean"
        del self.repo.certs["x"]
        self.assertWithheld("x", "legacy_audit_not_authority")

    def test_pending_second_seat_soft_reset_is_not_authority(self) -> None:
        self.repo.rows["x"].update(
            audit_status="audit_in_progress",
            blocker="awaiting_cross_confirmation",
            claim_type_provenance="audited_pending_cross_confirmation_after_criticality_bump",
            cross_confirmation={"status": "awaiting_second", "first_audit": {"x": 1}},
        )
        del self.repo.certs["x"]
        self.assertWithheld("x", "legacy_audit_not_authority")

    def test_no_certificate_awaits_certification(self) -> None:
        del self.repo.certs["x"]
        self.assertWithheld("x", "awaiting_certification")

    # C1: bytes, pin, kernel receipt.
    def test_note_edited_after_certification(self) -> None:
        self.repo.write(self.repo.rows["x"]["note_path"], "# x\nA wider claim.\n")
        self.assertWithheld("x", "note_stale")

    def test_unbound_runner(self) -> None:
        self.repo.rows["x"]["helper_runner_paths"] = [self.repo.write("scripts/helper.py", "1\n")]
        self.assertWithheld("x", "runner_unbound")

    def test_stale_pin(self) -> None:
        status, reason = self.repo.effective(pin={**PIN, "mathlib_commit": "fffffff"})["x"]
        self.assertEqual(status, "unaudited")
        self.assertIn("mathlib_off_pin", reason)

    def test_unset_pin(self) -> None:
        status, reason = self.repo.effective(pin={"lean_toolchain": None, "mathlib_commit": None})["x"]
        self.assertIn("certification_pin_unset", reason)

    def test_axiom_outside_allowlist(self) -> None:
        self.repo.rebind_receipt("x", axioms=["propext", "sorryAx"])
        self.assertWithheld("x", "axioms_outside_allowlist")

    def test_kernel_timeout_is_not_acceptance(self) -> None:
        self.repo.rebind_receipt("x", outcome="timeout")
        self.assertWithheld("x", "kernel_outcome:timeout")

    def test_receipt_for_another_declaration(self) -> None:
        self.repo.rebind_receipt("x", declaration="x.helper")
        self.assertWithheld("x", "receipt_declaration_mismatch")

    # C2: premises and dependencies.
    def test_hidden_scientific_dependency(self) -> None:
        self.repo.rows["x"]["deps"].append("hidden_input")
        self.assertWithheld("x", "dependency_unreconciled:hidden_input")

    def test_named_hypothesis_is_conditional_not_retained(self) -> None:
        self.repo.certs["x"]["premises"]["named_hypotheses"] = [{"name": "H_gap", "statement": "the gap is positive"}]
        self.assertEqual(self.repo.effective()["x"], ("retained_pending_chain", "certified_conditional:H_gap"))

    def test_changed_dependency_certificate_invalidates_consumer(self) -> None:
        self.repo.add("y")
        self.repo.depend("x", "y")
        self.assertEqual(self.repo.effective()["x"][0], "retained_bounded")
        self.repo.certs["y"]["certified_scope"] = "A different statement."
        self.assertWithheld("x", "dependency_certificate_changed:y")

    def test_consumer_waits_on_uncertified_dependency(self) -> None:
        self.repo.add("y")
        self.repo.depend("x", "y")
        self.repo.write(self.repo.rows["y"]["note_path"], "# y\nEdited.\n")
        status, reason = self.repo.effective()["x"]
        self.assertEqual(status, "retained_pending_chain")
        self.assertIn("chain_waiting_on:y", reason)

    def test_dependency_declared_but_not_used(self) -> None:
        self.repo.add("y")
        self.repo.depend("x", "y")
        self.repo.rebind_receipt("x", used_declarations=[])
        self.assertWithheld("x", "dependency_declared_not_used:y")

    # Non-vacuity.
    def test_vacuous_model_missing(self) -> None:
        self.repo.certs["x"]["joint_model"] = {}
        self.assertWithheld("x", "joint_model_missing")

    def test_joint_model_must_be_kernel_checked(self) -> None:
        self.repo.certs["x"]["joint_model"] = {"declaration": "x.unchecked_model"}
        self.assertWithheld("x", "joint_model_not_kernel_checked")

    # C3: faithfulness.
    def test_statement_narrower_than_claim(self) -> None:
        self.repo.certs["x"]["faithfulness"][0]["answers"] = _answers(statement="wrong")
        self.assertWithheld("x", "statement_wrong")

    def test_identification_undecided(self) -> None:
        self.repo.certs["x"]["faithfulness"][0]["answers"] = _answers(identification="undecided")
        self.assertWithheld("x", "identification_undecided")

    def test_optional_question_may_be_not_applicable(self) -> None:
        self.repo.certs["x"]["faithfulness"][0]["answers"] = _answers(comparator="not_applicable")
        self.assertEqual(self.repo.effective()["x"][0], "retained_bounded")

    def test_definitions_question_may_not_be_skipped(self) -> None:
        self.repo.certs["x"]["faithfulness"][0]["answers"] = _answers(definitions="not_applicable")
        self.assertWithheld("x", "definitions_not_applicable")

    def test_same_lineage_checker(self) -> None:
        self.repo.certs["x"]["faithfulness"][0]["checker"]["lineage"] = ["formalizer-session"]
        self.assertWithheld("x", "shares_lineage")

    def test_same_provider_needs_restricted_seat(self) -> None:
        self.repo.certs["x"]["faithfulness"][0]["checker"]["provider"] = "anthropic"
        self.assertWithheld("x", "same_provider_unrestricted")
        self.repo.certs["x"]["faithfulness"][0]["checker"]["restricted_seat"] = True
        self.assertEqual(self.repo.effective()["x"][0], "retained_bounded")

    def test_critical_row_needs_two_checkers(self) -> None:
        self.repo.rows["x"]["criticality"] = "critical"
        self.assertWithheld("x", "faithfulness_needs_2_checkers")
        second = copy.deepcopy(self.repo.certs["x"]["faithfulness"][0])
        second["checker"]["session"] = "chk-x-2"
        self.repo.certs["x"]["faithfulness"].append(second)
        self.assertEqual(self.repo.effective()["x"][0], "retained_bounded")

    def test_packet_from_another_commit(self) -> None:
        self.repo.certs["x"]["faithfulness"][0]["packet_commit"] = "other"
        self.assertWithheld("x", "packet_commit_mismatch")

    # Withdrawal.
    def test_withdrawn_certificate(self) -> None:
        self.repo.certs["x"]["withdrawn"] = {"check_record": "c.md", "reason": "wrong definition"}
        self.assertWithheld("x", "certificate_withdrawn")

    def test_adverse_audit_verdict_stays_visible_without_certificate(self) -> None:
        self.repo.rows["x"]["audit_status"] = "audited_failed"
        del self.repo.certs["x"]
        self.assertEqual(self.repo.effective()["x"], ("audited_failed", "terminal_audit"))


if __name__ == "__main__":
    unittest.main()
