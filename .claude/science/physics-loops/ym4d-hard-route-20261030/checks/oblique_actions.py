"""Test repeated local descent and the unmarked cost on a binary ring.

Each accepted flip is its own reverse. The transfer eigenvalues give
the original and doubled path normalizations. Obtain predictions by
summing over configurations, with no use of transfer eigenvectors.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import prod
from resource import RUSAGE_SELF, getrusage


def check(h, same, different):
    n = 2*h
    a, b, c, t = 1, 2, 1, 1
    q = (h-a-c-2*t)//(b-a)
    assert q > 0
    states = range(1 << n)
    weights = []
    for u in states:
        bits = [(u >> j) & 1 for j in range(n)]
        weights.append(prod(same if bits[j-1] == bits[j] else different
                            for j in range(n)))

    def trace(k):
        return (same+different)**k + (same-different)**k

    den = sum(weights)
    assert den == trace(n)

    def predictor(start, end):
        mask = sum(1 << j for j in range(start, end+1))
        total, signed = defaultdict(int), defaultdict(int)
        for u in states:
            total[u & mask] += weights[u]
            signed[u & mask] += (2*(u & 1)-1)*weights[u]
        values = {k: F(signed[k], w) for k, w in total.items()}
        return [values[u & mask] for u in states]

    def inner(f, g):
        return sum(weights[u]*f[u]*g[u] for u in states)/den

    f = predictor(a, h+a)
    g = predictor(b, h+b)
    common = predictor(b, h+a)
    power = inner(common, common)
    far = inner(g, g)-power
    near = inner(f, f)-power
    assert 0 <= far <= near
    ratio = F(trace(2*t)*trace(2*h-2*t), den)
    # Check even with the lower bound 1-1/ratio for log(ratio).
    assert q*far <= 4*(1-1/ratio)

    saved = F(0)
    for sites in [(1, h+a+2), (0,), (n-1, 1), (0,), (1,)]:
        assert all(j < b or h+a < j < n for j in sites)
        force = [F(0) for _ in states]
        slope = F(0)
        for j in sites:
            for u in states:
                v = u ^ (1 << j)
                delta = f[u]-f[v]
                flux = F(weights[v], weights[u]+weights[v])*delta
                force[u] += 2*flux
                slope += weights[u]*flux*delta/den
        cost = inner(force, force)
        assert inner(f, force) == slope
        assert inner(common, force) == 0
        if cost:
            f = [x-(slope/cost)*y for x, y in zip(f, force)]
            saved += slope**2/cost
        else:
            assert not slope
        assert inner(f, common) == power
        assert inner(f, f)-power+saved == near
        assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
    print(h, same, different, q, far, ratio, saved, near)


if __name__ == "__main__":
    for half in (5, 6):
        for p, r in ((1, 1), (3, 1), (9, 1), (1, 2)):
            check(half, p, r)
