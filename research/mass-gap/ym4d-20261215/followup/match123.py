"""Finite algebra controls for AC123. Python standard library only."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def cells(k):
    for axes in combinations(range(4), k):
        for x in product(*(range(-2, 4 - (i in axes)) for i in range(4))):
            c = (x, axes)
            if not all(a >= 0 and a + (i in axes) <= 1 for i, a in enumerate(x)) or surface(c, 0, 1):
                yield c


def surface(c, lo, hi):
    x, axes = c
    return (all(lo <= a <= hi - (i in axes) for i, a in enumerate(x))
            and any(a in (lo, hi) and i not in axes for i, a in enumerate(x)))


def boundary(c):
    x, axes = c
    for i in axes:
        other = tuple(j for j in axes if j != i)
        yield x, other
        yield tuple(a + (i == j) for j, a in enumerate(x)), other


def solve(rows):
    pivots = {}
    for a, b in rows:
        while a:
            i = a.bit_length() - 1
            if i not in pivots:
                pivots[i] = (a, b)
                break
            r, s = pivots[i]
            a, b = a ^ r, b ^ s
        else:
            if b:
                return None
    x = 0
    for i in sorted(pivots):
        r, b = pivots[i]
        x |= (((r & x).bit_count() ^ b) & 1) << i
    return x


# Quaternion group encoded by signed indices 1, i, j, k.
def mul(x, y):
    table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))
    return (1 if x*y > 0 else -1) * table[abs(x)-1][abs(y)-1]


def inv(x):
    return x if abs(x) == 1 else -x


def face(p, u):
    a, b, c, d = (u[e] for e in boundary(p))
    return mul(mul(c, b), mul(inv(d), inv(a)))


edges = list(cells(1))
idx = {e: i for i, e in enumerate(edges)}
faces = list(cells(2))
D = {p: sum(1 << idx[e] for e in boundary(p)) for p in faces}
cubes = [list(boundary(c)) for c in cells(3)]
inner = {p for p in faces if surface(p, 0, 1)}
outer = {p for p in faces if surface(p, -2, 3)}


def exchange(z, crossing):
    dz = {p for p in faces if (D[p] & z).bit_count() % 2}
    assert all(sum(p in dz for p in group) % 2 == 0 for group in cubes)
    w = inner & dz
    while True:
        old = len(w)
        for group in cubes:
            if any(p in w for p in group):
                w.update(p for p in group if p in dz)
        if len(w) == old:
            break
    assert bool(w & outer) == crossing
    pin = [(1 << i, (z >> i) & 1) for i, e in enumerate(edges) if surface(e, 0, 1)]
    pin += [(1 << i, 0) for i, e in enumerate(edges) if surface(e, -2, 3)]
    system = [(D[p], int(p in w)) for p in faces] + pin
    b = solve(system)
    if crossing:
        assert b is None
        return
    assert b is not None and all((b & a).bit_count() % 2 == r for a, r in system)
    assert solve([(D[p], 0) for p in faces] + pin) is None
    rng = Random(123)
    u = {e: rng.choice([1, 2, 3, 4, -1, -2, -3, -4]) for e in edges}

    def change(t, x):
        return {e: (-1 if (x >> i) & 1 else 1)*t[e] for i, e in enumerate(edges)}

    v = change(u, z)
    a, c = change(u, b), change(v, b)
    assert change(a, b) == u and change(c, b) == v
    assert any(mul(u[e], u[f]) != mul(u[f], u[e]) for e, f in zip(edges, edges[1:]))
    for p in faces:
        old = face(p, u), face(p, v)
        assert (face(p, a), face(p, c)) == (old[::-1] if p in w else old)
    print("links, faces, marked, exchanged", len(edges), len(faces), len(dz), len(w))


def bit(t):
    return 1 << idx[((0, -t, 0, 0), (0,))]


def controls():
    # A visible separating row. For any finite product of these chains,
    # conditional left-right independence holds coordinate by coordinate.
    for j in range(1, 9):
        r = 1 - Q(1, 2**j)
        signs = [-1, 1]
        law = {(x, a, y): (1+r*x*a)*(1+r*a*y)/8
               for x, a, y in product(signs, repeat=3)}
        for (x, a, y), p in law.items():
            assert p == 2*sum(law[x, a, t] for t in signs)*sum(law[t, a, y] for t in signs)
        assert sum(x*y*p for (x, a, y), p in law.items()) == r*r
    # A normalized rare sign invisible on the row.
    for p in [Q(1, 2), Q(1, 2**32)]:
        mass = (1-p, p)
        tv = sum(abs(mass[x]*(int(x == y)-mass[y])) for x, y in product(range(2), repeat=2))/2
        corr = sum(mass[x]*(x-p)**2 for x in range(2))/(p*(1-p))
        assert tv == 2*p*(1-p) and corr == 1
    print("forced crossing, Markov rows and rare static sign verified")


if __name__ == "__main__":
    assert mul(2, 3) == 4 and mul(3, 2) == -4
    exchange(bit(0) ^ bit(2), False)
    exchange(bit(0) ^ bit(1) ^ bit(2), True)
    controls()
