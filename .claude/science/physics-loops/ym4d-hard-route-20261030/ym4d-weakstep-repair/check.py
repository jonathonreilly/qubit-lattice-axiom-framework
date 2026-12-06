"""Replay the direct-name census of the local GapChain and check the integer arithmetic."""

import re
from pathlib import Path


def main() -> None:
    lane = Path(__file__).resolve().parents[1]
    sources = sorted((lane / "lean" / "gapchain").rglob("*.lean"))
    if not sources:
        raise SystemExit("No local GapChain Lean sources found.")

    names = (
        r"DensityLocality|DensityForgetting|density_locality|densities_are_local|"
        r"LocalityOfTheDensities|DensitiesOfTheImage|groundDensity|GasDensitiesForget|"
        r"chain_tail|tail_bound|imageHasHullExpansion|image_hull_expansion|\bforget\w*"
    )
    direct_use = re.compile(names, re.IGNORECASE)
    hits = 0
    for source in sources:
        for line_no, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            if direct_use.search(line):
                hits += 1
                print(f"{source.relative_to(lane)}:{line_no} {line.strip()}")
    print(f"Local Lean sources: {len(sources)}. Matching lines: {hits}.")

    least_side = 11 * 2**12 * 625 + 1
    least_range = 64 * least_side + 2**16
    base = least_range - 1
    assert base == 1_802_305_599
    assert 2**3074 < base**100 < 2**3075
    assert 67 * 2**30 < 40 * base
    assert 25 * base < 42 * 2**30
    assert 67**2 * 5 > 14 * 40**2
    assert 42**4 < 8 * 25**4
    assert 2**20 * (4096 + 1) - 1 > 2**32
    assert 2**14 * 2**15 + 2**11 * 2**5 + 2**20 - 1 > 2**29
    print(f"Three geometry clauses: minimum side {least_side}, minimum range {least_range}.")
    print(f"2^3074 < {base}^100 < 2^3075.")


if __name__ == "__main__":
    main()
