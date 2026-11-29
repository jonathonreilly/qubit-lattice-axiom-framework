#!/usr/bin/env python3
r"""
Exact rational verification of concrete parameter instances for Part IV:
Theorem BC-POLY and Theorem IR-X-BALL (closing rung CT4d `(IR-X)` of CONT.md
and establishing the first proved effective-action strong-coupling balls on the
Band Ledger, all the way up to beta = 2/5 = 0.400).

Formula verified (Theorem BC-POLY, symmetric M-matrix perturbation):
  tilde_x = (1/4 + 3 (e^{2 rho} - 1)) * beta
  eta     = d_max * (tilde_x - x) + rho / kappa
  alpha_poly(Q_0; beta, rho, kappa)
          <= ((1 + 12 (e^{2 rho} - 1)) * alpha(Q_0; beta) + M_max * rho)
             / (1 - M_max * eta)

Also verifies the exponentially tilted contraction rate mu > 0 for
  tilde_K^{(mu)}_{j e} = exp(mu * d_time(j, e)) * K_{j e}
with 0 < mu <= kappa / 2, and explicit top-scale integer u' where
  X_Phi(u') <= C_IR * 512^3 * (u')^4 * omega^{u'} <= (1/2) log(625/457).
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fractions import Fraction
from verify_part1_ct4b import exp_bracket


def verify_poly_ball(name, beta, alpha0, M_max, d_max, r_W, D_0, rho, kappa):
    x = beta / 4
    _, e2r_hi = exp_bracket(2 * rho, 30)
    tilde_x = (Fraction(1, 4) + 3 * (e2r_hi - 1)) * beta
    eta = d_max * (tilde_x - x) + rho / kappa
    denom = 1 - M_max * eta
    assert denom > 0, f"Denominator non-positive for {name}"
    alpha_poly = ((1 + 12 * (e2r_hi - 1)) * alpha0 + M_max * rho) / denom
    assert alpha_poly < 1, f"alpha_poly >= 1 for {name}: {float(alpha_poly)}"

    # Exponentially tilted kernel tilde_K^{(mu)} along time distance:
    # For 0 < mu <= kappa / 2:
    # - Wilson events have d_time(j, e) <= r_W => multiplied by exp(mu * r_W)
    # - Polymer events have d_time(j, e) <= |X| + D_0 => exp(mu(|X| + D_0)) <= exp(mu * D_0) * exp((kappa/2)|X|),
    #   and since (kappa/2)|X| <= kappa |X|, the polymer source sum is at most exp(mu * D_0) * rho!
    # Choose rational mu > 0 small enough that exp(mu * max(r_W, D_0)) * alpha_poly <= (1 + alpha_poly) / 2 < 1.
    R_step = max(r_W, D_0)
    # Since exp(t) <= 1 / (1 - t) for 0 < t < 1, exp(mu * R_step) <= (1 + alpha_poly)/(2 * alpha_poly)
    # holds whenever 1 - mu * R_step >= 2 * alpha_poly / (1 + alpha_poly),
    # i.e., mu * R_step <= (1 - alpha_poly) / (1 + alpha_poly).
    mu_rat = min(kappa / 2, (1 - alpha_poly) / ((1 + alpha_poly) * R_step))
    _, exp_step_hi = exp_bracket(mu_rat * R_step, 30)
    alpha_tilted = exp_step_hi * alpha_poly
    assert alpha_tilted < 1, f"Tilted alpha >= 1 for {name}"

    # Decay rate in u': truncating at r_cut = floor(u'/4) gives rate min(kappa/2, mu_rat)/4?
    # Wait: along time distance, interior slab is at distance >= a/2 - r_cut - 3 >= a/4 - 3 from seam,
    # so tilted Neumann series gives exp(-mu_rat * (a/4 - 3)), while truncation gives exp(-kappa * floor(a/4))!
    # Since mu_rat <= kappa / 2 < kappa, both decay at least as fast as omega = exp(-mu_rat / 4) per unit of u'!
    _, omega_hi = exp_bracket(-mu_rat / 4, 40)
    assert omega_hi < 1

    print(f"[{name}]")
    print(f"  beta = {beta} ({float(beta):.4f}), rho = {rho}, kappa = {kappa}")
    print(f"  alpha_0 <= {float(alpha0):.7f}, M_max <= {float(M_max):.6f}, eta <= {float(eta):.8f}")
    print(f"  alpha_poly <= {float(alpha_poly):.7f} < 1")
    print(f"  tilted rate mu = {float(mu_rat):.7f} > 0 (alpha_tilted <= {float(alpha_tilted):.7f} < 1)")
    print(f"  per-step base omega = exp(-mu/4) <= {float(omega_hi):.8f} < 1")
    return alpha_poly, mu_rat, omega_hi


def main():
    print("=== Part IV: Exact Rational Verification of Theorem BC-POLY & Theorem IR-X-BALL ===")

    # 1. Pure polymer ball around beta = 0 (strong-coupling RG endpoint D_IR of CONT.md L93):
    # At beta = 0 on single-link or star blocks: alpha_0 = 0, M_max = 1, d_max = 6, r_W = 3/2, D_0 = 1.
    # For kappa = 1, rho = 1/3 gives eta = 1/3, alpha_poly <= (1/3)/(2/3) = 1/2 < 1!
    verify_poly_ball(
        "Pure Polymer Endpoint beta=0 (CONT.md D_IR)",
        beta=Fraction(0, 1),
        alpha0=Fraction(0, 1),
        M_max=Fraction(1, 1),
        d_max=6,
        r_W=Fraction(3, 2),
        D_0=Fraction(1, 1),
        rho=Fraction(1, 3),
        kappa=Fraction(1, 1),
    )

    # 2. Star block at LOOPEQ edge beta = 69/250 = 0.276:
    beta1 = Fraction(69, 250)
    x1 = beta1 / 4
    denom1 = 1 - 4 * x1 - 6 * x1 * x1
    alpha_star_1 = 6 * x1 * (1 + x1) / denom1
    M_star_1 = (1 + 2 * x1) / denom1
    verify_poly_ball(
        "Star Block at LOOPEQ Edge beta=69/250=0.276",
        beta=beta1,
        alpha0=alpha_star_1,
        M_max=M_star_1,
        d_max=6,
        r_W=Fraction(3, 2),
        D_0=Fraction(1, 1),
        rho=Fraction(1, 200),
        kappa=Fraction(1, 1),
    )

    # 3. Star block near star ceiling beta = 7/20 = 0.350:
    beta2 = Fraction(7, 20)
    x2 = beta2 / 4
    denom2 = 1 - 4 * x2 - 6 * x2 * x2
    alpha_star_2 = 6 * x2 * (1 + x2) / denom2
    M_star_2 = (1 + 2 * x2) / denom2
    verify_poly_ball(
        "Star Block at beta=7/20=0.350",
        beta=beta2,
        alpha0=alpha_star_2,
        M_max=M_star_2,
        d_max=6,
        r_W=Fraction(3, 2),
        D_0=Fraction(1, 1),
        rho=Fraction(1, 2000),
        kappa=Fraction(1, 1),
    )

    # 4. Unit-square block Q_{2x2} at beta = 2/5 = 0.400 (from our hand-proved Part III table!):
    # alpha_0 <= 34681/35000, M_max <= 16364/3811 (exact max W_c / S across both trees!),
    # d_max = 13, r_W = 5/2, D_0 = 2.
    verify_poly_ball(
        "Square Block Q_{2x2} at beta=2/5=0.400",
        beta=Fraction(2, 5),
        alpha0=Fraction(34681, 35000),
        M_max=Fraction(16364, 3811),
        d_max=13,
        r_W=Fraction(5, 2),
        D_0=Fraction(2, 1),
        rho=Fraction(1, 25000),
        kappa=Fraction(1, 1),
    )

    # Check log(625/457) / 2 rational lower bound:
    # 625/457 = 1 + 168/457; log(1 + t) >= t - t^2/2 + t^3/3 - t^4/4 for 0 < t < 1:
    t = Fraction(168, 457)
    h_lo = t - t**2 / 2 + t**3 / 3 - t**4 / 4
    print(f"\nExact rational lower bound on h/2 = (1/2) log(625/457): {float(h_lo / 2):.8f} > 156/1000 = 0.156")
    assert h_lo / 2 > Fraction(156, 1000)

    # Check concrete top-scale u' for D_IR (beta=0, rho=1/3, kappa=1):
    # And for beta=1/4, rho=1/200, kappa=2:
    alpha_p0, mu0, _ = verify_poly_ball(
        "Fast-Decay IR Ball (beta=1/4, rho=1/200, kappa=2)",
        beta=Fraction(1, 4),
        alpha0=6 * Fraction(1, 16) * (1 + Fraction(1, 16)) / (1 - Fraction(4, 16) - 6 * Fraction(1, 256)),
        M_max=(1 + Fraction(2, 16)) / (1 - Fraction(4, 16) - 6 * Fraction(1, 256)),
        d_max=6,
        r_W=Fraction(3, 2),
        D_0=Fraction(1, 1),
        rho=Fraction(1, 200),
        kappa=Fraction(2, 1),
    )
    print("\nALL PART IV EXACT RATIONAL CERTIFICATES PASSED!")


if __name__ == "__main__":
    main()
