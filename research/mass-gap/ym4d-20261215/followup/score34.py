"""SG34 finite failure tests. Python 3.12 and SymPy 1.14, no trajectory data."""

from itertools import product

import sympy as sy


def gaussian_control():
    beta = sy.Rational(7, 3)
    for a in [sy.Rational(1, 2**k) for k in (1, 5, 20, 50)]:
        s = 1 - a**2
        inv_var = beta * (1 - s**2) / s
        # The conditional Gaussian has mean s*x and variance s/beta.
        fisher = beta**2 * (s / beta)
        assert inv_var * s / (1 - s) == fisher + beta
        assert inv_var * s / (1 - s) > fisher - beta  # wrong mixed sign
        assert inv_var / (fisher + beta) == (1 - s) / s
        assert (1 - s) / (s * a) <= 2 * a  # upper bound on -log(s)/a


def angular_diagonal():
    x, b, c, t = sy.symbols("x b c t")
    for parity, n in product((0, 1), range(7)):
        j = n + parity
        p = x**n + (b * x**(n - 1) if n else 0)
        # Apply the angle operator by d/dtheta = -sqrt(1-x^2) d/dx.
        sine = sy.sqrt(1 - x**2)
        first = -sine * sy.diff(sine**parity * p, x)
        applied = (sine * sy.diff(first, x) + t * sine * first) / sine**parity
        coeff = sy.Poly(sy.cancel(applied), x)
        assert coeff.nth(n + 1) == t * j
        diagonal = coeff.nth(n) - t * j * c
        assert sy.expand(diagonal - j**2 - t * ((j - 1) * (b if n else 0) - j * c)) == 0
        if parity:
            assert coeff.nth(n + 1) != t * n  # omitted derivative of odd factor


def ordered_field():
    # Exact quadrature for squares at frequencies at most two on each circle.
    circle = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    for triangular in (True, False):
        square = own = 0
        for (c, _), (d, _) in product(circle, repeat=2):
            # a = (sin x * (1 or cos y), cos x * sin y)
            dx, dy = (c if triangular else c * d), c * d
            square += (dx + dy)**2
            own += dx**2 + dy**2
        assert square == (1 if triangular else 2) * own


def ratio_ritz():
    # Uniform four-state law. The sign persists with eigenvalue s and the
    # second bit is resampled. A perturbed positive Gram kernel has rank two.
    points = list(product((-1, 1), repeat=2))
    one = sy.ones(4, 1)
    sign = sy.Matrix([z for z, _ in points])
    for k in (6, 12, 24, 48):
        delta = sy.Rational(1, 2**k)
        s = 1 - delta
        p = (one * one.T + s * sign * sign.T) / 4
        q = [1 + sy.Rational(t, 100) for _, t in points]
        b = sy.Matrix(4, 2, lambda i, j:
                      q[i] * (1 - delta * q[i] / 4 if points[i][0] == 2*j-1
                              else delta * q[i] / 4))
        approx = b * b.T / 2
        rel = max(abs(x / y - 1) for x, y in zip(approx, p))
        assert 0 < rel < sy.Rational(1, 20)
        eta = rel / (1 - rel)
        assert approx * one == sy.Matrix(q)
        normalized = sy.diag(*[1/w for w in q]) * b
        proj = normalized * (normalized.T * normalized).inv() * normalized.T
        omitted = sy.eye(4) - proj
        assert omitted * one == sy.zeros(4, 1)
        # Only the sign direction survives P on the centered space.
        loss = (sign.T * omitted * sign)[0] / 4
        assert s**2 * loss <= eta**2 * (1 - s**2)
        assert 1 + s * loss / (1 - s) <= 1 + eta + 2 * eta**2
        # Compare true Rayleigh quotients in the odd sector.
        def ritz_gap(basis):
            v = basis[:, 0] - basis[:, 1]
            assert not v.dot(one)
            return 1 - v.dot(p * v) / v.dot(v)

        good, raw = ritz_gap(normalized), ritz_gap(b)
        assert delta <= good <= delta * (1 + 3 * eta**2)
        if k >= 24:
            assert raw > 1000 * delta
    assert good < (1 + sy.Rational(1, 10**10)) * delta
    assert raw > 10**10 * delta
    print("Four-state control at gap 2^-48")
    print("  Relative Ritz gaps with and without row normalization",
          f"{float(good / delta):.12g}", f"{float(raw / delta):.8g}")


if __name__ == "__main__":
    gaussian_control()
    angular_diagonal()
    ordered_field()
    ratio_ritz()
    print("SG34 finite Gaussian, angular, ordering and Ritz tests passed.")
