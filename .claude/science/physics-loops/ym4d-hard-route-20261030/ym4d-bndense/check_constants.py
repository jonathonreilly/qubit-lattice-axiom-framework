"""Replay the rational arithmetic in FINISH row 2002; --lean also runs the kernel file."""

import argparse
from fractions import Fraction
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="run with Lean 4.36.0 on PATH")
    args = parser.parse_args()

    beta = Fraction(51, 50)
    assert Fraction(1011, 1000) < beta < Fraction(119, 100)
    assert Fraction(6, 5) < 2 * beta
    assert beta**2 < Fraction(21, 20)
    assert 36 * Fraction(21, 20) < 40 < Fraction(20, 3)**2

    mean_bound = Fraction(4, 5)
    assert mean_bound**2 + 3 * mean_bound / Fraction(20, 3) == 1
    staple_factor = 8 + 16 * mean_bound + 12 * mean_bound**2
    assert staple_factor == Fraction(712, 25)
    assert staple_factor * Fraction(21, 20) < 30
    adjoint_bound = Fraction(3 * 30, 3 * 24 + 4 * 30)
    assert adjoint_bound == Fraction(15, 32)

    uniform_cost = (6 + 6 * adjoint_bound) / 9
    horizontal_cutoff = 7 + 2 * adjoint_bound
    pattern_cost = (6 + 4 * adjoint_bound) / horizontal_cutoff
    assert horizontal_cutoff == Fraction(127, 16) < 8
    assert uniform_cost == Fraction(47, 48) < pattern_cost == Fraction(126, 127) < 1
    assert mean_bound**2 * Fraction(3, 2) == Fraction(24, 25) < 1
    print("The rational comparisons in (7), (8), and the linear-test bound agree.")

    if args.lean:
        source = Path(__file__).with_name("BNdense.lean")
        subprocess.run(["lean", str(source)], check=True)


if __name__ == "__main__":
    main()
