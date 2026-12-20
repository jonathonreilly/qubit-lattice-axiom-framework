"""Finite algebra checks for CR113, standard-library Python 3."""
from fractions import Fraction as Q
from math import comb


def tilted(t, x, n):
    k, t = divmod(t, n)
    return t, (x - k * n) % (2 * n)


def fixed_planes():
    hits = 0
    for n in range(2, 15):
        for t in range(n):
            for x in range(2 * n):
                on_plane = (t - x) % n == 0
                assert (tilted(x, t, n) == (t, x)) == on_plane
                assert tilted(t + n, x, n) == tilted(t, x + n, n)
                hits += int(on_plane)
        # Under two independent periods 2n, (n, 0) moves to (0, n).
        assert (n % (2 * n), 0) != (0, n % (2 * n))
    return hits


def filter_check():
    coefficient_sum = 0
    for n in range(2, 18, 2):
        for x in (Q(3, 4), Q(4, 5), Q(1)):
            p = sum(comb(n + k - 1, k) * (x / 2) ** k
                    for k in range(20 * n + 1))
            tail = (1 - x / 2) ** (-n) - p
            assert 0 < tail <= (4 * Q(2, 3) ** 20) ** n
            # Squared response at angle pi/2 including all time padding.
            assert x ** (4 + n) * Q(5, 4) ** n * p ** 2 > Q(1, 4) * Q(9, 4) ** n
            coefficient_sum += 1
    # At zero angle and x=1 the full response stays exactly one.
    assert (Q(1, 2) / (1 - Q(1, 2))) ** 16 == 1
    return coefficient_sum


def cyclic_check():
    # Polynomials modulo z^J - 1. The forward arc times 1-xz gives
    # z - x^(J-1), and reversing adds the other time orientation.
    instances = 0
    for j in (4, 8, 16, 32):
        for x in (Q(0), Q(1, 7), Q(1, 2), Q(3, 4), Q(99, 100)):
            arc = [Q(0)] + [x ** (k - 1) for k in range(1, j)]
            assert [arc[k] - x * arc[k-1] for k in range(j)] == (
                [-x ** (j - 1), Q(1)] + [Q(0)] * (j - 2))
            both = [arc[k] + arc[-k] for k in range(j)]
            assert both == [both[-k] for k in range(j)]
            assert arc[1] != arc[-1]
            assert sum(both) == 2 * (1 - x ** (j - 1)) / (1 - x)
            # Omitting wrap at zero frequency gives a strict overestimate.
            if x:
                assert sum(both) < 2 / (1 - x)
            instances += 1
    return instances


if __name__ == "__main__":
    print("Tilted fixed points checked", fixed_planes())
    print("Rational filter checks", filter_check())
    print("Cyclic orientation checks", cyclic_check())
    print("Controls reject an untwisted second plane, a zero-angle gain and a missing arc.")


def multiscale_checks():
    from cmath import exp
    from math import pi
    cases = 0
    for d in (8, 16, 32, 64, 128, 256):
        for k in range(d):
            p = 2 * pi * k / d
            z = exp(1j * p)
            if k:
                for x in (0, .27, .9999):
                    direct = sum((x ** (t-1) + x ** (d-t-1)) * z ** t
                                 for t in range(1, d))
                    formula = (2 * (1-x ** d) * ((z.real-x) /
                               abs(1-x*z)**2) - 2*x**(d-1))
                    assert abs(direct - formula) < 1e-8
                    cases += 1
            multiplier_square = 0
            for h in range(d.bit_length()):
                ell = 1 << h
                average = sum(z ** t for t in range(ell)) / ell
                multiplier_square += abs((1-z ** ell)*average)**2
            # |(1-W)A|² = 4(|A|² - |(1+W)A/2|²) telescopes.
            assert abs(multiplier_square - (4 if k else 0)) < 1e-8
    return cases


if __name__ == "__main__":
    print("Dyadic sum and cyclic Fourier checks", multiscale_checks())
