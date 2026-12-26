"""Finite support test for centered mixed plaquettes at period four."""

from itertools import combinations, product


def count_triples(slab: bool) -> int:
    period = 4
    orientations = list(product((0, 1), (2, 3)))
    vertices = product(range(5 if slab else 4), range(4), range(4), range(4))
    supports = []
    roots = []
    incident = {}
    for vertex in vertices:
        for i, j in orientations:
            if slab and i == 0 and vertex[0] == period:
                continue
            free = set()
            for first, second in product(range(2), repeat=2):
                point = list(vertex)
                point[i] += first
                point[j] += second
                if slab and point[0] in (0, period):
                    continue
                free.add(tuple(x % period for x in point))
            if not free:
                continue
            index = len(supports)
            supports.append(free)
            if vertex[1:] == (0, 0, 0) and (slab or vertex[0] == 0):
                roots.append(index)
            for point in free:
                incident.setdefault(point, set()).add(index)

    count = 0
    for index in roots:
        a = supports[index]
        neighbours = set.union(*(incident[v] for v in a)) - {index}
        for left, right in combinations(neighbours, 2):
            b, c = supports[left], supports[right]
            if a <= b | c and b <= a | c and c <= a | b:
                assert slab and min(len(a), len(b), len(c)) == 2
                count += 1
    return count


if __name__ == "__main__":
    bulk = count_triples(False)
    slab = count_triples(True)
    assert bulk == 0 and slab > 0
    print(f"period 4: anchored connected triples without a private vertex,"
          f" bulk={bulk}, slab={slab} (counts include choices of middle face)")
