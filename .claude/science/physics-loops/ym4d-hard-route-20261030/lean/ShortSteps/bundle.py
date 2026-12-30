"""Flatten the local GapChain imports for the lab Lean runner."""

from hashlib import sha256
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
CHAIN = HERE.parent / "gapchain" / "GapChain"
COURSE = (
    "TheoremS", "SequenceLemma", "LemmaM1", "Wilson", "Transfer", "Trace",
    "Periodic", "Assembly", "Stage0", "Stage2", "Stage3", "Stage3b", "Stage4",
)
SIGNATURE = """(∀ {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : GapChain.CutoffStates L K}
    {S : CumulantFamily},
    Conventions.IsAdmissibleBlockingFactor L → GapChain.Inputs L M g₀ K ν S →
    ∀ {ℓ : ℕ}, GapChain.KappaSeedAlong L M g₀ ℓ K → GapChain.ExpClusters L K ν (GapChain.gapRate ℓ))"""


PIN = "3216f947b63c4c93f2b49c5eaf1f5cc86e6703e4e6dda77f802b6f5132b23d18"
MODULES = (
    "Crossing", "Grow", "Iterate", "Width", "Application",
    "Double", "Signs", "Stripes", "Moment", "Small", "Fixed",
    "Response", "Band", "Passage", "Ladder", "Budget", "Calibration",
    "Local", "Physical",
    "Parity", "ParityTorus", "Freeze", "Connected", "Stars",
    "LinkModel", "Smooth", "Comparison",
)


def assemble():
    digest = sha256()
    blocks = ["import Mathlib", "import Formulation.FixedObservableContinuum",
              "import YangMills.Construction.TransferOperators.FactsOfTheOperatorsOfACubicTorus",
              "#eval Lean.versionString"]
    for name in COURSE:
        raw = (CHAIN / (name + ".lean")).read_bytes()
        digest.update(name.encode() + b"\x00" + raw + b"\x00")
        body = raw.decode()
        if name == "Stage0":
            # Keep definitions and the fixed-observable witness API. Omit the
            # unfinished roadmap proofs, including the entire section Chain.
            lines = body.splitlines()
            body = "\n".join(lines[:125] + lines[149:247] + lines[293:340] + ["end GapChain"])
        if name in ("Stage2", "Stage4"):
            body = re.sub(r"^example : type_of% @GapChain\..*$", "", body, flags=re.M)
        body = body.replace("type_of% @GapChain.expClusters_of_kappaSeed", SIGNATURE)
        body = re.sub(r"^(?:import |#print axioms ).*\n?", "", body, flags=re.M)
        blocks.extend(["section", body])
        if "noncomputable section" in body:
            blocks.append("end")
        blocks.append("end")
    if digest.hexdigest() != PIN:
        raise ValueError("review changes to the GapChain files before splicing")
    if {p.stem for p in HERE.glob("*.lean")} != set(MODULES):
        raise ValueError("review the module list")
    imports = {"Mathlib"} | {"GapChain." + n for n in COURSE}
    expected = []
    for name in MODULES:
        body = (HERE / (name + ".lean")).read_text(encoding="utf-8")
        header = re.match(r"(?:import [\w.]+\n)+", body)
        if not header or set(re.findall(r"import ([\w.]+)", header[0])) - imports:
            raise ValueError(f"check imports of {name}")
        imports.add(name)
        proofs = re.findall(r"^(?:theorem|lemma) (\w+)", body, re.M)
        if not proofs or sorted(proofs) != sorted(re.findall(r"^#print axioms (\w+)$", body, re.M)):
            raise ValueError(f"check proof coverage in {name}")
        expected += ["GapChain.ShortSteps." + n for n in proofs]
        blocks.extend(["section", body[header.end():], "end"])
    source = "\n".join(blocks) + "\n"
    if len(set(expected)) != len(expected):
        raise ValueError("duplicate declarations")
    if re.search(r"\b(sorry|admit|axiom|native_decide|sorryAx|unsafe|extern)\b|type_of%", source):
        raise ValueError("check combined source")
    return source.encode(), expected


if __name__ == "__main__":
    import sys
    sys.stdout.buffer.write(assemble()[0])
