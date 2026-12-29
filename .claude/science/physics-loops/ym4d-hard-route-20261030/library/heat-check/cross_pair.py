"""Check the mixed pair directly by spherical quadrature, with exact arithmetic."""

from itertools import product

import sympy as sp


def sphere():
    """Weights for the axes and cube corners, exact through degree four."""
    for i in range(3):
        for sign in (-1, 1):
            yield sp.Rational(1, 15), tuple(sign * int(j == i) for j in range(3))
    for v in product((-1, 1), repeat=3):
        yield sp.Rational(3, 40), tuple(x / sp.sqrt(3) for x in v)


def check():
    energy, momentum, s = sp.symbols("E p s", positive=True)
    # Move the separation (1,1,0,0)/sqrt(2) to the time axis.
    a = 1 / sp.sqrt(2)
    u = sp.Matrix([[a, a, 0, 0], [a, -a, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    assert u * u.T == sp.eye(4)
    x = u * sp.diag(2, -1, 1, -2) * u.T
    y = u * sp.diag(-5, -3, 5, -1) * u.T
    assert (x * y).trace() == x.trace() == 0
    scalar = tensor = 0
    for w, n in sphere():
        d = sp.Matrix([-energy] + [sp.I * momentum * a for a in n])
        r = d * d.T - s * sp.eye(4)
        scalar_part = (x * r).trace() * (y * r).trace()
        scalar += w * scalar_part
        tensor += w * ((x * r * y * r).trace() - scalar_part / 3)
    q = energy**2 - s
    scalar = sp.expand(scalar).subs(momentum**2, q).expand()
    tensor = sp.expand(tensor).subs(momentum**2, q).expand()
    assert scalar == 0
    # The reflected spatial curl contributes s*q²/3 before radial integration.
    # The two energy derivatives replace multiplication by distance squared.
    radial = sp.diff(q ** sp.Rational(5, 2), energy, 2)
    assert sp.simplify(tensor * sp.sqrt(q) - s * radial / 3) == 0
    print("scalar =", scalar)
    print("tensor =", tensor)
    print("radial identity verified")


if __name__ == "__main__":
    check()
