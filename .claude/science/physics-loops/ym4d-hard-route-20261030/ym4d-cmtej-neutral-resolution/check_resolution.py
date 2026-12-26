"""Finite diagnostics for row 2287. The analytic Wilson result uses no samples."""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt
import os
import resource
import sys


def check_sampling():
    rows = ((4, 1, 1), (1, 2, 1), (1, 1, 2))
    bins = ((0,), (1, 2))
    diagonal = [sum(x * x for x in row) for row in rows]
    marginal = [Fraction(value, sum(diagonal)) for value in diagonal]
    marginal_loss = Fraction(0)
    collision_loss = Fraction(0)
    collision_probability = Fraction(0)
    for cell in bins:
        mass = sum(marginal[i] for i in cell)
        for i, j in product(cell, repeat=2):
            radicand = diagonal[i] * diagonal[j]
            norm = isqrt(radicand)
            assert norm * norm == radicand
            overlap = sum(x * y for x, y in zip(rows[i], rows[j]))
            deficit = 1 - Fraction(overlap, norm)
            independent = marginal[i] * marginal[j]
            marginal_loss += independent * deficit / mass
            collision_loss += independent * deficit
            collision_probability += independent
    collision_loss /= collision_probability
    assert (marginal_loss, collision_loss) == (Fraction(1, 30), Fraction(1, 39))
    contrast = (0, 1, -1)
    image = tuple(sum(x * y for x, y in zip(row, contrast)) for row in rows)
    trace_test = Fraction(sum(x*x for x in image),
                          sum(diagonal) * sum(x*x for x in contrast))
    assert trace_test == marginal_loss
    print(f"per_element: Direct row overlaps give marginal-bin loss {marginal_loss} "
          f"and independent-hit loss {collision_loss}.")


def shifted(site, axis, step, side):
    result = list(site)
    result[axis] = (result[axis] + step) % side
    return tuple(result)


def check_plaquette_classes():
    for side in (4, 6, 8):
        sites = tuple(product(range(side), repeat=3))
        link_incidence = {}
        for i, j in combinations(range(3), 2):
            for parity in product(range(2), repeat=3):
                origins = {s for s in sites if tuple(x % 2 for x in s) == parity}
                assert len(origins) == (side // 2) ** 3
                for origin in origins:
                    # Two parallel i-links in a plaquette differ transversely.
                    for axis in range(3):
                        if axis != i:
                            for step in (-1, 1):
                                assert shifted(origin, axis, step, side) not in origins
                    edges = ((origin, i), (shifted(origin, j, 1, side), i),
                             (origin, j), (shifted(origin, i, 1, side), j))
                    for edge in edges:
                        link_incidence[edge] = link_incidence.get(edge, 0) + 1
        assert len(link_incidence) == 3 * side**3
        assert set(link_incidence.values()) == {4}
    print("per_site: Periodic sides 4, 6 and 8 each give 24 independent-link "
          "classes and four spatial plaquette incidences per link.")


def check_flow_defect_location():
    for side in (46, 48, 50, 64, 92):
        old = {i * side // 23 for i in range(23)}
        fine = {i * side // 46 for i in range(46)}
        assert old <= fine
        transverse = side // 46
        assert transverse in fine - old
        assert transverse > 0
    print("per_block: The transverse line of the one-link central defect lies "
          "in the fine grid and off the parent grid at D = 46, 48, 50, 64, 92.")


def check_bounds():
    unit = Fraction(1, 2**20)
    first_share = Fraction(1, 64 * 7689)
    shell = Fraction(32, 7 * 8**12)
    oscillators = 2 * 23**3 * (unit**2 + Fraction(2, 2**128))
    rotors = 3 * unit**2
    assert shell + oscillators + rotors < first_share
    assert Fraction(1, 8 * (8 * 64) ** 2) < first_share
    print("per_mode: The rational Gaussian shell, all retained-coordinate bins "
          "and three alpha=1 rotor bounds together fit the first share.")
    # Both endpoint odds are 1/6 for the joint two-point extremizer.
    p = Fraction(1, 7)
    ratio = (1 - p + p * 4 * 9) / ((1 - p + p * 4) * (1 - p + p * 9))
    assert ratio == Fraction(49, 25)
    print("lattice_wide: The likelihood-ratio extremizer gives 49/25 for "
          "endpoint ratios 4 and 9. No four-dimensional Wilson simulation was run.")


if __name__ == "__main__":
    priority = os.getpriority(os.PRIO_PROCESS, 0)
    if priority <= 0 or any(os.getenv(name) != "1" for name in
                            ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS")):
        sys.exit("Run at positive niceness with both thread counts set to one.")
    print(f"Process niceness {priority}, OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1.")
    check_sampling()
    check_plaquette_classes()
    check_flow_defect_location()
    check_bounds()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if sys.platform == "darwin" else 1024 * peak
    assert peak_bytes < 2_000_000_000
    print(f"Peak resident memory {peak_bytes} bytes.")
