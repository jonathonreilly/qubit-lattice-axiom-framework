"""MR282. Exact finite controls, no inference to a Wilson limit."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from functools import lru_cache
from math import prod


def chain(n, p, u):
    def transition(i, j):
        return u * (i == j) + (1-u) * (p if j else 1-p)
    return {x: (p if x[0] else 1-p) *
            prod(transition(i, j) for i, j in zip(x, x[1:]))
            for x in product((0, 1), repeat=n)}


def marked_path():
    n, N, p, u = 7, 3, Q(1, 19), Q(4, 5)
    mu = chain(n, p, u)
    assert sum(mu.values()) == 1
    # G scaled by sqrt(p(1-p)).
    g = {x: sum(x[:N])-N*p for x in mu}
    ng = sum(mu[x]*g[x]**2 for x in mu)
    assert ng == p*(1-p)*sum(u**abs(i-j) for i in range(N) for j in range(N))

    @lru_cache(None)
    def redraw(x, a):
        row = {}
        for word in product((0, 1), repeat=len(a)):
            y = list(x)
            for i, bit in zip(a, word):
                y[i] = bit
            row[tuple(y)] = mu[tuple(y)]
        z = sum(row.values())
        return {y: w/z for y, w in row.items()}

    stages = [(3, (0, 2), (1,), 1), (4, (2, 3), (0, 1), 2),
              (5, (1, 3), (0, 2), 1)]
    total = Q()
    dist = {(x, g[x], 0): w for x, w in mu.items()}
    for anchor, a, b, h in stages:
        output = defaultdict(Q)
        cost = Q()
        for (x, initial, peak), mass in dist.items():
            active = a if x[anchor] else b
            row = redraw(x, active)
            mean = sum(q*g[y] for y, q in row.items())
            for y, q in row.items():
                assert x[anchor] == y[anchor]
                assert mu[x]*q == mu[y]*redraw(y, active)[x]
                cost += mass*q*(g[y]-mean)**2
                output[y, initial, max(peak, (initial-g[y])**2)] += mass*q
        assert cost <= h*N*(1-u**(2*h))*p*(1-p)
        total += cost
        marg = defaultdict(Q)
        for (x, initial, peak), mass in output.items():
            marg[x] += mass
        assert marg == mu
        dist = output
    maximum = sum(peak*w for (x, initial, peak), w in dist.items())
    assert 0 < maximum <= 40*total
    # Illegally inspect the link to decide whether to redraw it.
    hot = sum(w*q*y[0] for x, w in mu.items() if x[0]
              for y, q in redraw(x, (0,)).items())
    assert hot < p


def strip(p, u, m=4):
    mu = chain(m+1, p, u)
    moments = defaultdict(lambda: [Q(), Q(), Q()])
    for x, mass in mu.items():
        entry = moments[x[0], x[-1]]
        for k in range(3):
            entry[k] += mass * sum(x[1:-1])**k
    v = sum(c - b*b/a for a, b, c in moments.values())/(p*(1-p))
    assert v >= Q(1, 4)*u**m*(1-u)**2*u**2*(m//2)**2
    return v


def corners():
    # Tangent frames at (1,0,0,0) and (3/5,4/5,0,0) with R=I.
    t, s = Q(3, 5), Q(4, 5)
    u, v = (1, 0, 0, 0), (t, s, 0, 0)
    common = [(0, 0, 1, 0), (0, 0, 0, 1)]
    aa, bb = [(0, 1, 0, 0)]+common, [(-s, t, 0, 0)]+common

    def dot(x, y):
        return sum(i*j for i, j in zip(x, y))

    def f(x, y):
        return dot(x, y)+11*x[1]-13*y[3]+17

    second = Q()
    for a, b, i, j in product(aa, bb, (-1, 1), (-1, 1)):
        x = tuple(t*l+i*s*k for l, k in zip(u, a))
        y = tuple(t*l+j*s*k for l, k in zip(v, b))
        diff = f(x, y) - f(x, v) - f(u, y) + f(u, v)
        assert diff == dot(x, y)-dot(x, v)-dot(u, y)+dot(u, v)
        second += diff**2 / 36
    odd = s**4*sum(dot(a, b)**2 for a in aa for b in bb)/9
    assert second >= odd == s**4*(2+dot(u, v)**2)/9
    assert odd < s**4/3  # false replacement of rank-two minimum by three


if __name__ == "__main__":
    marked_path()
    corners()
    for rarity in (2, 10**9):
        p = Q(1, rarity)
        fast = strip(p, Q(3, 4))
        slow = strip(p, Q(999999, 1000000))
        assert 0 < slow < fast/1000
    print("MR282 passed. Marked path, bad selection, paired variations, rare strips.")
