"""Small rational controls for tensor220x. No Wilson spectrum is assumed."""
from fractions import Fraction as Q
from itertools import product


def transpose(a):
    return list(zip(*a))


def mult(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in transpose(b)] for row in a]


def scale(a, r):
    return [[r * x for x in row] for row in a]


def total(a):
    return sum(map(sum, a))


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def sandwich(a):
    c = [[Q(3, 4), Q(1, 4)], [Q(1, 4), Q(3, 4)]]
    return scale(mult(mult(c, a), c), 1 / total(a))


def product_distance(a, b, n):
    from math import prod
    u, v = sum(a, []), sum(b, [])
    return sum(abs(prod(u[i] for i in key) - prod(v[i] for i in key))
               for key in product(range(4), repeat=n))


def outer(x):
    return [[a * b for a in x] for b in x]


def mean_rows(rows):
    return [[sum(row) / len(rows) for row in zip(*lines)]
            for lines in zip(*(outer(x) for x in rows))]


def difference(a, b):
    return sum(abs(x - y) for u, v in zip(a, b) for x, y in zip(u, v))


def main():
    # In row Haar coordinates the two-state vacuum has these positive entries.
    k = 10**9
    v = [Q(k * k - 1, k * k + 1), Q(2 * k, k * k + 1)]
    assert sum(x**2 for x in v) == 1
    p = v[1]**2
    assert 4 * 10**6 * p < Q(1, 10**9)
    top = outer(v)
    for rho in [Q(1, 10**30), Q(1, 2), 1 - Q(1, 10**9)]:
        a = [[(1 - rho) * top[i][j] + rho * int(i == j) for j in range(2)]
             for i in range(2)]
        assert det(a) == rho
        # The grid contains both unit coordinate columns. No vacuum input here.
        j = sandwich(a)
        assert det(j) == rho / (4 * total(a)**2)
        assert total(a) >= 1 and det(j) >= rho / 64
        if rho < Q(1, 128):
            distance = product_distance(j, sandwich(top), 4)
            assert distance**2 <= (1 + 4096 * rho**2)**4 - 1
        else:
            assert product_distance(j, sandwich(top), 4) > Q(1, 8)
        if rho > Q(9, 10):
            assert det(j) > Q(1, 17)
            # Two copies with independent labels have a nonsingular off-diagonal block.
            assert (j[0][0] * j[1][1])**2 - (j[0][1] * j[1][0])**2 > 0
            # A repeated display has no mass on the row (0,1).
            assert sum(j[0]) * sum(j[1]) > Q(1, 5)
    # Removing the acceptance floor permits a false signal in a fast refresh.
    rho = Q(1, 10**6)
    off = (1 - rho) / 10**15
    small = [[rho + off, off], [off, rho + off]]
    assert total(small) < Q(1, 2) and det(sandwich(small)) > Q(1, 17)
    # The midpoint is uniform. A signed rank-two fit with both excess and deficit.
    p_rows = [[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1, 2)]]
    m_rows = [[Q(3, 4), Q(1, 2)], [Q(1, 2), Q(1, 4)]]
    eps = difference(p_rows, m_rows) / 2
    assert det(m_rows) < 0 and eps == Q(1, 4)
    clipped = [[min(x, abs(y) / max(1, sum(map(abs, m)))) for x, y in zip(p, m)]
               for p, m in zip(p_rows, m_rows)]
    longer = mean_rows(p_rows)
    assert longer == scale(mult(transpose(p_rows), p_rows), Q(1, 2))
    assert total(clipped) / 2 >= 1 - eps
    assert difference(longer, mean_rows(clipped)) <= 2 * eps - eps**2
    assert total(mean_rows(m_rows)) > 1  # using the uncut rows can add mass
    # Genuine signed entries, a uniform stationary first marginal, and rare columns.
    p3 = [[Q(15, 32), Q(15, 32), Q(1, 16)]] * 2
    m3 = [[Q(9, 16), Q(7, 16), Q(-1, 16)], [Q(7, 16), Q(7, 16), Q(1, 16)]]
    cost = difference(p3, m3) / 2
    q3 = [[min(x, abs(y) / max(1, sum(map(abs, m)))) for x, y in zip(p, m)]
          for p, m in zip(p3, m3)]
    assert q3[0][2] > 0 and sum(q3[0]) < 1
    assert difference(mean_rows(p3), mean_rows(q3)) <= 2 * cost - cost**2
    # Two ordered signs given an imperfect row bit. The residual on the second
    # sign has positive return after averaging the first private coin separately.
    law = {}
    for z, a, b in product((-1, 1), repeat=3):
        law[z, a, b] = Q((2 + z * a) * (2 + z * b), 32)
    assert sum(law.values()) == 1
    for a in (-1, 1):
        assert sum(p * (b - Q(a, 4)) for (_, x, b), p in law.items() if x == a) == 0
    means = {z: 2 * sum(p * (b - Q(a, 4)) for (w, a, b), p in law.items() if z == w)
             for z in (-1, 1)}
    assert means == {-1: Q(-3, 8), 1: Q(3, 8)}
    rho = Q(2, 3)
    expected = sum(Q(1 + rho * z * w, 4) * means[z] * means[w]
                   for z, w in product((-1, 1), repeat=2))
    direct = sum(Q(1 + rho * z * w) * p * q * (b - Q(a, 4)) * (d - Q(c, 4))
                 for (z, a, b), p in law.items() for (w, c, d), q in law.items())
    assert direct == expected == rho * Q(9, 64)
    shared = sum(p * (b - Q(a, 4))**2 for (_, a, b), p in law.items())
    assert shared == Q(15, 16) and shared > direct
    print("Exact rational tests passed for the rare bit, product, floor, midpoint and residuals.")


if __name__ == "__main__":
    main()
