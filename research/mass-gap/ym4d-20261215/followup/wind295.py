"""TW295. Exact tests of cancellation and finite quaternion diagnostics.
Run with python3 wind295.py. No field sampling or estimate of a physical gap.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, cos, sin, pi, sqrt


def mul(x, y):
    a, b, c, d = x
    p, q, r, s = y
    z = (a*p-b*q-c*r-d*s, a*q+b*p+c*s-d*r,
            a*r-b*s+c*p+d*q, a*s+b*r-c*q+d*p)
    h = sqrt(sum(x*x for x in z))
    return tuple(x/h for x in z)


def inv(x):
    return x[0], -x[1], -x[2], -x[3]


def dist(x, y):
    return sum((a-b)**2 for a, b in zip(x, y))


one = (1., 0., 0., 0.)
minus = (-1., 0., 0., 0.)


def unit(j):
    x = (1., sin(1+j), cos(.7*j), sin(.31*j+2))
    k = sqrt(sum(y*y for y in x))
    return tuple(y/k for y in x)


def tube(a, b, t):
    vertices = list(product(range(t+1), range(a), range(b)))
    nbr = {(v, j): tuple(x+(k == j) for k, x in enumerate(v))
           for v in vertices for j in range(3) if v[j] < (t, a-1, b-1)[j]}
    edges = [(v, w) for (v, j), w in nbr.items()]
    field = {e: unit(i+1) for i, e in enumerate(edges)}
    axis = [(cos(pi*l/t), 0., sin(pi*l/t), 0.) for l in range(t+1)]

    def read(f, v, w):
        return f[v, w] if (v, w) in f else inv(f[w, v])

    def walk(f, path):
        u = one
        for v, w in zip(path, path[1:]):
            u = mul(u, read(f, v, w))
        return u

    faces = []
    for v in vertices:
        for i in range(3):
            for j in range(i+1, 3):
                if (v, i) in nbr and (v, j) in nbr:
                    x, y = nbr[v, i], nbr[v, j]
                    faces.append([v, x, nbr[x, j], y, v])

    def frames(f, j):
        root = (0, j, 0)
        g = {}
        for v in vertices:
            l, x, y = v
            path = [root]+[(i, j, 0) for i in range(1, l+1)]
            path += [(l, j, i) for i in range(1, y+1)]
            h = 1 if x >= j else -1
            path += [(l, i, y) for i in range(j+h, x+h, h)]
            g[v] = walk(f, path)
        c = [mul(mul(g[v], f[v, w]), inv(g[w])) for v, w in edges]
        return g, c

    def rotate(f, j):
        g, c = frames(f, j)
        h = {v: mul(mul(inv(g[v]), axis[v[0]]), g[v]) for v in vertices}
        q = {(v, w): mul(mul(h[v], f[v, w]), inv(h[w])) for v, w in edges}
        gg, cc = frames(q, j)
        for v in vertices:
            assert dist(gg[v], mul(inv(axis[v[0]]), g[v])) < 1e-20
        assert max(dist(x, y) for x, y in zip(c, cc)) < 1e-20
        for v in vertices:
            if v[0] != 0:
                continue
            path = [(l, v[1], v[2]) for l in range(t+1)]
            assert dist(walk(q, path), mul(minus, walk(f, path))) < 1e-20
        return q

    def cost(f, j):
        return sum(dist(x, one) for x in frames(f, j)[1])

    j = min(range(a), key=lambda k: cost(field, k))
    d = max(a, b)
    for f in (field, {e: one for e in edges}):
        h = sum(dist(one, walk(f, p))/2 for p in faces)
        assert cost(f, j) <= 4*d*d*h + 1e-14
        q = rotate(f, j)
        assert sum(dist(f[e], q[e]) for e in edges) <= 32*d*d*h+2*pi*pi*a*b/t
        for k in range(a):
            assert abs(cost(f, k)-cost(q, k)) < 1e-8
        for _ in range(2*t-1):
            q = rotate(q, j)
        assert max(dist(f[e], q[e]) for e in edges) < 1e-18


def tail(n, r, p):
    return sum(comb(n, i)*p**i*(1-p)**(n-i) for i in range(r+1))


def words():
    weights = [5, 2, 4, 1, 3, 2]
    z = sum(weights)
    mu = [Q(x, z) for x in weights]
    sigma = [min(x, mu[(j+1) % 6])/2 for j, x in enumerate(mu)]
    paired = [x+sigma[j-1] for j, x in enumerate(sigma)]
    rest = [x-y for x, y in zip(mu, paired)]
    assert min(rest) >= 0 and sum(paired)+sum(rest) == 1
    sign = [(-1)**j for j in range(6)]
    assert sum(x*y for x, y in zip(paired, sign)) == 0
    assert abs(sum(x*y for x, y in zip(mu, sign))) <= sum(rest)
    # A signed sum with no fixed odd position, every word misses one.
    n, r = 4, 1
    full = 0
    truncated = 0
    for idx in product(range(6), repeat=n):
        s = [sign[i] for i in idx]
        value = sum((j-2)*s[j] for j in range(n))*s[0]*s[1]*s[2]*s[3]
        weight = 1
        for i in idx:
            weight *= mu[i]
        full += weight*value
        sub = 0
        for omit in range(-1, n):
            prob = 1
            for j, i in enumerate(idx):
                prob *= paired[i] if j == omit else rest[i]
            sub += prob
        truncated += sub*value
        assert sub <= weight*tail(n, r, min(x/y for x, y in zip(paired, mu)))
    assert full == truncated and full != 0
    p = Q(1, 4)
    assert (1-p)**n < 1  # same sign reused four times gives 1
    assert tail(100, 60, 1-(1-p)**2) > Q(99, 100)


for shape in [(1, 1, 2), (2, 3, 4), (4, 2, 5), (3, 3, 3)]:
    tube(*shape)
words()
print("TW295 comb frames, strip costs, cyclic signs and exact paired truncation passed")
