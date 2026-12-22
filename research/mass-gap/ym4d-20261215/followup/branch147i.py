"""Small exact closed walk tests for BT147i. No large graph is allocated."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, log


def step(x, i):
    return x[:-1] if x and x[-1] == i else x + (i,)


def solve():
    d = 4
    radius = 8
    starts = range(d)
    # The permutation defined by a letter fixes unmatched boundary points.
    def act(x, i):
        y = step(x, i)
        return x if len(y) > radius else y

    levels = [Counter({(): 1})]
    for j in range(1, radius + 1):
        row = Counter()
        for x, weight in levels[-1].items():
            for i in starts:
                y = act(x, i)
                assert act(y, i) == x
                row[y] += weight
        levels.append(row)
        if j % 2:
            assert row[()] == 0
        else:
            l = j // 2
            catalan = comb(2 * l, l) // (l + 1)
            assert catalan * (d - 1) ** l <= row[()] <= catalan * d ** l

    for j in range(radius + 1):
        assert sum(w * levels[radius - j][x] for x, w in levels[j].items()) == levels[-1][()]
    # Track complete return paths. Test pins at 1 and 3, conditioned on root.
    counts = Counter()
    for letters in product(starts, repeat=radius):
        path = [()]
        for i in letters:
            path.append(step(path[-1], i))
        if path[-1] == ():
            counts[path[1], path[3]] += 1
    z = sum(counts.values())
    assert z == levels[-1][()]
    left, right = Counter(), Counter()
    for (x, y), w in counts.items():
        left[x] += w
        right[y] += w
    same = Q(sum(w for (x, y), w in counts.items() if x == y and x), z)
    null = Q(sum(w * right[x] for x, w in left.items() if x), z * z)
    assert same == Q(levels[2][()] * levels[6][()], z)
    assert 0 < null <= Q(1, d) and same > null
    info = sum(w / z * log(Q(w * z, left[x] * right[y]))
               for (x, y), w in counts.items())
    binary = same * log(same / null) + (1 - same) * log((1 - same) / (1 - null))
    assert info >= binary - 1e-14 and binary > 0
    # Average the collision over all assignments to three vertices.
    weights = (Q(1, 2), Q(1, 3), Q(1, 6))
    for n in range(1, 5):
        m = 2 ** n
        total = Q(0)
        for labels in product(range(m), repeat=3):
            law = Counter()
            for x, w in zip(labels, weights):
                law[x] += w
            total += m * sum(w * w for w in law.values()) - 1
        assert total / m ** 3 == (m - 1) * sum(w * w for w in weights)
    print("closed paths", z, "conditional event", same, "null", null)
    print("information", info, "binary", binary, "collision cases", 4)


if __name__ == "__main__":
    solve()
