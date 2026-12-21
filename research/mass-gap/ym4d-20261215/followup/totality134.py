"""WT134. Exact small self-tests, with deliberately altered identities."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial


def convolution(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, 0) + x * y
    return out


def fejer(n):
    g = {i: F(1, n) for i in range(n)}
    return convolution(g, {-k: x for k, x in g.items()})


def signed(n, coeff):
    out = {}
    for j, c in enumerate(coeff):
        size = n * 2**j
        for k, x in fejer(size).items():
            out[k] = out.get(k, 0) + c * size * x
    return out


def endpoints(a):
    return sum(a.values()), sum(v if k % 2 == 0 else -v for k, v in a.items())


def filter_tests():
    n = 12
    w = signed(n, (-2, 5, -2))
    assert all(w[k] == 1 for k in range(-n, n + 1))
    assert endpoints(w) == (0, 0)
    assert endpoints(signed(n, (-1, 2)))[0] != 0
    assert endpoints(signed(n - 1, (-2, 5, -2)))[1] != 0
    h = w
    for j in (2, 2, 4):
        h = convolution(h, fejer(j))
    assert all(h[k] == 1 for k in range(-7, 8))
    # Division by 2 sin^2(t) must leave a finite Laurent polynomial.
    d = max(h)
    q = {}
    for k in range(d, -d + 3, -1):
        q[k - 2] = 2 * q.get(k, 0) - q.get(k + 2, 0) - 2 * h[k]
    assert convolution(q, {-2: F(-1, 2), 0: 1, 2: F(-1, 2)}) == h


def positive_kernel():
    # Haar integration against 1-cos(2t) and the chord 2-2cos(t).
    for j in (3, 6, 12):
        f = fejer(j)
        h = convolution(convolution(f, f), f)
        g = convolution(h, {-2: F(-1, 2), 0: 1, 2: F(-1, 2)})
        z = g[0]
        moment = 2*(z-g[1])/z
        assert F(1, 10) < z*j**3 < 10
        assert 0 < moment*j*j < 20


def conditional_tests():
    # Two dependent three-valued coordinates, projecting each to affine degree.
    grid = list(product((-1, 0, 1), repeat=2))
    w = {(x, y): F(3)**(x*y + x) * F(2)**y for x, y in grid}

    def inner(f, g):
        return sum(w[u] * f[u] * g[u] for u in grid)

    def diff(f, g):
        return {u: f[u] - g[u] for u in grid}

    def size(f):
        return inner(f, f)

    def project(f, i, weighted=True):
        p = {}
        for u in grid:
            line = [v for v in grid if v[1-i] == u[1-i]]
            # Orthogonal complement annihilates 1 and x by second differences.
            z = {v: F(1 if v[i] else -2) / (w[v] if weighted else 1) for v in line}
            num = sum(z[v] * f[v] * (w[v] if weighted else 1) for v in line)
            den = sum(z[v]**2 * (w[v] if weighted else 1) for v in line)
            p[u] = f[u] - z[u] * num / den
        return p

    f = {(x, y): F(x*x*y*y + x*x - 2*y*y + x) for x, y in grid}
    a, b = project(f, 0), project(f, 1)
    for i, p in enumerate((a, b)):
        assert project(p, i) == p
        assert size(p) + size(diff(f, p)) == size(f)
        bad = project(f, i, False)
        assert inner(bad, diff(f, bad)) != 0
    assert project(a, 1) != project(b, 0)
    assert size(diff(project(a, 1), f)) <= 2 * (size(diff(a, f)) + size(diff(b, f)))


def quaternion_tests():
    def mul(a, b):
        r, x, y, z = a
        t, u, v, w = b
        return (r*t-x*u-y*v-z*w, r*u+x*t+y*w-z*v,
                r*v+y*t+z*u-x*w, r*w+z*t+x*v-y*u)

    a = (F(3, 5), F(4, 5), 0, 0)
    b = (F(1, 3), F(2, 3), F(2, 3), 0)
    inv = (b[0], *(-x for x in b[1:]))
    assert mul(a, b) != mul(b, a)
    target = 4*a[0]*b[0]
    assert 2*(mul(a, b)[0] + mul(a, inv)[0]) == target
    assert 4*mul(a, b)[0] != target
    # Haar moment (Tr U)^(2k) from integrating (2 cos t)^(2k) 2 sin^2(t).
    p = {0: 1}
    for k in range(1, 11):
        p = convolution(p, {-2: 1, 0: 2, 2: 1})
        pairs = factorial(2*k) // (2**k * factorial(k))
        assert p[0] - p[2] == F(2**k * pairs, factorial(k+1))
        assert F(pairs, factorial(k+1)) <= 2**k


def common_basis():
    # The maximum determinant pivot matters even in a two-dimensional space.
    cols = ((1, 0), (0, 1), (2, 3), (4, -1), (2, 2))

    def det(a, b):
        return a[0]*b[1] - a[1]*b[0]

    a, b = max(combinations(cols, 2), key=lambda pair: abs(det(*pair)))
    for v in cols:
        x = F(det(v, b), det(a, b))
        y = F(det(a, v), det(a, b))
        assert max(abs(x), abs(y)) <= 1
        assert tuple(x*i + y*j for i, j in zip(a, b)) == v
    assert max(abs(det(v, cols[1])) for v in cols) > 1


def losses():
    m, b = 100, 10**6
    def cost(e):
        return (b + e) * (F(1, b) + e) - 1
    assert cost(F(1, m*b)) < F(3, m)
    assert cost(F(1, m)) > 1


if __name__ == "__main__":
    filter_tests()
    positive_kernel()
    conditional_tests()
    quaternion_tests()
    common_basis()
    losses()
    print("WT134 exact finite filter, projection, SU(2), common basis and unequal-loss tests passed")
