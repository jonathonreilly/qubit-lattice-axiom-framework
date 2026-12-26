"""Replay row 2006's closed rational comparisons, optionally in Lean 4.36.0."""

import argparse
from fractions import Fraction as F
from pathlib import Path
import re
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="also run the kernel file")
    args = parser.parse_args()
    beta = F(51, 50)
    plaquette_floor = F(6, 25)
    q_lower = 2 / (4 + 2 * F(1, 3))
    q_upper = (2 * beta) / (4 + 2 * F(4, 13))
    forest_trace = (1 + 4 * plaquette_floor) * F(37, 40) - F(1, 20)
    variance = F(3, 40)
    staple_loss = 3 * variance**2 + F(5, 1600) + 3 * variance**3
    edge_loss = F(5, 2) * variance**2 + F(25, 16) * variance**3
    checks = {
        "zero-field matrix floor": beta * (1 + 4 * plaquette_floor) == F(2499, 1250)
            and F(2499, 1250) > F(7, 4) and F(7, 4)**2 > 3,
        "one-link lower and upper estimates": q_lower == F(3, 7)
            and 2 / (6 + 2 * F(1, 4)) == F(4, 13) and q_upper < F(9, 20),
        "loss on an alternate tree path": 5 * F(9, 20)**6 < F(1, 20),
        "averaged squared field mean": beta**2 < F(21, 20)
            and F(21, 20) * (1 - q_lower) / 8 == F(3, 40),
        "five disjoint tests": forest_trace == F(1763, 1000) and forest_trace > F(7, 4),
        "slab threshold": F(26, 15)**2 > 3 and F(26, 15) < F(17, 10) * beta
            and 1 + 4 * plaquette_floor - F(17, 10) == F(13, 50),
        "slab link overlap": 2 * plaquette_floor**2 / (1 + plaquette_floor**2)
            == F(72, 661),
        "character series tail": 2 * F(21, 80)**3 < F(1, 20)
            and 9 / (1 - F(1, 20)) < 10 and 10 * F(7, 20)**3 < F(1, 2),
        "four-link normalizer": (4 + 10 * F(7, 20)**4) * F(9, 20)**4 < F(1, 5),
        "single-link second moments": 4 + (2 * beta)**2 / 6 < F(24, 5)
            and (4 * beta)**2 < 18 and F(4, 7) < F(3, 5),
        "centred trace bracket": F(3, 4)**2 / 4 + F(3, 8) < F(3, 5)
            and (1 + F(9, 20)) * (1 + F(3, 4) * F(9, 20)) < 2,
        "changes of the means": F(5, 4) * (F(3, 4) + F(1, 4)) == F(5, 4)
            and F(5, 4) * (F(3, 2) + F(5, 16)) < F(12, 5),
        "local losses": staple_loss < F(11, 500) and edge_loss < F(3, 200),
        "complete-plaquette budget": F(49, 25) * (1 - variance)
            - 4 * F(11, 500) - F(3, 200) == F(171, 100) > F(17, 10),
    }
    for label, passed in checks.items():
        if not passed:
            raise ArithmeticError(label)
        print(f"PASS {label}", flush=True)

    if args.lean:
        version = subprocess.check_output(["lean", "--version"], text=True).strip()
        if not re.search(r"\bversion 4\.36\.0\b", version):
            raise SystemExit(f"Expected Lean 4.36.0, found {version}")
        print(version, flush=True)
        source = Path(__file__).resolve().with_name("MatrixBounds.lean")
        subprocess.run(["lean", str(source)], check=True)


if __name__ == "__main__":
    main()
