#!/usr/bin/env python3
"""
Exact rational/integer arithmetic checks for FINISH row 2473 (Cube Test 2567 for 4D SU(2) Yang-Mills).
Uses ONLY Python integers and fractions.Fraction (zero floating-point operations).
Also mirrors the exact unreduced (num, den) Nat cross-multiplication formulas in scratch/CubeTestChecks.lean.
"""

from fractions import Fraction


def qadd(a, b):
    return (a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return (a[0] * b[0], a[1] * b[1])


def qlt(a, b):
    return a[1] > 0 and b[1] > 0 and a[0] * b[1] < b[0] * a[1]


def qeq(a, b):
    return a[1] > 0 and b[1] > 0 and a[0] * b[1] == b[0] * a[1]


def check_machin_and_pi_quarter():
    # Machin's identity: 4 * arctan(1/5) - arctan(1/239) = pi/4 (zero-subtraction cross-checks)
    assert 5 ** 2 == 24 + 1 and 2 * 5 * 12 == 5 * 24
    assert 12 ** 2 == 119 + 5 ** 2 and 2 * 5 * 12 * 119 == 120 * 119
    assert 120 * 239 == 119 * 239 + 120 + 119

    # 1. log(2) = sum_{k>=1} 1/(k * 2^k) < sum_{k=1}^4 1/(k * 2^k) + 1/(5 * 2^4) = 667/960 < 7/10 < 3/4
    log2_pair = qadd(
        qadd(qadd((1, 2), (1, 2 * (2 ** 2))), qadd((1, 3 * (2 ** 3)), (1, 4 * (2 ** 4)))),
        (1, 5 * (2 ** 4)),
    )
    assert qeq(log2_pair, (667, 960))
    assert qlt((667, 960), (7, 10)) and qlt((7, 10), (3, 4))

    log2_upper = sum(Fraction(1, k * (2 ** k)) for k in range(1, 5)) + Fraction(1, 5 * (2 ** 4))
    assert log2_upper == Fraction(667, 960)

    # 2. pi/4 bounds via alternating Leibniz truncations (zero-subtraction form matching Lean 4)
    assert qeq(qadd((74, 375), (1, 3 * (5 ** 3))), (1, 5))
    assert qlt(qadd((3, 4), (1, 239)), (4 * 74, 375))
    assert qlt(
        qadd(qmul((4, 1), qadd((74, 375), (1, 5 * (5 ** 5)))), (1, 3 * (239 ** 3))),
        qadd((79, 100), (1, 239)),
    )

    atan_1_5_lower = Fraction(1, 5) - Fraction(1, 3 * (5 ** 3))
    atan_1_5_upper = atan_1_5_lower + Fraction(1, 5 * (5 ** 5))
    pi_quarter_lower = 4 * atan_1_5_lower - Fraction(1, 239)
    pi_quarter_upper = 4 * atan_1_5_upper - (Fraction(1, 239) - Fraction(1, 3 * (239 ** 3)))
    assert Fraction(3, 4) < pi_quarter_lower and pi_quarter_upper < Fraction(79, 100)

    # 3. exp(79/100) < sum_{k=0}^6 (79/100)^k / k! + (79/100)^7 / (7! * (1 - 79/800)) < 20/9
    assert 721 + 79 == 800
    exp_pair = qadd(
        qadd(
            qadd((1, 1), (79, 100)),
            qadd((79 ** 2, 2 * (100 ** 2)), (79 ** 3, 6 * (100 ** 3))),
        ),
        qadd(
            qadd((79 ** 4, 24 * (100 ** 4)), (79 ** 5, 120 * (100 ** 5))),
            qadd((79 ** 6, 720 * (100 ** 6)), ((79 ** 7) * 800, 5040 * 721 * (100 ** 7))),
        ),
    )
    assert qlt(exp_pair, (20, 9))
    assert exp_pair[0].bit_length() < 300 and exp_pair[1].bit_length() < 300

    # Mode ratio: (1 + 9/20) / (1 - 9/20) = 29/11
    assert 20 + 9 == 29 and 11 + 9 == 20

    x = Fraction(79, 100)
    fact = 1
    exp_upper = Fraction(0, 1)
    for k in range(7):
        if k > 0:
            fact *= k
        exp_upper += (x ** k) / fact
    exp_upper += (x ** 7) / (5040 * (1 - x / 8))
    assert exp_upper < Fraction(20, 9)

    return {
        "log2_upper": log2_upper,
        "pi_quarter_lower": pi_quarter_lower,
        "pi_quarter_upper": pi_quarter_upper,
        "exp_79_100_upper": exp_upper,
    }


def check_uv_su2_violation():
    # (3/4)^(9/2) = 27 * sqrt(3) / 64 < 37/50  <=>  3 * (27 * 25)^2 < (37 * 32)^2
    lhs_sq = 3 * ((27 * 25) ** 2)
    rhs_sq = (37 * 32) ** 2
    assert lhs_sq == 1366875 and rhs_sq == 1401856 and lhs_sq < rhs_sq
    assert 37 + 13 == 50

    # 2^18 * (13/50) * (29/11)^36 > 9 * 10^19
    assert 9 * (10 ** 19) * 50 * (11 ** 36) < (2 ** 18) * 13 * (29 ** 36)
    uv_coeff_lower = Fraction((2 ** 18) * 13, 50) * (Fraction(29, 11) ** 36)
    floor_val = uv_coeff_lower.numerator // uv_coeff_lower.denominator
    assert floor_val == 97657258561900786875
    return {"uv_coeff_floor": floor_val}


def check_cube_parameters():
    # Continuous & discrete cube propagation parameters (2559), Lemma 1202, Lemma 1203, Theorem 1207:
    # a = 5/3, H = 25/9, eta_cont = 1/100, sigma = 1/12, eta_disc = 1/200, N = 200
    assert 3 * 3 + 3 * 5 < 5 * 5
    assert (5 + 3) * 3 == 24 and 5 * 5 == 25 and 24 < 25
    assert 2 * 9 < 25
    assert 99 + 1 == 100 and 625 * (100 ** 2) < 8 * 81 * (99 ** 2)
    assert 2 * (12 + 4) * 9 < 25 * 12
    assert 2 * 667 * 400 < 3 * 200 * 960
    assert 397 + 3 == 400 and 625 * 400 * (200 ** 3) < 8 * 81 * 397 * (199 ** 3)
    assert 199 + 1 == 200

    a = Fraction(5, 3)
    H = a * a
    ratio_cont = (H ** 2) / ((1 - Fraction(1, 100)) ** 2)
    ratio_disc_upper = (H ** 2) * Fraction(400, 397) / ((1 - Fraction(1, 200)) ** 3)
    assert ratio_cont < 8 and ratio_disc_upper < 8
    return {"ratio_cont": ratio_cont, "ratio_disc_upper": ratio_disc_upper}


def check_strong_coupling_su2():
    # Theorem 296: for 0 <= beta <= 51/100, |B| = (8m)^3 = 512 m^3, z = 107/100:
    # 252000 * (51/100)^2 * 512 = 167795712 / 5
    assert 252000 * (51 ** 2) * 512 * 5 == 167795712 * (100 ** 2)
    # Base case k = floor(m/2) = 850 (m in {1700, 1701}, m <= 1701, k - 2 = 848): eta_m < 10^-6
    assert 167795712 * (1701 ** 3) * (100 ** 848) * 1000000 < 5 * (107 ** 848)
    # Monotonicity step for all k >= 850: ((2k+3)/(2k+1))^3 <= (1703/1701)^3 < 107/100
    assert (1703 ** 3) * 100 < (1701 ** 3) * 107
    # Envelope D <= M(M - 1) < (10^6 / (10^6 - 1)) * (1 / (10^6 - 1)) < 2 * 10^-6
    assert 999999 + 1 == 1000000 and (1000000 ** 2) < 2 * (999999 ** 2)

    coeff = Fraction(167795712, 5)
    eta_1701 = coeff * (1701 ** 3) * (Fraction(100, 107) ** 848)
    assert eta_1701 < Fraction(1, 10 ** 6)
    return {"coeff": coeff}


def check_solvable_benchmarks():
    # Two-level at x = 1/2: (3/2)*(1/2)*(1/4) / ((5/4)*(9/8)) = 2/15
    assert 3 * 1 * 1 * 4 * 8 * 15 == 2 * 2 * 4 * 5 * 9 * 2
    # Variational single-mode at x = 1/2: (1/2)*(1/4) / (9/8) = 1/9
    assert 1 * 1 * 8 * 9 == 2 * 4 * 9 * 1
    # Free 3+1D U(1) Maxwell 12 photon modes at |n| = 1: 12 * (9/20) * (1/4) / (1 + 12/8) = 27/50
    assert 12 * 9 * 1 * 8 * 50 == 20 * 4 * (8 + 12) * 27

    x = Fraction(1, 2)
    assert (1 + x) * x * ((1 - x) ** 2) / ((1 + x ** 2) * (1 + x ** 3)) == Fraction(2, 15)
    assert x * ((1 - x) ** 2) / (1 + x ** 3) == Fraction(1, 9)
    assert Fraction(12, 1) * Fraction(9, 20) * Fraction(1, 4) / (1 + Fraction(12, 8)) == Fraction(27, 50)


def main():
    r1 = check_machin_and_pi_quarter()
    r2 = check_uv_su2_violation()
    r3 = check_cube_parameters()
    r4 = check_strong_coupling_su2()
    check_solvable_benchmarks()

    print("ALL EXACT RATIONAL CHECKS PASSED.")
    print(f"1. log(2) < {r1['log2_upper']}; {r1['pi_quarter_lower']} < pi/4 < {r1['pi_quarter_upper']}")
    print(f"   exp(79/100) < {r1['exp_79_100_upper']} < 20/9 => (1+e^(-pi/4))/(1-e^(-pi/4)) > 29/11")
    print(f"2. UV SU(2) coefficient floor = {r2['uv_coeff_floor']} (> 9 * 10^19)")
    print(f"3. Cube parameters: (a+1)/a^2 = 24/25, H^2/(1-1/100)^2 = {r3['ratio_cont']} < 8,")
    print(f"   discrete H^2*e^(2h)/(1-1/200)^3 < {r3['ratio_disc_upper']} < 8")
    print(f"4. Strong-coupling SU(2) (0 <= beta <= 51/100, m >= 1700): coeff = {r4['coeff']}, D < 2 * 10^-6")
    print("5. Solvable benchmarks: two-level(1/2) = 2/15, var(1/2) = 1/9, Maxwell > 27/50")


if __name__ == "__main__":
    main()
