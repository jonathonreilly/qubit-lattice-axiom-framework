"""Exact controls for WT261. Run with Python 3. No sampling."""
from fractions import Fraction as F
from itertools import permutations, product


def mul(q, p):
    a, b, c, d = q
    w, x, y, z = p
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)


def inv(p):
    a, b, c, d = p
    return (a, -b, -c, -d)


def conj(g, p):
    return mul(mul(g, p), inv(g))


def compose(*xs):
    p = (1, 0, 0, 0)
    for x in xs:
        p = mul(p, x)
    return p


def tree():
    # Rational unit quaternions. The first three edges form an outward tree.
    x = (F(3, 5), F(4, 5), 0, 0)
    y = (F(5, 13), 0, F(12, 13), 0)
    z = (F(7, 25), 0, 0, F(24, 25))
    links = (y, z, x, mul(z, y))
    edges = ((0, 1), (1, 2), (0, 3), (3, 2))
    rot = (x, inv(x), mul(x, x), x)
    unit = (1, 0, 0, 0)
    axis = (0, 1, 0, 0)

    def paths(u):
        return (unit, u[0], mul(u[0], u[1]), u[2])

    g = paths(links)
    moves = [conj(inv(g[i]), r) for (i, _), r in zip(edges, rot)]
    new = tuple(map(mul, moves, links))
    for p, q in zip(g, paths(new)):
        assert conj(inv(p), axis) == conj(inv(q), axis)
    for (i, j), r, a, b in zip(edges, rot, links, new):
        assert compose(g[i], b, inv(g[j])) == compose(r, g[i], a, inv(g[j]))
    # Dropping transport changes the second tree axis.
    wrong = paths(tuple(map(mul, rot, links)))
    assert conj(inv(wrong[2]), axis) != conj(inv(g[2]), axis)
    for a in ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)):
        assert compose(axis, a, axis)[0] == 0
    assert compose(axis, (0, 0, 1, 0), (0, 0, 0, 1))[0] != 0


def projection():
    # On Z_3^4 solve the scalar Green equation by the number of nonzero axes.
    # A site at weight k has k inward and 2(4-k) outward neighbors.
    pts = list(product(range(3), repeat=4))
    g = [F(0)]
    for k in range(5):
        residual = (k == 0) - F(1, len(pts)) - k*(g[k]-g[k-1])
        if k < 4:
            g.append(g[k]-residual/(2*(4-k)))
        else:
            assert residual == 0

    def shift(x, i, s=1):
        return tuple((u+s*(i == j)) % 3 for j, u in enumerate(x))

    def green(x):
        return g[sum(t != 0 for t in x)]

    def edge(x, i):
        if i == 0:
            return green(x)-green(shift(x, 1, -1))
        if i == 1:
            return green(shift(x, 0, -1))-green(x)
        return F(0)

    def curl(x, i, j):
        return edge(x, i)+edge(shift(x, i), j)-edge(shift(x, j), i)-edge(x, j)

    norm2 = sum(curl(x, i, j)**2 for x in pts for i in range(4) for j in range(i+1, 4))
    local = curl(pts[0], 0, 1)
    assert norm2 == local == F(40, 81)   # harmonic mode removed
    assert 2*local-norm2 == local and -2*local-norm2 < 0
    assert local != F(1, 2)             # infinite-volume diagonal would be wrong
    # Compare two faces at separation one in direction 2. Compute
    # the two signed norms without using any off-diagonal formula.
    y = shift(pts[0], 2)
    cross = curl(y, 0, 1)
    assert cross != 0
    for sign in (-1, 1):
        sq = sum((curl(x, i, j)+sign*curl(shift(x, 2, -1), i, j))**2
                 for x in pts for i in range(4) for j in range(i+1, 4))
        assert sq == 2*local+2*sign*cross
        assert sq != 2*local


def colors():
    def orbit(v):
        for p in permutations(range(3)):
            invs = sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
            for a, b in product((-1, 1), repeat=2):
                signs = (a, b, a*b*(-1)**invs)
                yield tuple(signs[i]*v[p[i]] for i in range(3))

    x, y = (1, 2, -3), (2, 0, -4)
    xx, yy = list(orbit(x)), list(orbit(y))
    assert len(xx) == len(yy) == 24
    for i, j in product(range(3), repeat=2):
        coupled = sum(u[i]*v[j] for u, v in zip(xx, yy))
        separate = sum(u[i]*v[j] for u in xx for v in yy)
        assert separate == 0
        assert coupled == (i == j)*8*sum(a*b for a, b in zip(x, y))
        if i == j:
            assert coupled != 0


def winding():
    # Exact sign-cycle polynomial. Every proper edge subset has zero
    # nonempty contribution, yet the full cycle detects a winding sign.
    n = 7
    for twist in (1, -1):
        coeff = [0]*(n+1)
        for x in product((-1, 1), repeat=n):
            p = [1]
            for i in range(n):
                m = x[i]*x[i-1]*(twist if i == 0 else 1)
                p = [u+m*v for u, v in zip(p+[0], [0]+p)]
            coeff = [u+v for u, v in zip(coeff, p)]
        assert coeff == [2**n]+[0]*(n-1)+[twist*2**n]


def products():
    for a, b, c in product([F(i, 4) for i in range(-4, 5)], repeat=3):
        t = (a, b, c)
        one = sum((1-x*x)*(t[i-1]*t[i-2])**2 for i, x in enumerate(t))
        assert one <= 1-(a*b*c)**2 <= 2*(1-a*b*c) <= 2*sum(1-x for x in t)
    # Dropping the protecting factors at three zeros fails.
    assert 3*(1-0**2) > 2*(1-0**3)
    assert 3*3*3*F(1, 2)*F(1, 2)*F(1, 16) == F(27, 64)


def endpoint():
    def overlap(x):
        return (1+x*x)**2/((1+x)*(1+x**3))

    for x in (F(0), F(1, 10000), F(1, 4), F(9999, 10000), F(1)):
        assert 9*(1+x*x)**2-8*(1+x)*(1+x**3) == (1-4*x+x*x)**2
    assert overlap(F(0)) == overlap(F(1)) == 1
    assert overlap(F(1, 10000)) > F(999, 1000)
    assert overlap(F(9999, 10000)) > F(999, 1000)
    assert overlap(F(1, 4))**2 < F(8, 9) < overlap(F(1, 4))
    # A reversible bit of arbitrary stationary mass has trace 1+x^k.
    for pi in (F(1, 2), F(1, 10**40)):
        for x in (F(1, 10000), F(9999, 10000)):
            for k in range(1, 4):
                assert sum(y+(1-y)*x**k for y in (pi, 1-pi)) == 1+x**k


if __name__ == "__main__":
    for check in (tree, projection, colors, winding, products, endpoint):
        check()
        print("passed", check.__name__)
