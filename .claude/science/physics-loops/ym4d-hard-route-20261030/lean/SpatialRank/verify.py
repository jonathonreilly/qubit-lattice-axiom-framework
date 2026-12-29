"""Replay the spatial rank proofs with their checked local dependencies."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import re
from subprocess import run
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
FILES = (
    "Rank",
    "Grid",
    "Concentration",
    "Spatial",
    "Reading",
    "Bounds",
    "Mixture",
    "Arrays",
    "Slow",
    "Limit",
    "Power",
    "Differences",
    "Average",
    "Seed",
    "Window",
    "Finite",
    "Wilson",
    "Persistence",
    "Rates",
    "Superposition",
    "Signal",
    "Threshold",
    "Fixed",
    "Repeated",
    "Integrated",
    "Moments",
    "Products",
    "Separation",
    "Narrow",
    "Criterion",
    "Test",
)


def load(name, digest):
    spec = spec_from_file_location(name, HERE.parent / name / "verify.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    source, expected = module.assemble()
    if sha256(source).hexdigest() != digest:
        raise ValueError(f"review changes in {name} dependencies")
    return module, source, expected


def assemble():
    phase, source, reports = load(
        "Phase", "69d9ae4b24420f7f86f6d68b3144c4e6c10c77b246e5340a6c76ec40c4bb9cd3"
    )
    other, extra, additional = load(
        "Momentum", "1d5e9d2f8b7f65e9e611ed8bb536b7572aee80842a9144bd6864091c08d00c50"
    )
    # The two bundles have exactly the same Excitation prefix.
    common = run(
        [sys.executable, str(phase.BASE / "bundle.py")], check=True, capture_output=True
    ).stdout
    if not source.startswith(common) or not extra.startswith(common) or other.BASE != phase.BASE:
        raise ValueError("different constructions")
    source += extra[len(common):]
    reports |= additional
    if {f.stem for f in HERE.glob("*.lean")} != set(FILES):
        raise ValueError("unexpected file list")
    loaded = {"Mathlib", "Mixing", "Uniform", "Decay"}
    for name in FILES:
        text = (HERE / (name + ".lean")).read_text(encoding="utf-8")
        imports = re.match(r"(?:import \w+\n)+", text)
        if not imports or set(re.findall(r"import (\w+)", imports[0])) - loaded:
            raise ValueError(f"unexpected imports in {name}")
        loaded.add(name)
        body = text[imports.end():]
        if re.search(r"\b(sorry|admit|axiom|native_decide|unsafe|extern|opaque)\b", body):
            raise ValueError(f"unexpected declaration in {name}")
        proofs = re.findall(r"^(?:theorem|lemma) (\w+)", body, re.MULTILINE)
        if not proofs or sorted(proofs) != sorted(re.findall(r"^#print axioms (\w+)$", body, re.MULTILINE)):
            raise ValueError(f"missing report in {name}")
        for thm in proofs:
            key = "SpatialRank." + thm
            if key in reports:
                raise ValueError(f"duplicate {key}")
            reports.add(key)
        source += ("\nsection\n" + body + "end\n").encode()
    return phase, source, reports


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 verify.py NEW_DIRECTORY")
    phase, source, expected = assemble()
    directory = Path(sys.argv[1]).resolve()
    directory.mkdir(parents=True, exist_ok=False)
    (directory / "Check.lean").write_bytes(source)
    print("source", sha256(source).hexdigest(), flush=True)
    log = directory / "Check.log"
    with log.open("wb") as dst:
        run(["lean", "Check.lean"], cwd=directory, stdout=dst, stderr=dst, check=True)
    data = log.read_bytes()
    print("log", sha256(data).hexdigest())
    phase.check(data, expected)


if __name__ == "__main__":
    main()
