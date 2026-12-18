"""OA64. Exact checks of the two-copy identity and the shorter-cycle subtraction."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def chain(matrices):
    it = iter(matrices)
    ans = next(it)
    for m in it:
        ans = mul(ans, m)
    return ans


def check_swap():
    mats = [[[3, 2], [1, 4]], [[2, 1], [5, 2]], [[1, 2], [4, 3]]]
    assert mul(*mats[:2]) != mul(*mats[:2][::-1])
    p = chain(mats)
    z2, zz = trace(p)**2, trace(mul(p, p))
    plus, minus = 0, 0
    for pairs in product(tuple(product(range(2), repeat=2)), repeat=len(mats)):
        pos, neg = 1, 1
        for i, m in enumerate(mats):
            x, y = pairs[i]
            u, v = pairs[(i+1) % len(mats)]
            a, b = m[x][u]*m[y][v], m[x][v]*m[y][u]
            pos *= a+b
            neg *= a-b
        plus += pos
        minus += neg
    assert plus == 2**(len(mats)-1)*(z2+zz)
    assert minus == 2**(len(mats)-1)*(z2-zz)
    assert minus != 0
    print("Exchange numerator, denominator, ratio", minus, plus, Q(minus, plus))


def tensor(a, b):
    return [[x*y for x in row for y in other] for row in a for other in b]


def broken_choices(length):
    # Include the sign for any nonempty subset of the four wall tiles.
    one = sum((-1)**sum(mask) for mask in product(range(2), repeat=4) if any(mask))
    assert one == -1
    full = Counter()
    for cuts in product(range(2), repeat=length):
        indices = [i for i, x in enumerate(cuts) if x]
        key = (indices[0], indices[-1]) if indices else ()
        full[key] += one**sum(cuts)
    expected = {(): 1}
    expected.update({(i, i): -1 for i in range(length)})
    expected.update({(i, i+1): 1 for i in range(length-1)})
    assert {k: v for k, v in full.items() if v} == expected
    assert len(expected) == 2*length


def branches(length, coupled):
    # Two binary arms. Full end slabs need not split as tensor products.
    joint = [[5, 1, 2, 4], [1, 2, 1, 2], [2, 1, 5, 3], [4, 2, 3, 6]]
    cut = [[1, 1], [1, 1]]
    cap = [[1, 0], [0, 2]]
    weight = tensor(cap, cap)
    if coupled:
        weight[3][3] += 5
    tiles = [tensor(x, y) for x, y in product([[[3, 1], [1, 2]], cut],
                                              [[[4, 1], [1, 3]], cut])]
    full, reduced = Q(1), Q(1)
    cached = {}
    changes = 0
    for choices in product(range(4), repeat=length):
        matrices = [joint]
        for i, choice in enumerate(choices):
            if i:
                matrices.append(weight)
            matrices.append(tiles[choice])
        transfer = chain(matrices)
        ratio = Q(trace(transfer)**2, trace(mul(transfer, transfer)))
        sets = [[i for i, x in enumerate(choices) if x & bit] for bit in (1, 2)]
        key = tuple((s[0], s[-1]) if s else () for s in sets)
        changes += int(cached.setdefault(key, ratio) != ratio)
        signed = ratio**((-1)**sum(map(len, sets)))
        full *= signed
        if all(not s or s[-1]-s[0] <= 1 for s in sets):
            reduced *= signed
    assert (changes > 0) == coupled
    assert (full == reduced) != coupled
    assert full != 1
    print("Two arms", length, "coupled", coupled, "masks", 4**length,
          "changed after internal break", changes, "exact products agree", full == reduced)


if __name__ == "__main__":
    check_swap()
    for length in range(1, 11):
        broken_choices(length)
    print("Alternating break counts through length 10 passed")
    branches(4, False)
    branches(4, True)
