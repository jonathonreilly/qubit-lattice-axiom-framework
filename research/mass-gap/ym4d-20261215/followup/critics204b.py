"""Finite checks for CB204. Standard library, no physical data or estimates."""
from fractions import Fraction
from itertools import combinations, product
from math import floor, log, log2


def check_minor():
    # Bounded rank-two table from an affine function of the number of bits.
    xs = tuple(product((0, 1), repeat=3))
    ys = tuple(product((0, 1), repeat=2))
    table = {(x, y): Fraction(2 * sum(x + y) - 5, 5) for x in xs for y in ys}

    def minor(i, j, u, v):
        return table[i, u] * table[j, v] - table[i, v] * table[j, u]

    choices = [(i, j, u, v) for i, j in combinations(xs, 2)
               for u, v in combinations(ys, 2)]
    i, j, u, v = max(choices, key=lambda p: abs(minor(*p)))
    det = minor(i, j, u, v)
    assert det != 0
    for x in xs:
        a = minor(x, j, u, v) / det
        b = minor(i, x, u, v) / det
        assert max(abs(a), abs(b)) <= 1
        for y in ys:
            assert a * table[i, y] + b * table[j, y] == table[x, y]
    assert any(minor(i, j, u, v) and
               abs(minor(x, j, u, v)) > 2 * abs(minor(i, j, u, v))
               for i, j, u, v in choices for x in xs)


def check_planes():
    # Vary every signed endpoint of each box. The functions of the endpoints
    # tested here are affine, so these tests include the intermediate sites.
    n = 0
    for a, d, h in product((-1100, 12), (64, 100, 148), range(8, 19)):
        if 8 * h > d:
            continue
        c = a - d + h

        def p(z):
            x, t = z
            return t + c, x - c

        def q(z):
            x, t = z
            return c - t, c - x

        def neg(z):
            return z[0], -z[1]

        for w in range(h + 1):
            front = tuple(product((a - d // 4, a), (d, d + w)))
            rest = tuple(product((a + 4 * h, a + 2 * d), (d, d + w)))
            y = rest + tuple(map(neg, front + rest))
            assert all(x - t < c for x, t in front)
            assert all(x - t > c for x, t in y)
            for z in front:
                assert p(z)[1] <= d - h
                z = neg(z)
                assert sum(z) == sum(p(z)) < c
                assert p(q(z)) == q(p(z))
                z0, z1, z2, z3 = [v[1] for v in (z, q(z), p(z), p(q(z)))]
                assert -d - w <= z0 <= -d
                assert -d + h <= z1 <= -3 * d // 4 + h
                assert 3 * d // 4 - h <= z2 <= d - h
                assert d <= z3 <= d + w
            for z in rest + tuple(map(neg, rest)):
                assert sum(z) == sum(p(z)) > c
            # Bringing the second group inside the margin can spoil the cut.
            assert sum(neg((a + h, d + w))) <= c
            n += 1
    return n


def check_errors():
    # Logarithmic sensitivity recursion with explicit illustrative constants.
    alpha = log2(4 / 3)
    for r in range(1, 1025):
        eps_cost = log(64)
        rank_cost = 3 * log(r + 1)
        scale = log(2 * r) + rank_cost + eps_cost
        n, cost = r, 0
        while n:
            cost += 4 * eps_cost + 2 * log(n) + log(128)
            eps_cost = (4 / 3) * (eps_cost + log(16 * n) + rank_cost)
            n //= 2
        assert cost < 80 * scale * r ** alpha
    # The weaker single-mirror power 1/2 needs sensitivity 2^j.
    assert 2 ** 12 > 80 * (4 / 3) ** 12
    for t in range(4, 48):
        for k in range(1, floor(t / 2) + 1):
            for j in range(21):
                x = Fraction(j, 20)
                assert x ** (t-k) * (1 - x ** k) <= Fraction(2*k, t)
    # Two second-norm endpoints can have unbounded product norm.
    prob = Fraction(1, 169)
    assert prob * 13**2 == 1 and prob * 13**4 == 169


if __name__ == "__main__":
    check_minor()
    count = check_planes()
    check_errors()
    print(f"CB204: minor, {count} ordered reflection geometries, displacement,"
          " recurrence and adverse controls passed")
