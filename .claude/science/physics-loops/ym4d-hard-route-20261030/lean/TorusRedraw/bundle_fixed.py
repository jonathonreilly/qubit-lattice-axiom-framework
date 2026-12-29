"""Print one Lean source for the flat runner that cannot import local modules.

Keep the proof bodies verbatim. Use only the definitions and proved lemmas
in the two saved GapChain modules needed for the OS reconstruction here.
Run this script from any directory and redirect stdout to a fresh .lean file.
"""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path


HERE = Path(__file__).resolve().parent
CHAIN = HERE.parent / "gapchain" / "GapChain"


def pinned(name, digest, *spans):
    raw = (CHAIN / name).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f"Check the source ranges before using a changed {name}")
    lines = raw.decode("utf-8").splitlines()
    for first, last in spans:
        print("\n".join(lines[first - 1:last]))
        print()


def body(name, imports):
    contents = (HERE / name).read_text(encoding="utf-8")
    if not contents.startswith(imports):
        raise ValueError(f"Check the imports of {name}")
    print(contents[len(imports):])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--suite", action="store_true", help="Include all companion proofs")
    args = parser.parse_args()
    print("import Mathlib")
    print("import Formulation.FixedObservableContinuum")
    print("import YangMills.Construction.TransferOperators.FactsOfTheOperatorsOfACubicTorus")
    if args.suite:
        for name in ("Binary", "Redraw", "Spectrum", "Momentum", "Diagonal", "Reports", "Pins"):
            print("section")
            body(name + ".lean", "import Mathlib\n")
            print("end")
    body("Transfer.lean", "import Mathlib\n")
    pinned("Stage0.lean",
           "eb46735f0a44a13524c1cec8e1c0d3a4f220f3e7fa25f41a81a0c5954a069a1c",
           (17, 28), (150, 151), (176, 210), (223, 224), (233, 241), (294, 340))
    print("end GapChain\nend")
    pinned("Stage2.lean",
           "989e49720b4d8093479812dec3d85fbd03eba02124a6f1dc27fe37810b33db87",
           (11, 109), (113, 113), (119, 120), (520, 560))
    print("end GapChain.Stage2\nend")
    body("Fixed.lean", "import Transfer\nimport GapChain.Stage2\n")


if __name__ == "__main__":
    main()
