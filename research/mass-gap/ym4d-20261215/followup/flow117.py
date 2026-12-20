"""Finite FL117 checks. Exact signed paths, crossings, clock and adverse cases."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def step(x, i):
    return tuple(a + (j == i) for j, a in enumerate(x))


def chain(word):
    edges = Counter()
    x = (0, 0, 0)
    for i in word:
        edges[x, i] += 1
        x = step(x, i)
    return edges, x


def flow(r, i, side):
    a, b = [k for k in range(3) if k != i]
    edges = Counter()
    for j, k in product(range(r), repeat=2):
        path = []
        for h in range(1, r):
            path.append(i)
            for d, t in ((a, j), (b, k)):
                if h*t//(r-1) != (h-1)*t//(r-1):
                    path.append(d)
        out, endpoint = chain(path)
        tgt = list(endpoint)
        tgt[i] = side * (r - 1)
        tree = [d for d in (2, 1, 0) for _ in range(tgt[d])]
        ext = tree + [i] * ((1-side) * (r-1))
        ref, endpoint2 = chain(ext)
        assert endpoint2 == endpoint
        edges.update(out)
        edges.subtract(ref)
        edges.update(chain(tree)[0])
        squares = set()
        delta = Counter()
        origin = (0, 0, 0)
        for l, d in enumerate(ext):
            p = path.index(d, l)
            for t in range(p, l, -1):
                u = path[t-1]
                xyz = origin
                for e in path[l:t-1]:
                    xyz = step(xyz, e)
                sq = xyz, min(u, d), max(u, d)
                assert sq not in squares
                squares.add(sq)
                delta[xyz,u] += 1
                delta[step(xyz,u),d] += 1
                delta[xyz,d] -= 1
                delta[step(xyz,d),u] -= 1
                path[t], path[t-1] = path[t-1], path[t]
            origin = step(origin, d)
        out.subtract(ref)
        assert path == ext and delta == out and len(squares) <= 3*r*r
    div = Counter()
    for (x, d), count in edges.items():
        div[x] -= count
        div[step(x, d)] += count
    div[0,0,0] += r*r
    assert div == Counter(x for x in product(range(r),repeat=3)
                          if x[i] == side*(r-1))
    assert sum(v*v for v in edges.values()) <= 100*r**4


for r in (2, 4, 8):
    for i, side in product(range(3),range(2)):
        flow(r,i,side)
    n = r
    assert r*r*n*n == r**4
    assert F(1,r) / (r*r*n) == F(1,r**4)


def mul(x, y):
    a,b,c,d = x
    e,f,g,h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def add(*vectors):
    return tuple(map(sum,zip(*vectors)))


def neg(x):
    return tuple(-v for v in x)


def conj(x):
    return x[:1] + neg(x[1:])


n = (F(1,2),)*4
cl, cr, al, ar = (0,1,2,3), (0,2,0,1), (0,3,1,0), (0,1,-2,1)
s, t = mul(n,cl), mul(n,cr)
# Differentiate c_l(t) U(t+1) c_r(t)* U(t)* at (1,n,1,n).
p = add(cl, mul(t,conj(n)), mul(mul(n,conj(cr)),conj(n)),mul(n,conj(s)))
p_edge = mul(p,n)
assert p_edge == add(mul(cl,n),t,neg(s),neg(mul(n,cr)))
bl, br = add(al,neg(cl)), add(ar,neg(cr))
corrected = add(t,neg(s),mul(al,n),neg(mul(n,ar)))
rhs = add(p_edge,mul(bl,n),neg(mul(n,br)))
assert corrected == rhs and add(t,neg(s)) != rhs
assert corrected != add(p_edge,mul(bl,n),neg(mul(br,n)))
print("FL117 signed fillings, flow divergence, clock and mixed signs pass")
