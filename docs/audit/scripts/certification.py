#!/usr/bin/env python3
"""Validate Lean certification records, the only source of retained standing.

A certification record lives at ``docs/audit/data/certifications/<claim_id>.json``.
Only ``apply_certification.py`` writes it. This module checks every record
against the bytes on disk, the pin and the ledger row each time standing is
computed, and never trusts a stored verdict. The procedure is
``docs/ai_methodology/procedures/certify.md``; the design and its two reviews
are ``docs/ai_methodology/LEAN_CERTIFICATION_DESIGN_2026-12-10.md`` and the
``..._REVIEW_*.md`` files beside it.

A record (schema 2) is valid only when all of these hold.

* Row. The row is a positive or bounded theorem and the record certifies that
  same claim type. Obstructions are not certifiable until a no-go policy
  exists.
* Kernel. The receipt was written by ``lean_certify.py`` at the pinned tool
  hash, Lean toolchain and Mathlib commit; it is complete; its outcome is
  ``accepted``; the axioms of the theorem and of its joint model are inside
  the allowlist; no forbidden construct was found. At least one replay
  receipt, from a session outside the certifier's, reports the same result.
  Every hashed file (note, runners, modules, receipts, checks, packet
  manifests) matches the bytes on disk.
* Non-vacuity. The joint model is a kernel-checked declaration whose type the
  tool found definitionally equal to the joint realization of the theorem's
  hypotheses.
* Premises. Every hypothesis in the receipt's inventory is classified, in
  order, as a ``domain`` restriction of the universally quantified statement
  or a ``named_premise`` (which makes the record conditional, not retained
  grade). Framework foundations are refused until an owner-approved formal
  interface exists. Every science dependency of the row is a certified
  dependency (bound to that record's digest, valid and unconditional, and
  used by the proof) or a declared context citation; every certified
  dependency and context citation is a row dependency; every project
  declaration the proof uses was checked in this receipt or in a certified
  dependency's.
* Faithfulness. Every check record in the record's checks folder is listed
  and hashed; there is one, or two for a ``high`` or ``critical`` row; each
  checker is identified, outside the author's, formalizer's and certifier's
  lineage, from another provider unless it is a declared restricted seat,
  read a hashed packet frozen at the record's source commit, and gives every
  answer with its evidence.
* Provenance and measurement are recorded. The record is not withdrawn.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional

import premise_nodes

REPO_ROOT = Path(__file__).resolve().parents[3]
CERT_REL = Path("docs/audit/data/certifications")
PIN_REL = Path("docs/audit/data/certification_pin.json")
FORMAL_AXIOMS_APPROVAL_REL = Path("docs/audit/data/formal_axioms_approval.json")
CERT_DIR = REPO_ROOT / CERT_REL
PIN_PATH = REPO_ROOT / PIN_REL

SCHEMA_VERSION = 2
CHECK_SCHEMA = "faithfulness_check_v1"
AXIOM_ALLOWLIST = frozenset({"propext", "Classical.choice", "Quot.sound"})
RECEIPT_TOOL = "lean_certify"
RECEIPT_OUTCOME_ACCEPTED = "accepted"
TWO_CHECKER_CRITICALITY = frozenset({"high", "critical"})
CERTIFIABLE_CLAIM_TYPES = frozenset({"positive_theorem", "bounded_theorem"})
HYPOTHESIS_CLASSES = frozenset({"domain", "named_premise"})

# Questions every check answers. True: the answer must be "right". False:
# "not_applicable", with a reason, is also allowed.
FAITHFULNESS_QUESTIONS = {
    "statement": True,           # Lean statement = the row's claim: domain, quantifiers, edge cases
    "hypotheses": True,          # each hypothesis, instance, coercion and field classified correctly
    "definitions": True,         # no reachable definition fixes the conclusion or carries physics
    "identification": True,      # physical reading, observable and labels go no further than the statement
    "circularity": True,         # no hypothesis equivalent to or stronger than the target
    "presentation": True,        # title, summary and status lines claim no more than the statement
    "displayed_forms": False,    # every claim-bearing displayed form checked or excluded from the claim
    "runner_assertions": False,  # each load-bearing runner claim fails when its bridge is removed
    "comparator": False,         # comparison target and selection rule fixed before comparison
}
ANSWER_VALUES = frozenset({"right", "wrong", "undecided", "not_applicable"})

# Receipt fields that a replay must reproduce exactly.
REPLAY_FIELDS = (
    "tool", "tool_sha256", "declaration", "elaborated_type", "outcome",
    "lean_toolchain", "mathlib_commit", "modules", "axioms", "forbidden_constructs",
    "used_declarations", "accepted_declarations", "hypotheses", "joint_model",
    "joint_model_type", "joint_model_matches", "joint_model_axioms",
)


class Invalid(Exception):
    """A record fails one condition; the message is the reason."""


@dataclass
class CertResult:
    """Outcome of validating one record. ``ok`` with ``conditional`` premises
    is a valid implication that is not retained grade."""

    ok: bool
    reason: str
    claim_type: Optional[str] = None
    claim_scope: Optional[str] = None
    declaration: Optional[str] = None
    conditional: list = field(default_factory=list)
    context: list = field(default_factory=list)


def sha256_file(path: Path) -> Optional[str]:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def record_digest(record: object) -> str:
    """Digest of a record's content, used to bind consumers to it."""
    blob = json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def _load_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def load_pin(path: Path = PIN_PATH) -> dict:
    pin = _load_json(path)
    return pin if isinstance(pin, dict) else {}


def load_certificates(cert_dir: Path = CERT_DIR) -> dict:
    out: dict = {}
    if not cert_dir.is_dir():
        return out
    for path in sorted(cert_dir.glob("*.json")):
        record = _load_json(path)
        out[path.stem] = record if isinstance(record, dict) else {"_unreadable": True}
    return out


# --- small typed accessors -------------------------------------------------

def _dict(obj: object, label: str) -> dict:
    if not isinstance(obj, dict):
        raise Invalid(f"{label}_malformed")
    return obj


def _list(obj: object, label: str) -> list:
    if not isinstance(obj, list):
        raise Invalid(f"{label}_malformed")
    return obj


def _text(obj: object, label: str) -> str:
    if not isinstance(obj, str) or not obj.strip():
        raise Invalid(f"{label}_missing")
    return obj


def _str_list(obj: object, label: str) -> list:
    items = _list(obj, label)
    if not all(isinstance(x, str) for x in items):
        raise Invalid(f"{label}_malformed")
    return items


def _hashed(repo_root: Path, entry: object, label: str) -> str:
    entry = _dict(entry, label)
    rel = _text(entry.get("path"), f"{label}_path")
    digest = _text(entry.get("sha256"), f"{label}_sha256")
    if Path(rel).is_absolute() or ".." in Path(rel).parts:
        raise Invalid(f"{label}_path_outside_repo")
    actual = sha256_file(repo_root / rel)
    if actual is None:
        raise Invalid(f"{label}_missing:{rel}")
    if actual != digest:
        raise Invalid(f"{label}_stale:{rel}")
    return rel


def _identity(obj: object, label: str) -> dict:
    ident = _dict(obj, label)
    for key in ("provider", "model", "session"):
        _text(ident.get(key), f"{label}_{key}")
    _str_list(ident.get("lineage", []), f"{label}_lineage")
    return ident


def _sessions(ident: dict) -> set:
    return {ident["session"], *ident.get("lineage", [])}


def _load_receipt(repo_root: Path, entry: object, label: str) -> dict:
    rel = _hashed(repo_root, entry, label)
    receipt = _load_json(repo_root / rel)
    if not isinstance(receipt, dict):
        raise Invalid(f"{label}_unreadable")
    return receipt


def _check_receipt(receipt: dict, lean: dict, pin: dict, joint: str, label: str) -> None:
    if receipt.get("tool") != RECEIPT_TOOL:
        raise Invalid(f"{label}_not_from_certifier_tool")
    if receipt.get("tool_sha256") != pin["lean_certify_sha256"]:
        raise Invalid(f"{label}_tool_off_pin")
    if receipt.get("declaration") != lean["declaration"]:
        raise Invalid(f"{label}_declaration_mismatch")
    if _text(receipt.get("elaborated_type"), f"{label}_type") != lean["elaborated_type"]:
        raise Invalid(f"{label}_type_mismatch")
    if receipt.get("outcome") != RECEIPT_OUTCOME_ACCEPTED:
        raise Invalid(f"kernel_outcome:{receipt.get('outcome')}")
    if receipt.get("lean_toolchain") != pin["lean_toolchain"] or receipt.get("mathlib_commit") != pin["mathlib_commit"]:
        raise Invalid(f"{label}_off_pin")
    if not set(_str_list(receipt.get("axioms"), f"{label}_axioms")) <= AXIOM_ALLOWLIST:
        raise Invalid("axioms_outside_allowlist")
    if _list(receipt.get("forbidden_constructs"), f"{label}_forbidden_constructs"):
        raise Invalid("forbidden_constructs_present")
    accepted = set(_str_list(receipt.get("accepted_declarations"), f"{label}_accepted_declarations"))
    if lean["declaration"] not in accepted:
        raise Invalid(f"{label}_main_theorem_not_accepted")
    _str_list(receipt.get("used_declarations"), f"{label}_used_declarations")
    for h in _list(receipt.get("hypotheses"), f"{label}_hypotheses"):
        _text(_dict(h, f"{label}_hypothesis").get("type"), f"{label}_hypothesis_type")
    if receipt.get("joint_model") != joint or joint not in accepted:
        raise Invalid("joint_model_not_kernel_checked")
    if receipt.get("joint_model_matches") is not True:
        raise Invalid("joint_model_not_the_joint_realization")
    if not set(_str_list(receipt.get("joint_model_axioms"), f"{label}_joint_model_axioms")) <= AXIOM_ALLOWLIST:
        raise Invalid("joint_model_axioms_outside_allowlist")
    modules = {(m.get("path"), m.get("sha256")) for m in _list(receipt.get("modules"), f"{label}_modules")
               if isinstance(m, dict)}
    if modules != {(m["path"], m["sha256"]) for m in lean["modules"]}:
        raise Invalid(f"{label}_modules_mismatch")


def _check_faithfulness(record: dict, row: dict, repo_root: Path, people: dict) -> None:
    checks = _dict(record.get("checks"), "checks")
    folder = _text(checks.get("dir"), "checks_dir")
    entries = _list(checks.get("records"), "checks_records")
    listed = [_hashed(repo_root, e, "check_record") for e in entries]
    on_disk = sorted(str(p.relative_to(repo_root)) for p in (repo_root / folder).glob("*.json"))
    if sorted(listed) != on_disk or any(Path(p).parent != Path(folder) for p in listed):
        raise Invalid("check_records_not_all_listed")
    needed = 2 if row.get("criticality") in TWO_CHECKER_CRITICALITY else 1
    if len(listed) < needed:
        raise Invalid(f"faithfulness_needs_{needed}_checkers")
    blocked = set()
    for role in ("note_author", "formalizer", "certifier"):
        blocked |= _sessions(people[role])
    blocked_providers = {people["note_author"]["provider"], people["formalizer"]["provider"]}
    seen: set = set()
    for i, rel in enumerate(listed):
        check = _dict(_load_json(repo_root / rel), f"faithfulness_{i}")
        if check.get("schema") != CHECK_SCHEMA or check.get("claim_id") != row.get("claim_id"):
            raise Invalid(f"faithfulness_{i}_schema_or_claim_mismatch")
        checker = _identity(check.get("checker"), f"faithfulness_{i}_checker")
        _text(checker.get("effort"), f"faithfulness_{i}_checker_effort")
        if checker["session"] in seen:
            raise Invalid(f"faithfulness_{i}_duplicate_checker")
        seen.add(checker["session"])
        if _sessions(checker) & blocked:
            raise Invalid(f"faithfulness_{i}_shares_lineage")
        restricted = checker.get("restricted_seat", False)
        if not isinstance(restricted, bool):
            raise Invalid(f"faithfulness_{i}_restricted_seat_malformed")
        if checker["provider"] in blocked_providers:
            if not restricted:
                raise Invalid(f"faithfulness_{i}_same_provider_unrestricted")
            _text(checker.get("restriction"), f"faithfulness_{i}_restriction")
        if check.get("packet_commit") != record["source_commit"]:
            raise Invalid(f"faithfulness_{i}_packet_commit_mismatch")
        _hashed(repo_root, check.get("packet_manifest"), f"faithfulness_{i}_packet_manifest")
        _text(check.get("method"), f"faithfulness_{i}_method")
        answers = _dict(check.get("answers"), f"faithfulness_{i}_answers")
        for question, must_be_right in FAITHFULNESS_QUESTIONS.items():
            answer = _dict(answers.get(question), f"faithfulness_{i}_{question}")
            value = answer.get("value")
            if value not in ANSWER_VALUES:
                raise Invalid(f"faithfulness_{i}_{question}_unanswered")
            if value == "not_applicable":
                _text(answer.get("reason"), f"faithfulness_{i}_{question}_reason")
                if must_be_right:
                    raise Invalid(f"faithfulness_{i}_{question}_not_applicable")
                continue
            for key in ("source", "formal", "check"):
                _text(answer.get(key), f"faithfulness_{i}_{question}_{key}")
            if value != "right":
                raise Invalid(f"faithfulness_{i}_{question}_{value}")


def _validate(record: dict, row: dict, *, certificates: dict, pin: dict, repo_root: Path,
              dependency_result: Callable[[str], "CertResult"]) -> CertResult:
    cid = row.get("claim_id")
    if record.get("_unreadable"):
        raise Invalid("certificate_unreadable")
    if record.get("schema_version") != SCHEMA_VERSION:
        raise Invalid("certificate_schema_version")
    if record.get("claim_id") != cid:
        raise Invalid("certificate_claim_id_mismatch")
    if record.get("withdrawn"):
        raise Invalid("certificate_withdrawn")
    if row.get("claim_type") not in CERTIFIABLE_CLAIM_TYPES:
        raise Invalid(f"row_claim_type_not_certifiable:{row.get('claim_type')}")
    claim_type = record.get("certified_claim_type")
    if claim_type != row.get("claim_type"):
        raise Invalid("certified_claim_type_differs_from_row")
    scope = _text(record.get("certified_scope"), "certificate_scope")
    _text(record.get("source_commit"), "source_commit")

    # Source bytes.
    source = _dict(record.get("source"), "source")
    note = _dict(source.get("note"), "note")
    if note.get("path") != row.get("note_path"):
        raise Invalid("certificate_note_path_mismatch")
    _hashed(repo_root, note, "note")
    bound = {_hashed(repo_root, e, "runner") for e in _list(source.get("runners", []), "runners")}
    for runner in [row.get("runner_path")] + list(row.get("helper_runner_paths") or []):
        if runner and runner not in bound:
            raise Invalid(f"runner_unbound:{runner}")

    # Pin and kernel receipts.
    for key in ("lean_toolchain", "mathlib_commit", "lean_certify_sha256"):
        if not isinstance(pin.get(key), str) or not pin[key]:
            raise Invalid("certification_pin_unset")
    lean = _dict(record.get("lean"), "lean")
    if lean.get("lean_toolchain") != pin["lean_toolchain"]:
        raise Invalid("lean_toolchain_off_pin")
    if lean.get("mathlib_commit") != pin["mathlib_commit"]:
        raise Invalid("mathlib_off_pin")
    _text(lean.get("declaration"), "lean_declaration")
    _text(lean.get("elaborated_type"), "lean_elaborated_type")
    modules = _list(lean.get("modules"), "lean_modules")
    if not modules:
        raise Invalid("lean_modules_missing")
    for entry in modules:
        _hashed(repo_root, entry, "lean_module")
    joint = _text(_dict(record.get("joint_model"), "joint_model").get("declaration"), "joint_model")
    receipt = _load_receipt(repo_root, lean.get("receipt"), "receipt")
    _check_receipt(receipt, lean, pin, joint, "receipt")
    replays = _list(lean.get("replays"), "replays")
    if not replays:
        raise Invalid("kernel_replay_missing")
    for i, entry in enumerate(replays):
        replay = _load_receipt(repo_root, entry, f"replay_{i}")
        _check_receipt(replay, lean, pin, joint, f"replay_{i}")
        if any(replay.get(k) != receipt.get(k) for k in REPLAY_FIELDS):
            raise Invalid(f"replay_{i}_disagrees_with_receipt")

    # Provenance.
    prov = _dict(record.get("provenance"), "provenance")
    people = {role: _identity(prov.get(role), role)
              for role in ("note_author", "formalizer", "certifier", "replayer")}
    if _sessions(people["certifier"]) & (_sessions(people["note_author"]) | _sessions(people["formalizer"])):
        raise Invalid("certifier_shares_lineage")
    if people["replayer"]["session"] in _sessions(people["certifier"]):
        raise Invalid("replay_by_certifier_session")

    # Premises: hypotheses, foundations, dependencies.
    premises = _dict(record.get("premises"), "premises")
    inventory = _list(premises.get("hypotheses"), "hypothesis_inventory")
    kernel_hyps = receipt["hypotheses"]
    if len(inventory) != len(kernel_hyps):
        raise Invalid("hypothesis_inventory_incomplete")
    conditional = []
    for h, k in zip(inventory, kernel_hyps):
        h = _dict(h, "hypothesis")
        if h.get("type") != k.get("type") or h.get("name") != k.get("name"):
            raise Invalid("hypothesis_inventory_mismatch")
        if h.get("class") not in HYPOTHESIS_CLASSES:
            raise Invalid("hypothesis_unclassified")
        if h["class"] == "named_premise":
            _text(h.get("statement"), "named_premise_statement")
            conditional.append(str(h["name"]))
    if _list(premises.get("foundations", []), "foundations"):
        if not (repo_root / FORMAL_AXIOMS_APPROVAL_REL).is_file():
            raise Invalid("formal_axioms_unapproved")
        raise Invalid("framework_foundations_not_yet_supported")
    row_deps = set(_str_list(row.get("deps", []), "row_deps"))
    context = _str_list(premises.get("context_citations", []), "context_citations")
    if not set(context) <= row_deps:
        raise Invalid("context_citation_not_a_row_dependency")
    accepted_anywhere = set(receipt["accepted_declarations"])
    dep_ids: set = set()
    for dep in _list(premises.get("certified_dependencies", []), "certified_dependencies"):
        dep = _dict(dep, "certified_dependency")
        dep_id = _text(dep.get("claim_id"), "certified_dependency_claim_id")
        declaration = _text(dep.get("declaration"), "certified_dependency_declaration")
        if dep_id not in row_deps:
            raise Invalid(f"certified_dependency_not_a_row_dependency:{dep_id}")
        dep_record = certificates.get(dep_id)
        if not isinstance(dep_record, dict):
            raise Invalid(f"dependency_uncertified:{dep_id}")
        if dep.get("certificate_digest") != record_digest(dep_record):
            raise Invalid(f"dependency_certificate_changed:{dep_id}")
        if (dep_record.get("lean") or {}).get("declaration") != declaration:
            raise Invalid(f"dependency_declaration_mismatch:{dep_id}")
        dep_result = dependency_result(dep_id)
        if not dep_result.ok:
            raise Invalid(f"dependency_not_valid:{dep_id}")
        if dep_result.conditional:
            raise Invalid(f"dependency_conditional:{dep_id}")
        if declaration not in receipt["used_declarations"]:
            raise Invalid(f"dependency_declared_not_used:{dep_id}")
        dep_receipt = _load_json(repo_root / dep_record["lean"]["receipt"]["path"])
        accepted_anywhere |= set((dep_receipt or {}).get("accepted_declarations") or [])
        dep_ids.add(dep_id)
    for dep_id in sorted(row_deps):
        if dep_id in dep_ids or dep_id in context:
            continue
        if premise_nodes.is_accepted_premise_dep(dep_id):
            raise Invalid(f"foundation_cited_not_declared:{dep_id}")
        raise Invalid(f"dependency_unreconciled:{dep_id}")
    for used in receipt["used_declarations"]:
        if used not in accepted_anywhere:
            raise Invalid(f"used_declaration_unaccounted:{used}")

    _check_faithfulness(record, row, repo_root, people)

    measurement = _dict(record.get("measurement"), "measurement")
    if not isinstance(measurement.get("wall_seconds"), (int, float)):
        raise Invalid("measurement_wall_seconds_missing")
    _list(measurement.get("defects_found_by", []), "measurement_defects")

    return CertResult(True, "certified", claim_type=claim_type, claim_scope=scope,
                      declaration=lean["declaration"], conditional=conditional,
                      context=list(context))


def validate(record: object, row: dict, *, certificates: dict, pin: dict,
             repo_root: Path = REPO_ROOT,
             dependency_result: Optional[Callable[[str], CertResult]] = None) -> CertResult:
    """Check one record. Malformed input is refused, never raised."""
    if dependency_result is None:
        def dependency_result(dep_id: str) -> CertResult:
            return CertResult(False, "dependency_not_validated")
    try:
        if not isinstance(record, dict):
            raise Invalid("certificate_malformed")
        return _validate(record, row, certificates=certificates, pin=pin,
                         repo_root=repo_root, dependency_result=dependency_result)
    except Invalid as exc:
        return CertResult(False, str(exc))
    except (TypeError, AttributeError, KeyError, ValueError, OSError) as exc:
        return CertResult(False, f"certificate_malformed:{type(exc).__name__}")


def validate_all(rows: dict, *, certificates: Optional[dict] = None, pin: Optional[dict] = None,
                 repo_root: Path = REPO_ROOT) -> dict:
    """Validate every record, dependencies first. Records for unknown rows,
    and records in a dependency cycle, are invalid."""
    certificates = load_certificates(repo_root / CERT_REL) if certificates is None else certificates
    pin = load_pin(repo_root / PIN_REL) if pin is None else pin
    out: dict = {}
    in_progress: set = set()

    def result(cid: str) -> CertResult:
        if cid in out:
            return out[cid]
        if cid in in_progress:
            return CertResult(False, "dependency_cycle")
        record = certificates.get(cid)
        row = rows.get(cid)
        if record is None:
            return CertResult(False, "dependency_uncertified")
        if not isinstance(row, dict):
            out[cid] = CertResult(False, "certificate_for_unknown_row")
            return out[cid]
        in_progress.add(cid)
        res = validate(record, row, certificates=certificates, pin=pin,
                       repo_root=repo_root, dependency_result=result)
        in_progress.discard(cid)
        out[cid] = res
        return res

    for cid in sorted(certificates):
        result(cid)
    return out
