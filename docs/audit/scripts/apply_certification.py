#!/usr/bin/env python3
"""Write or withdraw a Lean certification record. The only writer of
``docs/audit/data/certifications/``.

Apply: ``apply_certification.py --draft <draft.json>``. The draft carries
everything except file hashes and the source commit: claim id, certified claim
type and scope, the Lean declaration, elaborated type, module and receipt
paths, premises, joint model, provenance and faithfulness records. This tool
hashes the named files as they are on disk, stamps the current commit, and
validates the result against the ledger row and every other record. It writes
nothing unless the record is valid (a conditional record is valid).

Withdraw: ``apply_certification.py --withdraw <claim_id> --check-record <path>
--reason <text>``. Used when a later check finds the statement, a hypothesis
or a definition wrong. Standing is lost at the next pipeline run, and every
consumer bound to this record's digest loses it too.

The working tree must be clean apart from the draft, so the hashes and the
stamped commit describe the same bytes.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import certification
import ledger_io

REPO_ROOT = certification.REPO_ROOT
LEDGER_PATH = REPO_ROOT / "docs" / "audit" / "data" / "audit_ledger.json"


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def _hashed(path: str) -> dict:
    digest = certification.sha256_file(REPO_ROOT / path)
    if digest is None:
        raise SystemExit(f"missing file: {path}")
    return {"path": path, "sha256": digest}


def _rows() -> dict:
    ledger_io.ensure_cache()
    return json.loads(LEDGER_PATH.read_text(encoding="utf-8")).get("rows", {})


def build_record(draft: dict, commit: str) -> dict:
    record = dict(draft)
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
    record["lean"] = lean
    record["withdrawn"] = None
    record["applied_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return record


def apply(draft_path: Path) -> int:
    draft = json.loads(draft_path.read_text(encoding="utf-8"))
    cid = draft.get("claim_id")
    rows = _rows()
    if cid not in rows:
        raise SystemExit(f"claim id not in ledger: {cid}")
    dirty = [line for line in _git("status", "--porcelain").splitlines()
             if not line.endswith(str(draft_path.name))]
    if dirty:
        raise SystemExit("working tree not clean; commit or remove:\n" + "\n".join(dirty))
    record = build_record(draft, _git("rev-parse", "HEAD"))
    certificates = certification.load_certificates()
    certificates[cid] = record
    result = certification.validate(
        record, rows[cid], certificates=certificates, pin=certification.load_pin()
    )
    if not result.ok:
        print(f"REFUSED {cid}: {result.reason}")
        return 1
    certification.CERT_DIR.mkdir(parents=True, exist_ok=True)
    out = certification.CERT_DIR / f"{cid}.json"
    out.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    kind = "conditional on " + ", ".join(result.conditional) if result.conditional else "unconditional"
    print(f"WROTE {out.relative_to(REPO_ROOT)} ({kind}); run the pipeline next")
    return 0


def withdraw(cid: str, check_record: str, reason: str) -> int:
    path = certification.CERT_DIR / f"{cid}.json"
    if not path.exists():
        raise SystemExit(f"no certification record for {cid}")
    if not (REPO_ROOT / check_record).exists():
        raise SystemExit(f"check record not found: {check_record}")
    record = json.loads(path.read_text(encoding="utf-8"))
    record["withdrawn"] = {
        "check_record": check_record,
        "reason": reason,
        "utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"WITHDREW {cid}; run the pipeline next")
    return 0


def main(argv: list[str] | None = None) -> int:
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
