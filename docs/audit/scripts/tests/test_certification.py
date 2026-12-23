"""Cutover tests for Lean certification as the only source of retained standing.

Each case withholds a promotion that the design or one of its reviews
(LEAN_CERTIFICATION_DESIGN_2026-12-10.md and the review files beside it) says
must be withheld, or grants the one that must be granted. Cases named
``test_rN_*`` are the counterexamples of the 2026-12-14 review, table A1, row N.
Files are written only under a temporary directory.

The fixture's receipts are JSON written here, not kernel output: these tests
check the validator's logic. The kernel tool is tested in test_lean_certify.py
and by its pilot receipts.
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

PIN = {
    "lean_toolchain": "leanprover/lean4:v4.36.0",
    "mathlib_commit": "0123abcd",
    "lean_certify_sha256": "f" * 64,
}
FOUNDATION = "minimal_axioms"  # registered in docs/audit/data/axiom_premise_nodes.json
COMMIT = "c0ffee"


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _answers(**override: str) -> dict:
    out = {}
    for q in certification.FAITHFULNESS_QUESTIONS:
        value = override.get(q, "right")
        if value == "not_applicable":
            out[q] = {"value": value, "reason": "fixture"}
        else:
            out[q] = {"value": value, "source": "note line 2", "formal": "Main.lean:1", "check": "fixture"}
    return out


def _ident(session: str, provider: str = "anthropic", lineage=()) -> dict:
    return {"provider": provider, "model": "m", "session": session, "lineage": list(lineage)}


class Repo:
    """A temporary repository with one or more certifiable statements."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.rows: dict = {}
        self.certs: dict = {}

    def write(self, rel: str, text: str) -> str:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return rel

    def entry(self, rel: str) -> dict:
        return {"path": rel, "sha256": _sha(self.root / rel)}

    def receipt_body(self, cid: str, **override) -> dict:
        body = {
            "tool": certification.RECEIPT_TOOL,
            "tool_sha256": PIN["lean_certify_sha256"],
            "declaration": f"{cid}.main",
            "elaborated_type": f"∀ (x : Nat), x ≥ 0 → P_{cid} x",
            "outcome": "accepted",
            "lean_toolchain": PIN["lean_toolchain"],
            "mathlib_commit": PIN["mathlib_commit"],
            "axioms": ["propext"],
            "forbidden_constructs": [],
            "modules": [self.entry(f"formalization/{cid}/Main.lean")],
            "used_declarations": [f"{cid}.main"],
            "accepted_declarations": [f"{cid}.main", f"{cid}.joint"],
            "hypotheses": [{"name": "hx", "type": "x ≥ 0"}],
            "joint_model": f"{cid}.joint",
            "joint_model_type": "∃ x, x ≥ 0",
            "joint_model_matches": True,
            "joint_model_axioms": [],
        }
        body.update(override)
        return body

    def write_receipts(self, cid: str, receipt: dict | None = None, replay: dict | None = None) -> None:
        receipt = self.receipt_body(cid) if receipt is None else receipt
        replay = copy.deepcopy(receipt) if replay is None else replay
        self.write(f"formalization/{cid}/receipt.json", json.dumps(receipt))
        self.write(f"formalization/{cid}/replay-1.json", json.dumps(replay))
        if cid in self.certs:
            lean = self.certs[cid]["lean"]
            lean["receipt"] = self.entry(f"formalization/{cid}/receipt.json")
            lean["replays"] = [self.entry(f"formalization/{cid}/replay-1.json")]

    def check_record(self, cid: str, n: int = 1, **override) -> dict:
        manifest = self.write(f"formalization/{cid}/checks/packet-{n}.txt", "packet manifest\n")
        rec = {
            "schema": certification.CHECK_SCHEMA,
            "claim_id": cid,
            "checker": {**_ident(f"chk-{cid}-{n}", provider="openai"), "effort": "high"},
            "packet_commit": COMMIT,
            "packet_manifest": self.entry(manifest),
            "method": "rebuilt the statement from the note and compared it binder by binder",
            "answers": _answers(),
        }
        rec.update(override)
        return rec

    def put_check(self, cid: str, rec: dict, n: int = 1) -> None:
        self.write(f"formalization/{cid}/checks/check-{n}.json", json.dumps(rec))
        self.relist_checks(cid)

    def relist_checks(self, cid: str) -> None:
        folder = self.root / f"formalization/{cid}/checks"
        self.certs[cid]["checks"]["records"] = [
            self.entry(str(p.relative_to(self.root))) for p in sorted(folder.glob("*.json"))
        ]

    def add(self, cid: str, *, deps=(), criticality="leaf", audit_status="unaudited") -> None:
        note = self.write(f"docs/{cid.upper()}_NOTE.md", f"# {cid}\nClaim of {cid}.\n")
        runner = self.write(f"scripts/{cid}_runner.py", "print('ok')\n")
        self.write(f"formalization/{cid}/Main.lean", f"theorem {cid}.main : True := trivial\n")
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
            "source_commit": COMMIT,
            "certified_claim_type": "bounded_theorem",
            "certified_scope": f"For all natural x with x ≥ 0, P_{cid} x.",
            "source": {"note": self.entry(note), "runners": [self.entry(runner)]},
            "lean": {
                "declaration": f"{cid}.main",
                "elaborated_type": f"∀ (x : Nat), x ≥ 0 → P_{cid} x",
                "lean_toolchain": PIN["lean_toolchain"],
                "mathlib_commit": PIN["mathlib_commit"],
                "modules": [self.entry(f"formalization/{cid}/Main.lean")],
            },
            "premises": {
                "foundations": [],
                "certified_dependencies": [],
                "context_citations": [FOUNDATION],
                "hypotheses": [{"name": "hx", "type": "x ≥ 0", "class": "domain"}],
            },
            "joint_model": {"declaration": f"{cid}.joint"},
            "provenance": {
                "note_author": _ident("author-session"),
                "formalizer": _ident("formalizer-session"),
                "certifier": _ident("certifier-session"),
                "replayer": _ident("replayer-session"),
            },
            "checks": {"dir": f"formalization/{cid}/checks", "records": []},
            "measurement": {"wall_seconds": 60, "tokens": None, "defects_found_by": []},
            "withdrawn": None,
        }
        self.write_receipts(cid)
        self.put_check(cid, self.check_record(cid))

    def depend(self, consumer: str, dep: str) -> None:
        self.rows[consumer]["deps"].append(dep)
        used = f"{dep}.main"
        body = self.receipt_body(consumer, used_declarations=[f"{consumer}.main", used],
                                 accepted_declarations=[f"{consumer}.main", f"{consumer}.joint", used])
        self.write_receipts(consumer, body)
        self.certs[consumer]["premises"]["certified_dependencies"].append(
            {"claim_id": dep, "declaration": used,
             "certificate_digest": certification.record_digest(self.certs[dep])}
        )

    def rebind_receipt(self, cid: str, **override) -> None:
        body = self.receipt_body(cid, **override)
        self.write_receipts(cid, body)

    def results(self, pin=PIN) -> dict:
        return certification.validate_all(self.rows, certificates=self.certs, pin=pin, repo_root=self.root)

    def effective(self, pin=PIN) -> dict:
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
        self.assertNotIn(status, {"retained", "retained_bounded", "retained_no_go"}, reason)
        self.assertIn(reason_part, reason)

    def cert(self, cid: str = "x") -> dict:
        return self.repo.certs[cid]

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

    # Bytes, pin, kernel receipt.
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

    def test_receipt_from_another_tool_version(self) -> None:
        self.repo.rebind_receipt("x", tool_sha256="0" * 64)
        self.assertWithheld("x", "receipt_tool_off_pin")

    def test_axiom_outside_allowlist(self) -> None:
        self.repo.rebind_receipt("x", axioms=["propext", "sorryAx"])
        self.assertWithheld("x", "axioms_outside_allowlist")

    def test_kernel_timeout_is_not_acceptance(self) -> None:
        self.repo.rebind_receipt("x", outcome="timeout")
        self.assertWithheld("x", "kernel_outcome:timeout")

    def test_receipt_for_another_declaration(self) -> None:
        self.repo.rebind_receipt("x", declaration="x.helper")
        self.assertWithheld("x", "receipt_declaration_mismatch")

    # Review A1, row 1: provenance of the kernel evidence.
    def test_r1_missing_replay(self) -> None:
        self.cert()["lean"]["replays"] = []
        self.assertWithheld("x", "kernel_replay_missing")

    def test_r1_replay_that_disagrees(self) -> None:
        receipt = self.repo.receipt_body("x")
        replay = self.repo.receipt_body("x", elaborated_type="∀ (x : Nat), x ≥ 0 → P_x x ∧ True")
        replay["elaborated_type"] = receipt["elaborated_type"]
        replay["used_declarations"] = ["x.main", "x.other"]
        self.repo.write_receipts("x", receipt, replay)
        self.assertWithheld("x", "replay_0_disagrees_with_receipt")

    def test_r1_replay_by_the_certifier(self) -> None:
        self.cert()["provenance"]["replayer"] = _ident("certifier-session")
        self.assertWithheld("x", "replay_by_certifier_session")

    # Review A1, row 2: incomplete receipts fail closed.
    def test_r2_main_theorem_not_accepted(self) -> None:
        self.repo.rebind_receipt("x", accepted_declarations=["x.joint"])
        self.assertWithheld("x", "receipt_main_theorem_not_accepted")

    def test_r2_missing_report_fields(self) -> None:
        for key in ("forbidden_constructs", "used_declarations", "hypotheses", "axioms"):
            with self.subTest(key=key):
                body = self.repo.receipt_body("x")
                del body[key]
                self.repo.write_receipts("x", body)
                self.assertWithheld("x", f"receipt_{key}_malformed")

    # Review A1, row 3: the joint model must be the joint realization.
    def test_r3_joint_model_that_is_not_the_joint_realization(self) -> None:
        self.repo.rebind_receipt("x", joint_model_matches=False)
        self.assertWithheld("x", "joint_model_not_the_joint_realization")

    def test_r3_main_theorem_named_as_its_own_model(self) -> None:
        self.cert()["joint_model"] = {"declaration": "x.main"}
        self.assertWithheld("x", "joint_model_not_kernel_checked")

    def test_r3_joint_model_axioms(self) -> None:
        self.repo.rebind_receipt("x", joint_model_axioms=["sorryAx"])
        self.assertWithheld("x", "joint_model_axioms_outside_allowlist")

    # Review A1, row 4: claim type is bound to the row; obstructions wait.
    def test_r4_type_switch_to_no_go(self) -> None:
        self.cert()["certified_claim_type"] = "no_go"
        self.assertWithheld("x", "certified_claim_type_differs_from_row")

    def test_r4_no_go_rows_not_yet_certifiable(self) -> None:
        self.repo.rows["x"]["claim_type"] = "no_go"
        self.cert()["certified_claim_type"] = "no_go"
        self.assertWithheld("x", "row_claim_type_not_certifiable:no_go")

    # Review A1, row 5: provenance and evidence are required.
    def test_r5_missing_provenance(self) -> None:
        del self.cert()["provenance"]
        self.assertWithheld("x", "provenance_malformed")

    def test_r5_checker_is_the_author(self) -> None:
        rec = self.repo.check_record("x")
        rec["checker"]["session"] = "author-session"
        self.repo.put_check("x", rec)
        self.assertWithheld("x", "shares_lineage")

    def test_r5_answer_without_evidence(self) -> None:
        rec = self.repo.check_record("x")
        rec["answers"]["statement"] = {"value": "right"}
        self.repo.put_check("x", rec)
        self.assertWithheld("x", "statement_source_missing")

    def test_r5_missing_commits(self) -> None:
        self.cert()["source_commit"] = ""
        self.assertWithheld("x", "source_commit_missing")

    # Review A1, row 6: framework foundations need an approved interface.
    def test_r6_foundation_without_approved_interface(self) -> None:
        self.cert()["premises"]["foundations"] = [FOUNDATION]
        self.cert()["premises"]["context_citations"] = []
        self.assertWithheld("x", "formal_axioms_unapproved")

    def test_r6_cited_foundation_must_be_declared(self) -> None:
        self.cert()["premises"]["context_citations"] = []
        self.assertWithheld("x", f"foundation_cited_not_declared:{FOUNDATION}")

    # Review A1, row 7: every used project declaration is accounted for.
    def test_r7_hidden_used_declaration(self) -> None:
        self.repo.rebind_receipt("x", used_declarations=["x.main", "hidden.main"])
        self.assertWithheld("x", "used_declaration_unaccounted:hidden.main")

    # Review A1, row 8: every hypothesis is in the inventory and classified.
    def test_r8_hypothesis_left_out_of_inventory(self) -> None:
        self.cert()["premises"]["hypotheses"] = []
        self.assertWithheld("x", "hypothesis_inventory_incomplete")

    def test_r8_hypothesis_unclassified(self) -> None:
        self.cert()["premises"]["hypotheses"][0]["class"] = "fine"
        self.assertWithheld("x", "hypothesis_unclassified")

    def test_named_premise_is_conditional_not_retained(self) -> None:
        self.cert()["premises"]["hypotheses"][0].update({"class": "named_premise", "statement": "assumed"})
        self.assertEqual(self.repo.effective()["x"], ("retained_pending_chain", "certified_conditional:hx"))

    # Dependencies (review A1, rows 9 and 10).
    def test_changed_dependency_certificate_invalidates_consumer(self) -> None:
        self.repo.add("y")
        self.repo.depend("x", "y")
        self.assertEqual(self.repo.effective()["x"][0], "retained_bounded")
        self.cert("y")["certified_scope"] = "A different statement."
        self.assertWithheld("x", "dependency_certificate_changed:y")

    def test_consumer_loses_standing_when_dependency_note_changes(self) -> None:
        self.repo.add("y")
        self.repo.depend("x", "y")
        self.repo.write(self.repo.rows["y"]["note_path"], "# y\nEdited.\n")
        self.assertWithheld("x", "dependency_not_valid:y")

    def test_r9_binding_without_ledger_edge(self) -> None:
        self.repo.add("y")
        self.repo.depend("x", "y")
        self.repo.rows["x"]["deps"].remove("y")
        self.assertWithheld("x", "certified_dependency_not_a_row_dependency:y")

    def test_r10_conditional_dependency(self) -> None:
        self.repo.add("y")
        self.cert("y")["premises"]["hypotheses"][0]["class"] = "named_premise"
        self.cert("y")["premises"]["hypotheses"][0]["statement"] = "assumed"
        self.repo.depend("x", "y")
        self.assertWithheld("x", "dependency_conditional:y")

    def test_r10_withdrawn_dependency_rebound(self) -> None:
        self.repo.add("y")
        self.cert("y")["withdrawn"] = {"check_record": "c.md", "reason": "wrong"}
        self.repo.depend("x", "y")
        self.assertWithheld("x", "dependency_not_valid:y")

    def test_hidden_scientific_dependency(self) -> None:
        self.repo.rows["x"]["deps"].append("hidden_input")
        self.assertWithheld("x", "dependency_unreconciled:hidden_input")

    def test_dependency_declared_but_not_used(self) -> None:
        self.repo.add("y")
        self.repo.depend("x", "y")
        self.repo.rebind_receipt("x", used_declarations=["x.main"])
        self.assertWithheld("x", "dependency_declared_not_used:y")

    def test_dependency_cycle(self) -> None:
        self.repo.add("y")
        self.repo.depend("x", "y")
        self.repo.depend("y", "x")
        self.assertWithheld("x", "dependency_")

    # Review A1, row 13: declared context is not chain evidence.
    def test_r13_unused_context_citation_does_not_block(self) -> None:
        self.repo.add("y")
        self.repo.rows["x"]["deps"].append("y")
        self.cert()["premises"]["context_citations"].append("y")
        del self.repo.certs["y"]
        self.assertEqual(self.repo.effective()["x"], ("retained_bounded", "certified"))

    def test_r13_context_must_be_a_row_dependency(self) -> None:
        self.cert()["premises"]["context_citations"].append("elsewhere")
        self.assertWithheld("x", "context_citation_not_a_row_dependency")

    # Review A1, row 14: adverse verdicts survive an invalid certificate.
    def test_r14_terminal_verdict_kept_when_certificate_invalid(self) -> None:
        self.repo.rows["x"]["audit_status"] = "audited_failed"
        self.cert()["withdrawn"] = {"check_record": "c.md", "reason": "wrong"}
        self.assertEqual(self.repo.effective()["x"], ("audited_failed", "terminal_audit"))

    def test_adverse_audit_verdict_stays_visible_without_certificate(self) -> None:
        self.repo.rows["x"]["audit_status"] = "audited_failed"
        del self.repo.certs["x"]
        self.assertEqual(self.repo.effective()["x"], ("audited_failed", "terminal_audit"))

    # Review A1, row 15: only theorem rows are certifiable.
    def test_r15_open_gate_row(self) -> None:
        self.repo.rows["x"]["claim_type"] = "open_gate"
        self.assertWithheld("x", "row_claim_type_not_certifiable:open_gate")

    # Review A1, rows 16 to 18: malformed input is refused, never raised.
    def test_r16_r17_malformed_records_do_not_crash(self) -> None:
        cases = {
            "array_record": lambda: self.repo.certs.__setitem__("x", []),
            "null_receipt": lambda: self.repo.write_receipts("x", None and {} or {"tool": None}),
            "object_in_axioms": lambda: self.repo.rebind_receipt("x", axioms=[{}]),
            "answer_not_object": lambda: self.repo.put_check(
                "x", {**self.repo.check_record("x"), "answers": {**_answers(), "statement": "right"}}),
            "session_list": lambda: self.repo.put_check(
                "x", {**self.repo.check_record("x"),
                      "checker": {**_ident(["s"], provider="openai"), "effort": "high"}}),
        }
        for name, mutate in cases.items():
            with self.subTest(case=name):
                self.tearDown()
                self.setUp()
                mutate()
                status, reason = self.repo.effective()["x"]
                self.assertEqual(status, "unaudited", reason)

    def test_r18_restricted_seat_must_be_boolean(self) -> None:
        rec = self.repo.check_record("x")
        rec["checker"].update(provider="anthropic", restricted_seat="false", restriction="separate context")
        self.repo.put_check("x", rec)
        self.assertWithheld("x", "restricted_seat_malformed")

    def test_same_provider_needs_declared_restricted_seat(self) -> None:
        rec = self.repo.check_record("x")
        rec["checker"]["provider"] = "anthropic"
        self.repo.put_check("x", rec)
        self.assertWithheld("x", "same_provider_unrestricted")
        rec["checker"].update(restricted_seat=True, restriction="fresh session, packet only")
        self.repo.put_check("x", rec)
        self.assertEqual(self.repo.effective()["x"][0], "retained_bounded")

    # Faithfulness.
    def test_statement_narrower_than_claim(self) -> None:
        self.repo.put_check("x", self.repo.check_record("x", answers=_answers(statement="wrong")))
        self.assertWithheld("x", "statement_wrong")

    def test_identification_undecided(self) -> None:
        self.repo.put_check("x", self.repo.check_record("x", answers=_answers(identification="undecided")))
        self.assertWithheld("x", "identification_undecided")

    def test_presentation_must_be_right(self) -> None:
        self.repo.put_check("x", self.repo.check_record("x", answers=_answers(presentation="not_applicable")))
        self.assertWithheld("x", "presentation_not_applicable")

    def test_optional_question_may_be_not_applicable_with_reason(self) -> None:
        self.repo.put_check("x", self.repo.check_record("x", answers=_answers(comparator="not_applicable")))
        self.assertEqual(self.repo.effective()["x"][0], "retained_bounded")

    def test_adverse_check_cannot_be_dropped(self) -> None:
        self.repo.write("formalization/x/checks/check-2.json",
                        json.dumps(self.repo.check_record("x", 2, answers=_answers(statement="wrong"))))
        self.assertWithheld("x", "check_records_not_all_listed")

    def test_critical_row_needs_two_checkers(self) -> None:
        self.repo.rows["x"]["criticality"] = "critical"
        self.assertWithheld("x", "faithfulness_needs_2_checkers")
        self.repo.put_check("x", self.repo.check_record("x", 2), n=2)
        self.assertEqual(self.repo.effective()["x"][0], "retained_bounded")

    def test_packet_from_another_commit(self) -> None:
        self.repo.put_check("x", self.repo.check_record("x", packet_commit="other"))
        self.assertWithheld("x", "packet_commit_mismatch")

    def test_packet_manifest_must_match(self) -> None:
        self.repo.write("formalization/x/checks/packet-1.txt", "changed\n")
        self.assertWithheld("x", "packet_manifest_stale")

    # Withdrawal.
    def test_withdrawn_certificate(self) -> None:
        self.cert()["withdrawn"] = {"check_record": "c.md", "reason": "wrong definition"}
        self.assertWithheld("x", "certificate_withdrawn")

    def test_summary_exposes_certified_scope(self) -> None:
        res = self.repo.results()["x"]
        self.assertEqual((res.declaration, res.claim_scope), ("x.main", self.cert()["certified_scope"]))


if __name__ == "__main__":
    unittest.main()
