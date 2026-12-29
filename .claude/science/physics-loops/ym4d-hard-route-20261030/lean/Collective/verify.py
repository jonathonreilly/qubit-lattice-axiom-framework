"""Build the combined Lean source, or check the output of that source."""
from pathlib import Path
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parent
ORDER = (
    "Ball", "Response", "Comparison", "Multiply", "Loss", "Windows", "Estimate",
    "Wall", "Transport", "Memory", "Neutral",
    "Sphere", "Noise", "Curl",
    "Rectangle", "Pin", "WilsonFace",
    "Skew", "Degree", "Moment", "Periodic", "Shift", "Frame", "Trace",
    "Dyadic", "Second", "Signed",
    "Lag", "Threshold", "Physical", "WallLimit", "SpectrumLink",
)


def bundle():
    if {p.stem for p in ROOT.glob("*.lean")} != set(ORDER):
        raise ValueError("Lean sources do not match the manifest")
    combined = ['import Mathlib', '#eval Lean.versionString']
    allowed = {"Mathlib"}
    for name in ORDER:
        lines = (ROOT / f"{name}.lean").read_text(encoding="utf-8").splitlines()
        if not lines[0].startswith("import "):
            raise ValueError(f"missing import in {name}")
        while lines[0].startswith("import "):
            dep = lines.pop(0).removeprefix("import ")
            if dep not in allowed:
                raise ValueError(f"unexpected import {dep} in {name}")
        combined.extend(["", f"-- {name}.lean", *lines])
        allowed.add(name)
    return "\n".join(combined) + "\n"


def check(source, path):
    names = re.findall(r"^#print axioms (\S+)$", source, flags=re.MULTILINE)
    if not names or len(set(names)) != len(names):
        raise ValueError("empty or repeated axiom requests")
    expected = ['"4.33.1"'] + [
        f"'Collective.{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
        for name in names
    ]
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines != expected:
        raise ValueError(f"unexpected Lean output in {path}")
    print(f"{len(names)} axiom reports checked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    text = bundle()
    if args.check is None:
        sys.stdout.write(text)
    else:
        check(text, args.check)
