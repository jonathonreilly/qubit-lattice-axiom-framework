"""Exact local geometry used by FP272 (3). No Wilson pressure is sampled."""
from itertools import combinations, product

axes = range(4)
normals = [tuple(int(i == a) + s * int(i == b) for i in axes)
           for a, b in combinations(axes, 2) for s in (-1, 1)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mirror(x, v, height):
    shift = height - dot(x, v)
    return tuple(a + shift*b for a, b in zip(x, v))


def crossing(x, y):
    # centers and heights doubled
    for v in normals:
        low, high = sorted([dot(x, v), dot(y, v)])
        for height in range(low+1, high):
            if height % 2 == 0:
                yield v, height


bad = 0
for link in axes:
    others = [i for i in axes if i != link]
    for (a, s), (b, t) in combinations(product(others, (-1, 1)), 2):
        x = tuple(int(i == link) + s*int(i == a) for i in axes)
        y = tuple(int(i == link) + t*int(i == b) for i in axes)
        pairs = list(crossing(x, y))
        if a == b:
            bad += sum(mirror(x, v, l) != y for v, l in pairs)
            continue
        assert len(pairs) == 1
        v, l = pairs[0]
        assert mirror(x, v, l) == y and v[link] == 0
assert bad > 0
for v in normals:
    for i, j in combinations(axes, 2):
        vertices = {tuple(a*int(k == i)+b*int(k == j) for k in axes)
                    for a, b in product((0, 1), repeat=2)}
        hs = [dot(x, v) for x in vertices]
        if max(hs) - min(hs) == 2:
            l = min(hs)+1
            assert hs.count(l) == 2
            assert {mirror(x, v, l) for x in vertices} == vertices
print("Perpendicular crossings and split faces agree. Coplanar defects:", bad)
