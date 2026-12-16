"""Finite controls for VM36. Python standard library. No Wilson sampling."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import exp, log, expm1, isclose


@lru_cache(None)
def axis_corr(i, distance):
    # Stationary fair signs in time. In space condition a Markov chain to
    # close the period by taking its ordinary trace.
    r = (Q(3, 4), Q(4, 5), Q(5, 6), Q(6, 7))[i]
    d = abs(distance)
    if i == 0:
        return r ** d
    d %= 43
    return (r ** d + r ** (43 - d)) / (1 + r ** 43)


def pairing(f, g):
    # One field given by the product of four independent sign chains.
    # Offsets use the same field and are not independent observations.
    out = 0
    for x, a in f:
        for y, b in g:
            c = a * b
            for i in range(4):
                c *= axis_corr(i, y[i] - x[i])
            out += c
    return out


def shifted(f, offset):
    return [(tuple(x[i] + offset[i] for i in range(4)), a) for x, a in f]


def reflect(f, i):
    return [(x[:i] + (-x[i],) + x[i + 1:], a) for x, a in f]


def transfer_and_geometry():
    # Exact identities only. This comparison field is not assumed to obey
    # the Wilson heat estimates or the size restrictions for activation.
    f = [((0, 0, 0, 1), Q(1, 3)), ((1, 1, 1, 0), Q(2, 3))]
    coeff = (Q(1, 4), Q(-1, 2), Q(1, 4))
    h, ell, t = 3, 6, 4
    g = [(x, a * b) for j, b in enumerate(coeff)
         for x, a in shifted(f, (j * h, 0, 0, 0))]
    left = reflect(g, 0)
    right = shifted(g, (t, 0, 0, 0))
    value = pairing(left, right)
    base = pairing(reflect(f, 0), shifted(f, (t, 0, 0, 0)))
    assert value == base * (1 - Q(3, 4) ** h) ** 4 / 16
    assert value != base * (1 - Q(3, 4) ** h) ** 2 / 16
    autocorr = {k: sum(coeff[i] * coeff[j] for i in range(3)
                       for j in range(3) if j - i == k) for k in range(-2, 3)}
    assert autocorr[0] ** 3 == Q(27, 512)
    assert sum(map(abs, autocorr.values())) ** 3 == 1
    filtered, off, bound = 0, 0, 0
    for shift in product(autocorr, repeat=3):
        c = autocorr[shift[0]] * autocorr[shift[1]] * autocorr[shift[2]]
        other = shifted(right, (0,) + tuple(ell * d for d in shift))
        cross = pairing(left, other)
        filtered += c * cross
        if shift == (0, 0, 0):
            continue
        off += c * cross
        i = next(j + 1 for j, d in enumerate(shift) if d)
        x, y = (left, other) if shift[i - 1] > 0 else (other, left)
        # Reflect about the middle of the empty gap. All offsets are integer
        # after reflection, also for odd gap length.
        twice_plane = max(z[i] for z, _ in x) + min(z[i] for z, _ in y)
        move = tuple(twice_plane if j == i else 0 for j in range(4))
        xx = pairing(x, shifted(reflect(x, i), move))
        yy = pairing(y, shifted(reflect(y, i), move))
        assert xx >= 0 and yy >= 0 and cross * cross <= xx * yy
        bound = max(bound, xx, yy)
    assert filtered > 0 and filtered - off == Q(27, 512) * value
    assert abs(off) <= bound and filtered - off != Q(27, 256) * value
    # Wrongly extrapolating normalized spectral Jensen from u to 2u fails.
    first, second = Q(1, 2), (Q(1, 4) ** 2 + Q(3, 4) ** 2) / 2
    assert first ** 2 < second <= first
    print("exact reflected pairs 124, diagonal 27/512, fourth difference and Jensen controls passed")


def block_difference(J, r):
    # Direct coefficients in two disjoint windows separated by J empty sites.
    a = [(j, Q(1, J)) for j in range(J)]
    b = [(j + 2 * J, -Q(1, J)) for j in range(J)]
    pair = lambda x, y: sum(c * d * r ** abs(i - j)
                            for i, c in x for j, d in y)
    total = pair(a + b, a + b)
    var = (J + 2 * sum((J - k) * r ** k for k in range(1, J))) / J ** 2
    cov = r ** (J + 1) * sum(r ** k for k in range(J)) ** 2 / J ** 2
    assert total == 2 * (var - cov)
    assert total <= min(6 * J * (1 - r), 2 * (1 + r) / ((1 - r) * J))
    return float(total)


def binary_kl(p, q):
    return p * log(p / q) + (1 - p) * log((1 - p) / (1 - q))


def spectral_controls():
    for J in (4, 9, 16):
        fast = block_difference(J, Q(1, 2))
        slow = block_difference(J, 1 - Q(1, J ** 3))
        assert slow < fast
    print("two windows, fast and slow signs, exact rational variance passed")
    p, gamma, delta, C = 0.25, 0.5, 0.25, 2.0
    B = 1 - delta
    m = 3 * B / C
    lam = (B - gamma) / (6 * B)
    assert p < gamma < B and isclose(1.5 * B * lam, (B - gamma) / 4)
    for energy in (m / 8, m / 2, 7 * m / 8):
        k = (B - gamma) * (1 - energy / m) / 4
        assert isclose(k, (B - gamma) / 4 - C * lam * energy / 2)
    print("L, sign heat, reverse binary/log L, late tiny-overlap ratio")
    for L in (10 ** 3, 10 ** 5, 10 ** 7):
        # Visible fair sign with energy L^-2. Stationary and independent
        # endpoint mismatch probabilities are q and 1/2 respectively.
        lag = L ** p
        q = -expm1(-lag / (L * L)) / 2
        heat = 2 - 2 * q
        y = exp(-C * log(L) / (2 * L * L))
        v = y * y
        binary = binary_kl(v / 2, q * v)
        assert binary <= binary_kl(0.5, q) + 1e-9
        assert (v / 2) * log(1 / (q * v)) <= binary + log(2)
        assert heat >= 2 * exp(-lag * L ** (-gamma))
        assert abs(binary / log(L) - (2 - p) / 2) < 0.06
        # An invisible or very weak extra eigenmode can be missed by heat.
        slow_E, w = L ** (-p / 2), L ** (-10)
        T = 40 * log(L)
        a = w * exp(-T * slow_E)
        b = (1 - w) * exp(-T * 2)
        ratio = (a * exp(-slow_E) + b * exp(-2)) / (a + b)
        assert ratio > exp(-m) and isclose(ratio, exp(-slow_E))
        assert exp(-lag * slow_E) < 0.1
        print(f"{L:d} {heat:.9f} {binary/log(L):.6f} {ratio:.6f}")
    # Density 3E^2 on [0,1]. Elementary integration gives its Laplace test.
    def massless(T):
        return 3 * (2 - exp(-T) * (T * T + 2 * T + 2)) / T ** 3
    ratio = massless(1001) / massless(1000)
    assert ratio > 0.99 and ratio > exp(-m)
    assert (m / 2) ** 3 - (10 ** 7) ** (-3 * gamma) > 0.1
    print(f"massless ratio at T=1000 {ratio:.6f}, putative bound {exp(-m):.6f}")


if __name__ == "__main__":
    transfer_and_geometry()
    spectral_controls()
