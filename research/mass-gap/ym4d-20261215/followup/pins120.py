"""PS120. Local geometry, perturbed paths and projection controls. Python 3."""
from fractions import Fraction as Q
from itertools import combinations
from math import sin, cos, sqrt, pi
from random import Random


def add(*vs):
    return tuple(map(sum, zip(*vs)))


def mul(c, v):
    return tuple(c * x for x in v)


def dot(v, w):
    return sum(x * y for x, y in zip(v, w))


def norm(v):
    return sqrt(dot(v, v))


def unit(v):
    return mul(1 / norm(v), v)


def conj(v):
    return (v[0],) + mul(-1, v[1:])


def cross(v, w):
    a, b, c = v[-3:]
    d, e, f = w[-3:]
    return (0, b*f-c*e, c*d-a*f, a*e-b*d)


def prod(*qs):
    p = (1, 0, 0, 0)
    for q in qs:
        p = (p[0]*q[0] - dot(p[1:], q[1:]),) + add(
            mul(p[0], q[1:]), mul(q[0], p[1:]), cross(p, q)[1:])
    return p


def expq(t, v):
    n = norm(v)
    return (cos(t*n),) + mul(sin(t*n)/n if n else t, v[1:])


one = (1, 0, 0, 0)
axes = [tuple(int(i == j) for i in range(4)) for j in range(4)]
arms = [mul(sign, a) for a in axes[1:] for sign in (1, -1)]
lam = Q(1, 12)
# 2/sqrt(10) - 44/144 - 2*(sqrt(10)-3) = 6 - 44/144 - 18/sqrt(10)
assert 10 * (6 - 44*lam**2 - Q(2,1000))**2 > 18**2
assert 10 * (6 - 22*lam**2)**2 < 19**2  # one row gives no such certificate

# Enumerate actual oriented faces in a non-wrapping patch. Time is coordinate 0.
o = (0, 0, 0, 0)
T = {(o, 0)} | {(a, 0) for a in arms}
Y = {}
for t in (0, 1):
    for a in arms:
        i = next(j for j in (1, 2, 3) if a[j])
        Y[a,t] = ((add(mul(t, one), a if a[i] < 0 else o), i), a[i])
Yset = {e for e, sign in Y.values()}
assert len(T) == 7 and len(Yset) == 12
faces = set()
for p, i in T | Yset:
    for j in range(4):
        if i != j:
            for q in (p, add(p, mul(-1, axes[j]))):
                faces.add((q, min(i,j), max(i,j)))


def boundary(f):
    p, i, j = f
    return (((p,i), 1), ((add(p,axes[i]),j), 1),
            ((add(p,axes[j]),i), -1), ((p,j), -1))


edges = {f: {e for e, sign in boundary(f)} for f in faces}
K = {f for f in faces if not edges[f] & T}
assert len(K) == 36 and len(faces-K) == 36
assert {len(edges[f] & T) for f in faces if edges[f] & Yset and f not in K} == {2}
assert all(sum(len(edges[f] & Yset) for f in faces if e in edges[f]) == 11
           for e in Yset)
assert all(len(edges[f] & Yset) <= 2 for f in faces)


def loop(f, field):
    return prod(*(field[e] if s > 0 else conj(field[e]) for e,s in boundary(f)))[0]


def aset(field, a, t, value):
    e, sign = Y[a,t]
    field[e] = value if sign > 0 else conj(value)


def aget(field, a, t):
    e, sign = Y[a,t]
    return field[e] if sign > 0 else conj(field[e])


def pin_trial(seed, scale):
    rng = Random(seed)

    def vec():
        return (0,) + tuple(rng.uniform(-1, 1) for _ in range(3))

    field = {}
    for e in sorted(set.union(*edges.values())):
        p, i = e
        if i:
            base, step = one, scale  # both spatial rows move
        elif p[0] == 0 and e not in T:
            base, step = unit(p), scale  # shell time pins move as well
        else:
            base, step = one, 2.2  # remaining exterior times are arbitrary
        field[e] = prod(expq(step, vec()), base)

    def rotate(d, t):
        data = field.copy()
        for a, j in Y:
            aset(data, a, j, prod(expq(t,d[a]), aget(field,a,j)))
        return data

    # Compute the five unrotated spokes by reading their four linear coefficients.
    raw = {}
    for a in arms:
        e = (a, 0)
        local = sorted(f for f in faces-K if e in edges[f] and not edges[f] & Yset)
        assert len(local) == 5
        raw[a] = tuple(sum(loop(f, {**field, e:q}) for f in local) for q in axes)

    defH = lambda data: {a: prod(aget(data,a,0), raw[a], conj(aget(data,a,1)))
                         for a in arms}
    H = defH(field)
    assert all(norm(add(H[a], mul(-(1+2*sqrt(2)), a))) < 30*scale+1e-12 for a in arms)

    def total(data, u, verify=False):
        h = defH(data)
        M = sum(norm(add(u, h[a])) for a in arms)
        val = M + sum(loop(f, data) for f in sorted(K))
        if verify:
            opt = data.copy()
            opt[o,0] = u
            for a in arms:
                opt[a,0] = prod(conj(aget(data,a,0)), unit(add(u,h[a])), aget(data,a,1))
            assert abs(val - sum(loop(f, opt) for f in sorted(faces))) < 2e-12
        return val

    def pole(u):
        for j in range(250):
            u = unit(add(*(unit(add(u,H[a])) for a in arms)))
        return u

    up, um = pole(one), pole(mul(-1,one))

    def dirs(v):
        return {a: cross(a,v) for a in arms}

    def derivative(v,u):
        d = dirs(v)
        motion = {}
        for (a,t), (e,sign) in Y.items():
            deriv = prod(d[a], aget(field,a,t))
            motion[e] = deriv if sign > 0 else conj(deriv)
        val = sum(loop(f,{**field,e:motion[e]})
                  for f in sorted(K) for e in sorted(edges[f] & Yset))
        for a in arms:
            hdot = add(prod(d[a],H[a]), mul(-1,prod(H[a],d[a])))
            val += dot(unit(add(u,H[a])),hdot)
        return val

    def linear(u):
        return (0,) + tuple(derivative(v,u) for v in axes[1:])

    L, R = linear(up), linear(um)
    v = unit(cross(L,R)) if scale else unit(cross(L, axes[1]))
    assert max(abs(dot(L,v)),abs(dot(R,v))) < 1e-9
    d = dirs(v)
    assert abs(2*sum(dot(w,w) for w in d.values())-8) < 1e-12
    plus, minus = total(field,up,True), total(field,um,True)
    for j in range(1,64):
        t = pi*j/64
        w = cos(t/2)**2
        u = unit(add(mul(w,up),mul(1-w,um),mul(sin(t),v)))
        actual = total(rotate(d,float(lam)*sin(t)),u,j in (1,27,32,63))
        assert actual > w*plus + (1-w)*minus + .002*sin(t)**2
    if not scale:
        # Reversing the upper rotation cancels the two forces.
        B = 1+2*sqrt(2)
        lower = upper = 0
        for a in arms:
            x = unit(add(v,mul(B,a)))
            lower += prod(d[a],x,conj(v))[0]
            upper -= prod(x,d[a],conj(v))[0]
        assert abs(lower-upper) < 1e-12 and lower+upper >= 24/sqrt(10)
        assert total(field,v) < min(plus,minus)  # holding the rows fixed fails
    else:
        assert abs(plus-minus)>1e-9  # actual perturbation removes the tie


for seed in (2,7,23):
    for scale in (0,1e-4,1e-3):
        pin_trial(seed, scale)

# Noncommuting conditional means on two positively correlated signs.
wts = (100000,1,1,100000)
initial = (-1,0,0,1)


def project(g,j):
    return tuple(Q(sum(wts[t]*g[t] for t in (i,i^j)),wts[i]+wts[i^j])
                 for i in range(4))


def n2(g):
    return sum(w*x*x for w,x in zip(wts,g))


g = initial
a = 0
for j in [1,2]*20:
    a += n2(add(initial,mul(-1,project(initial,j))))
    g = project(g,j)
    loss = n2(initial)-n2(g)
    displacement = n2(add(initial,mul(-1,g)))
    assert (loss+displacement)**2 <= 4*a*loss
    assert displacement <= a and loss <= 4*a
assert loss > Q(39,10)*a and project(g,1) != g
print("PS120 incidence, force signs, lifted pin paths and projection costs pass")
