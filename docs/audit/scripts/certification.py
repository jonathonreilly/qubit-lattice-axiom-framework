#!/usr/bin/env python3
"""Validate Lean certification records, the only source of retained standing.

A certification record lives at ``docs/audit/data/certifications/<claim_id>.json``.
It is written only by ``apply_certification.py``. This module checks a record
against the bytes on disk and against the ledger row each time standing is
computed; it never trusts a stored verdict. See
``docs/ai_methodology/procedures/certify.md`` for the procedure and
``docs/ai_methodology/LEAN_CERTIFICATION_DESIGN_2026-12-10.md`` for the design.

A record is valid only when all of these hold:

* C1 Lean certificate: the kernel receipt says ``accepted`` for the named
  declaration at the pinned Lean toolchain and Mathlib commit; its axiom report
  is inside the allowlist; the project modules have no forbidden construct;
  every hashed file (note, runner, helpers, Lean modules, receipt) matches.
* C2 Premises: every foundation is a registered axiom or approved primitive;
  the row's science dependencies are exactly the certified dependencies the
  proof uses, each bound to the digest of that dependency's current record;
  other cited rows are declared context. Named non-foundation hypotheses make
  the record conditional, which is not retained grade.
* C3 Faithfulness: one record per checker, two for a ``high`` or ``critical``
  row, each from a session outside the author's and formalizer's lineage and
  from another provider unless it is a recorded restricted seat; every answer
  is ``right`` (or ``not_applicable`` where the question allows it).
* Non-vacuity: a joint model of the hypotheses is named, except for an
  obstruction whose conclusion is that the family is empty.
* The record is not withdrawn.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path

import premise_nodes

REPO_ROOT = Path(__file__).resolve().parents[3]
CERT_DIR = REPO_ROOT / "docs" / "audit" / "data" / "certifications"
PIN_PATH = REPO_ROOT / "docs" / "audit" / "data" / "certification_pin.json"

SCHEMA_VERSION = 1
AXIOM_ALLOWLIST = frozenset({"propext", "Classical.choice", "Quot.sound"})
RECEIPT_TOOL = "lean_certify"
RECEIPT_OUTCOME_ACCEPTED = "accepted"
TWO_CHECKER_CRITICALITY = frozenset({"high", "critical"})

# Questions every faithfulness record answers. True: the answer must be
# "right". False: "not_applicable" is also allowed (the question may not
# apply to every statement).
FAITHFULNESS_QUESTIONS = {
    "statement": True,           # Lean statement = the row's claim, same domain/quantifiers
    "hypotheses": True,          # each hypothesis maps to a foundation, certified dep or named premise
    "definitions": True,         # no definition or implicit input fixes the conclusion or carries physics
    "identification": True,      # physical reading goes no further than the formal statement
    "circularity": True,         # no hypothesis equivalent to or stronger than the target
    "displayed_forms": False,    # every displayed closed form is a checked declaration or recomputed
    "runner_assertions": False,  # each load-bearing runner claim has a discriminating assertion
    "comparator": False,         # comparison target fixed before comparison, with its selection rule
    "obstruction_scope": False,  # obstruction family covers every route the wording excludes
}
ANSWER_VALUES = frozenset({"right", "wrong", "undecided", "not_applicable"})


@dataclass
class CertResult:
    """Outcome of validating one record. ``ok`` with ``conditional`` premises
    is a valid implication that is not retained grade."""

    ok: bool
    reason: str
    claim_type: str | None = None
    claim_scope: str | None = None
    conditional: list[str] = field(default_factory=list)


def sha256_file(path: Path) -> str | None:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def record_digest(record: dict) -> str:
    """Digest of a record's content, used to bind consumers to it."""
    blob = json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def load_pin(path: Path = PIN_PATH) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def load_certificates(cert_dir: Path = CERT_DIR) -> dict[str, dict]:
    out: dict[str, dict] = {}
    if not cert_dir.is_dir():
        return out
    for path in sorted(cert_dir.glob("*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            out[path.stem] = {"_unreadable": True}
            continue
        out[path.stem] = record
    return out


def _check_hash(repo_root: Path, entry: object, label: str) -> str | None:
    if not isinstance(entry, dict) or not entry.get("path") or not entry.get("sha256"):
        return f"{label}_hash_missing"
    actual = sha256_file(repo_root / str(entry["path"]))
    if actual is None:
        return f"{label}_missing:{entry['path']}"
    if actual != entry["sha256"]:
        return f"{label}_stale:{entry['path']}"
    return None


def _check_faithfulness(record: dict, row: dict) -> str | None:
    checks = record.get("faithfulness")
    if not isinstance(checks, list) or not checks:
        return "faithfulness_missing"
    needed = 2 if row.get("criticality") in TWO_CHECKER_CRITICALITY else 1
    if len(checks) < needed:
        return f"faithfulness_needs_{needed}_checkers"
    prov = record.get("provenance") or {}
    author = prov.get("note_author") or {}
    formalizer = prov.get("formalizer") or {}
    blocked_lineage = set(author.get("lineage") or []) | set(formalizer.get("lineage") or [])
    blocked_providers = {p for p in (author.get("provider"), formalizer.get("provider")) if p}
    sessions: set[str] = set()
    for i, check in enumerate(checks):
        if not isinstance(check, dict):
            return f"faithfulness_{i}_malformed"
        checker = check.get("checker") or {}
        session = checker.get("session")
        if not session or not checker.get("provider") or not checker.get("model"):
            return f"faithfulness_{i}_checker_unrecorded"
        if session in sessions:
            return f"faithfulness_{i}_duplicate_checker"
        sessions.add(session)
        if session in blocked_lineage or set(checker.get("lineage") or []) & blocked_lineage:
            return f"faithfulness_{i}_shares_lineage"
        if checker.get("provider") in blocked_providers and not checker.get("restricted_seat"):
            return f"faithfulness_{i}_same_provider_unrestricted"
        if check.get("packet_commit") != record.get("source_commit"):
            return f"faithfulness_{i}_packet_commit_mismatch"
        answers = check.get("answers") or {}
        for question, must_be_right in FAITHFULNESS_QUESTIONS.items():
            answer = (answers.get(question) or {}).get("value")
            if answer not in ANSWER_VALUES:
                return f"faithfulness_{i}_{question}_unanswered"
            if answer == "right":
                continue
            if answer == "not_applicable" and not must_be_right:
                continue
            return f"faithfulness_{i}_{question}_{answer}"
    return None


def validate(
    record: dict,
    row: dict,
    *,
    certificates: dict[str, dict],
    pin: dict,
    repo_root: Path = REPO_ROOT,
) -> CertResult:
    """Check one record against the files, the pin and the ledger row."""
    cid = row.get("claim_id")
    if record.get("_unreadable"):
        return CertResult(False, "certificate_unreadable")
    if record.get("schema_version") != SCHEMA_VERSION:
        return CertResult(False, "certificate_schema_version")
    if record.get("claim_id") != cid:
        return CertResult(False, "certificate_claim_id_mismatch")
    if record.get("withdrawn"):
        return CertResult(False, "certificate_withdrawn")

    claim_type = record.get("certified_claim_type")
    if claim_type not in {"positive_theorem", "bounded_theorem", "no_go"}:
        return CertResult(False, "certificate_claim_type_invalid")
    scope = record.get("certified_scope")
    if not isinstance(scope, str) or not scope.strip():
        return CertResult(False, "certificate_scope_missing")

    # C1: source bytes, then Lean bytes, then the kernel receipt.
    source = record.get("source") or {}
    if (source.get("note") or {}).get("path") != row.get("note_path"):
        return CertResult(False, "certificate_note_path_mismatch")
    for label, entry in [("note", source.get("note"))] + [
        ("runner", e) for e in source.get("runners") or []
    ]:
        err = _check_hash(repo_root, entry, label)
        if err:
            return CertResult(False, err)
    bound_runners = {e.get("path") for e in source.get("runners") or [] if isinstance(e, dict)}
    for runner in [row.get("runner_path")] + list(row.get("helper_runner_paths") or []):
        if runner and runner not in bound_runners:
            return CertResult(False, f"runner_unbound:{runner}")

    lean = record.get("lean") or {}
    if not pin.get("lean_toolchain") or not pin.get("mathlib_commit"):
        return CertResult(False, "certification_pin_unset")
    if lean.get("lean_toolchain") != pin["lean_toolchain"]:
        return CertResult(False, "lean_toolchain_off_pin")
    if lean.get("mathlib_commit") != pin["mathlib_commit"]:
        return CertResult(False, "mathlib_off_pin")
    modules = lean.get("modules") or []
    if not modules:
        return CertResult(False, "lean_modules_missing")
    for entry in modules:
        err = _check_hash(repo_root, entry, "lean_module")
        if err:
            return CertResult(False, err)
    err = _check_hash(repo_root, lean.get("receipt"), "receipt")
    if err:
        return CertResult(False, err)
    try:
        receipt = json.loads((repo_root / lean["receipt"]["path"]).read_text(encoding="utf-8"))
    except (OSError, ValueError, KeyError, TypeError):
        return CertResult(False, "receipt_unreadable")
    if receipt.get("tool") != RECEIPT_TOOL:
        return CertResult(False, "receipt_not_from_certifier_tool")
    declaration = lean.get("declaration")
    if not declaration or receipt.get("declaration") != declaration:
        return CertResult(False, "receipt_declaration_mismatch")
    if not receipt.get("elaborated_type") or receipt.get("elaborated_type") != lean.get("elaborated_type"):
        return CertResult(False, "receipt_type_mismatch")
    if receipt.get("outcome") != RECEIPT_OUTCOME_ACCEPTED:
        return CertResult(False, f"kernel_outcome:{receipt.get('outcome')}")
    if receipt.get("lean_toolchain") != pin["lean_toolchain"] or receipt.get("mathlib_commit") != pin["mathlib_commit"]:
        return CertResult(False, "receipt_off_pin")
    axioms = receipt.get("axioms")
    if not isinstance(axioms, list) or not set(axioms) <= AXIOM_ALLOWLIST:
        return CertResult(False, "axioms_outside_allowlist")
    if receipt.get("forbidden_constructs"):
        return CertResult(False, "forbidden_constructs_present")
    receipt_modules = {(m.get("path"), m.get("sha256")) for m in receipt.get("modules") or [] if isinstance(m, dict)}
    if receipt_modules != {(m.get("path"), m.get("sha256")) for m in modules}:
        return CertResult(False, "receipt_modules_mismatch")

    # C2: foundations, certified dependencies, declared context.
    premises = record.get("premises") or {}
    foundations = list(premises.get("foundations") or [])
    for fid in foundations:
        if not premise_nodes.is_accepted_premise_dep(fid):
            return CertResult(False, f"foundation_unregistered:{fid}")
    cert_deps = premises.get("certified_dependencies") or []
    dep_ids: set[str] = set()
    for dep in cert_deps:
        dep_id = dep.get("claim_id") if isinstance(dep, dict) else None
        if not dep_id or not dep.get("declaration"):
            return CertResult(False, "certified_dependency_malformed")
        dep_record = certificates.get(dep_id)
        if dep_record is None:
            return CertResult(False, f"dependency_uncertified:{dep_id}")
        if dep.get("certificate_digest") != record_digest(dep_record):
            return CertResult(False, f"dependency_certificate_changed:{dep_id}")
        if (dep_record.get("lean") or {}).get("declaration") != dep.get("declaration"):
            return CertResult(False, f"dependency_declaration_mismatch:{dep_id}")
        dep_ids.add(dep_id)
    context = set(premises.get("context_citations") or [])
    for dep_id in row.get("deps") or []:
        if premise_nodes.is_accepted_premise_dep(dep_id):
            if dep_id not in foundations:
                return CertResult(False, f"foundation_cited_not_used:{dep_id}")
            continue
        if dep_id in dep_ids or dep_id in context:
            continue
        return CertResult(False, f"dependency_unreconciled:{dep_id}")
    used = set(receipt.get("used_declarations") or [])
    for dep in cert_deps:
        if dep["declaration"] not in used:
            return CertResult(False, f"dependency_declared_not_used:{dep['claim_id']}")
    named = premises.get("named_hypotheses") or []
    if not all(isinstance(h, dict) and h.get("name") and h.get("statement") for h in named):
        return CertResult(False, "named_hypothesis_malformed")

    # Non-vacuity.
    joint = record.get("joint_model") or {}
    if claim_type != "no_go" and not joint.get("declaration"):
        return CertResult(False, "joint_model_missing")
    if joint.get("declaration") and joint["declaration"] not in set(receipt.get("accepted_declarations") or []):
        return CertResult(False, "joint_model_not_kernel_checked")

    # C3.
    err = _check_faithfulness(record, row)
    if err:
        return CertResult(False, err)

    return CertResult(
        True,
        "certified",
        claim_type=claim_type,
        claim_scope=scope,
        conditional=[str(h["name"]) for h in named],
    )


def validate_all(
    rows: dict[str, dict],
    *,
    certificates: dict[str, dict] | None = None,
    pin: dict | None = None,
    repo_root: Path = REPO_ROOT,
) -> dict[str, CertResult]:
    """Validate every record that names a ledger row. Records for unknown
    rows are reported under their file stem with ``ok=False``."""
    certificates = load_certificates() if certificates is None else certificates
    pin = load_pin() if pin is None else pin
    out: dict[str, CertResult] = {}
    for cid, record in certificates.items():
        row = rows.get(cid)
        if row is None:
            out[cid] = CertResult(False, "certificate_for_unknown_row")
            continue
        out[cid] = validate(record, row, certificates=certificates, pin=pin, repo_root=repo_root)
    return out
