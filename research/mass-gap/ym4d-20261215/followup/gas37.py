"""GAS37 finite diagnostics. Rational arithmetic, no Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from decimal import Decimal, localcontext


def scalar():
    # v = n log 6, tc = h log 6. Use integers j^n in the original sum.
    terms = ((1, 79), (2, 48), (3, 42), (6, 3))

    def raw(n):
        return sum(m * Q(j)**n for j, m in terms)

    assert raw(0) == 172
    with localcontext() as context:
        context.prec = 48
        n = Decimal(24 * 36**2)
        negative = sum(m * Decimal(j).sqrt() for j, m in terms)
        positive = sum(m / Decimal(j).sqrt() for j, m in terms)
        assert n / negative < 138 and n / positive > 224
        assert 2*79 - positive > 19
        print(f"Reciprocal at -1/2 and +1/2 {n/negative:.12f} {n/positive:.12f}")
    for h in (-1, 0, 1):
        weights = [m * Q(j)**h / raw(h) for j, m in terms]
        assert sum(weights) == 1
        p6 = weights[-1]
        # Integer weights for raising AM-GM to an integral power.
        counts = [int(6 * m * Q(j)**h) for j, m in terms]
        geom = prod(j**w for (j, _), w in zip(terms, counts))
        assert [Q(w, sum(counts)) for w in counts] == weights

        def f(n):
            return raw(h) / raw(n + h)

        for n in range(8):
            x, y = Q(1, 6**n), f(n)
            assert x <= y <= x / p6
            assert y**sum(counts) * geom**n <= 1
            assert y - x <= (1 / p6 - 1) * x * (1 - x)
            assert p6 * x <= x*x / y <= x
            pos = (raw(h-n) - 79) / (raw(h) - 79)
            assert weights[1] / (1-weights[0]) <= pos * 2**n <= 1
            assert f(n+1)**2 > y * f(n+2)  # rules out positive time mixtures
        # A smaller multiplicative constant fails in the tail.
        assert 6**24 * f(24) > 1 / p6 - 1
        levels = (0, 1, 2, 2, 5)
        z = sum(Q(1, 6**n) for n in levels)
        u = sum(map(f, levels))
        for k in (2, 3, 4):
            tensor = sum(f(sum(m)) for m in product(levels, repeat=k))
            zlong = sum(Q(1, 6**(k*n)) for n in levels)
            onetime = sum(f(k*n) for n in levels)
            repeated = sum(f(n)**k for n in levels)
            assert z**k <= tensor <= z**k / p6
            assert zlong <= onetime < repeated <= zlong / p6**k
            assert repeated < u**k and tensor < u**k <= (z / p6)**k
    print("Dirichlet sums: tilted scalar, shifted heat and replica comparisons exact")
    print("Three points violate log convexity. A smaller tail constant fails.")


def matmul(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def sign_test(q, p):
    states = list(product(range(2), range(8)))
    prob = (p, 1-p)
    pi = [prob[i] / 8 for i, _ in states]

    def step(i, g, j, h):
        k = q * (i == j) + (1-q) * prob[j]
        return k * ((g == h) if i == j == 0 else Q(1, 8))

    r = [[step(i, g, j, h) for j, h in states] for i, g in states]
    assert all(sum(row) == 1 for row in r)
    assert all(pi[i]*r[i][j] == pi[j]*r[j][i] for i, j in product(range(16), repeat=2))
    x = q+(1-q)*p
    # All sixteen eigenvectors, including the zero modes.
    vectors = [(1, [1]*16), (q, [(i == 0)-p for i, _ in states])]
    for mask in range(1, 8):
        for side, val in enumerate((x, 0)):
            v = [(i == side) * (-1)**((mask & g).bit_count()) for i, g in states]
            vectors.append((val, v))
    for lam, v in vectors:
        assert any(v) and lam >= 0
        assert matmul(r, [[z] for z in v]) == [[lam*z] for z in v]
    t = r
    for b in range(1, 7):
        if b > 1:
            t = matmul(t, r)
        for bit in (1, 2, 4):
            omega = sum(pi[i]*min(t[i][j], t[i][j ^ bit])
                        for i, j in product(range(16), repeat=2))
            assert x**b * (x-q) / (1-q) == 1-omega
            assert x**b > 1-omega  # omitting the neutral factor would fail
            d, gamma = 1-x**b, 1-q**b
            slack = (1-omega) - (1-d)*(1-d/gamma)
            assert slack == 0 if b == 1 else slack > 0
            assert d >= gamma*omega/(1+gamma) >= gamma*omega/2
        if not q and b == 1:
            assert d/(gamma*omega) < Q(501, 1000)
    print(f"Gate q={q} p={p}: all character blocks and three flips, equality at lags 1..6")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    scalar()
    for q0, p0 in ((Q(0), Q(999, 1000)), (Q(2, 3), Q(1, 4)), (Q(1, 8), Q(3, 5))):
        sign_test(q0, p0)
