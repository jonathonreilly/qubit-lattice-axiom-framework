"""Finite diagnostics for parts/seed.md. Exact rational arithmetic only."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def geometry(n, bad=False):
    # Starting points of the selected direction-1 links.
    choices = range(0, n, 2) if bad else range(0, n - 1, 2)
    starts = set(product(choices, repeat=3))
    adjacent = any((x, (y + 1) % n, z) in starts or
                   (x, y, (z + 1) % n) in starts for x, y, z in starts)
    if not bad:
        assert len(starts) == (n // 2)**3
    return not adjacent


def mixture_check():
    # Three conditionally independent signs, correlated after mixing.
    # Their different local biases mimic changing exterior fields.
    points = list(product((-1, 1), repeat=3))
    laws = []
    means = []
    for s in [-1, 1]:
        m = [Q(s * i, 5) for i in (1, 2, 3)]
        means.append(m)
        laws.append([prod((1 + a * b) / 2 for a, b in zip(x, m))
                     for x in points])
    marginal = [(a + b) / 2 for a, b in zip(*laws)]
    assert sum(marginal) == 1

    def inner(p, f, g):
        return sum(a * b * c for a, b, c in zip(p, f, g))

    basis = []
    subsets = sorted(range(8), key=int.bit_count)
    for mask in subsets:
        active = [i for i in range(3) if mask & (1 << i)]
        raw = [prod(x[i] for i in active) for x in points]
        f = raw[:]
        for g in basis:
            coef = inner(marginal, g, raw) / inner(marginal, g, g)
            f = [a - coef * b for a, b in zip(f, g)]
        for p, m in zip(laws, means):
            centered = [prod(x[i] - m[i] for i in active) for x in points]
            lower = prod(1 - m[i]**2 for i in active)
            assert inner(p, centered, f) == lower
            assert inner(p, f, f) >= lower
        assert inner(marginal, f, raw) == inner(marginal, f, f)
        basis.append(f)
    # Product of variances does fail if the two signs coincide.
    tied = [(-1, -1), (1, 1)]
    f = [x * y for x, y in tied]
    assert sum((x - 1)**2 for x in f) < 2 * 1 * 1


def controls():
    for n in range(4, 14):
        assert geometry(n)
    assert not geometry(5, bad=True)
    for ell in range(65):
        weights = range(ell, -ell - 1, -2)
        assert 4 * sum(2 * w >= ell for w in weights) >= ell + 1
    for n in range(1, 15):
        for t in range(1, 7):
            c = Q(2, 5)
            assert sum(comb(n, j) * c**(j * t) for j in range(1, n + 1)) == (
                (1 + c**t)**n - 1)
    # Conditional density and Fourier-sum controls for (4).
    for e in [Q(1, 20), Q(1, 4), Q(1, 2)]:
        p, r = [1+e, 1-e], [1-e, 1+e]
        c = sum(a*a/b for a,b in zip(p,r))/2
        assert 1+4*e**2 < c <= 1+4*e**2/(1-e)
        y = e/2
        assert sum((l+1)**2*y**l for l in range(1,40)) < (1+y)/(1-y)**3-1
    tail = Q(4, 21)
    assert tail / (1 + tail) == Q(4, 25)
    mutant = tail + Q(1, 10000)
    assert mutant / (1 + mutant) > Q(4, 25)


if __name__ == "__main__":
    mixture_check()
    controls()
    print("Plaquette packing, residual products, weights and threshold hold. Mutants rejected.")
