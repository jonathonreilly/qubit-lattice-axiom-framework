#!/usr/bin/env python3
"""
Exact rational & high-precision verification of Part I (Theorems 1.1, 1.2, 1.3)
of library/gap-iaem-carbon.md.

Run with: python3 -I carbon4/verify_part1_iaem_refutation.py
"""

from decimal import Decimal, getcontext
from fractions import Fraction as F
import json
from pathlib import Path


def alt_prefix(n: int, s: F) -> F:
    return (n + (n % 2)) * s


def alt_step(t: int, s: F) -> F:
    return alt_prefix(t + 1, s) - alt_prefix(t, s)


def signed_prefix(n: int, s: F) -> F:
    return (n + 2 * (n % 2)) * s


def signed_step(t: int, s: F) -> F:
    return signed_prefix(t + 1, s) - signed_prefix(t, s)


def verify_theorem_1_1() -> dict:
    """Exact rational check of Theorem 1.1 (recordCutoffs counterexamples to IAEM-l,q)."""
    s = F(11, 30)  # Exact symbolic positive slope proxy; all ratios scale linearly in s > 0.

    # 1. Check nonnegativity and HasAverageSlope a s s on [0, 80]
    for t in range(80):
        val = alt_step(t, s)
        assert val == (2 * s if t % 2 == 0 else F(0)), f"Unexpected alt_step at {t}"
        assert val >= 0
        sval = signed_step(t, s)
        assert sval == (3 * s if t % 2 == 0 else -s), f"Unexpected signed_step at {t}"

    max_dev_alt = F(0)
    max_dev_signed = F(0)
    for i in range(60):
        for k in range(i, 60):
            part_alt = sum((alt_step(t, s) for t in range(i, k)), F(0))
            assert part_alt == alt_prefix(k, s) - alt_prefix(i, s)
            dev_alt = abs(part_alt - s * (k - i))
            assert dev_alt <= s
            if dev_alt > max_dev_alt:
                max_dev_alt = dev_alt

            part_sig = sum((signed_step(t, s) for t in range(i, k)), F(0))
            assert part_sig == signed_prefix(k, s) - signed_prefix(i, s)
            dev_sig = abs(part_sig - s * (k - i))
            assert dev_sig <= 2 * s
            if dev_sig > max_dev_signed:
                max_dev_signed = dev_sig

    assert max_dev_alt == s
    assert max_dev_signed == 2 * s

    # 2. Verify EVERY odd k = 2*r + 1 lies in recordCutoffs for both sequences
    for r in range(30):
        k = 2 * r + 1
        for i in range(k):
            part_alt = sum((alt_step(t, s) for t in range(i, k)), F(0))
            part_sig = sum((signed_step(t, s) for t in range(i, k)), F(0))
            assert part_alt >= s * (k - i) > (s / 2) * (k - i)
            assert part_sig >= s * (k - i) > (s / 2) * (k - i)

    # 3. Verify exact 4x and 8x violation ratios against IAEM bound (1/4) * (3/2) * s / x0
    # Fine continuum leading gain (in units of g_eff^2 log L / pi^2): 11/8
    # Allowed IAEM bound: 11/32
    fine_coeff = F(11, 8)
    iaem_bound = F(11, 32)

    # Nonnegative alternating sequence:
    # Odd q -> a(K - q) = 2s -> coarse step = 2 * (11/8) = 22/8
    coarse_odd_q = 2 * fine_coeff
    lhs_odd_q = abs(fine_coeff - coarse_odd_q)
    # Even q -> a(K - q) = 0 -> coarse step = 0
    coarse_even_q = F(0)
    lhs_even_q = abs(fine_coeff - coarse_even_q)

    assert lhs_odd_q == F(11, 8) == 4 * iaem_bound
    assert lhs_even_q == F(11, 8) == 4 * iaem_bound

    # Signed alternating sequence:
    # Odd q -> a^\pm(K - q) = 3s -> coarse step = 33/8 -> |11/8 - 33/8| = 22/8 = 8 * (11/32)
    # Even q -> a^\pm(K - q) = -s -> coarse step = -11/8 -> |11/8 - (-11/8)| = 22/8 = 8 * (11/32)
    lhs_signed_odd_q = abs(fine_coeff - 3 * fine_coeff)
    lhs_signed_even_q = abs(fine_coeff - (-fine_coeff))
    assert lhs_signed_odd_q == F(11, 4) == 8 * iaem_bound
    assert lhs_signed_even_q == F(11, 4) == 8 * iaem_bound

    return {
        "max_interval_dev_alt_over_s": str(max_dev_alt / s),
        "max_interval_dev_signed_over_s": str(max_dev_signed / s),
        "odd_cutoffs_checked_in_records": 30,
        "iaem_violation_factor_nonneg_odd_q": str(lhs_odd_q / iaem_bound),
        "iaem_violation_factor_nonneg_even_q": str(lhs_even_q / iaem_bound),
        "iaem_violation_factor_signed_odd_q": str(lhs_signed_odd_q / iaem_bound),
        "iaem_violation_factor_signed_even_q": str(lhs_signed_even_q / iaem_bound),
    }


def verify_theorem_1_2() -> dict:
    """High-precision check of Theorem 1.2 (fixed-calibration scheme mismatch across ell)."""
    getcontext().prec = 100
    pi = Decimal("3.14159265358979323846264338327950288419716939937510")
    rho = Decimal(512)
    # Weak floor lower bound from Row 1847 Theorem N: x_0 > 2^2881
    log10_2 = Decimal(2).ln() / Decimal(10).ln()
    log10_x0_min = Decimal(2881) * log10_2
    # RHS of IAEM at x_0 = 2^2881 (divided by log L): (11 / (8 * pi^2)) / x_0
    log10_rhs_max = (Decimal(11) / (Decimal(8) * pi * pi)).log10() - log10_x0_min

    # Sub-regime IIb test point: beta_bar(ell) = 10^4, |c_scheme| = 1
    beta_bar = Decimal(10000)
    lhs_iib = (Decimal(55) / (Decimal(24) * pi * pi)) * (rho ** 3) / (beta_bar ** 3)
    log10_lhs_iib = lhs_iib.log10()
    log10_ratio_iib = log10_lhs_iib - log10_rhs_max

    assert log10_ratio_iib > Decimal(860)

    # Sub-regime I test point: beta_bar(ell) = 10^12, |c_scheme| = 1
    beta_bar_i = Decimal(10) ** 12
    b = Decimal(11) / (Decimal(3) * pi * pi)
    lhs_i = Decimal("1.5") * b / (beta_bar_i ** 2)
    log10_ratio_i = lhs_i.log10() - log10_rhs_max
    assert log10_ratio_i > Decimal(840)

    return {
        "log10_x0_floor_row1847": f"{log10_x0_min:.4f}",
        "log10_iaem_rhs_upper_bound": f"{log10_rhs_max:.4f}",
        "subregime_IIb_beta1e4_lhs_per_cscheme": f"{lhs_iib:.8e}",
        "log10_violation_ratio_IIb_beta1e4": f"{log10_ratio_iib:.2f}",
        "log10_violation_ratio_I_beta1e12": f"{log10_ratio_i:.2f}",
    }


def verify_theorem_1_3() -> dict:
    """Exact rational check of Theorem 1.3 (Row 1841 failure at y = 2^48 n_K^2)."""
    # 1. Secant condition (15/16) * (beta_K + 2^48 n_K^2) >= (256 * (L * n_K)^2)^2
    # At n_K = 2^16, L = 13, beta_K = 2^40 (negligible compared to 2^80):
    nK = 2 ** 16
    L = 13
    beta_K = 2 ** 40
    y_cut = (2 ** 48) * (nK ** 2)
    lhs_secant = F(15, 16) * (beta_K + y_cut)
    rhs_secant = F((256 * ((L * nK) ** 2)) ** 2, 1)
    assert lhs_secant < rhs_secant

    # 2. A_{n_K} / sqrt(y_cut) growth check at c = 8 (Row 1841 L447):
    # A_s = ((36300 + 66*(270*8 + 30))*(s/512) + 8019)*s^4 + 2924544*s^3
    def row1841_A(s: int, c: int = 8) -> int:
        v = s // 512
        return ((36300 + 66 * (270 * c + 30)) * v + 8019) * (s ** 4) + 2924544 * (s ** 3)

    ratios = {}
    for k_pow in (16, 20, 24):
        s = 2 ** k_pow
        A_val = row1841_A(s, 8)
        B_approx = (2 ** 24) * s  # sqrt(2^48 s^2)
        ratio = F(A_val, B_approx)
        ratios[f"s=2^{k_pow}"] = float(ratio)
        if k_pow == 20:
            assert ratio > 10 ** 18
        if k_pow == 24:
            assert ratio > 10 ** 23

    # 3. y -> infinity constant slack C_s = 1710 + 40 s + 34 v tau_8 s^3 (tau_8 = 30 / 2^22)
    s_test = 2 ** 16
    v_test = s_test // 512
    c_slack = F(1710, 1) + F(40 * s_test, 1) + F(34 * v_test * 30 * (s_test ** 3), 2 ** 22)
    assert c_slack > 2_000_000

    return {
        "secant_lhs_over_rhs_at_nK_2pow16_L13": f"{float(lhs_secant / rhs_secant):.6e}",
        "A_s_over_sqrt_y_cut": ratios,
        "y_inf_slack_at_s_2pow16": f"{float(c_slack):.2f}",
    }


def main() -> None:
    res = {
        "theorem_1_1": verify_theorem_1_1(),
        "theorem_1_2": verify_theorem_1_2(),
        "theorem_1_3": verify_theorem_1_3(),
        "status": "ALL_CHECKS_PASSED",
    }
    out_path = Path(__file__).resolve().parent / "part1_refutation_results.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
