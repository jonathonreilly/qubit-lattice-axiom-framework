"""Exact guide for the two independent binary Wilson plane families."""

from fractions import Fraction
from itertools import product
from math import prod


def bounds(side: int, factor: int, face_mean: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose the periodic pressure defect using bounds for log(1+u)."""
    area = side**2
    u = face_mean**area
    lower = 2 * area * (factor**4 - factor**2) * u / (1 + u)
    upper = 2 * area * factor**4 * u
    return lower, upper


def check_pin_laws() -> None:
    """Compare exact parity sums with the perimeter law and its one-sided cost."""
    disk = 4
    t = Fraction(1, 2)
    plus_probabilities = []
    means = []
    for area in (8, 12):
        mass = {-1: 0, 1: 0}
        central = {-1: 0, 1: 0}
        for signs in product((-1, 1), repeat=area):
            if prod(signs) != 1:
                continue
            perimeter = prod(signs[:disk])
            weight = 3 ** signs.count(1)
            mass[perimeter] += weight
            central[perimeter] += weight * signs[0]
        total = sum(mass.values())
        for s in (-1, 1):
            pin_prob = (1 + s * t**disk) * (1 + s * t ** (area - disk))
            assert Fraction(mass[s], total) == pin_prob / (2 * (1 + t**area))
            conditional = (t + s * t ** (disk - 1)) / (1 + s * t**disk)
            assert Fraction(central[s], mass[s]) == conditional
        plus_probabilities.append(Fraction(mass[1], total))
        means.append(Fraction(sum(central.values()), total))
    small, large = plus_probabilities
    assert small > large
    distance = 2 * t ** (disk - 1) * (1 - t**2) / (1 - t ** (2 * disk))
    assert (small - large) * distance == means[0] - means[1]
    assert small * (1 - large) * distance > means[0] - means[1]
    print("Binary pin laws at areas 8 and 12 match enumeration and the one-sided cost.")


def main() -> None:
    side, step = 4, 17
    factor = step**2
    target = Fraction(factor - 1, 162)
    before, before_upper = bounds(side, factor, Fraction(1, 2))
    _, after = bounds(step * side, factor, Fraction(1, 2))
    assert before > 2 * target
    assert after < target / 2
    assert before_upper / factor**4 <= Fraction(1, 1600)
    assert after < Fraction(7, 15) * before
    print(f"Binary planes at tanh(b)=1/2, q={factor}, sides {side} and {step * side}")
    print(f"Input lower bound exceeds {2 * target}.")
    print(f"Output upper bound is below {target / 2}.")
    print("The one-release-step upper bound is below 7/15 of the input lower bound.")

    # The pressure recursion uses dyadic spatial enlargement on the same cutoff.
    q = 256
    lo, hi = bounds(side, q, Fraction(1, 2))
    _, new_hi = bounds(2 * side, q, Fraction(1, 2))
    assert hi / q**4 <= Fraction(1, 1600)
    assert lo > Fraction(q - 1, 81)
    assert new_hi / q**4 < 1120 * (lo / q**4) ** 2
    old_gate_lower, binary_upper = bounds(side, 2, Fraction(1, 2))
    assert old_gate_lower > Fraction(1, 449)
    assert binary_upper < Fraction(1, 100)
    print("At q=256 the input exceeds CUB and meets the proposed sublevel.")
    print("The exact enclosures pass the quadratic step on doubling.")
    check_pin_laws()


if __name__ == "__main__":
    main()
