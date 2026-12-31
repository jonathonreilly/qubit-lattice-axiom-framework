"""RB310. Exact finite controls using outward rational enclosures."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import isqrt, prod

pairs = tuple(product(range(2), repeat=2))
eps = Q(1, 10**22)


def root(x, upper=0):
    y = x / (eps * eps)
    lo = isqrt(y.numerator // y.denominator) * eps
    assert lo * lo <= x < (lo + eps)**2
    return lo + upper * eps


@lru_cache(None)
def series(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    # 2 atanh(z), with the denominator of each tail term >= 61.
    s = 2*sum(z**i/i for i in range(1, 61, 2))
    assert 2*z**61/(61*(1-z*z)) < eps
    return (s//eps)*eps


@lru_cache(None)
def log_lower(x):
    assert x > 0
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    while x < 1:
        x *= 2
        k -= 1
    return series(x) + k*series(Q(2)) - 2*abs(k)*eps


def log_upper(x):
    return -log_lower(1/x)


def B(f, g, p, q):
    ans = 0
    for z in product(pairs, repeat=4):
        w = 1
        for i, (u, v) in enumerate(z):
            a, b = z[(i+1)%4]
            w *= (q if i%2 else p)[u, v] * f[v, a] * g[u, b]
        ans += w
    return ans


def trial(b0, b1, d, r, c, s):
    # Perron vector (c,s) can put very little stationary mass at site 0.
    assert c*c+s*s == 1 and 0 < r < 1
    a = b0+b1
    t = 2*d+a
    T = 2*t

    @lru_cache(None)
    def p(n):
        h = r**n
        return {(0, 0): c*c+s*s*h, (1, 1): s*s+c*c*h,
                (0, 1): c*s*(1-h), (1, 0): c*s*(1-h)}

    def Z(n):
        return 1+r**n

    def J(n, log):
        return sum(p(n)[i] * p(T-n)[i] * log(p(n)[i])
                   for i in pairs) / Z(T)

    P, Qb = p(b0), p(b1)
    f, g, flat, glat = [{i: root(p(n)[i], u) for i in pairs}
                        for u in (0, 1) for n in (d, d+a)]
    lo, hi = B(f, f, P, Qb), B(flat, flat, P, Qb)
    mix_lo, mix_hi = B(f, g, P, Qb), B(flat, glat, P, Qb)
    assert mix_hi**2 < lo*B(g, g, P, Qb)
    assert hi < Z(T) and B(glat, glat, P, Qb) < Z(T+4*a)
    # Independent evaluation by taking square roots of the two pairing
    # products directly, without relying on the orientation of B.
    raw = {}
    for (u, v), (w, x) in product(pairs, repeat=2):
        raw[(u, v), (w, x)] = P[u, v]*Qb[w, x]*p(d)[v, w]*p(d)[x, u]
    assert sum(raw.values()) == Z(t)
    direct = sum(root(prod(raw[x, y] for x in (u, v) for y in (w, z)))
                 for u, v, w, z in product(pairs, repeat=4))
    assert direct <= hi and lo <= direct + 256*eps
    for n in range(1, T-1):
        assert J(n, log_lower)+J(n+2, log_lower) > 2*J(n+1, log_upper)
    j = d//2
    assert J(d, log_lower) > J(t, log_upper)
    assert J(t, log_lower) > J(T, log_upper)
    assert J(j, log_upper)-J(T-j, log_lower) < log_lower(Z(2*j)/Z(T))
    assert J(T-j, log_upper) < (Q(j, d)*J(T-d, log_lower)
                               + Q(d-j, d)*J(T, log_lower))
    assert J(T-j, log_upper) < J(d, log_lower)
    assert p(j)[0, 0] > p(2*j)[0, 0]
    if (b0, b1) == (2, 4):
        assert J(j, log_lower) > J(T, log_upper)+log_upper(Z(2*j)/Z(T))
    gap = J(d, log_lower)-J(d+a, log_upper)
    assert log_lower(mix_lo/Z(T)) > -2*gap
    assert log_upper(Z(T)/lo) < 4*gap-log_upper(Z(T)/Z(T+4*a))
    assert J(d, log_upper)-J(d+a, log_lower) < (
        Q(a, d-j)*log_lower(Z(2*j)/Z(T)))


def controls():
    # Removing positive semidefiniteness can reverse the layer comparison.
    # This tests (3) for general symmetric f,g, not transfer square roots.
    I = {i: int(i[0] == i[1]) for i in pairs}
    W = {i: 9-8*I[i] for i in pairs}  # eigenvalues 10 and -8
    F = {i: 1+I[i] for i in pairs}
    H = {i: 2-I[i] for i in pairs}
    assert B(F, H, I, W) == 64642 > B(F, F, I, W) == B(H, H, I, W) == 28642
    # At fixed powers orthogonal rotations of eigenvectors change neither
    # purity nor the false zero cost of erasing every record.
    for r, passes in ((Q(1, 2), True), (Q(9999, 10000), False)):
        t = 12
        purity = (1+r**(2*t))/(1+r**t)**2
        assert (purity >= Q(41, 50)) == passes
        assert purity < 1


if __name__ == "__main__":
    controls()
    trial(0, 2, 4, Q(3, 4), Q(3, 5), Q(4, 5))
    trial(1, 1, 4, Q(2, 3), Q(3, 5), Q(4, 5))
    trial(2, 4, 4, Q(9999, 10000), Q(60, 901), Q(899, 901))
    print("RB310 exact pairing, layer positivity, lag bounds and controls passed")
