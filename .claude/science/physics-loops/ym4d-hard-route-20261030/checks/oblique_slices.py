"""Enumerate binary periodic chains to check the wall information estimate.

Use integer weights and rational predictions throughout. Logarithms enter
only the entropy comparisons. Diagnostic for cut positions and signs.
"""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
from resource import RUSAGE_SELF, getrusage


def check(t, half, a, b, c, q):
    n = 2*half
    shift = b-a
    remote = c+(q-1)*shift
    end = half+b
    middle = end-q*shift
    assert b <= middle <= end < n-remote <= n-c
    e = tuple(range(b, half+a+1))
    d = tuple(range(b, end+1))
    new = tuple(range(b, middle+1))
    x = tuple(range(-c, b))
    extra = tuple(range(-remote, b))
    z = (-remote,)
    blocks = {e, d, x+e, x+d, new, extra+new, extra+d, z, z+d, z+new}
    masses = {r: Counter() for r in blocks}
    signals = {r: Counter() for r in (e, d)}
    for u in product((0, 1), repeat=n):
        w = prod(t[u[i-1]][u[i]] for i in range(n))
        for r in blocks:
            key = tuple(u[i] for i in r)
            masses[r][key] += w
            if r in signals:
                signals[r][key] += (2*u[0]-1)*w
        assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
    total = sum(masses[d].values())

    @lru_cache(None)
    def term(w):
        return D(w)/total * (D(w)/total).ln()

    def k(r):
        return sum(term(w) for w in masses[r].values())

    far = sum(w*(F(signals[d][v], w) -
                 F(signals[e][v[:len(e)]], masses[e][v[:len(e)]]))**2
              for v, w in masses[d].items())/total
    small = k(x+d)-k(x+e)-k(d)+k(e)
    large = k(extra+d)-k(extra+new)-k(d)+k(new)
    info = k(z+d)-k(d)-k(z)
    left = k(z+new)-k(new)-k(z)
    tol = D('1e-40')
    assert abs(large-(info-left)) <= tol
    assert D(far.numerator)/far.denominator <= 4*small+tol
    assert q*small <= large+tol and large <= info+tol
    if shift == 0 or t == ((1, 1), (1, 1)):
        assert far == 0 and abs(small) <= tol
    else:
        assert far > 0 and small > tol
    print(t, half, shift, q, far, small, large, info)


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 60
        for weights in (((1, 1), (1, 1)), ((7, 1), (1, 7)),
                        ((1, 5), (5, 2)), ((3, 2), (1, 4))):
            for args in ((5, 2, 2, 1, 3), (6, 1, 2, 1, 3),
                         (7, 1, 3, 1, 2), (8, 2, 3, 2, 3)):
                check(weights, *args)
