#!/usr/bin/env python3
"""Write or withdraw a Lean certification record. The only writer of
``docs/audit/data/certifications/``.

Apply: ``apply_certification.py --draft <draft.json>``. Commit first, in
one or more commits: the Lean modules, the receipt and replay receipts that
``lean_certify.py`` wrote, the check records and their packet manifests. The
working tree must then be clean apart from the draft itself (keep the draft
outside the repository, or name it exactly). The draft carries everything but
hashes: the source commit, claim id, certified claim type and scope, the
Lean declaration and elaborated type, module, receipt and replay paths,
premises (hypothesis inventory, certified dependencies, context citations),
the joint model, provenance, the checks folder and the measurement. The tool
hashes every named file, lists every check record in the checks folder,
checks that ``source_commit`` (the commit the checkers' packet was frozen at)
is an ancestor of ``HEAD`` with every certified source file unchanged since,
and validates the result against the ledger row and every
other record. It writes the record only if it is valid; otherwise it writes a
refusal record under ``certifications/refusals/`` for ``repair``.

A record that already exists is moved to ``certifications/history/`` first.
A withdrawn record is replaced only by a draft whose
``resolves_withdrawal.check_record`` names a committed check record that
answers the adverse one. Nothing is applied while
``certification_suspension.json`` says the process is suspended; the owner
lifts a suspension.

Withdraw: ``apply_certification.py --withdraw <claim_id> --check-record <path>
--reason <text>``. The check record must be a committed file in the
repository that names the claim id. Withdrawal suspends certification
(``SETTINGS.md``, certification order) and every consumer bound to the old
record's digest loses standing at the next pipeline run.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import certification
import ledger_io

REPO_ROOT = certification.REPO_ROOT
LEDGER_PATH = REPO_ROOT / "docs" / "audit" / "data" / "audit_ledger.json"
SUSPENSION_REL = "docs/audit/data/certification_suspension.json"
CLAIM_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]*$")


def _utc() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args], check=True, capture_output=True, text=True
    ).stdout


def _rel_inside(path: str) -> str:
    """Return a repository-relative path, refusing anything outside it."""
    resolved = (REPO_ROOT / path).resolve()
    try:
        return str(resolved.relative_to(REPO_ROOT.resolve()))
    except ValueError:
        raise SystemExit(f"path outside the repository: {path}")


def _hashed(path: str) -> dict:
    rel = _rel_inside(path)
    digest = certification.sha256_file(REPO_ROOT / rel)
    if digest is None:
        raise SystemExit(f"missing file: {rel}")
    return {"path": rel, "sha256": digest}


def _rows() -> dict:
    ledger_io.ensure_cache()
    return json.loads(LEDGER_PATH.read_text(encoding="utf-8")).get("rows", {})


def _claim_id(cid: object, rows: dict) -> str:
    if not isinstance(cid, str) or not CLAIM_ID_RE.match(cid) or cid not in rows:
        raise SystemExit(f"not a ledger claim id: {cid!r}")
    return cid


def _suspended() -> dict:
    state = certification._load_json(REPO_ROOT / SUSPENSION_REL)
    return state if isinstance(state, dict) and state.get("suspended") else {}


def _dirty_paths(exempt: set) -> list:
    out = []
    for line in _git("status", "--porcelain", "--untracked-files=all").splitlines():
        path = line[3:].split(" -> ")[-1].strip().strip('"')
        if path not in exempt:
            out.append(line)
    return out


def build_record(draft: dict, commit: str) -> dict:
    record = {k: v for k, v in draft.items() if k != "resolves_withdrawal"}
    record["schema_version"] = certification.SCHEMA_VERSION
    record["source_commit"] = commit
    source = draft.get("source") or {}
    record["source"] = {
        "note": _hashed((source.get("note") or {})["path"]),
        "runners": [_hashed(r["path"]) for r in source.get("runners") or []],
    }
    lean = dict(draft.get("lean") or {})
    lean["modules"] = [_hashed(m["path"]) for m in lean.get("modules") or []]
    lean["receipt"] = _hashed((lean.get("receipt") or {})["path"])
    lean["replays"] = [_hashed(r["path"]) for r in lean.get("replays") or []]
    record["lean"] = lean
    folder = _rel_inside((draft.get("checks") or {})["dir"])
    record["checks"] = {
        "dir": folder,
        "records": [_hashed(str(p.relative_to(REPO_ROOT)))
                    for p in sorted((REPO_ROOT / folder).glob("*.json"))],
    }
    record["withdrawn"] = None
    record["applied_utc"] = _utc()
    return record


def _write_json(path: Path, obj: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def apply(draft_path: Path) -> int:
    state = _suspended()
    if state:
        raise SystemExit(f"certification is suspended since {state.get('since')}: {state.get('reason')}")
    draft = json.loads(draft_path.read_text(encoding="utf-8"))
    if not isinstance(draft, dict):
        raise SystemExit("draft is not a JSON object")
    rows = _rows()
    cid = _claim_id(draft.get("claim_id"), rows)
    exempt = set()
    try:
        exempt.add(str(draft_path.resolve().relative_to(REPO_ROOT.resolve())))
    except ValueError:
        pass
    dirty = _dirty_paths(exempt)
    if dirty:
        raise SystemExit("working tree not clean; commit or remove:\n" + "\n".join(dirty))

    out = REPO_ROOT / certification.CERT_REL / f"{cid}.json"
    existing = certification._load_json(out) if out.exists() else None
    if isinstance(existing, dict) and existing.get("withdrawn"):
        resolution = (draft.get("resolves_withdrawal") or {}).get("check_record")
        if not resolution or not (REPO_ROOT / _rel_inside(resolution)).is_file():
            raise SystemExit(f"{cid} was withdrawn; name the committed check record that resolves it "
                             "in resolves_withdrawal.check_record")

    commit = draft.get("source_commit")
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{7,40}", commit):
        raise SystemExit("draft.source_commit must name the commit the packet was frozen at")
    commit = _git("rev-parse", "--verify", f"{commit}^{{commit}}").strip()
    if subprocess.run(["git", "-C", str(REPO_ROOT), "merge-base", "--is-ancestor", commit, "HEAD"]).returncode:
        raise SystemExit(f"source_commit {commit} is not an ancestor of HEAD")
    record = build_record(draft, commit)
    frozen = [record["source"]["note"]["path"], *[r["path"] for r in record["source"]["runners"]],
              *[m["path"] for m in record["lean"]["modules"]], record["lean"]["receipt"]["path"],
              *[r["path"] for r in record["lean"]["replays"]]]
    if subprocess.run(["git", "-C", str(REPO_ROOT), "diff", "--quiet", commit, "HEAD", "--", *frozen]).returncode:
        raise SystemExit(f"a certified source file changed after the packet commit {commit}")
    certificates = certification.load_certificates(REPO_ROOT / certification.CERT_REL)
    certificates[cid] = record
    results = certification.validate_all(rows, certificates=certificates, repo_root=REPO_ROOT)
    result = results.get(cid) or certification.CertResult(False, "not_validated")
    if not result.ok:
        refusal = {"claim_id": cid, "refused_utc": _utc(), "reason": result.reason,
                   "draft_digest": certification.record_digest(draft)}
        stamp = refusal["refused_utc"].replace(":", "").replace("+", "Z")
        _write_json(REPO_ROOT / certification.CERT_REL / "refusals" / f"{cid}-{stamp}.json", refusal)
        print(f"REFUSED {cid}: {result.reason} (refusal record written; commit it with the repair request)")
        return 1
    if isinstance(existing, dict):
        history = REPO_ROOT / certification.CERT_REL / "history" / cid
        n = len(list(history.glob("*.json"))) if history.is_dir() else 0
        _write_json(history / f"{n:03d}.json", existing)
        resolution = (draft.get("resolves_withdrawal") or {}).get("check_record")
        if resolution:
            record["resolves_withdrawal"] = {"check_record": _rel_inside(resolution),
                                             "previous": f"history/{cid}/{n:03d}.json"}
    _write_json(out, record)
    kind = "conditional on " + ", ".join(result.conditional) if result.conditional else "unconditional"
    print(f"WROTE {out.relative_to(REPO_ROOT)} ({kind}); run the pipeline next")
    return 0


def withdraw(cid: str, check_record: str, reason: str) -> int:
    cid = _claim_id(cid, _rows())
    path = REPO_ROOT / certification.CERT_REL / f"{cid}.json"
    if not path.is_file():
        raise SystemExit(f"no certification record for {cid}")
    rel = _rel_inside(check_record)
    check = REPO_ROOT / rel
    if not check.is_file() or cid not in check.read_text(encoding="utf-8", errors="replace"):
        raise SystemExit(f"check record must be a file that names {cid}: {rel}")
    if not reason.strip():
        raise SystemExit("a reason is required")
    record = json.loads(path.read_text(encoding="utf-8"))
    record["withdrawn"] = {"check_record": rel, "reason": reason, "utc": _utc()}
    _write_json(path, record)
    if not _suspended():
        _write_json(REPO_ROOT / SUSPENSION_REL, {"suspended": True, "since": record["withdrawn"]["utc"],
                                      "claim_id": cid, "check_record": rel, "reason": reason,
                                      "lifted_by": "the owner only (SETTINGS.md, certification order)"})
    print(f"WITHDREW {cid}; certification is suspended until the owner decides; run the pipeline next")
    return 0


def main(argv: list | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--draft", type=Path)
    parser.add_argument("--withdraw")
    parser.add_argument("--check-record")
    parser.add_argument("--reason")
    args = parser.parse_args(argv)
    if args.draft and not args.withdraw:
        return apply(args.draft)
    if args.withdraw and args.check_record and args.reason and not args.draft:
        return withdraw(args.withdraw, args.check_record, args.reason)
    parser.error("use --draft, or --withdraw with --check-record and --reason")
    return 2


if __name__ == "__main__":
    sys.exit(main())
