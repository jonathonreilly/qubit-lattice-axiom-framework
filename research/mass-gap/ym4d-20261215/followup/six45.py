"""Finite controls for SX45. No field simulation or asymptotic assertion."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log
from random import Random


def discrepancy(slots, b):
    tests = list(product((0, 1), repeat=b))
    return max(
        F(sum(f[i]*g[j] for i, j in slots), len(slots))
        - F(sum(f)*sum(g), b*b)
        for f, g in product(tests, repeat=2)
    )


def witnesses():
    rng = Random(1073)
    b, m, ell = 4, 9, 2
    r = m//ell
    slots = [(rng.randrange(b), rng.randrange(b)) for _ in range(4*b*m*m)]
    error = discrepancy(slots, b)
    collapsed = discrepancy([(i, i) for i in range(b)], b)
    assert error <= F(1, m) < collapsed == F(1, 4)
    print("rectangle discrepancies", error, collapsed)
    tokens = {}
    starts = 0
    for index, ij in enumerate(slots):
        for x in product(range(r), repeat=2):
            if rng.randrange(601):
                continue
            starts += 1
            k, sign = rng.randrange(m), rng.choice((-1, 1))
            for j, sigma in product((0, 1), (-1, 1)):
                label = k//ell + sigma*x[j]
                tokens.setdefault((j, sigma, ij[j], label),
                                  (j, sigma, index, x, k, sign))
    X = len(tokens)
    assert X == len(set(tokens.values())) > 0
    assert comb(8*len(slots)*r*r*m, X)*X**X <= (96*b*m**5)**X
    for j, sigma in product((0, 1), (-1, 1)):
        levels, count = set(), 0
        for jj, ss, index, x, k, _ in tokens.values():
            if (j, sigma) != (jj, ss):
                continue
            count += 1
            for w in range(ell):
                levels.add(k+sigma*(8*m*slots[index][j]+ell*x[j]+w))
        assert 5*len(levels) >= ell*count
    assert F(starts, len(slots)*r*r) <= F(X*X, 4*b*b*r)+error
    print("positive starts, tokens", starts, X)


def labels():
    cube = list(product(range(2), repeat=3))
    for radii in product((-1, 0, 1), repeat=8):
        table = [(x, t) for x, t in zip(cube, radii) if t >= 0]
        B = {v+sg*t for x, t in table for v in x for sg in (-1, 1)}
        assert len(B)**18 >= len(table)**5
    # With just one orientation t-x_j, two diagonal centers can give label zero.
    assert {j-j for j in (0, 1)} == {0}
    mods = [7, 13, 19, 25]
    r = 7*13*19*25
    weights = [(r//p)*pow(r//p, -1, p) for p in mods]
    for x, y in product((0, 1, r//2, r-1), repeat=2):
        vals = [-x, x, -y, y]
        t = sum(a*b for a, b in zip(weights, vals)) % r
        assert all((t-v) % p == 0 for p, v in zip(mods, vals))
    print("cube masks and radii", 3**8, "CRT modulus", r)


def controls():
    assert (1+F(1, 4))*F(1, 5) == F(1, 4)
    for L in (100, 1000, 10000):
        w = 16*log(L)
        def signal(t):
            return exp(-t)+L**(-8)*exp(-t/L**2)
        assert signal(1)/signal(0) < .38
        assert signal(w+1)/signal(w) > .999
        assert 1-exp(-1/(2*L)) <= 1/L
        assert exp(-1) < .38
    print("threshold 1/5, gapped, late hidden signal and long-return controls OK")


if __name__ == "__main__":
    witnesses()
    labels()
    controls()
