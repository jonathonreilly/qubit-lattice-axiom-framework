"""KL269. Exact finite laws, numerical log checks, and a rational threshold."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import fsum, isclose, log, sqrt


def row_pairs(pi, r, d):
    """Enumerate the stationary path by one actual transition at a time."""
    w = {(i, i): p for i, p in enumerate(pi)}
    for _ in range(d):
        new = defaultdict(F)
        for (i, j), p in w.items():
            for k, mass in enumerate(pi):
                new[i, k] += p * ((j == k) * r + (1-r) * mass)
        w = new
    return w


def marked(interior, r):
    out = defaultdict(F)
    for (i, j), p in interior.items():
        for a, b in product((0, 1), repeat=2):
            mark = (a, b, i if a else -1, j if b else -1)
            out[mark] += p * r**(a+b) * (1-r)**(2-a-b)
    return out


def marginal(w, indices):
    out = defaultdict(F)
    for x, mass in w.items():
        out[tuple(x[i] for i in indices)] += mass
    return out


def lifted(w, idx, jdx):
    """Build the two independent endpoints even on an asymmetric order."""
    a, b = marginal(w, idx), marginal(w, jdx)
    q = {x: a[tuple(x[i] for i in idx)] * b[tuple(x[j] for j in jdx)] for x in w}
    assert sum(q.values()) == sum(w.values()) == 1
    z = sum(w[x]**2/q[x] for x in w)
    p = {x: w[x]**2 / (q[x]*z) for x in w}
    return p, q, z


def binary_bound(g, z):
    if not g:
        return 0.
    a = float(g)
    c = 1/sqrt(z)
    return -2*a*log(c) + (2*(1-a)*log((1-a)/(1-c*a)) if g != 1 else 0.)


def check(w, p, q, z):
    n = len(next(iter(w)))
    histories = [{x: 0. for x in w}]
    for i in range(n):
        prev = [marginal(law, range(i)) for law in (w, p, q)]
        curr = [marginal(law, range(i+1)) for law in (w, p, q)]
        costs = defaultdict(float)
        for h in curr[0]:
            u, v, t = [a[h]/b[h[:-1]] for a, b in zip(curr, prev)]
            costs[h[:-1]] += float(u)*log(u*u/(v*t))
        assert min(costs.values()) >= -1e-13
        histories.append({x: histories[-1][x]+costs[x[:i]] for x in w})
    s = histories[-1]
    assert isclose(fsum(float(w[x])*s[x] for x in w), log(z), abs_tol=1e-12)
    for cap in (.0001, .05, .15, .3, .6, 1., 2.):
        stop = {x: next((j for j in range(n) if histories[j+1][x] > cap), n) for x in w}
        g = sum(w[x] for x in w if stop[x] == n)
        stopped = fsum(float(w[x])*histories[stop[x]][x] for x in w)
        assert binary_bound(g, z) <= stopped+1e-12 and stopped <= cap+1e-12
        bad = 1-g
        if bad:
            remainder = fsum(float(w[x])*(s[x]-histories[stop[x]][x]) for x in w)
            assert remainder <= float(bad)*(log(z)-2*log(bad))+1e-12
    return sum(w[x] for x in w if s[x] <= .05)


def threshold():
    # For u>1, sum the atanh series with its geometric remainder.
    def bounds(u):
        v = (u-1)/(u+1)
        low = 2*sum(v**j/j for j in range(1, 31, 2))
        return low, low+2*v**31/(31*(1-v*v))

    g, c = F(49, 50), F(949, 1000)
    assert c*c > F(9, 10)
    lo = 2*(g*bounds(1/c)[0] - (1-g)*bounds((1-g*c)/(1-g))[1])
    assert lo > F(52, 1000)


def main():
    threshold()
    for h, r in [(F(1, 2), F(1, 4)), (F(1, 7), F(9, 10)),
                 (F(1, 10**12), F(999999, 10**6))]:
        pi, d = (1-h, h), 6
        w = row_pairs(pi, r, d)
        p, q, z = lifted(w, (0,), (1,))
        assert z == 1+r**(2*d)
        g = check(w, p, q, z)
        wd = marked(row_pairs(pi, r, d-2), r)
        pd, qd, zd = lifted(wd, (0, 2), (1, 3))
        assert z < zd == 1+r**(2*d-2) < 1+r**(2*d-4)
        gd = check(wd, pd, qd, zd)
        independent = {a+b: w[a]*w[b] for a, b in product(w, repeat=2)}
        repeat = {a+a: w[a] for a in w}
        assert lifted(independent, (0, 2), (1, 3))[2] == z*z
        assert lifted(repeat, (0, 2), (1, 3))[2] == z < z*z
        if h == F(1, 2):
            assert g == gd == 1
        if h < F(1, 10**9):
            # Deleting the thermal term would overlook the rare slow state.
            assert sum(float(w[x])*log(w[x]/q[x]) for x in w) < 1e-9
            assert z > F(199, 100) and max(g, gd) < F(49, 50)
        print(float(h), float(z), float(zd), float(g), float(gd))


if __name__ == "__main__":
    main()
