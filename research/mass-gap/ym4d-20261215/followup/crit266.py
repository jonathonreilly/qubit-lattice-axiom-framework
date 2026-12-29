"""CR266. Exact small-cell checks of the algebra, without an asymptotic claim.

Python 3, standard library. The raw two-copy integrals use positive bonds and
both spatial half actions on a periodic 2^3 row. The independent computation
uses the eight scalar normal modes. All tests use rational arithmetic.
"""
from fractions import Fraction as F
from math import prod


def zeros(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def det(a):
    # All input matrices here are positive definite.
    a = [row[:] for row in a]
    out = 1
    for j, row in enumerate(a):
        assert row[j] > 0
        out *= row[j]
        for i in range(j + 1, len(a)):
            if not a[i][j]:
                continue
            scale = a[i][j] / row[j]
            for k in range(j, len(a)):
                a[i][k] -= scale * row[k]
    return out


def add_bond(a, i, j, weight):
    a[i][i] += weight
    a[j][j] += weight
    a[i][j] -= weight
    a[j][i] -= weight


sites = range(8)
all_sites = set(sites)


def raw_det(period, mass_sq, mask, bad_half=False):
    a = zeros(16 * period)
    for sheet in range(2):
        for t in range(period):
            x = [8 * (sheet * period + t) + j for j in sites]
            y = [8 * (sheet * period + (t + 1) % period) + j for j in sites]
            z = y[:]
            if t + 1 == period:
                for j in mask:
                    y[j] += (1 - 2 * sheet) * 8 * period
            for j in sites:
                add_bond(a, x[j], y[j], F(1))
            for row in (x, z if bad_half else y):
                for j in sites:
                    a[row[j]][row[j]] += mass_sq / 2
                    for step in (1, 2, 4):
                        add_bond(a, row[j], row[j ^ step], F(1, 2))
    return det(a)


def character(j, x):
    return (-1) ** bin(j & x).count("1")


def multiplier(values, subset):
    return [[sum(values[j] * character(j, x ^ y) for j in sites) / 8
             for y in sorted(subset)] for x in sorted(subset)]


def normal_mode_test(period, mass_sq, chosen):
    # cosh(w)=1+d/2. For M=1,2 the two thermal covariance blocks
    # nu/alpha and nu*alpha are rational functions of d.
    d = [mass_sq + 4 * bin(j).count("1") for j in sites]
    c = [1 + x / 2 for x in d]
    if period == 1:
        q = [2 / x for x in d]
        p = [1 + x for x in c]
        spectral_sq = prod((x - 1) / (x + 1) for x in c)
    else:
        assert period == 2
        q = [x / (x * x - 1) for x in c]
        p = c
        spectral_sq = prod(1 - 1 / (x * x) for x in c)

    base = raw_det(period, mass_sq, set())
    ratios = {}
    for subset in (all_sites, chosen, all_sites - chosen):
        observed_sq = base / raw_det(period, mass_sq, subset)
        covariance_sq = 1 / (det(multiplier(q, subset)) * det(multiplier(p, subset)))
        assert observed_sq == covariance_sq
        ratios[frozenset(subset)] = observed_sq
    full = ratios[frozenset(all_sites)]
    assert full == spectral_sq
    left = ratios[frozenset(all_sites - chosen)] / (full * ratios[frozenset(chosen)])
    inverse = prod(det(multiplier([1 / z for z in block], chosen)) for block in (q, p))
    assert left == 1 / (ratios[frozenset(chosen)] * inverse)
    assert left >= 1
    assert left != ratios[frozenset(all_sites - chosen)] / ratios[frozenset(chosen)]
    # A swapped closing time bond with an unswapped spatial half is different.
    assert base / raw_det(period, mass_sq, chosen, True) != ratios[frozenset(chosen)]
    return full


def noise_test():
    # Exact finite Fourier expansion in the characters of (Z/2)^3.
    # Use both canonical blocks of a pure, non-product Gaussian state.
    small, far = {0, 1, 3}, {4, 6, 7}
    for exponent in (-1, 1):
        widths = [F((j + 1) ** 2) ** exponent / 2 for j in sites]
        cov = multiplier(widths, all_sites)
        plus, minus = zeros(8), zeros(8)
        for n in sites:
            u = [F(character(n, x)) if x in small else F(0) for x in sites]
            v = [sum(u[x] * cov[x][y] for x in small) / 8 if y in far else F(0)
                 for y in sites]
            for x in sites:
                for y in sites:
                    plus[x][y] += (u[x] + v[x]) * (u[y] + v[y]) / 2
                    minus[x][y] += (u[x] - v[x]) * (u[y] - v[y]) / 2
        errors = []
        for x in small | far:
            for y in small | far:
                joint = cov[x][y]
                separate = joint if (x in small) == (y in small) else 0
                assert joint + minus[x][y] == separate + plus[x][y]
                errors.append(joint + plus[x][y] - separate - minus[x][y])
        assert any(errors)  # reversing the signs fails


def mask_test():
    # Expand the truncated annihilator into the original creation and
    # annihilation basis. A profile correction can create vacuum excitations.
    roots = [F(2 * j + 1, j + 2) for j in sites]
    h = [F(1), F(1), F(1, 2), F(1, 4)] + [F(0)] * 4
    for j in sites:
        norm = creation = dual = F(0)
        for k in sites:
            f = sum(h[x] * character(j ^ k, x) for x in sites) / 8
            r = roots[j] / roots[k]
            ann = f * (r + 1 / r) / 2
            cre = f * (r - 1 / r) / 2
            norm += ann**2 + cre**2
            creation += cre**2
            dual += f**2 * (r**2 + r**-2)
        assert norm == dual / 2
        assert creation > 0 and norm - creation != dual / 2


if __name__ == "__main__":
    for length in (1, 2):
        for mass in (F(1, 4), F(9, 4)):
            value = normal_mode_test(length, mass, {0, 1, 3})
            print("M", length, "mass squared", mass, "full purity squared", value)
    noise_test()
    mask_test()
    print("Exact replica, covariance, paired noise and oscillator identities agree.")
    print("Detected omitted full factor, wrong seam half, reversed signs and omitted creation.")
