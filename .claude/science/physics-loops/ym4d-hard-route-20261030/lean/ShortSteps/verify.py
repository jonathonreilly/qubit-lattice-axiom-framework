"""Run the whole ShortSteps proof with the lab's Lean environment."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
from subprocess import run

from bundle import assemble

# Includes Lean 4.33.1 and all 79 inherited linter and deprecation warnings.
PREFIX = "1d4e265a4b28d3f3de890cb262989982b36b1502f963e9e9b3d55af8deafba38"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def check(data, expected):
    marker = b"'GapChain.ShortSteps."
    prefix, found, tail = data.partition(marker)
    if not found or sha256(prefix).hexdigest() != PREFIX:
        raise ValueError("check Lean version, errors and upstream warnings")
    reports = []
    for line in (marker + tail).decode().splitlines():
        m = re.fullmatch(
            r"'([^']+)' (?:depends on axioms: \[([^\]]+)\]|does not depend on any axioms)", line
        )
        if not m or (m[2] and set(m[2].split(", ")) - ALLOWED):
            raise ValueError(f"unexpected output {line!r}")
        reports.append(m[1])
    if sorted(reports) != sorted(expected):
        raise ValueError("axiom reports differ from proof list")
    print(len(reports), "axiom reports checked")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="new directory for source and full log")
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
