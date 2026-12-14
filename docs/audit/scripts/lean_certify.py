#!/usr/bin/env python3
"""Kernel-check one Lean declaration and write the receipt ``certification.py`` reads.

Run where Lean and the pinned Mathlib project exist (the Mac mini, see
``docs/ai_methodology/procedures/certify.md`` step 3)::

    python3 lean_certify.py --project <lake project> --repo-root <checkout> \
        --module formalization/<id>/Main.lean [--module ...] \
        --declaration Namespace.theorem --joint-model Namespace.model \
        --out formalization/<id>/receipt.json

What it does:

* Scans each project module for forbidden constructs (``sorry``, ``admit``,
  ``axiom``, ``opaque``, ``implemented_by``, ``extern``, ``unsafe``,
  ``native_decide``, ``skipKernelTC``, and every command that runs code or
  adds syntax at elaboration time). Comments and strings are ignored.
* Builds one module file: the modules' library imports, then each module's
  body in the order given. Project-internal imports are refused in this
  version.
* Compiles it with the pinned project's ``lean`` to an ``.olean``.
  Elaborating a file sends every declaration through the kernel; an error
  anywhere fails the run.
* Runs a separate meta file that imports only that compiled module and Lean,
  so nothing the modules open or declare can change how it is read. It
  prints, behind a per-run nonce the modules cannot know: the declaration's
  elaborated type, whether it is a theorem, its axiom report, the
  non-library declarations it uses transitively, every declaration the
  compiled module holds, and the hypothesis inventory (every Prop binder,
  Prop-valued instances included).
* Non-vacuity: it builds the joint-realization proposition (universe
  parameters set to zero, every non-Prop binder existentially quantified,
  every Prop binder conjoined) and checks by ``isDefEq`` that the named joint
  model's type is that proposition. To write the joint model, run once and
  copy ``joint_model_expected_type`` from the receipt.
* Writes the receipt with repository-relative paths only. The outcome is
  ``accepted`` only when every check passed; otherwise ``failed`` or
  ``timeout`` with the reason. A timeout is never a refutation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple

TOOL = "lean_certify"
STANDARD_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
LIBRARY_PREFIXES = (
    "Mathlib", "Batteries", "Std", "Lean", "Init", "Aesop", "Qq", "Plausible",
    "ProofWidgets", "ImportGraph", "LeanSearchClient",
)
# Word tokens forbidden in project modules.
FORBIDDEN_WORDS = (
    "sorry", "admit", "axiom", "opaque", "implemented_by", "extern", "unsafe",
    "native_decide", "skipKernelTC", "elab", "elab_rules", "macro",
    "macro_rules", "syntax", "initialize", "builtin_initialize", "run_cmd",
    "run_elab", "run_meta", "ofReduceBool",
)
# Hash commands forbidden in project modules.
FORBIDDEN_COMMANDS = ("#eval", "#exit", "#exec")
# A dot before the word still counts (``debug.skipKernelTC``): flagging a
# harmless qualified name only refuses, never accepts.
_WORD_RE = re.compile(r"(?<![\w'])(" + "|".join(FORBIDDEN_WORDS) + r")(?![\w'])")
_CMD_RE = re.compile(r"(" + "|".join(re.escape(c) for c in FORBIDDEN_COMMANDS) + r")(?![\w])")
_IMPORT_RE = re.compile(r"^\s*import\s+(.+?)\s*$")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def strip_comments_and_strings(src: str) -> str:
    """Blank out comments (nested ``/- -/`` and ``--``) and string literals,
    keeping newlines so line numbers survive."""
    out: List[str] = []
    i, n, depth = 0, len(src), 0
    while i < n:
        two = src[i:i + 2]
        if depth:
            if two == "/-":
                depth += 1
                i += 2
                continue
            if two == "-/":
                depth -= 1
                i += 2
                continue
            out.append("\n" if src[i] == "\n" else " ")
            i += 1
            continue
        if two == "/-":
            depth = 1
            i += 2
            continue
        if two == "--":
            while i < n and src[i] != "\n":
                i += 1
            continue
        if src[i] == '"':
            i += 1
            while i < n and src[i] != '"':
                if src[i] == "\\":
                    i += 1
                elif src[i] == "\n":
                    out.append("\n")
                i += 1
            i += 1
            out.append('""')
            continue
        out.append(src[i])
        i += 1
    return "".join(out)


def forbidden_constructs(src: str) -> List[str]:
    """Return ``line:token`` for every forbidden construct outside comments."""
    found: List[str] = []
    for lineno, line in enumerate(strip_comments_and_strings(src).splitlines(), 1):
        for m in _WORD_RE.finditer(line):
            found.append(f"{lineno}:{m.group(1)}")
        for m in _CMD_RE.finditer(line):
            found.append(f"{lineno}:{m.group(1)}")
    return found


def split_imports(src: str) -> Tuple[List[str], str]:
    """Split a module into its leading imports and its body.

    Imports must come before any other command. The body keeps one blank line
    per removed import line, so reported line numbers stay close."""
    imports: List[str] = []
    body_lines: List[str] = []
    in_header = True
    cleaned = strip_comments_and_strings(src).splitlines()
    for raw, clean in zip(src.splitlines(), cleaned):
        if in_header:
            m = _IMPORT_RE.match(clean)
            if m:
                imports.extend(m.group(1).split())
                body_lines.append("")
                continue
            if clean.strip():
                in_header = False
        body_lines.append(raw)
    return imports, "\n".join(body_lines) + "\n"


def is_library_module(name: str) -> bool:
    return any(name == p or name.startswith(p + ".") for p in LIBRARY_PREFIXES)


def read_pin(project: Path) -> Tuple[str, Optional[str]]:
    toolchain = (project / "lean-toolchain").read_text(encoding="utf-8").strip()
    manifest = json.loads((project / "lake-manifest.json").read_text(encoding="utf-8"))
    rev = None
    for pkg in manifest.get("packages", []):
        if pkg.get("name") == "mathlib":
            rev = pkg.get("rev")
    return toolchain, rev


def _lean_name_literal(name: str) -> str:
    if not re.fullmatch(r"[A-Za-z_][\w'.]*", name):
        raise SystemExit(f"declaration name not supported: {name!r}")
    return json.dumps(name)


# Fixed, not per run: Lean puts the module name into the names it generates
# (notation, auxiliary lemmas), so a per-run name would make two honest runs
# disagree on ``accepted_declarations``. The nonce stays in the output marker
# and the work folder.
CHECK_MODULE = "LeanCertifyCheck"


def meta_block(nonce: str, declaration: str, joint_model: str) -> str:
    """The checking file. It imports only the compiled modules and Lean, so
    nothing the modules open, declare as notation or leave in scope can change
    how this file is read."""
    mod = CHECK_MODULE
    prefixes = ", ".join(json.dumps(p) for p in LIBRARY_PREFIXES)
    return f"""import {mod}
import Lean

open Lean Elab Command Meta in
#eval show CommandElabM Unit from do
  let env ← getEnv
  let target := ({_lean_name_literal(declaration)}).toName
  let joint := ({_lean_name_literal(joint_model)}).toName
  let checked : Name := `{mod}
  let libPrefixes : List String := [{prefixes}]
  let moduleOf (n : Name) : Option Name :=
    match env.getModuleIdxFor? n with
    | Option.some idx => Option.some env.header.moduleNames[idx.toNat]!
    | Option.none => Option.none
  let isChecked (n : Name) : Bool := moduleOf n == Option.some checked
  let isLib (n : Name) : Bool :=
    match moduleOf n with
    | Option.some m =>
      let s := m.toString
      libPrefixes.any (fun p => s == p || s.startsWith (p ++ "."))
    | Option.none => false
  let Option.some ci := env.find? target | throwError "lean_certify: declaration not found"
  let isThm : Bool := match ci with
    | Lean.ConstantInfo.thmInfo _ => true
    | _ => false
  let tyStr ← liftTermElabM do
    let fmt ← ppExpr ci.type
    pure (fmt.pretty 100000)
  let axs ← collectAxioms target
  let mut seen : NameSet := {{}}
  let mut todo : Array Name := #[target]
  let mut used : Array String := #[]
  while todo.size > 0 do
    let n := todo.back!
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if isLib n then continue
    used := used.push n.toString
    if let Option.some c := env.find? n then
      let refs := c.type.getUsedConstants ++
        ((c.value? (allowOpaque := true)).map (·.getUsedConstants)).getD #[]
      for m in refs do
        unless seen.contains m do
          todo := todo.push m
  let mut accepted : Array String := #[]
  for i in [0:env.header.moduleNames.size] do
    if env.header.moduleNames[i]! == checked then
      for n in env.header.moduleData[i]!.constNames do
        accepted := accepted.push n.toString
  -- Hypothesis inventory and the joint-realization proposition: universe
  -- parameters set to zero, every non-Prop binder existentially quantified,
  -- every Prop binder conjoined, in binder order.
  let zeros := ci.levelParams.map (fun _ => levelZero)
  let closedTy := ci.type.instantiateLevelParams ci.levelParams zeros
  let (hyps, expectedStr, expected) ← liftTermElabM do
    forallTelescope closedTy fun xs _ => do
      let mut hyps : Array Json := #[]
      let mut props : Array Expr := #[]
      let mut data : Array Expr := #[]
      for x in xs do
        let t ← inferType x
        if ← isProp t then
          let decl ← x.fvarId!.getDecl
          let fmt ← ppExpr t
          hyps := hyps.push (Json.mkObj [
            ("name", toJson decl.userName.eraseMacroScopes.toString),
            ("type", toJson (fmt.pretty 100000))])
          props := props.push t
        else
          data := data.push x
      let conj : Expr := if props.isEmpty then mkConst ``True else
        props.pop.foldr (fun p acc => mkAnd p acc) props.back!
      let mut body := conj
      for d in data.reverse do
        body ← mkAppM ``Exists #[← mkLambdaFVars #[d] body]
      let fmt ← ppExpr body
      pure (hyps, fmt.pretty 100000, body)
  let mut jointFound := false
  let mut jointMatches := false
  let mut jointTy := ""
  let mut jointAxioms : Array String := #[]
  if let Option.some jc := env.find? joint then
    jointFound := isChecked joint
    let jz := jc.levelParams.map (fun _ => levelZero)
    let jTy := jc.type.instantiateLevelParams jc.levelParams jz
    jointTy ← liftTermElabM do pure ((← ppExpr jTy).pretty 100000)
    jointMatches ← liftTermElabM do
      withTransparency TransparencyMode.default (isDefEq jTy expected)
    jointAxioms := (← collectAxioms joint).map (·.toString)
  let out := Json.mkObj [
    ("declaration", toJson target.toString),
    ("declaration_in_checked_modules", toJson (isChecked target)),
    ("is_theorem", toJson isThm),
    ("elaborated_type", toJson tyStr),
    ("axioms", toJson (axs.map (·.toString))),
    ("used_declarations", toJson used),
    ("accepted_declarations", toJson accepted),
    ("hypotheses", toJson hyps),
    ("joint_model_expected_type", toJson expectedStr),
    ("joint_model_found", toJson jointFound),
    ("joint_model_type", toJson jointTy),
    ("joint_model_matches", toJson jointMatches),
    ("joint_model_axioms", toJson jointAxioms)]
  IO.println ("LEAN_CERTIFY_{nonce} " ++ out.compress)
"""


def build_check_file(modules: List[Tuple[str, str]]) -> Tuple[str, List[str]]:
    """Return the module file text (library imports, then each body in order)
    and any refused imports."""
    imports: List[str] = []
    bodies: List[str] = []
    refused: List[str] = []
    for rel, src in modules:
        mod_imports, body = split_imports(src)
        for imp in mod_imports:
            if not is_library_module(imp):
                refused.append(f"{rel}:{imp}")
            elif imp not in imports:
                imports.append(imp)
        bodies.append(f"-- lean_certify: begin {rel}\n{body}-- lean_certify: end {rel}\n")
    return "".join(f"import {i}\n" for i in imports) + "\n" + "".join(bodies), refused


def parse_output(stdout: str, nonce: str) -> Optional[dict]:
    marker = f"LEAN_CERTIFY_{nonce} "
    hits = [line[len(marker):] for line in stdout.splitlines() if line.startswith(marker)]
    if len(hits) != 1:
        return None
    try:
        return json.loads(hits[0])
    except ValueError:
        return None


def run(args: argparse.Namespace) -> dict:
    repo_root = Path(args.repo_root).resolve()
    project = Path(args.project).resolve()
    toolchain, mathlib_rev = read_pin(project)
    modules: List[Tuple[str, str]] = []
    module_hashes: List[dict] = []
    forbidden: List[str] = []
    for rel in args.module:
        data = (repo_root / rel).read_bytes()
        src = data.decode("utf-8")
        modules.append((rel, src))
        module_hashes.append({"path": rel, "sha256": sha256_bytes(data)})
        forbidden.extend(f"{rel}:{hit}" for hit in forbidden_constructs(src))

    receipt = {
        "tool": TOOL,
        "tool_sha256": sha256_bytes(Path(__file__).read_bytes()),
        "declaration": args.declaration,
        "joint_model": args.joint_model,
        "lean_toolchain": toolchain,
        "mathlib_commit": mathlib_rev,
        "modules": module_hashes,
        "forbidden_constructs": forbidden,
        "check_mode": "compiled_module_then_separate_meta_file",
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }

    version = subprocess.run(["lake", "env", "lean", "--version"], cwd=project,
                             capture_output=True, text=True)
    receipt["lean_version"] = version.stdout.strip()

    nonce = secrets.token_hex(16)
    text, refused = build_check_file(modules)
    if refused:
        receipt.update(outcome="failed", outcome_detail="project_import_refused:" + ",".join(refused))
        return receipt
    if forbidden:
        receipt.update(outcome="failed", outcome_detail="forbidden_constructs")
        return receipt

    mod = CHECK_MODULE
    meta = meta_block(nonce, args.declaration, args.joint_model)
    work = project / ".lean_certify" / nonce
    work.mkdir(parents=True)
    src_file, meta_file = work / f"{mod}.lean", work / "Meta.lean"
    src_file.write_text(text, encoding="utf-8")
    meta_file.write_text(meta, encoding="utf-8")
    receipt["check_file_sha256"] = sha256_bytes(text.encode("utf-8"))
    receipt["meta_file_sha256"] = sha256_bytes(meta.encode("utf-8"))
    lean_path = subprocess.run(["lake", "env", "printenv", "LEAN_PATH"], cwd=project,
                               capture_output=True, text=True, check=True).stdout.strip()
    env = dict(os.environ, LEAN_PATH=f"{lean_path}:{work}")
    start = time.monotonic()
    logs: List[str] = []
    try:
        steps = [
            # --root makes the module name ``LeanCertifyCheck`` rather than
            # one derived from the per-run work folder, which Lean would put
            # into private declaration names.
            ["lean", f"--root={work}", str(src_file), "-o", str(work / f"{mod}.olean")],
            ["lean", str(meta_file)],
        ]
        proc = None
        for cmd in steps:
            remaining = max(1, int(args.timeout - (time.monotonic() - start)))
            proc = subprocess.run(cmd, cwd=project, env=env, capture_output=True,
                                  text=True, timeout=remaining)
            logs.append(proc.stdout + proc.stderr)
            if proc.returncode != 0:
                break
    except subprocess.TimeoutExpired:
        receipt.update(outcome="timeout", outcome_detail=f"no result in {args.timeout} s",
                       elapsed_seconds=round(time.monotonic() - start, 1))
        return receipt
    finally:
        shutil.rmtree(work, ignore_errors=True)
    receipt["elapsed_seconds"] = round(time.monotonic() - start, 1)
    log = "".join(logs).replace(str(work), "<work>").replace(str(project), "<project>")
    receipt["diagnostics"] = [ln for ln in log.splitlines()
                              if f"LEAN_CERTIFY_{nonce}" not in ln][:200]

    result = parse_output(proc.stdout, nonce)
    if proc.returncode != 0:
        receipt.update(outcome="failed", outcome_detail=f"lean_exit_{proc.returncode}")
        return receipt
    if result is None:
        receipt.update(outcome="failed", outcome_detail="no_result_from_meta_block")
        return receipt
    if "declaration uses 'sorry'" in log:
        receipt.update(outcome="failed", outcome_detail="sorry_in_diagnostics")
        return receipt
    receipt.update(
        elaborated_type=result["elaborated_type"],
        axioms=sorted(result["axioms"]),
        used_declarations=sorted(result["used_declarations"]),
        accepted_declarations=sorted(result["accepted_declarations"]),
        hypotheses=result["hypotheses"],
        joint_model_expected_type=result["joint_model_expected_type"],
        joint_model_type=result["joint_model_type"],
        joint_model_matches=bool(result["joint_model_matches"]),
        joint_model_axioms=sorted(result["joint_model_axioms"]),
    )
    if result.get("declaration") != args.declaration:
        receipt.update(outcome="failed", outcome_detail="declaration_name_mismatch")
    elif not result["is_theorem"]:
        receipt.update(outcome="failed", outcome_detail="declaration_not_a_theorem")
    elif not result["declaration_in_checked_modules"]:
        receipt.update(outcome="failed", outcome_detail="declaration_not_in_checked_modules")
    elif not result["joint_model_found"]:
        receipt.update(outcome="failed", outcome_detail="joint_model_not_in_checked_modules")
    elif not result["joint_model_matches"]:
        receipt.update(outcome="failed", outcome_detail="joint_model_type_is_not_the_joint_realization")
    elif not set(result["joint_model_axioms"]) <= STANDARD_AXIOMS:
        receipt.update(outcome="failed", outcome_detail="joint_model_axioms_outside_allowlist")
    elif not set(result["axioms"]) <= STANDARD_AXIOMS:
        receipt.update(outcome="failed", outcome_detail="axioms_outside_allowlist")
    else:
        receipt.update(outcome="accepted", outcome_detail="kernel accepted every declaration")
    return receipt


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--project", required=True, help="pinned lake project with Mathlib")
    p.add_argument("--repo-root", required=True)
    p.add_argument("--module", action="append", required=True,
                   help="repository-relative .lean path; repeat in dependency order")
    p.add_argument("--declaration", required=True)
    p.add_argument("--joint-model", required=True,
                   help="theorem whose type is the joint realization the tool prints")
    p.add_argument("--out", required=True, help="repository-relative receipt path")
    p.add_argument("--timeout", type=int, default=1800)
    args = p.parse_args(argv)
    receipt = run(args)
    out = Path(args.repo_root) / args.out
    out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{receipt['outcome']}: {receipt.get('outcome_detail')} -> {args.out}")
    return 0 if receipt["outcome"] == "accepted" else 1


if __name__ == "__main__":
    sys.exit(main())
