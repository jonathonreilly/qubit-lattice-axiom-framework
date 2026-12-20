"""DG98 local algebra. Exact rational quaternions, no Wilson sampling."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod

one = (1, 0, 0, 0)
zero = (0, 0, 0, 0)


def mul(q, p):
    a, b, c, d = q
    w, x, y, z = p
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)


def adj(q):
    a, b, c, d = q
    return (a, -b, -c, -d)


def unit(d, n):
    q = [F(n*n-1, n*n+1), 0, 0, 0]
    q[d+1] = F(2*n, n*n+1)
    return tuple(q)


def step(x, d, v):
    return tuple(a+(v if i == d else 0) for i, a in enumerate(x))


def dist2(u, v):
    return sum((x-y)**2 for x, y in zip(u, v))


def corners(x):
    return list(product(*[(0, 2) if a == 1 else (a,) for a in x]))


def cell(curved):
    # A pure gauge, optionally perturbed by three noncommuting twists.
    pts = list(product(range(3), repeat=3))
    g = {x: unit(sum(x) % 3, 2+sum(x)) for x in pts}
    edges = {}
    for x in pts:
        for d in range(3):
            if x[d] == 2:
                continue
            y = step(x, d, 1)
            t = unit(d, 64+d) if curved and x == (0, 0, 0) else one
            edges[x, y] = mul(mul(g[x], t), adj(g[y]))
            edges[y, x] = adj(edges[x, y])

    def path(x, y):
        q = one
        for d in range(3):
            while x[d] != y[d]:
                z = step(x, d, 1 if x[d] < y[d] else -1)
                q, x = mul(q, edges[x, z]), z
        return q

    max_face = F(0)
    for x in pts:
        for i, j in combinations(range(3), 2):
            if x[i] < 2 and x[j] < 2:
                a, b = step(x, i, 1), step(x, j, 1)
                z = step(a, j, 1)
                max_face = max(max_face, dist2(mul(edges[x, a], edges[a, z]),
                                                mul(edges[x, b], edges[b, z])))
    # Actual midpoint interpolation in eight orthogonal corner coordinates.
    f = {}
    for x in pts:
        C = corners(x)
        f[x] = {c: tuple(F(u, len(C)) for u in path(x, c)) for c in C}
    assert min(sum(dist2(v, zero) for v in row.values()) for row in f.values()) == F(1, 8)
    errors = []
    for y in pts:
        for d in range(3):
            if y[d] == 1:
                continue
            z = step(y, d, 1-y[d])
            # Predict half of the transported parental edge differences.
            pred = {}
            for c, q in f[y].items():
                b = step(c, d, 2-2*c[d])
                pred[c] = tuple(u/2 for u in q)
                pred[b] = tuple(-u/2 for u in mul(q, path(c, b)))
            err = F(0)
            for c, val in f[z].items():
                moved = mul(edges[y, z], val)
                actual = tuple(a-b for a, b in zip(f[y].get(c, zero), moved))
                err += dist2(actual, pred[c])
            errors.append(err)
    assert len(errors) == 54 and max(errors) <= 16*max_face
    assert (max(errors) > 0) == curved  # dropping the square cost fails
    print("curved" if curved else "flat", "edges", len(errors),
          "largest squared correction", max(errors))


cell(False)
cell(True)

# Pythagorean pairs (sine, cosine), ending at a compulsory stop.
pairs = [(0, 1), (F(3,5), F(4,5)), (F(5,13), F(12,13)), (1, 0)]
angles = [a+((1, 0),) for a in product(pairs, repeat=2)]


def weights(a):
    return [s*prod(c for _, c in a[:i]) for i, (s, _) in enumerate(a)]


for a, b in product(angles, repeat=2):
    assert sum(x*x for x in weights(a)) == 1
    cost = [dist2(x, y) for x, y in zip(a, b)]
    rhs = sum(c*prod(a[k][1]*b[k][1] for k in range(i)) for i, c in enumerate(cost))
    assert dist2(weights(a), weights(b)) == rhs <= sum(cost)
wrong = [pairs[1][0]] + weights((pairs[2], (1, 0)))
assert sum(x*x for x in wrong) > 1  # missing the first cosine
print("angle pairs", len(angles)**2, "omitted cosine rejected")
