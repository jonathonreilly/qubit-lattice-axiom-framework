"""Exact enclosures for the ordered Wilson draws in FINISH row 2112."""

from fractions import Fraction as Q
from math import ceil, floor, isqrt


def haar_half_trace_moment(order):
    # Multiplication by the fundamental character sends k to k+1 and, at k>0,
    # to k-1. The trivial-character coefficient is its Haar integral.
    multiplicities = {0: 1}
    for _ in range(order):
        product = {}
        for label, count in multiplicities.items():
            product[label + 1] = product.get(label + 1, 0) + count
            if label > 0:
                product[label - 1] = product.get(label - 1, 0) + count
        multiplicities = product
    return Q(multiplicities.get(0, 0), 2**order)


def neighbors(point, side):
    result = []
    for axis in range(3):
        for sign in (-1, 1):
            adjacent = list(point)
            adjacent[axis] = (point[axis] + sign) % side
            result.append(tuple(adjacent))
    return result


def normalization_checks():
    m0, m1, m2, m3, m4 = (haar_half_trace_moment(k) for k in range(5))
    assert (m0, m1, m2, m3, m4) == (1, 0, Q(1, 4), 0, Q(1, 8))
    assert m2 / 2 == Q(1, 8) and m4 / 24 == Q(1, 192)
    assert m4 / 6 - m2**2 / 2 == -Q(1, 96)
    u, v = (0, 0, 0), (1, 0, 0)
    assert neighbors(u, 2).count(v) == 2
    for side in (3, 4):
        upins = set(neighbors(u, side)) - {v}
        vpins = set(neighbors(v, side)) - {u}
        assert len(upins) == len(vpins) == 5
        marked = (side - 1, 0, 0)
        assert marked in upins
        assert upins & vpins == ({marked} if side == 3 else set())
    print("Haar moments 1, 0, 1/4, 0, 1/8. Log derivative starts s/4 - s^3/96.")
    print("Distinct pin sets on side four. One shared pin on side three. Double bond on side two.")


def scaled_bessel(order, beta):
    # I_j(beta) divided by (beta/2)^j / j!. Bound the positive series tail.
    z = beta**2 / 4
    partial = term = Q(1)
    for k in range(1, 10):
        term *= z / (k * (k + order))
        partial += term
    first_omitted = term * z / (10 * (10 + order))
    ratio = z / (11 * (11 + order))
    assert 0 <= ratio < 1
    return partial, partial + first_omitted / (1 - ratio)


def response_bounds(beta, rlo, rhi, slo, shi):
    assert 0 <= rlo <= rhi < 1
    return (beta * (slo * (1 - rhi**2) + 5 * rlo) / 4,
            beta * (shi * (1 - rlo**2) + 5 * rhi) / 4)


def response_interval(beta):
    assert 0 < beta <= 1
    one_lo, one_hi = scaled_bessel(1, beta)
    two_lo, two_hi = scaled_bessel(2, beta)
    rlo = beta * two_lo / (4 * one_hi)
    rhi = beta * two_hi / (4 * one_lo)
    scale = 10**12
    root = isqrt(15 * scale**2)
    assert root**2 < 15 * scale**2 < (root + 1)**2
    series = response_bounds(beta, rlo, rhi, Q(root, scale), Q(root + 1, scale))

    # A second enclosure uses the continued fraction and the square-root
    # endpoints used by the Lean arithmetic statements.
    rlo, rhi = Q(0), beta / 14
    for j in range(5, 0, -1):
        base = 2 * (j + 1)
        rlo, rhi = beta / (base + beta * rhi), beta / (base + beta * rlo)
    slo, shi = Q(3872983346, 10**9), Q(3872983347, 10**9)
    assert slo**2 < 15 < shi**2
    cf = response_bounds(beta, rlo, rhi, slo, shi)
    assert cf[0] <= series[0] <= series[1] <= cf[1]
    return cf


def decision(beta):
    lo, hi = response_interval(beta)
    if hi < 1:
        return "pass"
    if lo > 1:
        return "fail"
    raise ArithmeticError(f"Threshold undecided at {beta}")


def main():
    normalization_checks()
    scale = 10**6
    for beta, expected in [(Q(1, 2), "pass"), (Q(4, 5), "pass"), (Q(1), "fail")]:
        lo, hi = response_interval(beta)
        low = floor(scale * lo)
        high = ceil(scale * hi)
        assert Q(low, scale) < lo <= hi < Q(high, scale)
        assert decision(beta) == expected
        print(f"beta={beta}  {low}/{scale} < K < {high}/{scale} ({expected})")

    # The written proof gives a unique crossing. Bisect the millionth grid.
    left, right = 4 * scale // 5, scale
    while right - left > 1:
        middle = (left + right) // 2
        if decision(Q(middle, scale)) == "pass":
            left = middle
        else:
            right = middle
    assert decision(Q(left, scale)) == "pass" and decision(Q(right, scale)) == "fail"
    print(f"{left}/{scale} < beta_star < {right}/{scale}")


if __name__ == "__main__":
    main()
