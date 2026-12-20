"""Exact restricted bridge controls on finite probability spaces. No quadrature."""

from fractions import Fraction as Q
from itertools import product


def readings(pi, step, good, period, root):
    """Kernels relative to pi. root is proportional to sqrt(diag R^B)."""
    n = len(pi)
    rows = range(n)
    assert sum(pi) == 1 and all(x > 0 for x in pi)
    assert all(step[i][j] == step[j][i] > 0 for i, j in product(rows, repeat=2))
    assert all(sum(pi[j] * step[i][j] for j in rows) == 1 for i in rows)
    k = step
    for _ in range(1, period // 2):
        k = [[sum(k[i][l] * pi[l] * step[l][j] for l in rows)
              for j in rows] for i in rows]
    diag = [sum(pi[j] * k[i][j] ** 2 for j in rows) for i in rows]
    scale = diag[0] / root[0] ** 2
    assert all(root[i] > 0 and scale * root[i] ** 2 == diag[i] for i in rows)
    z = sum(pi[i] * diag[i] for i in rows)
    s = sum(pi[i] * diag[i] for i in good)
    p = s / z
    d = 1 - scale * sum(pi[i] * sum(pi[j] * k[i][j] * root[j] for j in rows) ** 2
                for i in good) / (s * z)
    # Compare the actual bounded four-label observation to the two-index trace.
    hit = Q(0)
    for i, j, u, v in product(good, rows, good, rows):
        old = k[i][j] * k[u][v]
        new = k[i][v] * k[u][j]
        weight = pi[i] * pi[j] * pi[u] * pi[v] * old ** 2
        hit += weight * (2 * old * new) / (old ** 2 + new ** 2)
    D = 1 - hit / s ** 2
    purity = sum(pi[j] * pi[v] *
                 sum(pi[i] * k[i][j] * k[i][v] for i in good) ** 2
                 for j, v in product(rows, repeat=2)) / s ** 2
    assert 1 - D == purity
    assert 0 <= d < 1 and 0 <= D < 1
    assert s * (1 - min(d, D)) <= 1
    # Equation (4), with both square roots removed by sign-aware squaring.
    a, b = 1 - d, (1 - p) * d / p
    delta = z * a ** 4 - a ** 2 - b
    assert delta <= 0 or delta ** 2 <= 4 * a ** 2 * b
    return z, p, d, D


def threshold():
    # Two refresh signs and one fully refreshed label. Drop one atom of mass .01.
    states = list(product([-1, 1], [-1, 1], [0, 1]))
    pi = [Q(1 if c else 24, 100) for _, _, c in states]
    good = range(7)
    for a, b in [(Q(7, 8), Q(4, 7)), (Q(3, 5), Q(2, 5)), (Q(1, 4), Q(1, 5))]:
        step = [[(1 + a * i * u) * (1 + b * j * v) for u, v, _ in states]
                for i, j, _ in states]
        B = 4
        yield pi, step, good, B, [a, b, a * b]


def sharp():
    # Vary q slightly with B so the three row norms are rational.
    for B in (4, 8, 12):
        r = Q(1, 400)
        e = r ** B
        n = 400 ** B // 100
        q = e * n ** 2 / (2 * n + 1)
        rho = 1 - q
        pi = [rho, q / 2, q / 2]
        sig = [0, 1, -1]
        step = [[1 + r * i * j / q for j in sig] for i in sig]
        root = [Q(1), Q(n + 1, n), Q(n + 1, n)]
        z, p, d, D = readings(pi, step, [0], B, root)
        assert z == 1 + e and p == rho / z and p >= Q(99, 100)
        assert D == 0 and d == rho * q / (n ** 2 * z)
        ratio = 4 * q * d / (rho * e ** 2)
        assert 1 - 2 / Q(n) < ratio < 1
        print("Three atoms", B, "1 - 4 q d / (rho e^2) =", 1 - ratio)


if __name__ == "__main__":
    for pi, step, good, B, values in threshold():
        z, p, d, D = readings(pi, step, good, B, [Q(1)] * len(pi))
        assert p == Q(99, 100)
        assert z == 1 + sum(r ** B for r in values)
        assert d == 1 - 1 / z
        slow = sum(r ** B for r in values if r >= Q(1, 2))
        for x in (d, D):
            cap = x / ((2 * p - 1) * (1 - x))
            assert slow <= cap
            for t in (0, 1, 7):
                assert sum(r ** (B + t) for r in values) <= (
                    cap + Q(1, 2) ** t * (1 / (p * (1 - x)) - 1))
        print("Excited spectrum", values, "d =", d, "D =", D)
    sharp()
