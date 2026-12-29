"""Check phase selection together with the pinned Excitation proofs."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
from subprocess import run
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "Excitation"
FILES = (
    "Amplify", "Shift", "Mixing", "Combine", "Selection",
    "Powers", "Moments", "Optimum", "Uniform",
    "Growth", "Difference", "Quartic", "Peak", "Dissipation",
    "Perturb", "Series", "Profile",
    "Sign", "ReadSign", "Weight", "Distribution", "Together",
    "Permute", "Product", "Multiply", "Continuous", "Separate", "Estimate",
    "Localize", "Approximate", "Gain", "Two",
    "Place", "Project", "Reflected", "Wilson",
    "Penalty", "Loss", "Threshold", "Bound", "Mass",
    "SpatialProduct", "Pack", "ProductLimit", "Repeat",
    "Crossing", "Telescope", "Interior",
    "Surplus", "Strict", "Choose", "Minimum", "Margin",
    "Band", "FiniteBand", "Window",
    "Dilation", "Rescale", "FixedCost", "Homogeneous", "QuarticTest",
    "Alternative", "Calibrated", "BetaMoment", "Comparison",
    "Sphere", "Quadratic", "Block", "Insert", "Split", "Branch", "Weights", "Balance", "Disjoint", "Tower", "Arrays",
    "BlockLoss", "AllCoefficients", "Degree", "TailSites", "Omission", "ProductTests",
)
BASE_HASH = "3b40c10f46b1d5c1b645003c231622b5d26016a966f0a9ec24224857ad11d386"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def assemble():
    base = run([sys.executable, str(BASE / "bundle.py")], check=True, capture_output=True).stdout
    if sha256(base).hexdigest() != BASE_HASH:
        raise ValueError("review changes to the Excitation bundle")
    if {p.stem for p in HERE.glob("*.lean")} != set(FILES):
        raise ValueError("update the module list")
    source = base.decode()
    names = re.findall(r"^#print axioms (\w+)$", source, re.MULTILINE)
    if len(names) != 106:
        raise ValueError("incomplete baseline")
    expected = ["TorusRedraw.Transfer." + n for n in names[:5]]
    expected += ["TorusRedraw.Fixed." + n for n in names[5:8]]
    expected += ["Excitation." + n for n in names[8:]]
    imports = {"Mathlib", "Orbit", "Positions", "Final", "Component", "Tail"}
    for module in FILES:
        text = (HERE / (module + ".lean")).read_text(encoding="utf-8")
        header = re.match(r"(?:import \w+\n)+", text)
        if not header or set(re.findall(r"import (\w+)", header[0])) - imports:
            raise ValueError(f"check imports of {module}")
        imports.add(module)
        body = text[header.end():]
        if re.search(r"\b(sorry|admit|axiom|native_decide|unsafe|extern|opaque)\b", body):
            raise ValueError(f"unexpected declaration in {module}")
        proofs = re.findall(r"^(?:theorem|lemma) (\w+)", body, re.MULTILINE)
        if not proofs or sorted(proofs) != sorted(re.findall(r"^#print axioms (\w+)$", body, re.MULTILINE)):
            raise ValueError(f"check proof coverage in {module}")
        expected += ["Phase." + n for n in proofs]
        source += "section\n" + body + "end\n"
    if len(set(expected)) != len(expected):
        raise ValueError("duplicate declarations")
    return (source + "\n").encode(), set(expected)


def check(data, expected):
    reports = set()
    versions = []
    for line in data.decode().splitlines():
        if line == '"4.33.1"':
            versions.append(line)
            continue
        m = re.fullmatch(
            r"'([^']+)' (?:depends on axioms: \[([^\]]+)\]|does not depend on any axioms)", line
        )
        if not m or m[1] in reports or (m[2] and set(m[2].split(", ")) - ALLOWED):
            raise ValueError(f"unexpected output {line!r}")
        reports.add(m[1])
    if len(versions) != 1 or expected != reports:
        raise ValueError(f"version or coverage error {reports ^ expected}")
    print(len(reports), "axiom reports checked")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="new directory for combined source and log")
    work = parser.parse_args().work.resolve()
    source, expected = assemble()
    work.mkdir(parents=True, exist_ok=False)
    (work / "Check.lean").write_bytes(source)
    print("source", sha256(source).hexdigest(), flush=True)
    log = work / "Check.log"
    with log.open("wb") as out:
        run(["lean", "Check.lean"], cwd=work, stdout=out, stderr=out, check=True)
    data = log.read_bytes()
    print("log", sha256(data).hexdigest())
    check(data, expected)


if __name__ == "__main__":
    main()
