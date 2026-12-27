"""EC225 diagnostics. Python 3, standard library. No Monte Carlo."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, log, isclose

def add(*vs):
    return tuple(map(sum, zip(*vs)))

def neg(v):
    return tuple(-x for x in v)

def face(o, a, b):
    return frozenset([o, add(o, a), add(o, b), add(o, a, b)])

def geometry():
    o = (0, 0, 0, 0)
    i, j, k, t = [tuple(int(a == b) for b in range(4)) for a in range(4)]
    center = {face(o, i, t)}
    detours = Counter()
    for u in (j, neg(j), k, neg(k)):
        for p, a, b, n in [(o, i, u, neg(t)), (t, i, u, t),
                           (u, i, t, u), (o, u, t, neg(i)), (i, u, t, i)]:
            f = face(p, a, b)
            assert f not in center
            center.add(f)
            detours.update([face(add(p, n), a, b), face(p, a, n),
                            face(add(p, b), a, n), face(p, b, n),
                            face(add(p, a), b, n)])
    assert len(center) == 21 and center.isdisjoint(detours)
    assert Counter(detours.values()) == {1: 84, 4: 4}
    all_faces = center.union(detours)
    assert len(all_faces) == 109
    assert len({frozenset(tuple(x % 8 for x in p) for p in face_set)
                for face_set in all_faces}) == 109
    for cs in zip(*set.union(*(set(f) for f in all_faces))):
        assert max(cs)-min(cs) <= 4

def margin(ks):
    a = sum(F(9, 8*(1+k)) for k in ks)
    b = sum(F(9, 8*(4-k)) for k in ks)
    return (1+a)*(1+b)

geometry()
for r, a, b, c, d, e in product(range(12), *([range(1,3)]*5)):
    shifts = [(4, 4+a, b), (4-c, 4+a-c, -c),
              (-4, -4+a, d), (-4-e, -4+a-e, -e)]
    ks = [sum((r+x) % 12 < r for x in triple) for triple in shifts]
    assert 0 in ks or 3 in ks
    assert all(x % 12 for triple in shifts for x in triple)
values = [margin(ks) for ks in product(range(4), repeat=4) if 0 in ks or 3 in ks]
assert min(values) == F(4697, 512) > (1+F(101, 50))**2
assert margin([1]*4) < 9
assert 2*F(201, 200) < F(101, 50)
assert F(201, 200)/(2*F(201, 200)-1) == F(201, 202)

# Marginals, conditional tilt, and entropy decrement for small positive channels.
def phi(t, u):
    return t*log(t/u)-t+u if t else u

for strength in (.1, .5, 2., 4.):
    xs, zs = [-1., 0., .8], [-.5, .6, 1.]
    ij = list(product(range(3), repeat=2))
    p = {(i,j):(i+1)*(j+2)*exp(strength*xs[i]*zs[j]) for i,j in ij}
    p = {k:v/sum(p.values()) for k,v in p.items()}
    mu = [sum(p[i,j] for j in range(3)) for i in range(3)]
    nu = [sum(p[i,j] for i in range(3)) for j in range(3)]
    for i,j in ij:
        inv = sum(p[a,b]*exp(-strength*(xs[i]-xs[a])*(zs[j]-zs[b])) for a,b in ij)
        assert isclose(inv*p[i,j], mu[i]*nu[j], rel_tol=1e-12)
    for raw in ([1.,0.,0.], [1., 1.1, .8], [.01, 7., 2.]):
        f = [v/sum(a*b for a,b in zip(raw, mu)) for v in raw]
        g = [sum(p[i,j]*f[i] for i in range(3))/nu[j] for j in range(3)]
        D = sum(p[i,j]*phi(f[i], g[j]) for i,j in ij)
        H = sum(p[i,j]*(phi(f[i],1)-phi(g[j],1)) for i,j in ij)
        assert isclose(D, H, abs_tol=1e-12)
        assert D >= sum(p[i,j]*(f[i]**.5-g[j]**.5)**2 for i,j in ij)-1e-12
print("EC225 passed. 109 distinct faces. Minimum product", min(values))
