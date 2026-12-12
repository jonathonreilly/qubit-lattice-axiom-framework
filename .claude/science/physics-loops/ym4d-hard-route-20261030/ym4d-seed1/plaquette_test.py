"""Exact central Fourier norm for the Wilson plaquette test of FINISH 2108."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import ceil, floor

ORIGIN = (0, 0, 0, 0)


def shifted(site, axis, step, side):
    result = list(site)
    result[axis] = (result[axis] + step) % side
    return tuple(result)


def edge_mask(site, axis, side):
    address = sum(x * side**i for i, x in enumerate(site))
    return 1 << (4 * address + axis)


def face_mask(site, axis, other, side):
    return (edge_mask(site, axis, side)
            ^ edge_mask(shifted(site, axis, 1, side), other, side)
            ^ edge_mask(shifted(site, other, 1, side), axis, side)
            ^ edge_mask(site, other, side))


def walsh_counts():
    """Coefficient per subset, in units of R(2 beta), R(4 beta), R(6 beta) over 64."""
    rows = {}
    for size in (1, 3, 5):
        counts = [0, 0, 0]
        for signs in product((-1, 1), repeat=6):
            field = sum(signs)
            if field == 0:
                continue
            factor = 1 if field > 0 else -1
            for sign in signs[:size]:
                factor *= sign
            counts[abs(field) // 2 - 1] += factor
        rows[size] = counts
    return rows


def torus_coefficients(side):
    """Push each of the four exact updates to Walsh characters of actual positive links."""
    p = face_mask(ORIGIN, 0, 1, side)
    edges = ((ORIGIN, 0), (ORIGIN, 1),
             (shifted(ORIGIN, 0, 1, side), 1), (shifted(ORIGIN, 1, 1, side), 0))
    coefficients = defaultdict(lambda: [0, 0, 0])
    counts_by_size = walsh_counts()
    for site, axis in edges:
        faces = []
        for other in range(4):
            if other != axis:
                faces.append(face_mask(site, axis, other, side))
                faces.append(face_mask(shifted(site, other, -1, side), axis, other, side))
        for size, counts in counts_by_size.items():
            for subset in combinations(faces, size):
                boundary = p
                for face in subset:
                    boundary ^= face
                for i, count in enumerate(counts):
                    coefficients[boundary][i] += count
    del coefficients[0]
    return coefficients.values()


def bessel_bounds(t, depth=12):
    """GL4, starting with 0 <= I_(d+1)/I_d <= t/(2(d+1))."""
    lo, hi = Fraction(0), t / (2 * (depth + 1))
    for n in range(depth - 1, 0, -1):
        lo, hi = t / (2 * (n + 1) + t * hi), t / (2 * (n + 1) + t * lo)
    return lo, hi


def haar_mean_bounds(t, order=16):
    """Enclose Z'(t)/Z(t) by positive series, independently of the continued fraction."""
    term = mass = Fraction(1)
    weighted = Fraction(1, 2)
    for k in range(1, order + 1):
        term *= t**2 / (4 * k * (k + 1))
        mass += term
        weighted += term / (k + 2)
    ratio = t**2 / (4 * (order + 1) * (order + 2))
    if ratio >= 1:
        raise ArithmeticError("The geometric tail bound requires ratio < 1")
    tail = term * ratio / (1 - ratio)
    lo = t * weighted / (2 * (mass + tail))
    hi = t * (weighted + tail / (order + 3)) / (2 * mass)
    return lo, hi


def linear_bounds(counts, bounds):
    lo = hi = Fraction(0)
    for weight, (lower, upper) in zip(counts, bounds):
        lo += weight * (lower if weight >= 0 else upper)
        hi += weight * (upper if weight >= 0 else lower)
    return lo, hi


def absolute_bounds(lo, hi):
    return max(lo, -hi, 0), max(-lo, hi)


def torus_norm(beta, coefficients):
    bounds = [haar_mean_bounds(k * beta) for k in (2, 4, 6)]
    lower = upper = Fraction(0)
    for counts in coefficients:
        lo, hi = absolute_bounds(*linear_bounds(counts, bounds))
        lower += lo
        upper += hi
    return lower / 256, upper / 256  # 64 signs and four edges


def formula_norm(beta):
    bounds = [bessel_bounds(k * beta) for k in (2, 4, 6)]
    lo, hi = linear_bounds((115, -4, -9), bounds)
    return lo / 32, hi / 32


def main():
    scale = 10**6
    for side in (2, 4):
        coefficients = torus_coefficients(side)
        for beta in (Fraction(1, 2), Fraction(4, 5), Fraction(1)):
            lo, hi = torus_norm(beta, coefficients)
            flo, fhi = formula_norm(beta)
            assert max(lo, flo) <= min(hi, fhi)
            lower, upper = floor(scale * lo), ceil(scale * hi)
            assert lower < scale * lo <= scale * hi < upper
            assert lower < scale * flo <= scale * fhi < upper
            print(f"N={side} beta={beta}  {lower}/{scale} < K < {upper}/{scale}")

    # The note proves strict increase to beta=1. Locate the unique root on a rational grid.
    left, right = 0, scale
    while right - left > 1:
        mid = (left + right) // 2
        lo, hi = formula_norm(Fraction(mid, scale))
        if hi < 1:
            left = mid
        elif lo > 1:
            right = mid
        else:
            raise ArithmeticError("Increase continued fraction depth")
    smallest = torus_coefficients(2)
    assert torus_norm(Fraction(left, scale), smallest)[1] < 1
    assert torus_norm(Fraction(right, scale), smallest)[0] > 1
    print(f"endpoint  {left}/{scale} < beta_star < {right}/{scale}")


if __name__ == "__main__":
    main()
