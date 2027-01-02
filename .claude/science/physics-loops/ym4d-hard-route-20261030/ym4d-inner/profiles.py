"""Exact checks on fundamental profiles. Output consists only of aggregate counts."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import factorial


def shift(site, axis, amount, period):
    point = list(site)
    point[axis] = (point[axis] + amount) % period
    return tuple(point)


def colour(link):
    point, axis = link
    result = axis
    for direction, value in enumerate(point):
        if value % 2:
            result ^= (0, 2, 3, 1)[axis ^ direction]
    return result


def sides(face, period):
    base, i, j = face
    return [(base, i), (base, j), (shift(base, j, 1, period), i),
            (shift(base, i, 1, period), j)]


def tube(length, period, capped):
    faces = set()
    origin = (0, 0, 0, 0)
    for level in range(length):
        base = shift(origin, 0, level, period)
        for i, j in ((1, 2), (2, 1)):
            faces.update([(base, 0, i), (shift(base, j, 1, period), 0, i)])
    if capped:
        faces.update([(origin, 1, 2), (shift(origin, 0, length, period), 1, 2)])
    return faces


def closed_square_tube(period):
    faces = set()
    for i, transverse in ((1, 2), (2, 1)):
        for j, normal in ((0, 3), (3, 0)):
            for a, b in product((0, 1), repeat=2):
                base = shift(shift((0, 0, 0, 0), transverse, a, period), normal, b, period)
                faces.add((base, min(i, j), max(i, j)))
    return faces


def counts(faces, period, selected):
    graph = defaultdict(set)
    links = Counter()
    for face in faces:
        rim = sides(face, period)
        links.update(rim)
        left, right = (edge for edge in rim if colour(edge) in selected)
        graph[left].add(right)
        graph[right].add(left)
    if any(len(neighbours) != 2 for neighbours in graph.values()):
        return len(faces), len(links), None
    unseen = set(graph)
    circuits = 0
    while unseen:
        pending = [unseen.pop()]
        while pending:
            for target in graph[pending.pop()]:
                if target in unseen:
                    unseen.remove(target)
                    pending.append(target)
        circuits += 1
    return len(faces), len(links), circuits


def shell(base, axes, period):
    faces = set()
    for normal in axes:
        i, j = sorted(set(axes) - {normal})
        faces.update(((base, i, j), (shift(base, normal, 1, period), i, j)))
    return faces


def chord_count(faces, period, selected):
    nodes = {link for face in faces for link in sides(face, period)
             if colour(link) in selected}
    incident = set()
    for site, axis in nodes:
        for transverse in set(range(4)) - {axis}:
            i, j = sorted((axis, transverse))
            incident.update(((site, i, j), (shift(site, transverse, -1, period), i, j)))
    return sum(all(link in nodes for link in sides(face, period) if colour(link) in selected)
               for face in incident - faces)


def local_chords():
    period = 26
    selected = (0, 1)
    maxima = [0, 0, 0]
    for site in product(range(2), repeat=4):
        for axis in range(4):
            if colour((site, axis)) not in selected:
                continue
            cubes = []
            for first, second in combinations(set(range(4)) - {axis}, 2):
                for offset_first, offset_second in product((0, -1), repeat=2):
                    base = shift(shift(site, first, offset_first, period),
                                 second, offset_second, period)
                    axes = (axis, first, second)
                    faces = shell(base, axes, period)
                    edges = {edge for face in faces for edge in sides(face, period)}
                    cubes.append((set(axes), faces, edges))
            for (axes_a, a, edges_a), (axes_b, b, edges_b) in combinations(cubes, 2):
                if a & b:
                    kind = 0 if axes_a == axes_b else 1
                elif len(edges_a & edges_b) == 1:
                    kind = 2
                else:
                    continue
                maxima[kind] = max(maxima[kind], chord_count(a ^ b, period, selected))
    assert tuple(maxima) == (1, 2, 0)
    print("straight, bent and single-contact maximum extra chords", tuple(maxima))


def torus_moments():
    period = 6
    graph = defaultdict(list)
    for site in product(range(period), repeat=4):
        for i, j in combinations(range(4), 2):
            a, b = [edge for edge in sides((site, i, j), period) if colour(edge) in (0, 1)]
            graph[a].append(b)
            graph[b].append(a)
    root = ((0, 0, 0, 0), 0)
    values = {root: 1}
    moments = [1]
    for length in range(1, 11):
        after = Counter()
        for node, multiplicity in values.items():
            for target in graph[node]:
                after[target] += multiplicity
        values = after
        if length % 2 == 0:
            moments.append(values.get(root, 0))
    assert moments[:5] == [1, 6, 70, 1166, 23814]
    tenth = (moments[5] - 50*moments[4] + 875*moments[3] - 6250*moments[2]
             + 15625*moments[1] - 6250 + 4)
    assert 0 < tenth < 61201
    print("side-six tenth cyclic return count", tenth)


def main():
    moment = Fraction(1)
    for order in range(1, 6):
        moment *= Fraction(2 * order - 1, 2 * order + 2)
        if order == 1:
            assert moment == Fraction(1, 4)
    assert moment == Fraction(21, 512)
    for length, capped in ((1, True), (2, True), (3, True), (26, False),
                           (1, False), (2, False)):
        faces = tube(length, 26, capped)
        print(length, capped, counts(faces, 26, (0, 1)))
    closed = closed_square_tube(26)
    assert all(counts(closed, 26, pair) == (16, 32, 2)
               for pair in combinations(range(4), 2))
    print("four-band closed square tube", counts(closed, 26, (0, 1)))
    assert Fraction(2 * 4**2 + 2 * 4, 2**8 * factorial(3)**2) == Fraction(5, 1152)
    assert Fraction(2 * 4**2 + 2 * 4, 2**12) == Fraction(5, 512)
    local_chords()
    torus_moments()


if __name__ == "__main__":
    main()
