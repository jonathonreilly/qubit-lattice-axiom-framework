"""Finite algebra tests for alternating spatial calibration. No Wilson verification."""

from fractions import Fraction as F
from itertools import product
from math import cos, pi


def inner(x, y):
    return sum(a * b for a, b in zip(x, y))


def trapezoid():
    # A nonsymmetric two-edge polynomial with nonzero radial gradients.
    def polynomial(x):
        return x[0] ** 3 * x[2] + x[1] * x[3] ** 2 + x[0] * x[3]

    def gradient(x):
        a, b, c, d = x
        return (3 * a * a * c + d, d * d, a**3, 2 * b * d + a)

    def radial(x, i):
        return inner(x[i:i + 2], gradient(x)[i:i + 2])

    def crossing(x, y):
        g = gradient(x)
        return sum((g[j] - x[j] * radial(x, j // 2 * 2)) * (x[j] - y[j])
                   for j in range(4))

    def error(x, y):
        dx = [a - b for a, b in zip(x, y)]
        leading = inner(gradient(x), dx) + inner(gradient(y), dx)
        normal = sum(inner(dx[i:i + 2], dx[i:i + 2]) *
                     (radial(x, i) - radial(y, i)) for i in (0, 2))
        return leading - 2 * (polynomial(x) - polynomial(y)) - normal / 2

    def circle(t):
        d = 1 + t * t
        return F(1 - t * t, d), F(2 * t, d)

    points = [circle(i) + circle(j) for i, j in product(range(-2, 3), repeat=2)]
    worst = 0
    for x, y in product(points, repeat=2):
        exact = crossing(x, y) - crossing(y, x)
        residual = exact - 2 * (polynomial(x) - polynomial(y))
        assert residual == error(x, y) == -error(y, x)
        worst = max(worst, abs(residual))
    assert worst > F(1, 10)  # The odd remainder is genuinely present.
    # At arbitrary ambient x, constant/linear/quadratic terms in x-y vanish.
    # Here the degree after substitution is at most six, so use exact differences.
    for x in points:
        def value(t):
            return error(x, tuple(a + i * t for i, a in enumerate(x, 1)))
        assert value(0) == 0
        assert 45 * (value(1) - value(-1)) - 9 * (value(2) - value(-2)) + (
            value(3) - value(-3)) == 0
        assert 270 * (value(1) + value(-1)) - 27 * (value(2) + value(-2)) + 2 * (
            value(3) + value(-3)) == 0
    print("two-ended projected gradient, nonzero skew remainder and cubic cancellation")


def calibration():
    for r in (F(1, 10), F(1, 3), F(3, 4), F(99, 100)):
        q = r + 1 / r - 2
        c = r / (1 - r * r)
        # Wick covariance at each lag is geometric in r^2.
        alternating = (q * c) ** 2 / 2 * (1 - r**2) / (1 + r**2)
        L = q / (2 * (q + 2))
        # For a two-sided linear score, compute the lag-zero and lag-one
        # covariances by pairing the two independent factors in Wick's formula.
        inv = {-1: -1, 0: q + 2, 1: -1}
        def cx(i, j):
            return c * r ** abs(i - j)
        def mixed(i, j):
            return sum(a * cx(i, j + u) for u, a in inv.items())
        def ss(lag):
            cs = sum(a * mixed(u, lag) for u, a in inv.items())
            return L**2 * (cx(0, lag) * cs + mixed(0, lag) * mixed(lag, 0))
        assert ss(0) - 2 * ss(1) == L * q * c == alternating
        assert ss(2) == ss(3) == 0
        assert ss(0) + 2 * ss(1) != alternating
        # Expanding the two-ended score in a finite alternating string
        # must leave 4f from each interior gradient contribution.
        values = [F((i + 1) ** 3 % 13, 7) for i in range(8)]
        actual = sum((-1)**i * L * values[i] * sum(a * values[(i + j) % 8]
                     for j, a in inv.items()) for i in range(8))
        expected = sum((-1)**i * q * x**2 / 2 for i, x in enumerate(values))
        assert actual == expected and actual
    print("alternating score, endpoint factor four, Ward pairing and Gaussian normalization")


def stencil():
    for j in (0, 1, 5, 13):
        # Build the real-space coefficients by paths, then compare the
        # symbol against the residual Hessian on the entire finite grid.
        zero = (0, 0, 0)
        walk = {zero: F(1, 16)}
        kernel = {}
        for _ in range(j + 1):
            nxt = {}
            for z, w in walk.items():
                kernel[z] = kernel.get(z, 0) + w
                for i in range(3):
                    for s in (-1, 1):
                        y = tuple(a + s * (i == k) for k, a in enumerate(z))
                        nxt[y] = nxt.get(y, 0) + w / 8
            walk = nxt
        assert sum(kernel.values()) == F(1, 4) * (1 - F(3, 4)**(j + 1))
        for p in product((0, pi / 3, pi / 2, pi), repeat=3):
            q = sum(2 * (1 - cos(x)) for x in p)
            t = sum(float(w) * cos(inner(z, p)) for z, w in kernel.items())
            assert abs((2 * (q + 2) * t - 1) + ((6 - q) / 8)**(j + 1)) < 5e-13
    print("finite path stencil and exact Hessian residual, including both endpoint frequencies")


if __name__ == "__main__":
    trapezoid()
    calibration()
    stencil()
