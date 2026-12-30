"""HA296. Exact finite controls for the group algebra and submeasure only."""
from itertools import product
from math import gcd

# A signed integer tuple denotes the unit quaternion in this direction.
one, i, j, k = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))


def inv(q):
    a, b, c, d = q
    return a, -b, -c, -d


def mul(*args):
    a, b, c, d = one
    for w, x, y, z in args:
        u = (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
             a*y+c*w+d*x-b*z, a*z+d*w+b*y-c*x)
        div = gcd(*u)
        a, b, c, d = (v // div for v in u)
    return a, b, c, d


def adj(q):
    """Trace from conjugating the imaginary basis by q in O."""
    return sum(mul(q, v, inv(q))[n] for n, v in enumerate((i, j, k), 1))


O = [a for a in product((-1, 0, 1), repeat=4) if sum(x*x for x in a) in (1, 2, 4)]
Q = [a for a in O if sum(x*x for x in a) == 1]
assert len(O) == 48 and len(Q) == 8
assert all(mul(a, b) in O for a, b in product(O, repeat=2))
for g in O:
    assert adj(g)*sum(x*x for x in g) == 4*g[0]**2 - sum(x*x for x in g)
    assert sum(adj(mul(q, g)) for q in Q) == 0
    # A repeated fundamental character keeps a singlet.
    assert sum(4*mul(q, g)[0]**2 for q in Q) == 8*sum(x*x for x in g)


def half(q):
    if q == one:
        return one
    if q[0] == -1:
        return i
    return (1,) + q[1:]


assert all(mul(half(q), half(q)) == q for q in Q)
minus = mul(i, i)
assert mul(half(i), half(j)) != half(mul(i, j))

# Tree o->m->u->v, m->w. The second path uses the chord w->v.
edges = ("om", "mu", "uv", "mw", "wv", "uE", "vF", "FE", "Eo")
level = dict(o=0, m=1, u=2, v=2, w=1)


def frame(x):
    a, b, c, d = (x[e] for e in edges[:4])
    return dict(o=one, m=a, u=mul(a, b), v=mul(a, b, c), w=mul(a, d))


def transform(x, q):
    G = frame(x)
    ds = (one, half(q), q)
    h = {v: mul(inv(G[v]), ds[level[v]], G[v]) for v in G}
    y = dict(x)
    for e in edges[:5]:
        y[e] = mul(h[e[0]], x[e], inv(h[e[1]]))
    assert all(frame(y)[v] == mul(inv(ds[level[v]]), G[v]) for v in G)
    return y


def cut(x, q, omit=False):
    G = frame(x)
    y = dict(x)
    for e in ("uE", "vF"):
        g = one if omit else G[e[0]]
        y[e] = mul(inv(g), inv(q), g, x[e])
    return y


def paths(x):
    return tuple(mul(*(x[e] for e in line.split()))
                 for line in ("om mu uE Eo", "om mw wv vF FE Eo"))


def singlet(x):
    return mul(inv(x["uE"]), x["uv"], x["vF"], x["FE"])


miss = False
for a in O:
    x = dict(zip(edges, (a, i, (1, 1, 0, 0), j, one, k, i, j, a)))
    for q in Q:
        y = transform(x, q)
        assert paths(y) == paths(cut(x, q))
        assert singlet(y) == singlet(x)
        miss |= singlet(cut(x, q, True)) != singlet(x)
        for r in Q:
            assert paths(cut(y, r)) == paths(cut(x, mul(q, r)))
            assert paths(transform(y, r)) == paths(cut(x, mul(q, r)))
    for n in range(2):
        assert sum(adj(paths(transform(x, q))[n]) for q in Q) == 0
assert miss

# O^2 stores the middle and terminal tree coordinates. Count the
# pushforward by forward enumeration and compare inverse fibers.
D = [(mul(half(q), h), mul(q, end))
     for q in Q for h, end in ((one, one), (i, minus))]
X = list(product(O, repeat=2))


def act(d, x):
    return mul(inv(d[0]), x[0]), mul(inv(d[1]), x[1])


def back(d, y):
    return mul(d[0], y[0]), mul(d[1], y[1])


w = {x: 1 + (13*n + n//9) % 31 for n, x in enumerate(X)}
b = {x: min(w[act(d, x)] for d in D) for x in X}
sigma = dict.fromkeys(X, 0)
wrong = dict.fromkeys(X, 0)
for x in X:
    for d in D:
        y = act(d, x)
        assert back(d, y) == x
        sigma[y] += b[x]
        wrong[y] += w[x]
den = len(D)
assert sum(sigma.values()) == den*sum(b.values())
for y in X:
    assert den*min(b[back(d, y)] for d in D) <= sigma[y] <= den*w[y]
assert sum(sigma[y]*adj(y[1]) for y in X) == 0
assert any(wrong[y] > den*w[y] for y in X)
print("HA296 exact finite controls: transported cuts, singlet and submeasure")
