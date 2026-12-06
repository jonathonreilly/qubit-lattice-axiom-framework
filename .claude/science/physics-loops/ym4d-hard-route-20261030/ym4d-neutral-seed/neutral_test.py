"""Exact rational checks for row 2100. Run 'pair' before 'supports'."""

import argparse
from fractions import Fraction as F
from math import factorial


THRESHOLD = F(1, 5041)
R_LO = F(15, 77)
R_HI = F(1, 5)


def outward(value, places, upper=False):
    scale = 10**places
    scaled = value * scale
    digits = -(-scaled.numerator // scaled.denominator) if upper else int(scaled)
    return f"{digits // scale}.{digits % scale:0{places}d}"


def falsifier():
    b = 3 * 6**3
    x = F(64, 25)
    haar_mgf_hi = 1 + x / 2 + x**2 / 12 + (x**3 / 144) / (1 - x / 20)
    assert haar_mgf_hi < 3
    # Endpoints of the concave lower polynomial for 16 Var times the MGF squared.
    assert min(F(3), 4 + F(128, 25) - 9) > 0
    covariance_lo = F(5, 6) * R_LO**5
    assert covariance_lo > F(1, 4300) > THRESHOLD
    assert F(5, 6) * F(19, 100)**5 > F(1, 5000)
    assert 5000 * (1 + 4 * b * R_HI**4) == 25736
    mixing_sq_lo = 4 * b * R_LO**6
    pair_hi = 1 + 1 / (1 + mixing_sq_lo)
    pair_lo = F(1, 25736 * 3**b)**3
    assert 0 < pair_lo < THRESHOLD < pair_hi < F(19, 10)
    print("h=3, b=648; strict bounds for the physical two-direction return")
    print(f"(25736 * 3^648)^(-3) < R_pair < {outward(pair_hi, 9, upper=True)}")
    print(f"one-step Schur diagonal > {outward(covariance_lo, 12)}")
    print(f"squared constant-to-plaquette matrix element of A/Z > {outward(mixing_sq_lo, 9)}")
    print("physical threshold interval straddles 1/5041")


def supports():
    # Spatial one-link tilt s is at most 16/5. The continued fraction is
    # written in s squared to include s=0 without taking a quotient by s.
    s2 = F(256, 25)
    y = 1 / (6 / s2 + 1 / (8 + s2 / 10))
    assert y / (4 + y) < F(4, 15)
    r_hi = F(39, 200)
    degree_two_hi = r_hi * F(2, 15)
    ratio_hi = F(9, 4) * F(2, 15)**4
    assert ratio_hi < F(1, 1000)
    spin_charge = F(9, 5) * r_hi**4 + 9 * degree_two_hi**4 / (1 - ratio_hi)
    assert spin_charge < F(261, 100000) < F(1, 380)
    r8_hi = F(2, 5)**8 / factorial(9)
    assert r8_hi < F(1, 500000000)
    high_spin_charge = 81 * r8_hi**4 / (1 - ratio_hi)
    print("Strict outward bounds. w < 1/380. Cutoff k <= 7.")
    print("h  b  max_squares  endpoint_tail_upper  fixed_tiles_upper  one_step_price_lower  neutral_upper")
    for h, n in ((3, 24), (4, 48), (5, 80), (6, 128)):
        b = 3 * (2*h)**3
        tiles = b // 4
        x_hi = 1 / (1 + 4 * b * R_LO**6)
        mean = F(b, 380)
        assert 9 * b < 380 * (n+1)
        count_tail = mean**(n+1) / factorial(n+1) / (1 - mean / (n+2))
        ceil_mean = -(-mean.numerator // mean.denominator)
        spin_tail = b * high_spin_charge * 3**ceil_mean
        endpoint_tail = count_tail + spin_tail
        assert endpoint_tail < F(2, 10**12)
        z = tiles * F(1, 95)**h
        fixed_tiles = x_hi**h * z / (1-z)
        one_step_price = x_hi * b * R_LO**4 / 16
        neutral_hi = x_hi * F(96, 95)**tiles
        assert 0 < fixed_tiles < THRESHOLD < one_step_price < neutral_hi
        print(f"{h}  {b}  {n}  {scientific_upper(endpoint_tail)}  "
              f"{scientific_upper(fixed_tiles)}  {outward(one_step_price, 6)}  "
              f"{outward(neutral_hi, 3, upper=True)}")


def excursions():
    print("h  pairs_tested  empty_to_two_squares_squared_lower_in_spatial_units")
    for h in range(3, 7):
        b = 3 * (2*h)**3
        family_size = b // 12
        pairs = 12 * family_size * (family_size-1) // 2
        mean_pair_lo = (4 * family_size * R_LO**2 - F(9, 5)) / (family_size-1)
        assert mean_pair_lo > F(3, 25)
        charge = pairs * R_LO**8 * mean_pair_lo**2
        assert charge > F(1, 2000)
        print(f"{h}  {pairs}  {outward(charge, 9)}")


def scientific_upper(value):
    exponent = 0
    while value < 1:
        value *= 10
        exponent -= 1
    return f"{outward(value, 3, upper=True)}e{exponent}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("test", choices=("pair", "supports", "excursions"))
    test = parser.parse_args().test
    if test == "pair":
        falsifier()
    elif test == "supports":
        supports()
    else:
        excursions()
