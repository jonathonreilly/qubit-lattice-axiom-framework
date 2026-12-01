"""Finite arithmetic and a separate readback of the archived GUIDE statistics."""
from decimal import Decimal
from fractions import Fraction as F
import json
from pathlib import Path

LANE = Path(__file__).resolve().parents[1]


def weak_budget():
    # Machin's identity and alternating arctangent series. The inequalities here
    # concern only the first-order polynomial in the squared thermal coupling.
    assert F(55, 768) / (F(1, 8) * F(11, 12)) == F(5, 8)
    a, b = F(1, 5), F(1, 239)
    pi_lo = 16 * (a - a**3 / 3) - 4 * b
    pi_hi = 16 * (a - a**3 / 3 + a**5 / 5) - 4 * (b - b**3 / 3)
    assert F(157, 50) < pi_lo and pi_hi < F(22, 7)
    u_lo = 5 / (2 * F(22, 7)**2)
    u_hi = 5 / (2 * F(157, 50)**2)
    assert F(29, 100) < u_lo + u_lo**2 / 2 + u_lo**3 / 3
    assert u_hi + u_hi**2 / (2 * (1 - u_hi)) < F(3, 10)
    assert F(3, 10) / F(201, 10) < F(3, 200)


def pin_and_price():
    tree = F(1, 4) + F(6, 36) + F(5, 100)
    assert tree == F(7, 15) and 1 / (4 * tree) == F(15, 28)
    assert F(675, 4) * 43**2 == F(1248075, 4) < 313600
    assert F(4 * 313600, 675) == F(50176, 27)
    assert F(675, 4) * 44**2 == 326700 > 313600
    assert 25 * 228**2 == 1299600
    assert F(50552, 50625) < 1
    assert F(825764816900, 18727249653) > 44
    assert F(21784003087352, 468181241325) > 44


def estimator_examples():
    variances = (F(1, 2), F(1, 3))
    energies = (F(1), F(1, 2))
    ratios = [v / d for v, d in zip(variances, energies)]
    responses = [v * r for v, r in zip(variances, ratios)]
    assert max(variances) * max(ratios) == F(1, 3) > max(responses) == F(1, 4)

    # Known mean zero, a fair independent sign, and two possible squares.
    squares = (F(1, 4), F(1, 2))
    mean_v = sum(squares) / 2
    mean_d = 1 - mean_v
    mean_ratio = sum(x / (1 - x) for x in squares) / 2
    mean_response = sum(x**2 / (1 - x) for x in squares) / 2
    assert mean_ratio == F(2, 3) > mean_v / mean_d == F(3, 5)
    assert mean_response == F(7, 24) > mean_v**2 / mean_d == F(9, 40)
    assert F(1, 4) * 2 + F(3, 4) * F(1, 4) == F(11, 16) < 1 < 2


def records(path):
    for line in path.read_text().splitlines():
        yield json.loads(line, parse_float=Decimal)


def guide_readback():
    # Decimal strings in these files are already rounded Monte Carlo estimates.
    # This readback neither reconstructs samples nor estimates a confidence bound.
    rows = []
    for path in sorted((LANE / "ym4d-ec").glob("bn_L*_a*.jsonl")):
        for row in records(path):
            beta = F(row["beta"])
            if F(row["c"]) != 2 * beta:
                continue
            assert row["pK"] == row["pR"] and row["zK_abs"] != row["zR_abs"]
            signal = 4 * beta**2 * F(row["R_sel"][0])**2 * F(row["D_sel"][0])
            rows.append((beta, row["L"], signal))
    expected = {(F(51, 50), 6), (F(51, 50), 8), (F(23, 20), 6),
                (F(6, 5), 6), (F(13, 10), 6), (F(13, 10), 8)}
    assert len(rows) == len(expected) and {(b, l) for b, l, _ in rows} == expected
    for beta, side, value in sorted(rows):
        print(f"GUIDE same-vector readback  beta={beta} L={side}: {float(value):.4f}")
    expected_cases = {(F(8, 5), "A1"), (F(8, 5), "A2"),
                      (F(13, 10), "a"), (F(8, 5), "a")}
    seen = set()
    for row in records(LANE / "ym4d-bntyp" / "bntyp_L6.jsonl"):
        key = (F(row["beta"]), row["case"])
        if key in expected_cases:
            assert key not in seen
            seen.add(key)
            value = max(row["eps_lb_K"], row["eps_lb_R"])
            kind = "fixed control" if row["case"] == "a" else "one outer draw"
            print(f"GUIDE {kind}  beta={key[0]} {key[1]}: {value}")
    assert seen == expected_cases


if __name__ == "__main__":
    weak_budget()
    pin_and_price()
    estimator_examples()
    print("Exact finite comparisons passed.")
    guide_readback()
