"""Exact order sums for RW255. The finite path test uses different kernels."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import exp, prod

X = range(3)
pairs = tuple(product(X, repeat=2))
first, last = (0, 2), (0, 1)
rev = last[::-1]


def one(t, a, b):
    return 1 + ((t + 2) * (a + 3) + b * b + (a + t) * (b + 1)) % 11


@lru_cache(None)
def k(l, r, a, b):
    if r == l + 1:
        return one(l, a, b)
    return sum(k(l, r - 1, a, c) * one(r - 1, c, b) for c in X)


@lru_cache(None)
def increment(l, r, x, y):
    a, b = sorted(x)
    c, d = sorted(y)
    p = k(l, r, a, c) * k(l, r, b, d)
    q = k(l, r, a, d) * k(l, r, b, c)
    return F(p - q, p + q)


def raw(l, r, x, y):
    return k(l, r, x[0], y[0]) * k(l, r, x[1], y[1])


def moments(h, offsets):
    end = 4 * h * len(offsets)
    windows = {(4*h*j+u, 4*h*j+u+2*h) for j, u in enumerate(offsets)}
    cuts = sorted({0, end} | {t for w in windows for t in w})
    result = []
    for mode in ("unit", "signed", "bound"):
        v = {first: F(1)}
        for l, r in zip(cuts, cuts[1:]):
            def step(x, y):
                z = increment(l, r, x, y)
                if mode == "signed":
                    return z
                return abs(z) if mode == "bound" and (l, r) in windows else F(1)
            v = {y: sum(v[x] * raw(l, r, x, y) * step(x, y) for x in v)
                 for y in pairs}
        result.append(v[last] + v[rev])
    z, signed, bound = result
    q = raw(0, end, first, last)
    crossed = raw(0, end, first, rev)
    assert z == q + crossed and signed == q - crossed
    assert 0 < abs(signed) <= bound <= z
    return bound / z


def adaptive():
    # Countercheck. Choosing a cut using private variables before summing
    # the orders need not preserve the fixed-cut identity.
    z = 0
    signed = [F(0), F(0), F(0)]
    for interior in product(pairs, repeat=3):
        for target in (last, rev):
            w = (first,) + interior + (target,)
            wt = prod(raw(t, t+1, w[t], w[t+1]) for t in range(4))
            z += wt
            for i, u in enumerate((0, 1, int(w[1][0] == 0))):
                cuts = sorted({0, u, u+2, 4})
                signed[i] += wt * prod(increment(a, b, w[a], w[b])
                                       for a, b in zip(cuts, cuts[1:]))
    goal = raw(0, 4, first, last) - raw(0, 4, first, rev)
    assert signed[0] == signed[1] == goal and signed[2] != goal
    return F(goal, z), signed[2] / z


def controls():
    m, b, repeats = 1000, 1000, 20000
    def root(g):
        return (1+exp(-g*b/m))/(2*(1+exp(-g*b*repeats/m))**(1/repeats))
    assert root(1) < .7 and root(1/m) > .999
    return root(1), root(1/m)


def rare():
    # Direct powers on a nonuniform two-state space, including both restricted
    # roots to their kth powers. Product redraw of the private bits is exact.
    p, b, repeats = F(1, 49), 7, 4
    r = F(48, 49)
    pi = (1-p, p)
    P = [[r*(a == c)+(1-r)*pi[c] for c in range(2)] for a in range(2)]

    def mul(A, B):
        return [[sum(A[i][l]*B[l][j] for l in range(2))
                 for j in range(2)] for i in range(2)]

    def power(A, e):
        out = [[1, 0], [0, 1]]
        for _ in range(e):
            out = mul(out, A)
        return out

    def trace(A):
        return A[0][0]+A[1][1]

    T = power(P, b)
    Z = trace(power(T, repeats))
    for i in range(2):
        killed = [[T[a][c]*(a == i) for c in range(2)] for a in range(2)]
        val = trace(power(killed, repeats)) / Z
        assert val == (r**b+(1-r**b)*pi[i])**repeats/(1+r**(b*repeats))
    f = (-p, 1-p)
    for delay in (0, 1, 75):
        H = power(P, delay)
        ft = [sum(H[a][c]*f[c] for c in range(2)) for a in range(2)]
        norm = sum(pi[a]*ft[a]**2 for a in range(2))
        corr = sum(pi[a]*ft[a]*T[a][c]*ft[c]
                   for a, c in product(range(2), repeat=2))
        assert corr == r**b*norm > 0
    return r**b


def geometry():
    for h in (1, 2, 3):
        for n in (1, 2, 3):
            L, D = 2*h, 4*h*n
            interior = set(product(range(1, L), repeat=3))
            edges = {(x, i) for x in product(range(L+1), repeat=3)
                     for i in range(3) if x[i] < L and (x in interior or
                     tuple(a+int(j == i) for j, a in enumerate(x)) in interior)}
            chosen = {(t, x, i) for t in range(D-1) for x, i in edges}
            chosen.update((D-1, (x[0]-1, x[1], x[2]), 0) for x in interior)
            assert len(chosen) == len(edges)*(D-1)+len(interior)
            for j in range(n):
                times = [4*h*j+u+s for u in range(2*h) for s in (0, 2*h)]
                assert sorted(times) == list(range(4*h*j, 4*h*(j+1)))


if __name__ == "__main__":
    geometry()
    for h, n in ((1, 2), (2, 2)):
        values = [moments(h, u) for u in product(range(2*h), repeat=n)]
        print("fixed grids", h, n, len(values), float(sum(values) / len(values)))
    print("fixed and adaptive", *adaptive())
    print("gapped and collapsing", *controls())
    print("rare after waiting", rare())
