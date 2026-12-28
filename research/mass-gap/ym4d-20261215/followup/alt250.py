"""Exact finite checks for DA250. No Wilson samples or chart asymptotics."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def scale(c, a):
    return tuple(c*x for x in a)


def add(a, b, s=1):
    return tuple(x+s*y for x, y in zip(a, b))


def sq(a):
    return dot(a, a)


def unit(k, n=4):
    return tuple(int(j == k) for j in range(n))


def quat(a, b):
    s, x, y, z = a
    t, u, v, w = b
    return (s*t-x*u-y*v-z*w, s*u+x*t+y*w-z*v,
            s*v-x*w+y*t+z*u, s*w+x*v-y*u+z*t)


def det(columns):
    n = len(columns)
    return sum((-1)**sum(i > j for i, j in combinations(p, 2)) *
               prod(columns[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


def seam():
    # A periodic spatial cube with a finite time interval.
    # The commuting subgroup is represented by exponents modulo six.
    # cos(j*pi/3) is exact, including the half-trace threshold.
    n = 4
    words = [0, 0, 1, 2, 3, 3]
    cosine = [F(1), F(1, 2), F(-1, 2), F(-1), F(-1, 2), F(1, 2)]
    def edge(v, i):
        return words[v[3]] if i == 0 and v[0] == 0 else 0
    def shift(v, i):
        return tuple((u+int(j == i)) % n if j < 3 else u+int(j == i)
                     for j, u in enumerate(v))
    def chosen(v, i):
        return int(cosine[edge(v, i)] < 0)
    def curl(f, v, i, j):
        return f(v, i)+f(shift(v, i), j)-f(shift(v, j), i)-f(v, j)
    changed, cost, marks = [], [], set()
    for v in product(range(n), range(n), range(n), range(len(words))):
        for i in range(4):
            if i == 3 and v[3] == len(words)-1:
                continue
            d2 = 2*(1-abs(cosine[edge(v, i)]))
            if d2:
                changed.append(d2)
        for i, j in combinations(range(4), 2):
            if j == 3 and v[3] == len(words)-1:
                continue
            cost.append(1-cosine[curl(edge, v, i, j) % 6])
            if curl(chosen, v, i, j) % 2:
                assert (i, j) == (0, 3)
                marks.add(v)
    assert len(changed) == 2*n*n and set(changed) == {1}
    assert max(cost) == F(1, 2) and sum(cost) == F(3, 2)*n*n
    assert len(marks) == len({(v[1], v[2]) for v in marks}) == n*n
    for y, z in product(range(n), repeat=2):
        period = [sum(chosen((x, y, z, t), 0) for x in range(n)) % 2
                  for t in (0, len(words)-1)]
        assert period == [0, 1]


def angular():
    c, s = F(3, 5), F(4, 5)
    q = (2, 3, -4, 1)
    h = (c, s, 0, 0)
    assert quat(h, q) == (2*c-3*s, 2*s+3*c, -4*c-s, -4*s+c)
    assert quat(q, h) != quat(h, q)
    for z in [unit(2), (c*c, c*s, s, 0), h]:
        cols = [quat(z, unit(j)) for j in range(4)]
        assert det(cols) == 1
        assert all(dot(a, b) == int(i == j) for i, a in enumerate(cols)
                   for j, b in enumerate(cols))
    assert quat(unit(2), unit(0)) == unit(2)
    # Sample a half-circle of lifts with last representative switched back.
    lifts = [(1, 0), (c, s), (0, 1), (-c, s), (1, 0)]
    signs = [1 if dot(a, b) > 0 else -1 for a, b in zip(lifts, lifts[1:])]
    assert prod(signs) == -1
    # Vertex signs affect two incident edges.
    for mask in product([-1, 1], repeat=4):
        v = [scale(k, p) for k, p in zip(mask, lifts)]
        assert prod(1 if dot(a, b) > 0 else -1 for a, b in zip(v, v[1:]+v[:1])) == -1


def hodge():
    # Direct cubical derivative on a four-torus, with 3 components per link.
    n = 3
    vertices = list(product(range(n), repeat=4))
    def shift(v, i, s=1):
        return tuple((x+s*int(k == i)) % n for k, x in enumerate(v))
    field = {v: tuple(((j+5)**2+sum((i+j+1)**2*x for i, x in enumerate(v))) % 17-8
                      for j in range(12)) for v in vertices}
    def action(a):
        def link(v, i):
            return a[v][i*3:i*3+3]
        curl = div = 0
        for v in vertices:
            d = (0, 0, 0)
            for i in range(4):
                d = add(d, add(link(v, i), link(shift(v, i, -1), i), -1))
            div += sq(d)
            for i, j in combinations(range(4), 2):
                l = add(link(v, i), link(shift(v, i), j))
                r = add(link(v, j), link(shift(v, j), i))
                curl += sq(add(l, r, -1))
        return F(curl, 2), F(div, 2)
    cols = (0, 1, 3, 4)
    moved = dict(field)
    for v in vertices[::7]:
        z = (F(12, 25), F(16, 25), F(3, 5), 0)
        out = list(field[v])
        for k, x in zip(cols, quat(z, tuple(out[t] for t in cols))):
            out[k] = x
        moved[v] = tuple(out)
    expected = sum(dot(field[v], field[shift(v, i)]) -
                   dot(moved[v], moved[shift(v, i)]) for v in vertices for i in range(4))
    c0, d0 = action(field)
    c1, d1 = action(moved)
    assert expected == c1+d1-c0-d0 != 0
    assert c1-c0 != expected


def shear():
    # Green column at the origin of a Dirichlet 5^4 box. Fold signed permutations.
    orb = list(combinations_with_replacement(range(3), 4))
    def key(v):
        return tuple(sorted(map(abs, v)))
    shifts = [scale(k, unit(j)) for j in range(4) for k in (1, -1)]
    origin, e = (0,)*4, unit(1)
    rows = []
    for v in orb:
        neighbors = [key(add(v, h)) for h in shifts]
        rows.append([F(8*(w == v)-neighbors.count(w)) for w in orb]+[F(v == origin)])
    for i in range(len(rows)):
        rows[i] = scale(1/rows[i][i], rows[i])
        for j in range(len(rows)):
            if i != j:
                rows[j] = add(rows[j], rows[i], -rows[j][i])
    green = {v: row[-1] for v, row in zip(orb, rows)}
    def G(v):
        return green.get(key(v), 0)
    for v in product(range(-2, 3), repeat=4):
        assert 8*G(v)-sum(G(add(v, h)) for h in shifts) == int(v == origin)
    assert G(origin) > G(scale(2, e)) > 0 and G(e) > 0
    # Angular derivative at zero. Evaluate each rotated coordinate pairing by
    # separately transporting the two unit basis vectors, not by a sine formula.
    def J(v):
        return (-v[1], v[0])
    def tangent(v):
        answer = 0
        for i in range(2):
            u = unit(i, 2)
            answer += dot(scale(v[1], J(u)), J(u))+dot(u, J(J(u)))
        return answer*G(add(v, e, -1))
    result = 8*tangent(origin)-sum(tangent(h) for h in shifts)
    assert result == -2*(G(origin)-G(scale(2, e))) < 0
    assert 8*tangent(origin) != result
    # Odd sign control over m=7, including a normalized wait.
    for r in (F(5, 6), F(999, 1000)):
        v = (F(1), F(-1))
        def step(w):
            return tuple(((1+r)*x+(1-r)*y)/2 for x, y in zip(w, w[::-1]))
        for _ in range(41):
            v = step(v)
        start = sq(v)
        for _ in range(7):
            v = step(v)
        assert sq(v)/start == r**14


if __name__ == "__main__":
    seam()
    angular()
    hodge()
    shear()
    print("DA250 finite identities passed: seam, angular lift, Hodge change, shear sign, wait.")
