"""Finite integer/rational checks of R25's cut/Hodge trial. Not proof verification."""
from collections import defaultdict
from fractions import Fraction as Q
from math import factorial


def shift(x, i, s=1):
    return tuple(x[j] + s * (i == j) for j in range(len(x)))


def adjoint(b):
    a = defaultdict(int)
    for (x, i, j), v in b.items():
        a[x, i] += v
        a[shift(x, i), j] += v
        a[shift(x, j), i] -= v
        a[x, j] -= v
    return {k: v for k, v in a.items() if v}


def curl(a, d):
    b = defaultdict(int)
    for (x, i), v in a.items():
        for j in range(d):
            if j > i:
                b[x, i, j] += v
                b[shift(x, j, -1), i, j] -= v
            elif j < i:
                b[shift(x, j, -1), j, i] += v
                b[x, j, i] -= v
    return {k: v for k, v in b.items() if v}


def smoothed_link_trial(d, ell, m):
    impulse = {(tuple([0] * (d - 1) + [j]), 0, 1): 1 for j in range(ell)}
    a0 = adjoint(impulse)
    a = a0.copy()
    for j in range(m):
        out = defaultdict(int)
        for (x, i), v in a.items():
            out[x, i] += 2 * d * v
            for k in range(d):
                for s in (-1, 1):
                    out[shift(x, k, s), i] += v
        for k, v in a0.items():
            out[k] += (4 * d) ** (j + 1) * v
        a = {k: v for k, v in out.items() if v}
    f = curl(a, d)
    central = f[next(iter(impulse))]
    assert all(f[p] == central for p in impulse)
    outer_norm = sum(v * v for p, v in f.items() if p not in impulse)
    return central, Q(outer_norm, ell * central**2), len(a), len(f)


base = smoothed_link_trial(4, 2, 0)
assert base == (4, Q(1), 8, 34)
c, ratio, la, lf = smoothed_link_trial(4, 2, 1)
assert (c, ratio, la, lf) == (96, Q(43, 48), 56, 208)
s = Q(3, 4)
gamma = (1 - ratio) * s**2 / 2 - s**4 / 24
assert gamma == Q(33, 2048)
print('Two-slice central, off/central quadratic ratio, links/faces:', c, ratio, la, lf)
print('Two-slice strict per-face energy gain:', gamma)

c, ratio, la, lf = smoothed_link_trial(3, 1, 10)
assert (c, ratio, la, lf) == (481768131024, Q(827659079378237268757, 1611809250488597439504), 3564, 6093)
s = Q(19, 10)
cos_up = sum((-1)**j * s**(2*j) / factorial(2*j) for j in range(5))
finite_upper = 1 + cos_up + ratio * s**2 / 2
limit_upper = 1 + cos_up + s**2 / 4
assert finite_upper < Q(161, 100) and limit_upper < Q(79, 50)
print('Static central, off/central quadratic ratio, links/faces:', c, ratio, la, lf)
print('Finite m=10 and fixed-m-then-limit static upper action:', float(finite_upper), float(limit_upper))

# Exact dual cubic cut certificate. Positive superlevels only; negative are reflected.
A, B = (0, 0, 0), (0, 0, -1)
a = {A: 1, B: -1}
for j in range(10):
    r = defaultdict(int)
    for x, v in a.items():
        r[x] += 6 * v
        for i in range(3):
            for s in (-1, 1):
                r[shift(x, i, s)] += v
    r[A] += 12**(j+1)
    r[B] -= 12**(j+1)
    a = {x: v for x, v in r.items() if v}
assert a[A] == 120442032756 and a[B] == -a[A]
assert len(a) == 1782
assert all(a[x, y, -z-1] == -v for (x, y, z), v in a.items())
assert all((z >= 0) == (v > 0) for (x, y, z), v in a.items())
assert max(a.values()) == a[A]


def faces(c):
    return [(i, shift(c, i, s)) for i in range(3) for s in (0, 1)]


def face_vertices(p):
    i, x = p
    j, k = [d for d in range(3) if d != i]
    return [x, shift(x, j), shift(shift(x, j), k), shift(x, k)]


def face_edges(p):
    v = face_vertices(p)
    return [tuple(sorted((x, y))) for x, y in zip(v, v[1:] + v[:1])]


def connected(adj):
    seen, todo = set(), [next(iter(adj))]
    while todo:
        v = todo.pop()
        if v in seen:
            continue
        seen.add(v)
        todo.extend(adj[v] - seen)
    return len(seen) == len(adj)


def sphere_boundary(S):
    F = set()
    for c in S:
        F.symmetric_difference_update(faces(c))
    E, V = defaultdict(list), defaultdict(list)
    for p in F:
        es = face_edges(p)
        for e in es:
            E[e].append(p)
        for v in face_vertices(p):
            V[v].append(tuple(e for e in es if v in e))
    assert all(len(ps) == 2 for ps in E.values())
    assert len(V) - len(E) + len(F) == 2
    adj = defaultdict(set)
    for p, q in E.values():
        adj[p].add(q)
        adj[q].add(p)
    assert connected(adj)
    for v, pairs in V.items():
        adj = defaultdict(set)
        for e, e1 in pairs:
            adj[e].add(e1)
            adj[e1].add(e)
        assert all(len(n) == 2 for n in adj.values()) and connected(adj)
    return F

levels = sorted({v for v in a.values() if v > 0})
assert len(levels) == 138
# Independently accumulate their cut weights; this checks the weighted coarea count.
cut = defaultdict(int)
old = 0
f0 = (2, (0, 0, 0))
for level in levels:
    S = {x for x, v in a.items() if v >= level}
    assert A in S and B not in S
    F = sphere_boundary(S)
    assert f0 in F
    for p in F:
        i, (x, y, z) = p
        cut[p] += level - old
        cut[i, (x, y, -z - (i != 2))] += level - old
    old = level
assert cut[f0] == 2 * a[A]
del cut[f0]
# Direct discrete potential differences agree exactly with cut incidence.
edges = {(x, i) for x in a for i in range(3)} | {(shift(x, i, -1), i) for x in a for i in range(3)}
comparison = {(i, shift(x, i)): abs(a.get(x, 0) - a.get(shift(x, i), 0)) for x, i in edges if (x, i) != (B, 2)}
assert cut == {p: v for p, v in comparison.items() if v}
assert len(cut) == 6050
weights = [Q(v, a[A]) for v in cut.values()]
K = sum(w*w for w in weights)
J = sum(w**4 for w in weights)
bound_b = 2 * Q(22, 7) * max(weights) / K
assert K == Q(1633563704622535988509, 201476156311074679938)
assert J == Q(13753703113099945693492262443053317404184293, 2922670192455691025936009267126098057236768)
assert bound_b < Q(7, 10)
AA = Q(1, 2) - 2 / K
BB = Q(1, 24) - 4 * J / (3 * K**4)
x0 = Q(99, 25)
F0 = 2 - AA*x0 + BB*x0**2 - x0**3/720
deriv = -AA + 2*BB*x0 - x0**2/240
assert BB - x0/240 - (10-x0)/720 > 0
low = F0 - max(x0, 10-x0)*abs(deriv)
assert low > Q(77, 50)
print('Cut support, levels, marked faces:',len(a),len(levels),len(cut)+1)
print('K, J and tangent parameter maximum bound:',float(K),float(J),float(bound_b))
print('Exact-rational certified lower action:',float(low),'> 77/50')
print('Signed identity-field cost 2 exceeds lower bound; no >2 assertion.')
