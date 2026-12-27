"""Exact finite controls for the spatial covariant heat argument. No sampling."""
from fractions import Fraction as F
from itertools import product
from math import prod

zero = (0, 0, 0, 0)
one = (1, 0, 0, 0)
axes = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sc(c, x):
    return tuple(c * a for a in x)


def sub(x, y):
    return add(x, sc(-1, y))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def sq(x):
    return dot(x, x)


def bar(x):
    return (x[0], -x[1], -x[2], -x[3])


def mul(q, r):
    a, b, c, d = q
    x, y, z, w = r
    return (a*x-b*y-c*z-d*w, a*y+b*x+c*w-d*z,
            a*z-b*w+c*x+d*y, a*w+b*z-c*y+d*x)


def hol(edges):
    q = one
    for edge in edges:
        q = mul(q, edge)
    return q


def act(q, f, adj):
    z = mul(q, f)
    return mul(z, bar(q)) if adj else z


def diff(q, dq, f, adj):
    if not adj:
        return mul(dq, f)
    return add(mul(mul(dq, f), bar(q)), mul(mul(q, f), bar(dq)))


def orient(q, sign):
    return q if sign == 1 else bar(q)


raw = [sc(F(1, 5), x) for x in
       [(3, 4, 0, 0), (4, 0, 3, 0), (-3, 0, 0, 4), (0, 3, 4, 0)]]
assert all(sq(q) == 1 for q in raw)
tests = [(0, 2, 1, -1), (0, 3, -4, 2), (0, -1, 3, 2), (0, 1, 1, 4)]
bad_orientation = bad_sign = bad_remainder = False
for signs in product((-1, 1), repeat=4):
    path = [orient(q, s) for q, s in zip(raw, signs)]
    prefix = [hol(path[:i]) for i in range(5)]
    q = prefix[-1]
    x = sub(q, sc(q[0], one))
    for adj in (False, True):
        # Differentiate each stored link independently in three left-frame axes.
        direct = planted = 0
        for i, e in enumerate(raw):
            for axis in axes:
                de = orient(mul(axis, e), signs[i])
                dh = -hol(path[:i] + [de] + path[i+1:])[0]
                dform = -2*dot(tests[i], diff(path[i], de, tests[(i+1) % 4], adj))
                direct += dh*dform
                planted += signs[i]*dh*dform
        z = [act(p, tests[i % 4], adj) for i, p in enumerate(prefix)]
        y = [sub(z[i+1], z[i]) for i in range(4)]
        if adj:
            leading = 8*q[0]*(sq(x)*sq(z[0]) - dot(x, z[0])**2)
        else:
            leading = 2*sq(x)*sq(z[0])
        err = -2*sum(dot(y[i], diff(one, x, y[j], adj))
                     for j in range(4) for i in range(j))
        assert direct == leading + err
        assert err**2 <= (6 if adj else 3)**2 * sq(x) * sum(map(sq, y))**2
        bad_orientation |= direct != planted
        bad_sign |= direct != -leading + err
        bad_remainder |= direct != leading
assert bad_orientation and bad_sign and bad_remainder
print('Plaquette current, both representations and all link orientations: exact')

# Weighted graph identities. Test arbitrary sections before specializing to eigenvectors.
for adj in (False, True):
    def form(f, g):
        return sum(dot(sub(f[i], act(q, f[(i+1) % 4], adj)),
                       sub(g[i], act(q, g[(i+1) % 4], adj)))
                   + i*dot(f[i], g[i]) for i, q in enumerate(raw))

    def weighted(a):
        return [sc(c, v) for c, v in zip(a, tests)]

    def edge_error(a):
        return sum((a[i]-a[(i+1) % 4])**2 *
                   dot(tests[i], act(q, tests[(i+1) % 4], adj))
                   for i, q in enumerate(raw))

    u = [1, F(3, 5), 0, F(4, 5)]
    v = [0, F(4, 5), 1, F(3, 5)]
    assert all(x*x+y*y == 1 for x, y in zip(u, v))
    delta = sum(form(weighted(a), weighted(a)) for a in (u, v)) - form(tests, tests)
    assert delta == edge_error(u)+edge_error(v) != 0
    assert delta != (edge_error(u)+edge_error(v))/2
    g = [0, 2, 5, 1]
    rem = form(weighted(g), weighted(g)) - form(weighted([x*x for x in g]), tests)
    assert rem == edge_error(g) != 0
print('Partition and weighted energy identities with boundary terms: exact')

# The relative interval comparison is tested by direct enumeration of three outcomes.
def tail(rows, k):
    return sum(prod(row[j] for row, j in zip(rows, outcomes))
               for outcomes in product(range(3), repeat=len(rows))
               if 0 not in outcomes and outcomes.count(1) >= k)


delta = F(1, 5)
for n in range(1, 7):
    p = [F(i+1, n+1) for i in range(n)]
    q = [delta*x + F((-1)**i, 20*(n+1)) for i, x in enumerate(p)]
    rows = [(x-y, y, 1-x) for x, y in zip(p, q)]
    eps = sum(max(0, y-delta*x) for x, y in zip(p, q))
    for k in range(1, n+1):
        assert tail(rows, k) <= delta**k + eps
# Omitting the exterior error, or replacing one common draw by independent copies, fails.
assert tail([(F(1, 2), F(1, 2), 0)], 1) > delta
assert tail([(1-delta, delta, 0)]*4, 4) == delta**4 < delta
print('Competing-box count and planted failures: exact')

# One edge has two r-dimensional endpoints and a purely off-diagonal derivative.
# On just r selected directions its compression may be a nonzero scalar.
for r in (2, 3):
    a, b = F(3, 5), F(4, 5)
    basis = [tuple(int(i == j) for j in range(2*r)) for i in range(2*r)]
    vectors = [add(sc(a, basis[i]), sc(b, basis[r+i])) for i in range(r)]
    vectors.append(add(sc(-b, basis[0]), sc(a, basis[r])))
    assert all(dot(v, u) == int(i == j) for i, v in enumerate(vectors)
               for j, u in enumerate(vectors))
    mat = [[dot(u, v[r:]+v[:r]) for u in vectors] for v in vectors]
    scalar = mat[0][0]
    assert scalar != 0 and all(mat[i][j] == (i == j)*scalar
                               for i in range(r) for j in range(r))
    witness = add(sc(b, vectors[0]), sc(a, vectors[-1]))
    assert sq(witness) == 1 and not any(witness[:r])
    assert dot(witness, witness[r:]+witness[:r]) == 0
    assert sum((mat[i][j]-(i == j)*scalar)**2
               for i in range(r+1) for j in range(r+1)) >= scalar**2
    # Only indices 0 and r mix. Check the Taylor coefficient against the determinant.
    gap = F(1, 17)
    second = -2*mat[0][r]**2/gap
    determinant_coeff = -gap*second/2-mat[0][r]**2
    assert determinant_coeff == 0 and gap*second/2-mat[0][r]**2 != 0
    assert second + 2*mat[r][0]**2/gap == 0
print('Endpoint rank threshold and eigenvalue curvature sign: exact')

# Complex bilinear two-state compression. Real and imaginary parts are rational pairs.
def cmul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def bilin(v, w):
    f, g = v
    h, j = w
    return dot(f, h)-dot(g, j), dot(f, j)+dot(g, h)


def cross(axis, v):
    return tuple((0,) + mul(axis, x)[1:] for x in v)


def bilinear_main(z, x, axis):
    return sub(sc(dot(axis, x), bilin(z, z)),
               cmul(bilin(z, (x, zero)), bilin(z, (axis, zero))))


isotropic = (axes[0], axes[1])
assert bilin(isotropic, isotropic) == (0, 0)
assert all(bilinear_main(isotropic, axes[2], d) == (0, 0) for d in axes)
for z in (isotropic, (axes[1], zero), (tests[2], tests[3])):
    assert any(bilinear_main(z, x, d) != (0, 0) for d in axes for x in axes[:2])
for signs in product((-1, 1), repeat=4):
    path = [orient(q, s) for q, s in zip(raw, signs)]
    prefix = [hol(path[:i]) for i in range(5)]
    q = prefix[-1]
    x = sub(q, sc(q[0], one))
    vertex = [(tests[i], tests[(i+1) % 4]) for i in range(4)]
    transported = [tuple(act(p, v, True) for v in vertex[i % 4])
                   for i, p in enumerate(prefix)]
    inc = [tuple(sub(u, v) for u, v in zip(transported[i+1], transported[i]))
           for i in range(4)]
    for axis in axes:
        direct = (0, 0)
        for i, edge in enumerate(path):
            local = act(bar(prefix[i]), axis, True)
            dv = tuple(diff(edge, mul(local, edge), f, True)
                       for f in vertex[(i+1) % 4])
            direct = add(direct, sc(-2, bilin(vertex[i], dv)))
        z = vertex[0]
        main = sc(8*q[0], bilinear_main(z, x, axis))
        quad = sc(-8, bilin(z, cross(axis, cross(x, cross(x, z)))))
        rem = (0, 0)
        for j in range(4):
            for i in range(j):
                rem = add(rem, sc(-4, bilin(inc[i], cross(axis, inc[j]))))
        assert direct == add(add(main, quad), rem)
print('Adjoint bilinear identity and one-axis isotropic failure: exact')
