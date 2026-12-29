"""NF265 finite controls. Integer group operations, exact trace counts and literal reductions."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod


perms = tuple(permutations(range(3)))
q = len(perms)
G = range(q)
mul = [[perms.index(tuple(x[i] for i in y)) for y in perms] for x in perms]
inv = [next(j for j in G if mul[i][j] == 0) for i in G]
conj = [[mul[mul[g][x]][inv[g]] for x in G] for g in G]


def act(g, word):
    return tuple(conj[g][x] for x in word)


def defects(word):
    return sum(mul[x][y] != mul[y][x] for x, y in combinations(word, 2))


def orbit_classes():
    assert [g for g in G if list(conj[g]) == list(G)] == [0]
    triples = [x for x in product(G, repeat=3) if not defects(x)]
    orbits = {frozenset(act(g, x) for g in G) for x in triples}
    assert sum(map(len, orbits)) == len(triples)
    # A fourth temporal holonomy must stabilize all three spatial ones.
    flat4 = sum(not defects(w) for w in product(G, repeat=4))
    assert flat4 == q * len(orbits)
    assert flat4 != len(orbits)  # omitting Haar on the last holonomy
    assert len(orbits) == 1 + (2**3-1) + (3**3-1)//2
    return orbits


def one_vertex_transfer(orbits):
    # One vertex with three spatial loops. Let z = m^(-8) and a = 1/sqrt(z).
    # All entries of q^3 T have common denominator q*a^12.
    m = 2
    a = m**4
    den = q * a**12
    powers = [a**j for j in range(13)]
    words = tuple(product(G, repeat=3))
    costs = {x: defects(x) for x in words}
    orbit_of = {x: orb for orb in orbits for x in orb}
    squared, flat_squared, difference = 0, 0, 0
    for x in words:
        gauges = [act(g, x) for g in G]
        for y in words:
            # Direct face count in the two halves and on the crossing links.
            exponents = [costs[x] + costs[y] + 2 * sum(u != v for u, v in zip(gx, y))
                         for gx in gauges]
            value = sum(powers[12 - n] for n in exponents)
            flat = powers[12] * exponents.count(0)
            expected = den // len(orbit_of[x]) if x in orbit_of and y in orbit_of[x] else 0
            assert flat == expected
            assert value >= flat and value > 0
            squared += value**2
            flat_squared += flat**2
            difference += (value - flat)**2
    assert flat_squared == den**2 * len(orbits)
    excess = Q(squared - flat_squared, den**2)
    assert 0 < Q(difference, den**2) <= excess
    assert excess <= q**3 * ((1 + Q(q, m**8))**12 - 1)


def initial_edges(shape):
    if len(shape) == 1:
        return {((t,), 0) for t in range(shape[0])}
    axis = len(shape) - 1
    base = {(x + (0,), i) for x, i in initial_edges(shape[:-1])}
    axial = {(x, axis) for x in product(*map(range, shape)) if x[-1] < shape[-1] - 1}
    wrap = ((0,)*axis + (shape[-1] - 1,), axis)
    return base | axial | {wrap}


def square_completion(shape):
    def step(x, i):
        return x[:i] + ((x[i] + 1) % shape[i],) + x[i+1:]

    axes = range(len(shape))
    faces = [{(x, i), (step(x, i), j), (step(x, j), i), (x, j)}
             for x in product(*map(range, shape)) for i, j in combinations(axes, 2)]
    assert all(len(p) == 4 for p in faces)

    def solve(start):
        known = set(start)
        while True:
            before = len(known)
            for p in faces:
                if len(p - known) == 1:
                    known.update(p)
            if len(known) == before:
                return before

    initial = initial_edges(shape)
    assert len(initial) == prod(shape) - 1 + len(shape)
    assert solve(initial) == len(shape) * prod(shape)
    last = len(shape) - 1
    wrap = ((0,)*last + (shape[-1]-1,), last)
    assert solve(initial - {wrap}) < len(shape) * prod(shape)


def defect_geometry(shape):
    # Enumerate both adjacent three-cubes of each perpendicular direction.
    # At a short period their far faces can coincide.
    def move(x, i, sign):
        return x[:i] + ((x[i] + sign) % shape[i],) + x[i+1:]

    origin = (0, 0, 0, 0)
    for pair in combinations(range(4), 2):
        used = set()
        for normal in sorted(set(range(4)) - set(pair)):
            for sign in (1, -1):
                x = origin if sign == 1 else move(origin, normal, -1)
                triple = set(pair) | {normal}
                faces = {(base, tuple(sorted(triple - {j})))
                         for j in triple for base in (x, move(x, j, 1))}
                assert len(faces) == 6
                faces.remove((origin, pair))
                if sign == -1 and shape[normal] == 2:
                    assert len(faces & used) == 1
                else:
                    assert not (faces & used)
                    used.update(faces)
        assert len(used) >= (15 if 2 in shape else 20)


def dense_cube(s):
    vertices = tuple(product(range(s), repeat=3))
    neighbors = defaultdict(set)
    erased = 0
    for x in vertices:
        for j in range(3):
            y = x[:j] + ((x[j]+1) % s,) + x[j+1:]
            if 0 not in x and 0 not in y:
                erased += 1
            else:
                neighbors[x].add(y)
                neighbors[y].add(x)
    assert erased == 3*(s-2)*(s-1)**2
    seen = set()
    todo = [(0, 0, 0)]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(neighbors[v])
    assert seen == set(neighbors)
    for axis in range(3):
        loop = [tuple(j if i == axis else 0 for i in range(3)) for j in range(s)]
        assert all(y in neighbors[x] for x, y in zip(loop, loop[1:]+loop[:1]))


def erasure(orbits):
    # Three based loops at 0 and an outside edge 0->1 are retained.
    # Erase the alternate path 0->2->1. Its concatenation is the outside edge.
    supports = set()
    common = None
    leaked = set()
    for orbit in orbits:
        representative = min(orbit)
        records = set()
        for g, h, j in product(G, repeat=3):
            outside = act(g, representative) + (mul[g][inv[h]],)
            inside = (mul[g][inv[j]], mul[j][inv[h]])
            records.add((outside, inside))
        blocks = defaultdict(list)
        for b, a in records:
            assert mul[a[0]][a[1]] == b[-1]
            blocks[b].append(a)
        assert not supports.intersection(blocks)
        supports.update(blocks)
        reduced = Counter()
        for words in blocks.values():
            for x, y in product(words, repeat=2):
                reduced[x, y] += Q(1, len(records))
        assert sum(v for (x, y), v in reduced.items() if x == y) == 1
        if common is None:
            common = reduced
        assert reduced == common
        assert any(x != y and c for (x, y), c in reduced.items())
        # Moving the third generator into the erased region reveals a class.
        leaked.add(frozenset(b[2] for b in blocks))
    assert len(leaked) > 1
    # Independent expression obtained by binding the free vertex gauge.
    by_gauge = Counter()
    for x, y, h in product(G, repeat=3):
        by_gauge[(x, y), (mul[x][inv[h]], mul[h][y])] += Q(1, q*q)
    assert by_gauge == common


if __name__ == "__main__":
    classes = orbit_classes()
    one_vertex_transfer(classes)
    for sizes in ((2, 2), (3, 2, 4), (2, 2, 2, 2), (4, 3, 5, 2)):
        square_completion(sizes)
    defect_geometry((3, 4, 5, 2))
    defect_geometry((3, 4, 5, 6))
    for side in (3, 4, 8):
        dense_cube(side)
    erasure(classes)
    print("NF265 exact controls: flat orbits", len(classes),
          "with finite transfer, wrap and erasure tests")
