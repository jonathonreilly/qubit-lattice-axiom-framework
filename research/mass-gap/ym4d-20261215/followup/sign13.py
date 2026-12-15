"""Finite diagnostics for sign13.md. Standard library, Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import asin, comb, exp, expm1, log, log1p, pi


def h(x):
    return 2 * asin(x) / pi


def conditioning():
    # Reversible two-state chain with transition r I + (1-r) P.
    p, r = Q(1, 7), Q(3, 5)
    mass = (1-p, p)
    K = [[r*(x == y) + (1-r)*mass[y] for y in range(2)] for x in range(2)]
    F = [x-p for x in range(2)]
    f = [sum(K[x][y]*F[y] for y in range(2)) for x in range(2)]
    square = sum(mass[x]*f[x]**2 for x in range(2))
    assert square == r*r*p*(1-p)
    pairs = {}
    for a,x,y,b in product(range(2), repeat=4):
        weight = mass[a]*K[a][x]*K[x][y]*K[y][b]
        pairs[x,y] = pairs.get((x,y),0) + weight*F[a]*F[b]
    for x,y in product(range(2), repeat=2):
        assert pairs[x,y] == mass[x]*K[x][y]*f[x]*f[y]
    assert sum(pairs.values()) == square*r


def copies():
    # Fair signs with probability 3/4 of agreement. Symmetry kills the mean.
    r = .5
    def common(k):
        return sum(float(Q(comb(k,i)*3**i, 4**k))*h(2*i/k-1)
                   for i in range(k+1))
    assert abs(common(1)-r) < 1e-14
    assert abs(common(128)-h(r)) < .003
    assert abs(r-h(r)) > .1  # duplicate copies of one pair keep r
    # Rare states stay invisible at fixed k by a union bound.
    k, p = 20, Q(1,10**8)
    assert 1-(1-p)**(2*k) <= 2*k*p < Q(1,100000)
    assert h(exp(-1e-8)) > .999  # massless frequency control
    # The centering subtraction need not vanish for a rare centered indicator.
    assert (2*p-1)**2 > Q(99,100)


def crossing():
    # A fair sign eigenmode has whole-slice supremum equal to r**t.
    q = Q(1, 4)
    for seed in (50, 100, 500):
        r = 1-Q(1, int(seed**.5))
        m = next(t for t in range(1, 2*seed) if r**t <= q)
        assert q-Q(1,m) <= r**m <= q < r**(m-1)
        assert float(r) <= exp(-1/seed)


def rare_heat():
    # Exact heat crossing equation, using a moderate fixed aspect in this test.
    for n in (10000,100000,1000000):
        u = n//8
        e = expm1(log(1.25)/n**3)
        a = u/(-log(e))
        assert abs(n**3*log1p(exp(-u/a))-log(1.25)) < 1e-12
        assert a < n and a > 10
        assert h(exp(-int(a)/a)) >= h(exp(-1))
        # Estimated size of the rare set for local and full supports.
        assert a**4*a**(-30) < 1e-8 and a**33*a**(-30) > 100


if __name__ == "__main__":
    conditioning()
    copies()
    crossing()
    rare_heat()
    print("reflected conditioning, shared signs, rare and massless controls passed")
