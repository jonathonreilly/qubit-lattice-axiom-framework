"""Exact finite checks for JK311. No Wilson samples or continuum claim."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb


def inverse(a):
    n = len(a)
    rows = [[F(t) for t in row] + [F(i == j) for j in range(n)]
            for i, row in enumerate(a)]
    for j in range(n):
        i = next(i for i in range(j, n) if rows[i][j])
        rows[i], rows[j] = rows[j], rows[i]
        rows[j] = [t / rows[j][j] for t in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = [x - rows[i][j] * y for x, y in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


def matvec(a, x):
    return [sum(y * z for y, z in zip(row, x)) for row in a]


def resolvent():
    # A finite half-line with boundary coupled by the last basis vector.
    H = [[3, -1, 0], [-1, 4, -1], [0, -1, 7]]
    e = [0, 0, 1]
    h = matvec(inverse(H), e)
    for lam in (3, 8, 15, 24, 35):
        D = [[H[i][j] + lam * (i == j) for j in range(3)] for i in range(3)]
        y = matvec(inverse(D), e)
        diff = h[-1] - y[-1]
        assert 0 < diff == lam * sum(x * z for x, z in zip(h, y))
        assert diff == lam * sum(x * z for x, z in zip(h, matvec(H, matvec(inverse(D), h))))
        assert diff != lam * sum(x * x for x in h)  # missing resolvent


states = range(4)
bits = (1, 2)
q = [F(1), F(3), F(2), F(11)]
f = [F(3), F(-5), F(1), F(4)]


def mul(a, b):
    return [x * y for x, y in zip(a, b)]


def crossing(r):
    # Kinetic multipliers 1,r,r,r^2 on a pair of signs.
    return [[F(1, 4) * (1 + (-r if (i ^ j) & 1 else r))
                    * (1 + (-r if (i ^ j) & 2 else r)) for j in states] for i in states]


def derivative(r):
    # Differentiate the explicit kernel in log r.
    return [[r * (F(1, 2) * r * (-1 if (i ^ j) in (1, 2) else 1)
                  + (F(1, 2) if i == j else -F(1, 2) if (i ^ j) == 3 else 0))
             for j in states] for i in states]


def sweep(w, g):
    def norm(z):
        return sum(a * b * b for a, b in zip(w, z))

    def update(z, d):
        return [(w[i] * z[i] + w[i ^ d] * z[i ^ d]) / (w[i] + w[i ^ d])
                for i in states]

    def dist(z):
        return norm([a - b for a, b in zip(g, z)])

    costs = [dist(update(g, d)) for d in bits]
    assert min(costs) > 0
    pair = [update(update(g, a), b) for a, b in permutations(bits)]
    assert pair[0] != pair[1]  # genuinely noncommuting conditional laws
    for word in product((bits, bits[::-1]), repeat=4):
        z = g
        for k, order in enumerate(word, 1):
            for d in order:
                z = update(z, d)
            assert dist(z) <= k * sum(costs)
    return sum(costs)


def bridge(r, t):
    # Time increases with decreasing r and increasing t, rt fixed.
    # Derivatives use time units in which -d log r / ds = 1.
    U, V = crossing(r), crossing(t)
    u, v = matvec(U, q), matvec(V, q)
    up = [-z for z in matvec(derivative(r), q)]
    vp = matvec(derivative(t), q)
    c = sum(mul(u, v))
    assert c == sum(mul(q, matvec(crossing(r * t), q)))
    w = [z / c for z in mul(u, v)]
    assert sum(w) == 1
    assert sum(mul(up, v)) + sum(mul(u, vp)) == 0

    def prediction(a):
        h = matvec(U, mul(q, a))
        return [x / y for x, y in zip(h, u)]

    def energy(g, b):
        return sum(v[i] * u[i ^ d] * (g[i] - g[i ^ d]) * (b[i] - b[i ^ d])
                   for i in states for d in bits) / (4 * c)

    h = matvec(U, mul(q, f))
    hp = [-z for z in matvec(derivative(r), mul(q, f))]
    g = prediction(f)
    # Quotient derivative of sum v h^2 / (c u), independent of edge enumeration.
    dnorm = sum(vp[i] * h[i]**2 / u[i] + 2*v[i]*g[i]*hp[i]
                - v[i]*g[i]**2 * up[i] for i in states) / c
    assert -dnorm == 2 * energy(g, g) > 0
    assert dnorm != dnorm - sum(vp[i] * h[i]**2 / u[i] for i in states) / c
    cost = sweep(w, g)
    # For one sign the Haar-density maximum is two, even on rare exteriors.
    assert cost <= 2 * energy(g, g)
    I = [[F(i == j) for i in states] for j in states]
    basis = [prediction(b) for b in I]
    gram = [[sum(mul(w, mul(a, b))) for a in basis] for b in basis]
    gi = inverse(gram)
    tr = sum(gi[i][j] * energy(basis[i], basis[j]) for i in states for j in states)
    # Full determinant: det G = const * r^8 * product(v_i / u_i).
    direct = 4 - sum(vp[i]/v[i] - up[i]/u[i] for i in states)/2
    assert tr == direct > 0
    return c


def adverse():
    for m in (100, 400, 900):
        b = 2*m + 1
        # a=e^{-sqrt m} is between 3^{-sqrt m} and 2^{-sqrt m}.
        k = {100: 10, 400: 20, 900: 30}[m]
        a = F(1, 3**k)
        tie = comb(2*m, m) * F(3, 16)**m
        assert tie <= F(3, 4)**m
        err = sum(comb(b, z)*3**(b-z) for z in range(m+1, b+1)) / F(4**b)
        assert err < a/2
        # Var >= a/4, and each conditional variance is at most tie/4.
        assert b * tie/a < F(1, 1000)
    for x in (F(0), F(1), F(1, 3), F(10**6-1, 10**6)):
        for k in (1, 9, 50):
            assert k*x**(2*k)*(1-x*x) <= 1-x**(2*k)
    for m in (4, 16, 64, 256):
        # Rational slower mode and overlap 2^{-m} at the initial reading.
        r = 1 - F(1, m*m)
        a = F(1, 2**m)
        late = (1-a)*F(1, 2)**(2*m) + a*r**(2*m)
        after = (1-a)*F(1, 2)**(4*m) + a*r**(4*m)
        assert after / late > F(1, 2)
        assert (1-a)*F(1, 2)**(2*m) + a*r**(2*m) < F(1, 8)


if __name__ == "__main__":
    resolvent()
    for r, t in [(F(1, 4), F(1, 16)), (F(2, 3), F(1, 5)), (F(1, 8), F(1, 8))]:
        assert bridge(r, t) == bridge(t, r)
    adverse()
    print("JK311 rational checks passed: resolvent, split orientation, Gram, ordered sweeps, rare signs")
