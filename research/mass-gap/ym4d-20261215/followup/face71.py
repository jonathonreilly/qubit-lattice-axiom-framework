"""BX71 finite checks. Enumeration uses integer weights until normalization."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod
import sys

from check71 import monitor


def geometry(L):
    axes = range(4)
    rim = set()
    single = set()
    per_link = Counter()
    per_term = Counter()
    deleted = set()

    def bases(directions):
        return product(*(range(n+int(i not in directions)) for i, n in enumerate(L)))

    def shift(x, i):
        return tuple(v+int(i == j) for j, v in enumerate(x))

    def modulo(x):
        return tuple(v % n for v, n in zip(x, L))

    def faces(x, directions):
        return sum(x[i] in (0, L[i]) for i in axes if i not in directions)

    for k in axes:
        for x in bases([k]):
            m = faces(x, [k])
            if m >= 2:
                rim.add((x, k))
            elif m == 1:
                single.add((x, k))
            per_link[modulo(x), k] += Fraction(1, 2**m)

    # Count a single face from its own three-dimensional grid.
    assert len(single) == sum(2*L[k]*prod(L[r]-1 for r in axes if r not in (i, k))
                              for i in axes for k in axes if k != i)
    for i, j in combinations(axes, 2):
        for x in bases([i, j]):
            edges = {(x, i), (x, j), (shift(x, j), i), (shift(x, i), j)}
            key = modulo(x), i, j
            if edges & rim:
                deleted.add(key)
            else:
                per_term[key] += Fraction(1, 2**faces(x, [i, j]))
    assert set(per_link.values()) == set(per_term.values()) == {1}
    assert len(per_link) == 4*prod(L)
    assert len(deleted)+len(per_term) == 6*prod(L)
    assert deleted.isdisjoint(per_term)
    print("BX71 sides", L, "rim copies", len(rim), "trimmed face links", len(single),
          "omitted orbits", len(deleted), "retained", len(per_term))
    monitor()


def cuts():
    # Face states 1 and 2 reverse to one another in their tangential axis.
    colors = range(3)
    pairs = list(product(colors, repeat=2))
    rev = (0, 2, 1)
    psi = (1, 2, 2)  # counting L2 norm three
    weight = {}
    for a, b, c, d in product(colors, repeat=4):
        orbit = ((a, b, c, d), (b, a, rev[c], rev[d]), (rev[a], rev[b], d, c),
                 (rev[b], rev[a], rev[d], rev[c]))
        weight[a, b, c, d] = sum(1+(3*x+5*y+7*z+9*w)**3 % 17
                                  for x, y, z, w in orbit)

    # Explicit two-by-two cyclic tensor contraction versus layer matrices.
    cap = Fraction(sum(v*prod(psi[a] for a in ids)
                       for ids, v in weight.items()), 3**4)
    layer = {(a, b): Fraction(sum(weight[a, b, c, d]*psi[c]*psi[d]
                                   for c, d in pairs), 9) for a, b in pairs}
    assert all(layer[a, b] == layer[b, a] for a, b in pairs)
    partial = sum(v*v for v in layer.values())**2
    rows = {(u, v): sum(weight[a, b, u[0], v[0]]*weight[b, a, u[1], v[1]]
                        for a, b in pairs) for u, v in product(pairs, repeat=2)}
    assert all(rows[u, v] == rows[v, u] for u, v in rows)
    closed = sum(v*v for v in rows.values())
    literal = sum(weight[a, b, e, f]*weight[b, a, g, h] *
                  weight[c, d, f, e]*weight[d, c, h, g]
                  for a, b, c, d, e, f, g, h in product(colors, repeat=8))
    assert closed == literal and cap**4 < partial < closed
    print("BX71 projected", cap**4, "one axis joined", partial, "both axes", closed)
    # A nonsymmetric positive layer [[1,16],[1,1]] with the flat test.
    assert Fraction(19, 2)**2 > 2+2*16
    # Full joint face test of two independently transmitted binary colors.
    result = 2*((.9)**1.5+(.1)**1.5)**2
    assert abs(result-1.568) < 1e-12 and result > 1
    print("BX71 nonsymmetric", 9.5**2, "versus", 34,
          "joint face weight", round(result, 5), "versus", 1)


if __name__ == "__main__":
    monitor()
    for lengths in ((4, 5, 6, 7), (8, 8, 8, 8)):
        geometry(lengths)
    cuts()
    print("finite face controls passed")
    print("peak bytes", monitor(), file=sys.stderr)
