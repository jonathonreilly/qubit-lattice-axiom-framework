"""Emit a self-contained Mathlib import for the flat Lean runner."""

import hashlib
import pathlib
import re
import sys


MODULES = """
Axial Euler Reflection Weights Shell Threshold Bridge
Peak Fourier Local Regulated Staple Overlap Variance Redraw
Mask Flag Coupling Compression Propagation Rotation
""".split()


def assemble():
    root = pathlib.Path(__file__).resolve().parent
    sources = {p.stem for p in root.glob("*.lean")}
    if sources != set(MODULES):
        raise ValueError(f"Unexpected source inventory {sources ^ set(MODULES)}")
    seen = {"Mathlib"}
    pieces = ["import Mathlib\n#eval Lean.versionString\n"]
    for name in MODULES:
        body = (root / f"{name}.lean").read_text(encoding="utf-8")
        if re.search(r"\b(sorry|admit|axiom|unsafe|native_decide)\b", body):
            raise ValueError(f"Review proof source {name}")
        lines = []
        for line in body.splitlines():
            if line.startswith("import "):
                if line[7:] not in seen:
                    raise ValueError(f"Unresolved {line} in {name}")
            else:
                lines.append(line)
        seen.add(name)
        pieces.append("\n".join(lines))
    return ("\n".join(pieces) + "\n").encode("utf-8")


def verify(bundle, log):
    reports = re.findall(rb"^#print axioms (\S+)", bundle, flags=re.M)
    if not reports:
        raise ValueError("Missing axiom reports")
    output = pathlib.Path(log).read_bytes().splitlines()
    if not output or not re.fullmatch(rb'"[0-9]+\.[0-9]+\.[0-9]+"', output[0]):
        raise ValueError("Missing Lean version")
    expected = [
        b"'Separation." + name + b"' depends on axioms: [propext, Classical.choice, Quot.sound]"
        for name in reports
    ]
    if output[1:] != expected:
        raise ValueError("Inspect Lean log for errors, changed reports or warnings")
    print("Lean", output[0].decode(), "modules", len(MODULES), "reports", len(reports))
    print("Source SHA-256", hashlib.sha256(bundle).hexdigest())
    print("Log SHA-256", hashlib.sha256(pathlib.Path(log).read_bytes()).hexdigest())


if __name__ == "__main__":
    source = assemble()
    if len(sys.argv) == 1:
        sys.stdout.buffer.write(source)
    elif len(sys.argv) == 3 and sys.argv[1] == "--check-log":
        verify(source, sys.argv[2])
    else:
        raise SystemExit("usage: python3 bundle.py [--check-log FILE]")
