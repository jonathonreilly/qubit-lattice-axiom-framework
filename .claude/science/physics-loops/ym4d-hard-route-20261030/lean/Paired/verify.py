"""Replay the paired tests together with the local SpatialRank dependency tree."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import re
from subprocess import run
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ORDER = (
    "Square", "Rows", "Products", "Window", "Wilson",
    "Cubes", "Convolve", "Translate", "UniformGrid", "Least", "Criterion", "Smooth",
    "Ray", "Stride", "Heat", "Quadratic", "Cone", "Mixture", "Application",
)
BASE = "0deceb9eab3a0b9d452722f995658b4adf65b00cbc11af94ac415af8337956a2"


def assemble():
    spec = spec_from_file_location("spatial", HERE.parent / "SpatialRank" / "verify.py")
    spatial = module_from_spec(spec)
    spec.loader.exec_module(spatial)
    phase, source, expected = spatial.assemble()
    if sha256(source).hexdigest() != BASE:
        raise ValueError("review changes in SpatialRank")
    if set(ORDER) != {p.stem for p in HERE.glob("*.lean")}:
        raise ValueError("unexpected module list")
    loaded = {"Limit", "Persistence", "Threshold"}
    for name in ORDER:
        text = (HERE / (name + ".lean")).read_text(encoding="utf-8")
        header = re.match(r"(?:import \w+\n)+", text)
        if not header or set(re.findall(r"import (\w+)", header[0])) - loaded:
            raise ValueError(f"check imports in {name}")
        loaded.add(name)
        body = text[header.end():]
        if re.search(r"\b(sorry|admit|axiom|native_decide|unsafe|extern|opaque|implemented_by)\b", body):
            raise ValueError(f"unexpected declaration in {name}")
        proofs = re.findall(r"^(?:theorem|lemma) (\w+)", body, re.MULTILINE)
        if not proofs or proofs != re.findall(r"^#print axioms (\w+)$", body, re.MULTILINE):
            raise ValueError(f"check axiom reports in {name}")
        for theorem in proofs:
            key = "Paired." + theorem
            if key in expected:
                raise ValueError(f"duplicate declaration {key}")
            expected.add(key)
        source += ("\nsection\n" + body + "end\n").encode()
    return phase, source, expected


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 -B verify.py NEW_DIRECTORY")
    directory = Path(sys.argv[1]).resolve()
    phase, source, expected = assemble()
    directory.mkdir(parents=True, exist_ok=False)
    (directory / "Check.lean").write_bytes(source)
    print("source", sha256(source).hexdigest(), flush=True)
    log = directory / "Check.log"
    with log.open("wb") as out:
        run(["lean", "Check.lean"], cwd=directory, stdout=out, stderr=out, check=True)
    data = log.read_bytes()
    print("log", sha256(data).hexdigest())
    phase.check(data, expected)


if __name__ == "__main__":
    main()
