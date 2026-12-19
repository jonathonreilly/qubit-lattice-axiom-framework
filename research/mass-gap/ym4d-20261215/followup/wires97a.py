"""WM97a. Small exact algebra controls. Python 3, standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def step(v, i, n=1):
    return tuple(x + n * (i == j) for j, x in enumerate(v))


def boundary(c):
    out = Counter()
    for (v, i), w in c.items():
        out[step(v, i)] += w
        out[v] -= w
    return {v: x for v, x in out.items() if x}


def pair(a, b):
    return sum(x * b[e] for e, x in a.items())


def mesh():
    # Deliberately nonuniform blocks with a short last wire segment.
    sides = (7, 6, 5)
    starts = ((0, 2, 5), (0, 3), (0, 2))
    vertices = list(product(*(range(n) for n in sides)))
    edges = [(v, i) for v in vertices for i in range(3)
             if v[i]+1 < sides[i]]
    p = {v: tuple(max(a for a in starts[i] if a <= v[i])
                  for i in range(3)) for v in vertices}
    wire = {e for e in edges if all(e[0][j] in starts[j]
                                    for j in range(3) if j != e[1])}
    paths = {(v, i): [(step(p[v], i, j), i)
                      for j in range(p[step(v, i)][i]-p[v][i])]
             for v, i in edges}
    potential = {v: v[0]**2 + 3*v[1]*v[2] - 2*v[2] for v in vertices}
    b = {e: (13*j+3) % 17-8 for j, e in enumerate(edges)}
    pulled = {e: sum(b[k] for k in t) for e, t in paths.items()}
    for (v, i), t in paths.items():
        assert all(u in wire for u in t)
        assert sum(potential[step(w, j)]-potential[w] for w, j in t) == (
            potential[p[step(v, i)]] - potential[p[v]])
    count = lost = 0
    for v in vertices:
        for i, j in [(0, 1), (1, 2), (0, 2)]:
            if v[i]+1 == sides[i] or v[j]+1 == sides[j]:
                continue
            f = {(v, i): 1, (step(v, i), j): 1,
                 (step(v, j), i): -1, (v, j): -1}
            h = Counter()
            for e, x in f.items():
                for u in paths[e]:
                    h[u] += x
            assert not boundary(h)
            assert pair(h, b) == pair(f, pulled)
            count += 1
            if any(h.values()):
                # Treating one repeated step as absent breaks conservation.
                h[next(u for u in h if h[u])] += 1
                assert boundary(h)
                lost += 1
    assert 0 < lost < count
    print("mesh edges, wire edges, plaquettes, deliberate breaks",
          len(edges), len(wire), count, lost)


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    return [[sum(x*y for x, y in zip(v, w)) for w in transpose(b)]
            for v in a]


def add(a, b):
    return [[x+y for x, y in zip(v, w)] for v, w in zip(a, b)]


def times(c, a):
    return [[c*x for x in v] for v in a]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    m = [v+w for v, w in zip(a, eye(n))]
    for i in range(n):
        j = next(q for q in range(i, n) if m[q][i])
        m[i], m[j] = m[j], m[i]
        m[i] = [x/m[i][i] for x in m[i]]
        for k in range(n):
            if k != i:
                m[k] = [x-m[k][i]*y for x, y in zip(m[k], m[i])]
    return [v[n:] for v in m]


def restrict(a, idx):
    return [[a[i][j] for j in idx] for i in idx]


def gradient():
    # A square and a pendant edge. Compute the cycle projection independently.
    edges = ((0, 1), (1, 2), (3, 2), (0, 3), (0, 4))
    n = len(edges)
    a = [[F(int(j == w)-int(j == v)) for j in range(5)] for v, w in edges]
    mean = [[F(1, 5)]*5 for _ in range(5)]
    green = add(inverse(add(mm(transpose(a), a), mean)), times(-1, mean))
    noise = mm(mm(a, green), transpose(a))
    cycle = [[1, 1, -1, -1, 0]]
    proj = times(F(1, 4), mm(transpose(cycle), cycle))
    assert add(proj, noise) == eye(n)
    assert mm(proj, noise) == times(0, eye(n))
    # A covariance of 1/3 in the transverse subspace, 1 on gradients.
    post = add(times(F(1, 3), proj), noise)
    decrease = times(F(5, 7), proj)
    count = 0
    for mask in product((0, 1), repeat=n):
        idx = [i for i, z in enumerate(mask) if z]
        if not idx:
            continue
        h, d = restrict(post, idx), restrict(decrease, idx)
        q = mm(inverse(h), d)
        assert sum(q[i][i] for i in range(len(idx))) <= 3*sum(
            d[i][i] for i in range(len(idx)))
        count += 1
    assert post[4][4] == 1 and proj[4][4] == 0
    print("conditional trace tests, pendant variance with/without noise",
          count, post[4][4], proj[4][4])


def rotations():
    # Discrete independent central SU(2) rotations with explicit mean.
    prob = {1: F(7, 8), -1: F(1, 8)}
    m = sum(u*p for u, p in prob.items())
    out = []
    for k in range(1, 5):
        moment = F(0)
        for z in product(prob, repeat=k):
            w = F(1)
            for u in z:
                w *= u*prob[u]
            moment += w
        assert moment == m**k
        out.append(str(moment))
    wrong = sum(u**4*p for u, p in prob.items())
    assert wrong != m**4
    print("face multipliers, shared sign on four links", *out, wrong)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    mesh()
    gradient()
    rotations()
