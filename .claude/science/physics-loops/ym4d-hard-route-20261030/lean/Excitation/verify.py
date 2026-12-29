"""Run and audit the combined Lean proof in a clean directory."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
from subprocess import run
import sys


HERE = Path(__file__).resolve().parent
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def check(output, expected):
    reports = {}
    version = []
    for line in output.splitlines():
        if line.startswith('"') and line.endswith('"'):
            version.append(line)
            continue
        match = re.fullmatch(r"'([^']+)' depends on axioms: \[([^\]]+)\]", line)
        if not match:
            raise ValueError(f"unexpected output {line!r}")
        name, axioms = match.groups()
        if name in reports or set(axioms.split(", ")) - AXIOMS:
            raise ValueError(f"duplicate or unexpected axiom set for {name}")
        reports[name] = axioms
    if version != ['"4.33.1"'] or set(reports) != expected:
        raise ValueError(f"version {version}, report differences {set(reports) ^ expected}")
    return len(reports)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="fresh directory outside the source tree")
    args = parser.parse_args()
    directory = args.directory.resolve()
    directory.mkdir(parents=True, exist_ok=False)
    source = run([sys.executable, str(HERE / "bundle.py")],
                 check=True, capture_output=True).stdout
    (directory / "Check.lean").write_bytes(source)
    names = re.findall(r"^#print axioms (\w+)$", source.decode(), re.MULTILINE)
    # Check that every local proof has a report and occurs once in the bundle.
    proofs = []
    for path in sorted(HERE.glob("*.lean")):
        body = re.sub(r"^(?:import [^\n]+\n)+", "", path.read_text(encoding="utf-8"))
        if source.count(body.encode("utf-8")) != 1:
            raise ValueError(f"source coverage for {path.name}")
        proofs.extend(re.findall(r"^(?:theorem|lemma) (\w+)", body, re.MULTILINE))
    if sorted(proofs) != sorted(names[8:]):
        raise ValueError("proof inventory differs from axiom requests")
    expected = {f"Excitation.{n}" for n in proofs}
    expected.update("TorusRedraw.Transfer." + n for n in
                    ("centered_norm", "finiteCriterion", "allTimes", "fromMeasurements", "necessary"))
    expected.update("TorusRedraw.Fixed." + n for n in ("criterion", "finite_iff", "su2"))
    required = {"Excitation.su2", "Excitation.component", "Excitation.slow_fails",
                "Excitation.four_iff", "Excitation.restricted", "Excitation.common_test",
                "Excitation.noncompact", "Excitation.compact_rate",
                "Excitation.line_tests", "Excitation.batch_estimate",
                "Excitation.sample_passes", "Excitation.sample_fails"}
    if len(expected) != len(names) or not required.issubset(expected):
        raise ValueError("incomplete theorem inventory")
    print("source", sha256(source).hexdigest(), flush=True)
    log = directory / "Check.log"
    with log.open("wb") as out:
        run(["lean", "Check.lean"], cwd=directory, stdout=out, stderr=out, check=True)
    data = log.read_bytes()
    print("log", sha256(data).hexdigest())
    print(check(data.decode(), expected), "reports verified")


if __name__ == "__main__":
    main()
