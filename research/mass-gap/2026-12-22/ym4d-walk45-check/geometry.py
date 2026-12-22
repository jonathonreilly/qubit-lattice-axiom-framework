"""Construct the Z^4 graph from doubled midpoints and exhibit class bijections.

Usage: python3 geometry.py SCRATCH. The graph, class maps and link dictionary
live in scratch. All coordinates and all affine isometries are integral.
"""
from collections import deque
from functools import lru_cache
from itertools import permutations, product
import json
from pathlib import Path
import sys


def move(point, axis, amount):
    return point[:axis] + (point[axis] + amount,) + point[axis+1:]


def residue(point):
    return tuple(x % 4 for x in point)


def colour(link):
    axis, = [i for i, x in enumerate(link) if x % 2]
    c = axis
    for j, x in enumerate(link):
        if (x // 2) % 2:
            c ^= (0, 2, 3, 1)[axis ^ j]
    return c


@lru_cache(None)
def sides(face):
    links = [move(face, j, s) for j, x in enumerate(face) if x % 2 for s in (1, -1)]
    ordered = sorted(links, key=colour)
    assert list(map(colour, ordered)) == [0, 1, 2, 3]
    return ordered


@lru_cache(None)
def faces(link):
    return [move(link, j, s) for j, x in enumerate(link) if x % 2 == 0 for s in (1, -1)]


def other(link, face):
    a, b = sides(face)[:2]
    assert link in (a, b)
    return b if a == link else a


def image(point, operation):
    perm, signs, shift = operation
    return tuple(s * point[j] + 2*t for j, s, t in zip(perm, signs, shift))


def classify(objects, operations):
    """Map each residue class to a representative and an actual affine witness."""
    ids = {tuple(map(residue, obj)): i for i, obj in enumerate(objects)}
    assert len(ids) == len(objects)
    witnesses = {}
    for i, obj in enumerate(objects):
        if i in witnesses:
            continue
        for op in operations:
            moved = tuple(image(p, op) for p in obj)
            j = ids[tuple(map(residue, moved))]
            # Shift all coordinates together to fix the requested root lift.
            delta = tuple(x-y for x, y in zip(objects[j][0], moved[0]))
            assert all(d % 4 == 0 for d in delta)
            assert all(tuple(x+d for x, d in zip(p, delta)) == q
                       for p, q in zip(moved, objects[j]))
            if j in witnesses:
                assert witnesses[j][0] == i
            else:
                witnesses[j] = (i, op, delta)
    return [witnesses[i] for i in range(len(objects))]


def build(scratch):
    base = [tuple(2*((mask >> j) & 1) for j in range(4)) for mask in range(16)]
    links = [move(z, axis, 1) for z in base for axis in range(4)]
    selected = [v for v in links if colour(v) < 2]
    holes = [v for v in links if colour(v) >= 2]
    arcs = [(v, f) for v in selected for f in faces(v)]
    assert (len(selected), len(holes), len(arcs)) == (32, 32, 192)
    operations = []
    pair_images = set()
    for op in product(permutations(range(4)), product((1, -1), repeat=4),
                      product(range(2), repeat=4)):
        colours = {colour(image(v, op)) for v in selected}
        if len(colours) == 2:
            pair_images.add(tuple(sorted(colours)))
        if colours == {0, 1}:
            operations.append(op)
    assert len(pair_images) == 6
    arc_witnesses = classify(arcs, operations)
    link_witnesses = classify([(v,) for v in holes], operations)

    arc_ids = {(residue(v), residue(f)): i for i, (v, f) in enumerate(arcs)}
    def cls(v, f):
        return arc_ids[residue(v), residue(f)]
    reverse = [cls(other(v, f), f) for v, f in arcs]
    through = [[(v, f) for f in faces(h) for v in sides(f)[:2]] for h in holes]
    for row in through:
        assert len({cls(v, f) for v, f in row}) == 12

    arc_reps = sorted({w[0] for w in arc_witnesses})
    link_reps = sorted({w[0] for w in link_witnesses})
    seeds = [arcs[i] for i in arc_reps] + [a for i in link_reps for a in through[i]]
    border = {p for v, f in seeds for p in (v, other(v, f))}
    distance = dict.fromkeys(border, 0)
    queue = deque(sorted(border))
    while queue:
        v = queue.popleft()
        if distance[v] == 12:
            continue
        for f in faces(v):
            u = other(v, f)
            if u not in distance:
                distance[u] = distance[v] + 1
                queue.append(u)
    nodes = {v: i for i, v in enumerate(sorted(distance))}
    def arc_id(v, f):
        return 6 * nodes[v] + faces(v).index(f)
    labels = {}
    with (scratch / 'graph').open('w') as out:
        print(len(nodes), file=out)
        for v in nodes:
            for f in faces(v):
                u = other(v, f)
                if u not in nodes:
                    assert distance[v] == 12
                    print(-1, 0, 0, file=out)
                else:
                    m = [labels.setdefault(p, len(labels)+1) for p in sides(f)[2:]]
                    print(arc_id(u, f), *m, file=out)
        print(len(arc_reps), *(arc_id(*arcs[i]) for i in arc_reps), file=out)
        print(len(link_reps), file=out)
        for i in link_reps:
            print(*(arc_id(v, f) for v, f in through[i]), file=out)
    assert len(labels) < 65535
    data = dict(arc_witnesses=arc_witnesses, link_witnesses=link_witnesses,
                arc_reps=arc_reps, link_reps=link_reps, reverse=reverse,
                links=[[cls(v, f) for v, f in row] for row in through],
                labels=list(labels), root_links=holes)
    (scratch / 'geometry.json').write_text(json.dumps(data))
    print('selection-preserving isometries', len(operations), 'selected pairs', len(pair_images))
    print('arc representatives and orbit sizes',
          [(i, sum(w[0] == i for w in arc_witnesses)) for i in arc_reps])
    print('unselected link representatives and orbit sizes',
          [(i, sum(w[0] == i for w in link_witnesses)) for i in link_reps])
    print('Z4 ball nodes', len(nodes), 'complementary link IDs', len(labels))


if __name__ == '__main__':
    build(Path(sys.argv[1]))
