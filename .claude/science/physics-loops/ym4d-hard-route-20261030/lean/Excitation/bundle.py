"""Combine selected checked sources for the single-file Lean runner."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
import sys

HERE = Path(__file__).resolve().parent
TORUS = HERE.parent / "TorusRedraw"
CHAIN = HERE.parent / "gapchain" / "GapChain"


def pinned(path, expected):
    data = path.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"review changed dependency {path.name}")
    return data.decode("utf-8")


def build():
    pinned(TORUS / "bundle_fixed.py",
           "76f5b942468dda27826ad2efdbc7c620a4abb809c0c05e0835c07c9c608247b9")
    pinned(TORUS / "Fixed.lean",
           "85fd880d3f381e56c4c10ebf39fed5ad0d7c3e04011950b47262b1073560d7c2")
    pinned(TORUS / "Transfer.lean",
           "f1ed4b1b1d6eda50f56b4d2f081e76267f334c6c3d1b1b5a59312c7ec907d3cc")
    base = run([sys.executable, str(TORUS / "bundle_fixed.py")],
               check=True, capture_output=True).stdout.decode("utf-8")
    print(base)
    print("#eval Lean.versionString")
    lines = pinned(CHAIN / "PurIo.lean",
                   "956de7cf4da125b22485c69e31323a3c9e9c7424840eb00510286d1c1076e14b").splitlines()
    for first, last in [(12, 22), (156, 183)]:
        print("\n".join(lines[first-1:last]))
    print("end GapChain.PurIo\nend")
    for name, imports in [
        ("Passage", ["GapChain.PurIo"]),
        ("Rich", ["Passage"]),
        ("Positive", ["Rich"]),
        ("Bumps", ["Positive"]),
        ("Average", ["Rich"]),
        ("Spectrum", ["TorusRedraw.Transfer"]),
        ("Disintegrate", ["Mathlib"]),
        ("Orbit", ["Spectrum", "Disintegrate"]),
        ("Tail", ["Orbit"]),
        ("Bridge", ["Average", "Orbit", "TorusRedraw.Fixed"]),
        ("Phases", ["Bridge"]),
        ("Witness", ["Phases"]),
        ("Motion", ["Witness"]),
        ("Unique", ["Bridge", "Bumps"]),
        ("Cross", ["Motion", "Unique"]),
        ("Four", ["Phases"]),
        ("Finite", ["Four"]),
        ("Final", ["Motion", "Cross", "Unique", "Four", "Finite"]),
        ("First", ["Final"]),
        ("Component", ["First"]),
        ("Compact", ["Component"]),
        ("Spatial", ["Compact"]),
        ("Positions", ["Spatial"]),
        ("Gram", ["Mathlib"]),
        ("Translates", ["Positions", "Gram"]),
        ("Line", ["Translates"]),
        ("Example", ["Line", "Tail"]),
    ]:
        text = (HERE / f"{name}.lean").read_text(encoding="utf-8")
        prefix = "".join(f"import {dep}\n" for dep in imports)
        if not text.startswith(prefix):
            raise ValueError(f"unexpected imports for {name}")
        print("section")
        print(text[len(prefix):])
        print("end")


if __name__ == "__main__":
    build()
