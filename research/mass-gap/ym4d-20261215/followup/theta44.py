"""TH44 finite identity and exponent diagnostics. No Wilson samples."""
from fractions import Fraction as F
from math import exp, log, pi, log1p
from itertools import product


def add_cost(a, b):
    """Negative logarithm of a sum from two negative logarithms."""
    return min(a, b) - log1p(exp(-abs(a - b)))


def charged_bits(v):
    # Three independent bits, one-period correlation v**2.
    weights = [((1 + v) / 2) ** (3 - a.bit_count()) *
               ((1 - v) / 2) ** a.bit_count() for a in range(8)]
    norm = sum(x * x for x in weights)
    error = 1 - max(weights) ** 2 / norm
    single = (1 - v) ** 2 / (2 * (1 + v * v))
    assert error == 1 - (1 - single) ** 3
    D = F(0)
    for g in range(1, 8):
        q = sum(x * weights[a ^ g] for a, x in enumerate(weights)) / norm
        # Independent diagonalization by the eight real characters.
        char = sum((-1) ** ((g & e).bit_count()) * v ** (2 * e.bit_count())
                   for e in range(8)) / (1 + v ** 2) ** 3
        assert q == char == ((1 - v * v) / (1 + v * v)) ** g.bit_count()
        D += q
    assert 2 * error <= D and max(F(0), D - 7 * error) ** 2 <= 28 * error
    return float(D), float(error)


def powers():
    A = 1 << 16
    kappa = log(2) / 8
    b = kappa / (2 * A)
    C = 2 * 320 ** 2 * 16 ** 6
    L = log(2 * C)
    cost = 2 * kappa * A - log(8)
    cases = 0
    for j in range(9):
        w = A << j
        assert cost >= b * w * w + L
        assert 3 * log(128 * w ** 3) - w * log(2) <= -2 * kappa * w - 1
        X = 16 * w ** 2
        for offset, tall in product((0, 2, 3 * X // 2, 3 * X - 2), (False, True)):
            n = X + offset
            T = 2 * ((n * n + 31) // 32) if tall else n
            assert T <= 64 * 16 * w ** 4
            f = cost
            for size in (T, n):
                f = add_cost(f, 2 * kappa * w ** 2) - log(80 * size / X)
            assert f >= b * w ** 2 / 2
            for _ in range(2):
                f = n / (16 * w) * (f - log(16))
            assert f >= b / 4 * (n / 16) ** 2
            cases += 1
        cost = add_cost(4 * cost, 2 * kappa * w ** 2) - log(C)
    return cases


if __name__ == '__main__':
    assert 2 * (1e-10 + 56 * (1 + 1e-5)**(2/3) *
                (1e-20 + 1e-18)**(1/3)) < 1/4096
    print("rectangular paths", powers())
    for v in (F(1, 2), F(15, 16), F(1023, 1024)):
        D, err = charged_bits(v)
        print("v = %s  D = %.9g  h = %.9g" % (v, D, err))
    for x in (2 * pi, 48):
        z = exp(-x/2)
        d = log1p(z) - log1p(-z)
        assert (d < 1/4096) == (x == 48)
        print("oscillator sE = %.8g  deficit = %.8g" % (x, d))
    for rarity in (F(1, 2), F(1, 10**9)):
        r = F(10**6 - 1, 10**6)
        p = ((1 - rarity) * (1 - r) + r, rarity * (1 - r),
             (1 - rarity) * (1 - r), rarity * (1 - r) + r)
        # Trace of P^2 from entries, including the rare state.
        assert p[0]**2 + 2*p[1]*p[2] + p[3]**2 == 1 + r**2
        assert (1 + r)**2 / (1 + r*r) > F(199, 100)
    z = F(1, 10**8)
    assert 1 + z - 2 * F(1, 2) == z
    assert 1 + z*z - 2 * F(1, 2)**2 > F(1, 2)
    print("rare bit and signed-power controls passed")
