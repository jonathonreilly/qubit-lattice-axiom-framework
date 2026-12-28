"""Finite diagnostics for RP248. Run python3 row248.py. No physics inference."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, log1p, pi, sqrt


def apply(k, x):
    return tuple(sum(a*b for a, b in zip(row, x)) for row in k)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def common_end():
    # Symmetric Markov kernel with eigenvalues 1 and 3/5.
    k = ((F(4, 5), F(1, 5)), (F(1, 5), F(4, 5)))
    h = (F(2), F(9))
    p = [h]
    for _ in range(16):
        p.append(apply(k, p[-1]))
    a = [dot(x, x) for x in p]
    for n in range(1, 9):
        assert a[n] == dot(h, p[2*n])
        for j in range(1, n+1):
            assert a[n-j]**n <= a[n]**(n-j)*a[0]**j
    # With different nonnegative ends cross moments need not be log convex.
    b = [dot((9, 2), x) for x in p]
    assert b[2]**2 > b[0]*b[4]


def subsets():
    # Three conditionally independent trials given one common bit.
    qs = ((F(1, 4), F(1, 2), F(2, 3)), (F(1, 8), F(1, 7), F(1, 3)))
    rows = list(product((0, 1), repeat=3))
    def moment(bits, mode):
        value = F(1, 2)
        for hit, q in zip(bits, mode):
            if hit:
                value *= q
        return value
    def prob(bits, mode):
        value = F(1, 2)
        for hit, q in zip(bits, mode):
            value *= q if hit else 1-q
        return value
    lhs = sum(moment(z, q) for z in rows for q in qs)
    rhs = sum(2**sum(z)*prob(z, q) for z in rows for q in qs)
    assert lhs == rhs
    assert sum(moment((1, 1, 1), q) for q in qs) > F(3, 16)*F(9, 28)*F(1, 2)


def parities():
    # Two cubes with two choices each, initial exterior bit, adaptive order.
    totals = {}
    for row in product((-1, 1), repeat=5):
        y, a, b, c, d = row
        for i in (0, 1):
            left, right = ((a, b), (c, d)) if y == 1 else ((c, d), (a, b))
            u = left[i]
            j = int(u == 1)
            t = (y, i, u, j, right[j])
            totals[t] = totals.get(t, 0) + y*a*b*c*d
    assert not any(totals.values())
    assert sum((a*b*c*d*y)**2 for y, a, b, c, d in product((-1, 1), repeat=5)) == 32
    for L in (1024, 4096, 16384):
        tau = 4*log(L)
        j = int(L/(12*tau))
        count = (2*j+1)**3-1
        assert count*log1p(exp(-tau*2*pi*sqrt(3)*j/L)) >= count*log1p(exp(-1))
        assert (2*L+1)**3*exp(-tau) < 0.01


if __name__ == "__main__":
    common_end()
    subsets()
    parities()
    print("RP248 finite diagnostics passed")
