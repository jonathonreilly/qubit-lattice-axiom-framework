"""Rational checks of RN169i and finite tests of the angular split."""
from fractions import Fraction as F
from math import factorial

import numpy as np


def exp_bounds(x):
    assert 0 < x < 1
    val = sum(x**j / factorial(j) for j in range(19))
    return val, val + F(3, factorial(19))


def mass(a):
    # log(2) = 2 atanh(1/3), with a geometric upper tail.
    log_lo = 2 * sum(F(1, 3**j * j) for j in range(1, 40, 2))
    log_hi = log_lo + F(9, 4 * 41 * 3**41)
    lo = exp_bounds(a * log_lo)[0]
    hi = exp_bounds(a * log_hi)[1]
    return tuple(2 / (7 * a) / (1 - F(8, 7) / y) for y in [hi, lo])


def transport():
    # A thin signed input separates the midpoint reversal from omission.
    rng = np.random.default_rng(231)
    h = rng.uniform(size=(6, 3, 5))
    v = rng.normal(size=(6, 6))
    upper = np.linalg.qr(v)[0]
    c = upper @ np.diag([10, 3, 1, .7, .5, .2]) @ upper.T
    low = upper[:, 2:] @ np.diag([1, .7, .5, .2]) @ upper[:, 2:].T
    high = c - low

    def image(y):
        return np.einsum("azx,ab,bzw->xw", h, y, h)

    # Compute a fourth trace instead as the joined disk of eight triangles.
    # Each test joins the two radii pointing out of the side midpoint.
    def disk(y):
        return np.einsum(
            "aij,ab,bik,clk,cd,dls,ers,ef,fru,gtu,gh,htj->",
            h, y, h, h, y, h, h, y, h, h, y, h, optimize=True
        )

    for y in [low, high, c]:
        block = image(y)
        fourth = np.trace(np.linalg.matrix_power(block, 4))
        assert np.isclose(disk(y), fourth, rtol=2e-12)
        d = np.einsum("azx,bzx->ab", h, h)
        assert np.isclose(np.trace(block), np.trace(d @ y))
    assert np.linalg.eigvalsh(image(np.eye(6) - low)).min() > -1e-9
    assert np.linalg.norm(image(c) - image(low) - image(high)) < 1e-10
    # Reversing just one side list changes this test.
    error = abs(disk(high[:, ::-1]) / disk(high) - 1)
    assert error > .02
    print("disk reversal relative change", float(error))


def main():
    lo = F("0.8152037")
    hi = F("0.8152038")
    assert mass(lo)[0] > 1 > mass(hi)[1]
    assert mass(F("0.816678"))[1] < 1
    assert F(8, 7)**5 < 2 and lo > F(3, 5)
    for q, p in [(3, 2), (0, 7), (-4, -3), (1, -5)]:
        x = F(8*q - 3*p, 14)
        assert x + F(p, 2) == F(4, 3)*(q - x) == F(2*(2*q+p), 7)
    print("averaging mass minus one", float(mass(lo)[0]-1), float(mass(hi)[1]-1))
    # A missing Jacobian under doubling would give infinite mass here.
    assert F(8, 7) * exp_bounds((1-lo)*F(2, 3))[0] > 1
    transport()


if __name__ == "__main__":
    main()
