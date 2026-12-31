"""Exact finite algebra controls for FM322. No Wilson data or fitted constants."""

from fractions import Fraction as F
from itertools import product
from math import prod


def anisotropic(x):
    return sum(F(1, sum(x) + u) for u in x) / 4


def spectrum():
    a = anisotropic((1, 0, 0, 0))
    assert all(t * anisotropic((t, 0, 0, 0)) == a for t in range(1, 16))
    # This would be forbidden by the lower in (6) with spectator one.
    assert anisotropic((1, 1, 0, 0)) < a / 2
    # At fixed integer spectator, positive mixtures obey reciprocal concavity.
    for energy_sq in ((1, 3), (2, 5), (3, 3)):
        for u in (F(1, 20), F(1, 2), F(19, 20)):
            def density(x):
                return u / (x + energy_sq[0]) + (1 - u) / (x + energy_sq[1])
            for x in range(5):
                assert density(x+1) * (x+2) >= density(x) * (x+1)
                assert 2 / density(x+1) >= 1 / density(x) + 1 / density(x+2)


def iteration():
    # (1+2^j)^(2+1/(2J)) <= 8*2^(2j), tested as integer powers.
    for J in range(1, 20):
        for j in range(J, 2*J):
            assert (1 + 2**j)**(4*J+1) <= (8 * 2**(2*j))**(2*J)
    # Symmetric difference directly from finite sets, including all sign choices.
    for R in (1, 2):
        box = set(product(range(-R, R+1), repeat=4))
        for z in box:
            shifted = {tuple(a+b for a, b in zip(x, z)) for x in box}
            overlap = prod(2*R+1-abs(t) for t in z)
            assert len(shifted ^ box) == 2 * (len(box) - overlap)
            assert len(shifted ^ box) * R <= 4 * max(map(abs, z)) * len(box)
    # Multiplicative loss summed in the sixth moment layer integral.
    assert sum(F(2)**(-k) for k in range(-2, 40)) < 8


def components():
    # Compute the mean contrast by direct pair summation, including rare laws.
    for den in (2, 10, 10**25):
        u = F(1, den)
        weights = (u, 1-u)
        means = (2, -1)
        for v in ((0, 0), (1, 7), (11, 0)):
            mean = sum(a*m for a, m in zip(weights, means))
            static = sum(a*(m-mean)**2 for a, m in zip(weights, means))
            total = static + sum(a*b for a, b in zip(weights, v))
            x = static / total
            value = sum(weights[i] * weights[j] *
                        ((means[i]-means[j])**2 - x*(v[i]+v[j]))
                        for i, j in product(range(2), repeat=2))
            assert value == 2 * x**2 * total > 0
        # A frozen standardized label keeps its full squared norm.
        assert (u*(1-u)**2 + (1-u)*u**2) / (u*(1-u)) == 1


if __name__ == "__main__":
    spectrum()
    iteration()
    components()
    print("FM322 exact controls: anisotropic obstruction, reciprocal concavity,"
          " boundary count, dilation, component contrast and rare normalization")
