"""UF264. Exact small checks for parity, elimination, inverse gluing and costs."""
from fractions import Fraction as F
from itertools import combinations, product


def connected(height, width, twist):
    # All vertex words on a 2D torus. Time lift at the last edge must toggle.
    vertices = list(product(range(height), range(width)))

    def shift(p, i):
        return ((p[0] + (i == 0)) % height, (p[1] + (i == 1)) % width)

    squares = [[(p, 0), (p, 1), (shift(p, 1), 0), (shift(p, 0), 1)]
               for p in vertices]
    checked = 0
    for bits in product((0, 1), repeat=len(vertices)):
        label = dict(zip(vertices, bits))
        marks = {(p, i) for p in vertices for i in (0, 1)
                 if label[p] ^ label[shift(p, i)] ^ (twist and i == 0 and p[0] == height-1)}
        adjacent = {e: set() for e in marks}
        for square in squares:
            edges = marks.intersection(square)
            assert len(edges) % 2 == 0
            for e in edges:
                adjacent[e].update(edges)
        odd = 0
        while marks:
            comp = {marks.pop()}
            pending = list(comp)
            while pending:
                new = adjacent[pending.pop()].intersection(marks)
                marks.difference_update(new)
                comp.update(new)
                pending.extend(new)
            totals = [sum(((t, x), 0) in comp for t in range(height)) % 2
                      for x in range(width)]
            assert len(set(totals)) == 1
            odd += totals[0]
        assert odd % 2 == twist
        if twist:
            assert odd > 0
        elif not any(bits):
            assert not odd   # no guaranteed witness if the seam toggle is removed
        checked += 1
    return checked


def tree(s):
    vertices = list(product(range(s), repeat=3))
    root = (s-1,) * 3
    unused = set(vertices)
    for v in sorted(vertices, key=sum):
        if v == root:
            break
        i = next(i for i in range(3) if v[i] < s-1)
        w = tuple(a + (i == j) for j, a in enumerate(v))
        assert w in unused and v in unused
        unused.remove(v)
    assert unused == {root}


def lifts():
    # Coordinates run around a face: bottom space, right time, top space, left time.
    for crossing in (0, 1):
        sheet = (0, 0, crossing, 0)
        for selectors in product((0, 1), repeat=4):
            local = tuple(i ^ j for i, j in zip(selectors, sheet))
            # b values with sheet 0 in the lift, expressed in ordinary labels
            assert all((selectors[e] ^ sheet[e]) == local[e] for e in range(4))
            # recover the ordinary zero sheet from the two lifted values
            assert all((sheet[e] ^ local[e] ^ selectors[e]) == 0 for e in range(4))
            if local[0] != local[2]:
                assert (local[0] != local[3]) ^ (local[2] != local[3])
                assert (local[0] != local[1]) ^ (local[2] != local[1])
    assert (0, 0, 0, 0) != (0, 0, 1, 0)  # seam lifts differ even for a constant base assignment


def reciprocal():
    # A two-point base with two hidden sheet choices under each posterior.
    p = ((F(1, 6), F(1, 12)), (F(1, 4), F(1, 2)))
    q = ((F(1, 8), F(5, 8)), (F(1, 10), F(3, 20)))
    assert sum(map(sum, p)) == sum(map(sum, q)) == 1
    cases = list(product(range(2), repeat=3))
    count = 0
    for size in range(9):
        for event in combinations(cases, size):
            w = left = right = F(0)
            for z, i, j in event:
                a, b = sum(p[z]), sum(q[z])
                t = p[z][i] * q[z][j] / (a*b)
                r = F((1+i+z)**2, (1+j)**2)
                w += t
                left += a*t*r
                right += b*t/r
            # a*b=3/16 for both z. No floating point square roots.
            assert F(3, 16) * w*w <= left*right
            count += 1
    return count


def controls():
    purity = lambda z: (1+z*z)/(1+z)**2
    assert purity(F(0)) > F(41, 50) > purity(F(1))
    assert purity(F(1, 9)) == F(41, 50)
    assert purity(F(1, 8)) < F(41, 50)
    assert 6144 * F(3, 2) / (4 * 8 * 4 * 24) == 3


if __name__ == "__main__":
    print("vertex words", sum(connected(3, 4, flag) for flag in (0, 1)))
    for side in (3, 4, 8):
        tree(side)
    lifts()
    controls()
    print("reciprocal events", reciprocal())
