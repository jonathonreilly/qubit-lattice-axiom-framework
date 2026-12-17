"""LF42. Finite checks only. No Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, factorial, log, pi


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for j in range(n + 1):
            for tail in compositions(n - j, k - 1):
                yield (j,) + tail


def nearest(labels, M):
    ans = F(1)
    for i, x in enumerate(labels):
        d = min(min((x-y) % M, (y-x) % M)
                for j, y in enumerate(labels) if i != j)
        ans /= (1 + d)
    return ans


def cyclic_count(M, k):
    # Exact labeled expectation, then the ordered-gap upper bound.
    lhs = sum(nearest((0,) + xs, M)
              for xs in product(range(M), repeat=k-1)) / M**(k-1)
    gap = F(0)
    for g in compositions(M, k):
        p = F(1)
        for i in range(k):
            p /= (1 + min(g[i-1], g[i]))
        gap += p
    rhs = gap * factorial(k-1) / M**(k-1)
    assert lhs <= rhs
    if k == 2:
        # Exact two-label comparison, including the coincident term.
        assert lhs == sum(F(1, (1+min(j, M-j))**2)
                          for j in range(M)) / M
    return lhs, rhs


def cycles(n):
    # Coordinate list for a fundamental rectangle of the skew quotient.
    def wrap(t, x):
        q, rem = divmod(t, n//2)
        return rem, (x-q*(n//2)) % (2*n)

    def order(step):
        for j in range(1, 2*n+1):
            if wrap(j*step[0], j*step[1]) == (0, 0):
                return j
        raise AssertionError(step)

    assert len({wrap(t, x) for t in range(n//2)
                for x in range(2*n)}) == n*n
    assert tuple(order(s) for s in ((1, 0), (0, 1), (1, 1), (1, -1))) == (
        2*n, 2*n, n//2, n)
    assert wrap(n, 0) != (0, 0)  # Losing the closure changes the cycle.


def line_bits(periods):
    # Count binary lines on a coarse rectangular torus, in bits.
    return sum(periods[j-1]*periods[j-2]*periods[j-3] for j in range(4))


for size, k in [(7, 2), (11, 4), (7, 6), (4, 8)]:
    x, y = cyclic_count(size, k)
    print(f"M={size} k={k} exact={x} ordered={y}")
for n in range(4, 42, 2):
    cycles(n)
print("19 skew closures")
for j in [4, 16, 256]:
    L, r = 2*j**3, 2*j
    heat_bits = line_bits([r]*4) - 3*r**3
    rect_bits = line_bits([2, 2, r//2, 2*r]) - 3*4*r
    assert heat_bits == 4*L and rect_bits == 16*j*j-4*j
    print(f"K={j} normalized bits/L={heat_bits/L:g} rectangle bits/L={rect_bits/L:g}")
for L in [10**4, 10**8, 10**16]:
    t = 10*log(L)
    massless = int(L/(12*t))**3 * (-log(1-exp(-1)))
    massive = exp(-t/2)*(1+2/expm1(pi*t/L))**3/(1-exp(-t))
    assert massless > 1 and massive < 1
    print(f"L={L} massless lower={massless:.6g} massive upper={massive:.6g}")
    def ret(s):
        return exp(-s) + L**(-8)*exp(-s/L)
    assert ret(1)/ret(0) < 0.38 and ret(16*log(L)+1)/ret(16*log(L)) > 0.99
