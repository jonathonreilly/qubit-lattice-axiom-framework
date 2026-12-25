"""Exact finite geometry checks for CL190. No simulated probabilities."""

from itertools import combinations, product


def move(x, axis):
    return tuple(a + (i == axis) for i, a in enumerate(x))


def face(x, i, j):
    return {(x, i), (x, j), (move(x, i), j), (move(x, j), i)}


def verify(n):
    def inside(v):
        return all(0 <= x < n for x in v)

    def internal(edge):
        x, i = edge
        return inside(x) and inside(move(x, i))

    vertices = {(x, 0, 0, 0) for x in range(1, n-1, 4)}
    stars = {v: {} for v in vertices}
    # Generate the surrounding faces by bases, independently of staple counts.
    for x in product(range(-1, n), range(-1, 2), range(-1, 2), range(-1, 2)):
        for i, j in combinations(range(4), 2):
            p = face(x, i, j)
            free = {e for e in p if internal(e)}
            if not free or free == p:
                continue
            edge, = free
            a, axis = edge
            for v in {a, move(a, axis)} & vertices:
                stars[v].setdefault(edge, []).append(p - free)

    seen = set()
    all_mates = set()
    misses = 0
    for v, star in stars.items():
        assert len(star) == 5
        data = set()
        assert sorted(map(len, star.values())) == [2, 2, 2, 3, 3]
        for edge, lists in star.items():
            # Powers of exp(2 pi i /3) in the integral basis (1, z).
            values = [(1, 0), (-1, 0)] if len(lists) == 2 else [(1, 0), (0, 1), (-1, -1)]
            field = {}
            for triple, val in zip(lists, values):
                data.update(triple)
                mate, = [e for e in triple if e[1] == edge[1]]
                assert mate not in all_mates
                all_mates.add(mate)
                assert not inside(mate[0]) and not inside(move(*mate))
                for other in triple - {mate}:
                    assert inside(other[0]) != inside(move(*other))
                field[mate] = val

            def resultant(lost):
                return tuple(sum(val[k] for m, val in field.items() if m != lost) for k in [0, 1])

            assert resultant(None) == (0, 0)
            for m in field:
                assert resultant(m) != (0, 0)
                misses += 1
        assert data.isdisjoint(seen)
        seen.update(data)
    print("side", n, "stars", len(stars), "outside links", len(seen), "missing-mate failures", misses)


if __name__ == "__main__":
    for n in (6, 7, 10, 15, 31):
        verify(n)
