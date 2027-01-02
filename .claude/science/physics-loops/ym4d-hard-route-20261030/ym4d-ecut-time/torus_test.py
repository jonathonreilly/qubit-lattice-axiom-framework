"""Exact rational enclosures for the row 2098 Wilson transfer test."""

from fractions import Fraction
from itertools import combinations, product
from math import factorial


def bessel_bounds(order, last_index):
    half_beta = Fraction(2, 5)
    term = half_beta**order / factorial(order)
    partial = term
    for j in range(1, last_index + 1):
        term *= half_beta**2 / (j * (order + j))
        partial += term
    j = last_index + 1
    first_omitted = term * half_beta**2 / (j * (order + j))
    ratio = half_beta**2 / ((j + 1) * (order + j + 1))
    return partial, partial + first_omitted / (1 - ratio)


def continued_fraction(tail):
    value = Fraction(tail)
    for k in range(8, 0, -1):
        value = 2 / (5 * (k + 1) + 2 * value)
    return value


def check_spatial_torus(side):
    def shift(site, axis):
        neighbour = list(site)
        neighbour[axis] = (neighbour[axis] + 1) % side
        return tuple(neighbour)

    count = 0
    for site in product(range(side), repeat=3):
        for i, j in combinations(range(3), 2):
            edges = [(site, i), (shift(site, i), j), (shift(site, j), i), (site, j)]
            sign_exponent = sum(sum(x[:axis]) for x, axis in edges)
            selected = sum(axis == 0 and all(v % 2 == 0 for v in x) for x, axis in edges)
            assert len(set(edges)) == 4 and sign_exponent % 2 == 1 and selected <= 1
            count += 1
    assert count == 3 * side**3


def outward(value, upper, digits=7):
    """Print a positive fraction with directed integer rounding."""
    numerator, denominator = value.as_integer_ratio()
    exponent = len(str(numerator)) - len(str(denominator))
    if value < Fraction(10) ** exponent:
        exponent -= 1
    scaled = value * Fraction(10) ** (digits - 1 - exponent)
    whole, remainder = divmod(scaled.numerator, scaled.denominator)
    whole += int(upper and remainder != 0)
    if whole == 10**digits:
        whole //= 10
        exponent += 1
    s = str(whole)
    return f"{s[0]}.{s[1:]}e{exponent:+d}"


def report_interval(label, lower, upper):
    assert 0 < lower <= upper
    print(f"{label} [{outward(lower, False)}, {outward(upper, True)}]")


def report_volume_check():
    gram_inverse_bound = 4 * 3**10
    inverse_moment_bound = 4 * 72**4
    cost = gram_inverse_bound * inverse_moment_bound
    assert cost == 2**16 * 3**18
    # For h=3 the neutral lower bound (L/2)^3 / cost^3 equals one here.
    side = 2 * cost
    assert Fraction((side // 2)**3, cost**3) == 1
    print(f"Neutral count: B={cost}, h=3, L={side}, S_0 >= 1")
    lower_on_six = Fraction(27, cost**3)
    print(f"Neutral count on side six: S_0 >= {outward(lower_on_six, False)}")


def run():
    side = 6
    check_spatial_torus(side)
    plaquettes = 3 * side**3
    links = plaquettes
    dimension = plaquettes - 3
    beta = Fraction(4, 5)
    threshold = Fraction(1, 5041)
    i1_lo, i1_hi = bessel_bounds(1, 12)
    i2_lo, i2_hi = bessel_bounds(2, 12)
    spin_lo, spin_hi = i2_lo / i1_hi, i2_hi / i1_lo
    cf_lo, cf_hi = continued_fraction(0), continued_fraction(1)
    assert cf_lo <= spin_lo <= spin_hi <= cf_hi
    assert Fraction(19, 100) < spin_lo <= spin_hi < Fraction(1, 5)

    # The vacuum lower bound uses the Haar second moment of the spatial action.
    top_lo = 1 + beta**2 * plaquettes / 8
    top_hi = 3**plaquettes
    # For each unit vector in the test space its second moment is r_1^8 / top^2.
    # Jensen gives the lower third moment. Spectral contraction gives the upper.
    probe_lo = dimension * spin_lo**12 / top_hi**3
    probe_hi = dimension * spin_hi**8 / top_lo**2
    # All physical excited states. Drop the vertex constraints only in the upper bound.
    electric_factor = Fraction(125, 121) ** links
    full_hi = (top_hi / top_lo) ** 3 * (electric_factor - 1)
    # A second enclosure from GL4 checks the same rounded endpoints as the Lean source.
    assert Fraction(2079613, 10**12) <= cf_lo**8 <= cf_hi**8 <= Fraction(2079614, 10**12)
    assert Fraction(5791812, 10**940) <= dimension * cf_lo**12 / top_hi**3
    assert dimension * cf_hi**8 / top_lo**2 <= Fraction(4804152, 10**13)
    assert full_hi <= 3218098 * 10**925
    assert probe_lo < threshold < full_hi
    assert probe_hi < Fraction(1, 10**6) < threshold

    print(f"SU(2), beta={beta}, periodic {side}^3 x 3, threshold={threshold}")
    print(f"Spatial plaquettes={plaquettes}, test dimension={dimension}, top lower={top_lo}")
    report_interval("Two-step unnormalized Rayleigh moment", spin_lo**8, spin_hi**8)
    report_interval("Full normalized excited weight", probe_lo, full_hi)
    print("Full trace decision: inconclusive")
    report_interval("Normalized three-step neutral test weight", probe_lo, probe_hi)
    print("Projected test decision: below threshold for the tested subspace")


if __name__ == "__main__":
    run()
    report_volume_check()
