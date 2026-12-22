"""Exact finite controls for OR147i. Run with python3 -B -W error."""

from fractions import Fraction as Q
from itertools import product


def transpose(x):
    return list(zip(*x))


def mul(x, y):
    cols = transpose(y)
    return [[sum(a * b for a, b in zip(row, col)) for col in cols] for row in x]


def dot(x, y):
    return sum(a * b for l, r in zip(x, y) for a, b in zip(l, r))


def minus(x, y):
    return [[a - b for a, b in zip(l, r)] for l, r in zip(x, y)]


def action(j, h, x):
    return mul(mul(j, x), transpose(h))


def turn(j, h, x):
    return minus(action(j, h, x), action(transpose(j), transpose(h), x))


def finite_transfer():
    # Four spins on a ring. D couples nearest neighbors. C is a product.
    states = list(product((-1, 1), repeat=4))
    d = [2 ** sum(x[i] == x[i - 1] for i in range(4)) for x in states]
    c = [[2 ** sum(a == b for a, b in zip(x, y)) for y in states] for x in states]
    t = [[a * b * z for b, z in zip(d, row)] for a, row in zip(d, c)]
    inv = [[Q(z * (-1) ** sum(a != b for a, b in zip(x, y)), 81 * d[i] * d[j])
            for j, (y, z) in enumerate(zip(states, row))]
           for i, (x, row) in enumerate(zip(states, c))]
    unit = [[int(x == y) for y in states] for x in states]
    assert mul(t, inv) == unit
    powers = [unit]
    for _ in range(14):
        powers.append(mul(t, powers[-1]))

    def mark(index, skew):
        return [[x[index] * int(all(a == (-b if skew and i == index else b)
                                     for i, (a, b) in enumerate(zip(x, y))))
                 for y in states] for x in states]

    total = 0
    for skew in (False, True):
        h = mark(0, skew)
        j = mul(mul(t, h), inv)
        assert mul(j, t) == mul(t, h)
        wrong = [[z * Q(d[k], d[i]) for k, z in enumerate(row)]
                 for i, row in enumerate(j)]
        failed = 0
        for n in (8, 10, 12, 14):
            for a in range(2, n // 2 + 1):
                left, right = powers[a], powers[n - a]

                def f(l):
                    return dot(powers[n - l], action(h, h, powers[l]))

                diff = f(a - 1) - f(a + 1)
                assert (diff == 0) == (2 * a == n) and diff >= 0
                assert dot(right, action(j, h, left)) == f(a - 1)
                assert dot(right, turn(j, h, left)) == diff
                assert dot(left, turn(j, h, left)) == 0
                failed += dot(right, turn(wrong, h, left)) != diff
                total += 1
        assert failed > 0
        print("skew", skew, "failures after dropping exterior weights", failed)
        # Opposite sites can share frozen neighbors. A moved skew mark
        # acts on neighbors too, so only use the multiplier in this test.
        if not skew:
            b = mark(2, False)
            k = mul(mul(t, b), inv)
            x = powers[3]
            assert turn(j, h, turn(k, b, x)) == turn(k, b, turn(j, h, x))
            assert any(dot(x, action(j, h, x)) != 0 for x in powers[2:4])
    print("trace tests", total)


def paired():
    # Diagonal spectrum with two distinct equal-energy summands.
    lam = [Q(1), Q(1), Q(4, 5), Q(2, 3)]
    total = 0
    for n in range(8, 21):
        for a in range(2, (n + 1) // 2):
            entries = [(x, y, (i + j + 1) ** 2)
                       for i, x in enumerate(lam) for j, y in enumerate(lam)]

            def f(l):
                return sum(x ** (n - l) * y ** l * w for x, y, w in entries)

            pairs = [(x ** n * w, y / x) for x, y, w in entries if x > y]
            assert f(a - 1) - f(a + 1) == sum(
                w * r ** (a - 1) * (1 - r * r) * (1 - r ** (n - 2 * a))
                for w, r in pairs)
            assert f(0) - f(1) == sum(
                w * (1 - r) * (1 - r ** (n - 1)) for w, r in pairs)
            total += 1
    print("paired spectra", total)


if __name__ == "__main__":
    finite_transfer()
    paired()
