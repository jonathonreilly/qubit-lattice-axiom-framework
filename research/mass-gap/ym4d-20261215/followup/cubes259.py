"""Finite controls for TC259. Uses only the Python standard library."""
from fractions import Fraction
from itertools import product
from math import asinh, exp, fsum, log, log1p, pi, prod, sin, sqrt


def purity(weights):
    return sum(x * x for x in weights) / sum(weights) ** 2


def threshold():
    edge = Fraction(481, 512)
    assert purity([Fraction(31), 1]) == edge
    assert purity([Fraction(30), 1]) < edge
    assert purity([Fraction(31), Fraction(1, 2), Fraction(1, 2)]) < edge
    # log(1+x) <= x and log(512/481) >= 31/512.
    assert 16 * Fraction(4, 3)**3 / 100000 < Fraction(31, 512 * 16)
    assert (1 + Fraction(1, 100000))**64 < (1 + Fraction(1, 44))**27
    # A static bit fails, even though checking only the leading state passes.
    assert purity([Fraction(1), 1]) < edge < purity([Fraction(1)])
    for k in range(1, 7):
        weights = [Fraction(1, 16**i) for i in range(k)]
        assert sum(weights) / 16 == (1 - Fraction(1, 16**k)) / 15
        logs = [Fraction((i + 7)**3, i + 1) for i in range(k + 1)]
        assert sum(w * (logs[i] - logs[i+1] / 16)
                   for i, w in enumerate(weights)) == logs[0] - logs[k] / 16**k
    return log(512 / 481) / 16


def log_gaussian(shape, a):
    # Direct four-dimensional determinant, without the transfer formula.
    terms = [[4 * sin(pi * k / side)**2 for k in range(side)] for side in shape]
    return -fsum(log(a*a + sum(freq)) for freq in product(*terms)) / 2


def by_transfer(shape, a):
    t, *spatial = shape
    terms = [[4 * sin(pi * k / side)**2 for k in range(side)] for side in spatial]
    energies = [2 * asinh(sqrt(a*a + sum(freq)) / 2) for freq in product(*terms)]
    return fsum(-t * e / 2 - log1p(-exp(-t * e)) for e in energies)


def gaussian(d):
    for a in (1 / 64, 1 / 4, 1):
        for n in (4, 6):
            sides = [(n,) * 4, (n,) + (2*n,) * 3, (2*n,) * 4]
            small, rect, big = [log_gaussian(shape, a) for shape in sides]
            for shape in sides:
                raw = log_gaussian(shape, a)
                for i in range(4):
                    assert abs(raw - by_transfer(shape[i:] + shape[:i], a)) < 1e-9
            assert 16 * small > 2 * rect > big
            # The crossed pressure inequality would fail if reversed.
            assert big - 16 * small < big - 2 * rect < 0
    for m in (10**3, 10**4, 10**5):
        n = 360 * m
        r = exp(-n * 2 * asinh(1 / (2 * m*m)))
        assert (1 - r) / (1 + r) < exp(-16*d)
    ratio = exp(-1/5)
    bound = 16 * exp(-18) / (1 - exp(-18)) * ((1 + ratio)/(1 - ratio))**3
    assert bound < d
    return bound


def rank_mod_three(shape):
    # Build the stencil before row reduction, including collisions on size one.
    points = list(product(*(range(d) for d in shape)))
    ix = {p: i for i, p in enumerate(points)}
    pivots = {}
    for p in points:
        row = [0] * len(points)
        for b in product((0, 1), repeat=len(shape)):
            j = ix[tuple((u + v) % d for u, v, d in zip(p, b, shape))]
            row[j] = (row[j] + (-1)**sum(b)) % 3
        for j in range(len(row)):
            if row[j] == 0:
                continue
            if j not in pivots:
                pivots[j] = [row[j]*x % 3 for x in row]
                break
            row = [(x - row[j]*y) % 3 for x, y in zip(row, pivots[j])]
    return len(pivots)


def coarse():
    for shape in ((1, 1, 1, 1), (1, 2, 3, 4), (2, 2, 2, 2), (2, 3, 3, 4),
                  (3, 3, 3, 3), (4, 4, 4, 4)):
        rank = rank_mod_three(shape)
        assert rank == prod(d-1 for d in shape)
        for i in range(4):
            # Number of transverse equivalence classes times the size of
            # one class raised to the number of axial rows.
            transverse = shape[:i] + shape[i+1:]
            classes = rank_mod_three(transverse)
            assert classes + shape[i] * (prod(transverse) - classes) == prod(shape) - rank
    for r in (2, 3, 11, 100):
        charge = r**4 - (r-1)**4
        assert charge - Fraction(charge, r**4)*r**4 == 0
    assert 4**16 < 2**15 * (1 + 3**15)
    # A static pair, in contrast, attains the two-label threshold.
    assert 2**16 == 2**15 * 2
    return log(4) - log(1 + 3**15)/16


if __name__ == "__main__":
    cutoff = threshold()
    print(f"TC259 D={cutoff:.10f}, massive upper={gaussian(cutoff):.10f}, "
          f"coarse delta={coarse():.10f}")
