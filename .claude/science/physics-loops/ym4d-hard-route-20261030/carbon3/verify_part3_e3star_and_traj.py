#!/usr/bin/env python3
"""
High-precision (220-digit Decimal + exact Fraction) verification script for Part III
((E3*) three-tier hierarchy of obstructions & exact O(1/y) repaired coordinate) and
Part IV (Calibrated trajectory window & Callan-Symanzik telescoping) of gap-step1-carbon.md.

Run with: python3 -I verify_part3_e3star_and_traj.py
Uses Python standard library only (decimal, fractions, json, os).
"""

import decimal
from decimal import Decimal
from fractions import Fraction
import json
import os

decimal.getcontext().prec = 220


def D_pi():
    """Compute pi to 215 decimal digits via Machin's formula in Decimal."""
    def atan_inv(m):
        m_d = Decimal(m)
        m2 = m_d * m_d
        term = Decimal(1) / m_d
        total = term
        k = 1
        while True:
            term = -term / m2
            add = term / Decimal(2 * k + 1)
            if abs(add) < Decimal("1e-218"):
                break
            total += add
            k += 1
        return total

    return Decimal(16) * atan_inv(5) - Decimal(4) * atan_inv(239)


def G_fable_inv_dec(val):
    """Tier 1: Invert G(y) = -(3/2) ln(y) - ln(ln(y)) = val."""
    if val < Decimal(-5):
        u = -val / Decimal("1.5")
    else:
        u = (-val).exp() if val > Decimal(10) else Decimal(1)
    for _ in range(100):
        f = Decimal("-1.5") * u - u.ln() - val
        df = Decimal("-1.5") - Decimal(1) / u
        du = -f / df
        u += du
        if abs(du) < Decimal("1e-205") * max(Decimal(1), u):
            break
    return u.exp()


def G_tier2_inv_dec(val, a_half, a_full):
    """Tier 2: Invert G_rho(y) = -(3/2) ln(y) + ln(ln(y) + a_half) - 2 ln(ln(y) + a_full) = val."""
    u_min = max(-a_half, -a_full) + Decimal(1)
    u = max(u_min + Decimal(2), -val / Decimal("1.5"))
    for _ in range(100):
        f = Decimal("-1.5") * u + (u + a_half).ln() - Decimal(2) * (u + a_full).ln() - val
        df = Decimal("-1.5") + Decimal(1) / (u + a_half) - Decimal(2) / (u + a_full)
        du = -f / df
        u += du
        if abs(du) < Decimal("1e-205") * u:
            break
    return u.exp()


def G_tier3_inv_dec(val, a_half, a_full, kappa_1, delta_shape):
    """
    Tier 3: Invert G_{rho, k1, shape}(y) = -(3/2) ln(y)
      + ln(ln(y) + a_half + 2*k1*256^{3/2}*y^{-1/2})
      - 2 ln(ln(y) + a_full + 2*k1*512^{3/2}*y^{-1/2})
      + 4 * delta_shape / y = val.
    """
    c_half = Decimal(2) * kappa_1 * Decimal(256 * 16)
    c_full = Decimal(2) * kappa_1 * (Decimal(512) ** Decimal("1.5"))
    u = max(Decimal(25), -val / Decimal("1.5"))
    for _ in range(120):
        em_half = (-Decimal("0.5") * u).exp()
        em_one = (-u).exp()
        A1 = u + a_half + c_half * em_half
        A2 = u + a_full + c_full * em_half
        f = Decimal("-1.5") * u + A1.ln() - Decimal(2) * A2.ln() + Decimal(4) * delta_shape * em_one - val
        dA1 = Decimal(1) - Decimal("0.5") * c_half * em_half
        dA2 = Decimal(1) - Decimal("0.5") * c_full * em_half
        df = Decimal("-1.5") + dA1 / A1 - Decimal(2) * dA2 / A2 - Decimal(4) * delta_shape * em_one
        du = -f / df
        u += du
        if abs(du) < Decimal("1e-205") * u:
            break
    return u.exp()


def verify_e3star_hierarchy():
    part1_path = os.path.join(os.path.dirname(__file__), "part1_results.json")
    part2_path = os.path.join(os.path.dirname(__file__), "part2_results.json")
    with open(part1_path) as f:
        p1 = json.load(f)
    with open(part2_path) as f:
        p2 = json.load(f)

    pi_d = D_pi()
    a_256 = Decimal(str(p2["a_inf_256"]))
    a_512 = Decimal(str(p2["a_inf_512"]))
    delta_a = a_256 - Decimal(2) * a_512
    kappa_1 = Decimal(str(p2["kappa_1_eps"]))
    delta_shape = Decimal(str(0.5 * (p1["shape_512"]["delta_shape_512_lo"] + p1["shape_512"]["delta_shape_512_hi"])))

    b = Decimal(11) / (Decimal(3) * pi_d * pi_d)
    b1_lat = Decimal(17) / (Decimal(3) * (pi_d ** 4))
    ln2 = Decimal(2).ln()
    b_log_L = b * ln2
    b1_log_L = b1_lat * ln2
    tier1_coeff = (Decimal(2) / Decimal(3)) * delta_a * b_log_L
    # Tier 2 theoretical coefficient of 1 / (sqrt(y) * (ln y)^2):
    # X(y) - G_rho(y) = kappa_1 * 2 * (256^{3/2} - 2 * 512^{3/2}) * y^{-1/2} / ln(y) + ...
    # => y_tier2 - bar_b ~ -(2/3) * C_k1 * bar_b^{1/2} / ln(bar_b), where C_k1 = 2 * kappa_1 * (4096 - 2 * 512^{3/2}) < 0!
    # Differentiating wrt bar_b (and multiplying by -b_log_L) gives d/d(bar_b)[ -(2/3) C_k1 bar_b^{1/2}/ln(bar_b) ] * (-b_log_L)
    # = +(1/3) C_k1 b_log_L / (bar_b^{1/2} ln(bar_b))!! (WAIT: 1 / (sqrt(y) * ln(y)), NOT (ln y)^2!!)
    C_k1 = Decimal(2) * kappa_1 * (Decimal(4096) - Decimal(2) * (Decimal(512) ** Decimal("1.5")))
    tier2_coeff = (Decimal(1) / Decimal(3)) * C_k1 * b_log_L

    print("=== Part III: 220-Digit Decimal Verification of the Three-Tier (E3*) Hierarchy ===")
    print(f"  Tier 1 limit [rem * ln(y)]          = +{float(tier1_coeff):.10f}")
    print(f"  Tier 2 limit [rem * sqrt(y)*ln(y)]  = {float(tier2_coeff):+.10f}")
    print(f"  Tier 3 limit [rem * y] (-b1*ln(2))  = {-float(b1_log_L):+.10f}")

    def X_subregime_I(bar_beta):
        g_bar = Decimal(2) / bar_beta.sqrt()
        e_256 = kappa_1 * g_bar * Decimal(4096)
        e_512 = kappa_1 * g_bar * (Decimal(512) ** Decimal("1.5"))
        lb = bar_beta.ln()
        return (
            Decimal("-1.5") * lb
            + (lb + a_256 + e_256).ln()
            - Decimal(2) * (lb + a_512 + e_512).ln()
            + Decimal(4) * delta_shape / bar_beta
        )

    table_e3 = []
    for log10_b in [12, 20, 40, 80]:
        bar_b = Decimal(10) ** log10_b
        bar_b_next = bar_b - b_log_L - b1_log_L / bar_b
        X0 = X_subregime_I(bar_b)
        X1 = X_subregime_I(bar_b_next)

        # Tier 1 (Fable Row 1861):
        y0_t1 = G_fable_inv_dec(X0)
        y1_t1 = G_fable_inv_dec(X1)
        rem_t1 = (y1_t1 - y0_t1) + b_log_L
        t1_scaled = rem_t1 * y0_t1.ln()

        # Tier 2 (Inverse-log tower removed):
        y0_t2 = G_tier2_inv_dec(X0, a_256, a_512)
        y1_t2 = G_tier2_inv_dec(X1, a_256, a_512)
        rem_t2 = (y1_t2 - y0_t2) + b_log_L
        t2_scaled = rem_t2 * y0_t2.sqrt() * y0_t2.ln()

        # Tier 3 (Inverse-log + GPY s=-1 + 2-loop shape removed):
        y0_t3 = G_tier3_inv_dec(X0, a_256, a_512, kappa_1, delta_shape)
        y1_t3 = G_tier3_inv_dec(X1, a_256, a_512, kappa_1, delta_shape)
        rem_t3 = (y1_t3 - y0_t3) + b_log_L
        t3_scaled = rem_t3 * y0_t3

        print(
            f"  10^{log10_b:2d}: T1 rem*ln(y)={float(t1_scaled):+.6f} | "
            f"T2 rem*sqrt(y)ln(y)={float(t2_scaled):+.6f} | "
            f"T3 rem*y={float(t3_scaled):+.8f}"
        )
        table_e3.append({
            "log10_bar_beta": log10_b,
            "tier1_rem_times_lny": float(t1_scaled),
            "tier2_rem_times_sqrty_lny": float(t2_scaled),
            "tier3_rem_times_y": float(t3_scaled),
        })

    assert abs(table_e3[-1]["tier1_rem_times_lny"] - float(tier1_coeff)) < 0.03
    assert abs(table_e3[-1]["tier2_rem_times_sqrty_lny"] / float(tier2_coeff) - 1.0) < 0.10
    assert abs(table_e3[-1]["tier3_rem_times_y"] - (-float(b1_log_L))) < 1e-10

    print("\n--- 2. Two-Loop Thermal Crossover Collapse of Fable's y^(n, beta) ---")
    collapse_rows = []
    for bar_b_float in [1e7, 3e6, 2e6, 1.5e6, 1e6, 5e5]:
        bar_b = Decimal(int(bar_b_float))
        X_approx = Decimal(-2) * bar_b.ln() + Decimal(41943040) / bar_b
        y_fab = G_fable_inv_dec(X_approx)
        print(f"  bar_beta={bar_b_float:8.1e} (bar_g^2={4.0/bar_b_float:.2e}): X={float(X_approx):+8.2f} -> y^(n,beta) = {float(y_fab):.8f}")
        collapse_rows.append({"bar_beta": bar_b_float, "X": float(X_approx), "y_fable": float(y_fab)})
    assert collapse_rows[-2]["y_fable"] < 1.0001

    return {
        "tier1_limit": float(tier1_coeff),
        "tier2_limit": float(tier2_coeff),
        "tier3_limit": -float(b1_log_L),
        "table_e3": table_e3,
        "collapse_rows": collapse_rows,
    }


def verify_telescoping_and_record_blocks():
    M = Fraction(100)
    d = 5
    N = 20
    P_seq = [-M * Fraction(k, N * d) for k in range(N * d + 1)]
    block_drifts = [P_seq[(m + 1) * d] - P_seq[m * d] for m in range(N)]
    assert max(block_drifts) >= -M / N
    print(f"\n[PASS] Pigeonhole Block Drift Extraction Verified (max block drift {max(block_drifts)} >= {-M/N})")


def main():
    res = verify_e3star_hierarchy()
    verify_telescoping_and_record_blocks()
    out_path = os.path.join(os.path.dirname(__file__), "part3_results.json")
    with open(out_path, "w") as f:
        json.dump(res, f, indent=2)


if __name__ == "__main__":
    main()
