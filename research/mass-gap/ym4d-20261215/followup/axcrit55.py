"""Finite algebra and adverse controls for AC55. No Wilson sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import cos, expm1, hypot, prod, tan


def interpolation():
    # Mesh 1/M on [0,1], target in adjacent interval. Compare with a
    # single-pole function, whose exact residual follows by clearing the pole.
    for k in range(2, 13):
        M = 8 * k + 5
        xs = [F(round(F((2*j+1)*M, 2*k)), M) for j in range(k)]
        z, pole = F(2), F(300)
        weights = [prod((z-t)/(s-t) for t in xs if s != t) for s in xs]
        assert min(t-s for s, t in zip(xs, xs[1:])) >= F(1, 2*k)
        assert sum(map(abs, weights)) + 1 <= 64**k
        assert all(sum(w*x**p for w, x in zip(weights, xs)) == z**p
                   for p in range(k))
        exact = prod((z-t)/(pole-t) for t in xs)/(pole-z)
        residual = 1/(pole-z)-sum(w/(pole-x) for w, x in zip(weights, xs))
        assert residual == exact and 0 < exact <= 2*F(6, 101)**k
        assert residual + weights[-1]/(pole-xs[-1]) != exact
    print("rounded interpolation k=2..12, last exact pole error %.8g" % float(exact))


def reads(field_sign, n, missing):
    outcomes = Counter()
    for bits in product((-1, 1), repeat=n+1):
        path = (field_sign*bits[0],) + tuple(
            a*b for a, b in zip(bits, bits[1:])) + (bits[-1],)
        assert prod(path) == field_sign
        outcomes[tuple(x for i, x in enumerate(path) if i not in missing)] += 1
    return outcomes


def visibility():
    n = 5
    all_indices = range(n+2)
    plus, minus = (reads(sign, n, set()) for sign in (1, -1))
    assert not (plus.keys() & minus.keys())
    for mask in range(1, 2**(n+2)):
        omit = {i for i in all_indices if mask >> i & 1}
        assert reads(1, n, omit) == reads(-1, n, omit)
    # Break injectivity: two starts share one matched child. Their field
    # product is now observable without either final mark.
    def joined(b):
        return Counter((s, b*t, s*u, t*u)
                       for s, t, u in product((-1, 1), repeat=3))
    assert not (joined(1).keys() & joined(-1).keys())
    print("complete path supports disjoint, every proper subset blind")
    print("two starts with shared child leak joint sign before the end")


def saddle():
    lo, hi = .4, .6
    for _ in range(60):
        y = (lo+hi)/2
        if tan(2*y) + 4*expm1(-y) > 0:
            hi = y
        else:
            lo = y
    d = expm1(y)/(1-cos(4*y))
    slack = [1-d*(1-cos(4*y))/expm1(hypot(y, m))
             for m in (1, 1/8, 1/64, 0)]
    assert slack[0] > slack[1] > slack[2] > 0 and abs(slack[-1]) < 1e-14
    print("at y*=%.8f, mass 1,1/8,1/64,0 slack" % y,
          " ".join("%.8f" % s for s in slack))


if __name__ == "__main__":
    interpolation()
    visibility()
    saddle()
