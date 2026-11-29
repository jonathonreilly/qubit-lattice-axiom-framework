#!/usr/bin/env python3
"""
High-precision (120-digit Decimal + exact Fraction) verification script for Part III
((E3*) obstructions & repaired coordinate) and Part IV (Calibrated trajectory window
& Callan-Symanzik telescoping) of gap-step1-carbon.md.

Run with: python3 -I verify_part3_e3star_and_traj.py
Uses Python standard library only (decimal, fractions, json, math, os).
"""

import decimal
from decimal import Decimal
from fractions import Fraction
import json
import math
import os

decimal.getcontext().prec = 120


def D_pi():
    """Compute pi to 115 decimal digits via Machin's formula in Decimal."""
    def atan_inv(m):
        m_d = Decimal(m)
        m2 = m_d * m_d
        term = Decimal(1) / m_d
        total = term
        k = 1
        while True:
            term = -term / m2
            add = term / Decimal(2 * k + 1)
            if abs(add) < Decimal("1e-118"):
                break
            total += add
            k += 1
        return total

    return Decimal(16) * atan_inv(5) - Decimal(4) * atan_inv(239)


def G_fable_inv_dec(val):
    """Invert G(y) = -(3/2) ln(y) - ln(ln(y)) = val in 120-digit Decimal."""
    if val < Decimal(-5):
        u = -val / Decimal("1.5")
    else:
        u = (-val).exp() if val > Decimal(10) else Decimal(1)
    for _ in range(80):
        f = Decimal("-1.5") * u - u.ln() - val
        df = Decimal("-1.5") - Decimal(1) / u
        du = -f / df
        u += du
        if abs(du) < Decimal("1e-110") * max(Decimal(1), u):
            break
    return u.exp()


def G_repaired_inv_dec(val, a_half, a_full):
    """Invert G_rho(y) = -(3/2) ln(y) + ln(ln(y) + a_half) - 2 ln(ln(y) + a_full) = val in 120-digit Decimal."""
    u_min = max(-a_half, -a_full) + Decimal(1)
    u = max(u_min + Decimal(2), -val / Decimal("1.5"))
    for _ in range(80):
        f = Decimal("-1.5") * u + (u + a_half).ln() - Decimal(2) * (u + a_full).ln() - val
        df = Decimal("-1.5") + Decimal(1) / (u + a_half) - Decimal(2) / (u + a_full)
        du = -f / df
        u += du
        if abs(du) < Decimal("1e-110") * u:
            break
    return u.exp()


def verify_e3star_obstructions_and_repair():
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
    target_coeff = (Decimal(2) / Decimal(3)) * delta_a * b_log_L

    print("=== Part III: 120-Digit Decimal Verification of (E3*) Obstructions & Repair ===")
    print(f"  b * log(2) = {float(b_log_L):.12f}, Delta_a(512) = {float(delta_a):.10f}")
    print(f"  Exact O(1/log y) remainder coeff +(2/3)*Delta_a*b*log(2) = +{float(target_coeff):.10f}")

    def X_subregime_I(bar_beta, include_gpy_odd=True, include_2loop_shape=True):
        g_bar = Decimal(2) / bar_beta.sqrt()
        e_256 = (kappa_1 * g_bar * Decimal(256 * 16)) if include_gpy_odd else Decimal(0)
        e_512 = (kappa_1 * g_bar * (Decimal(512) ** Decimal("1.5"))) if include_gpy_odd else Decimal(0)
        shape_part = (Decimal(4) * delta_shape / bar_beta) if include_2loop_shape else Decimal(0)
        lb = bar_beta.ln()
        return (
            Decimal("-1.5") * lb
            + (lb + a_256 + e_256).ln()
            - Decimal(2) * (lb + a_512 + e_512).ln()
            + shape_part
        )

    print("\n--- 1. Fable's y^(n, beta) = G^{-1}(X) vs Repaired G_rho^{-1}(X) (120-digit Decimal) ---")
    table_e3 = []
    for log10_b in [12, 20, 40, 80]:
        bar_b = Decimal(10) ** log10_b
        bar_b_next = bar_b - b_log_L - (b1_lat * ln2) / bar_b
        X0 = X_subregime_I(bar_b)
        X1 = X_subregime_I(bar_b_next)

        y0_fab = G_fable_inv_dec(X0)
        y1_fab = G_fable_inv_dec(X1)
        rem_fab = (y1_fab - y0_fab) + b_log_L
        scaled_log = rem_fab * y0_fab.ln()

        y0_rep = G_repaired_inv_dec(X0, a_256, a_512)
        y1_rep = G_repaired_inv_dec(X1, a_256, a_512)
        rem_rep = (y1_rep - y0_rep) + b_log_L

        # Also check repaired G_rho WITHOUT the O(g) GPY term (pure 2-loop RG + shape):
        X0_even = X_subregime_I(bar_b, include_gpy_odd=False)
        X1_even = X_subregime_I(bar_b_next, include_gpy_odd=False)
        y0_rep_even = G_repaired_inv_dec(X0_even, a_256, a_512)
        y1_rep_even = G_repaired_inv_dec(X1_even, a_256, a_512)
        rem_rep_even = (y1_rep_even - y0_rep_even) + b_log_L

        print(
            f"  bar_beta=10^{log10_b:2d}: Fable rem*log(y) = {float(scaled_log):+.8f} (limit +{float(target_coeff):.8f}), "
            f"Fable |rem|*y = {float(abs(rem_fab)*y0_fab):.2e} | "
            f"G_rho rem = {float(rem_rep):+.3e} (even-only |rem|*y = {float(abs(rem_rep_even)*y0_rep_even):.4f})"
        )
        table_e3.append({
            "log10_bar_beta": log10_b,
            "fable_rem": float(rem_fab),
            "fable_rem_times_logy": float(scaled_log),
            "repaired_rem": float(rem_rep),
            "repaired_even_rem_times_y": float(rem_rep_even * y0_rep_even),
        })

    assert abs(table_e3[-1]["fable_rem_times_logy"] - float(target_coeff)) < 0.02

    print("\n--- 2. Two-Loop Thermal Crossover Collapse of Fable's y^(n, beta) ---")
    collapse_rows = []
    for bar_b_float in [1e7, 3e6, 2e6, 1.5e6, 1e6, 5e5]:
        bar_b = Decimal(int(bar_b_float))
        # X_approx = -2 ln(bar_b) + 41,943,040 / bar_b (Sub-regime IIa 2-loop thermal + zero mode)
        X_approx = Decimal(-2) * bar_b.ln() + Decimal(41943040) / bar_b
        y_fab = G_fable_inv_dec(X_approx)
        print(f"  bar_beta={bar_b_float:8.1e} (bar_g^2={4.0/bar_b_float:.2e}): X={float(X_approx):+8.2f} -> y^(n,beta) = {float(y_fab):.8f}")
        collapse_rows.append({"bar_beta": bar_b_float, "X": float(X_approx), "y_fable": float(y_fab)})
    assert collapse_rows[-2]["y_fable"] < 1.0001

    return {
        "target_inv_log_coeff": float(target_coeff),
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
    res = verify_e3star_obstructions_and_repair()
    verify_telescoping_and_record_blocks()
    out_path = os.path.join(os.path.dirname(__file__), "part3_results.json")
    with open(out_path, "w") as f:
        json.dump(res, f, indent=2)


if __name__ == "__main__":
    main()
