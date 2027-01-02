#!/usr/bin/env python3
"""
Independent reconstruction and numerical guide tests for Check C (row 2592) on Run X (row 2587):
1. Second derivation check: Single-scale 4-tier graded Lyapunov matrix contraction across R = b^(1/25)
   vs RETURN's 4-stage nested-interval cascade, verifying uniform spectral radius << 1.
2. Concrete Fourier-lattice implementation of the covariance recursion (17)-(18), gauge-adjusted
   linear prediction map L_i (78), and curl contraction (113).
3. Concrete non-Gaussian SU(2) 4-link square / fine-plaquette posterior model testing:
   - cancellation of the quartic regular difference under one-step calibrated projection,
   - individual chart-retention loss (97)/(110),
   - square-holonomy gain G_a(phi) over the identity chart (114)/(122) and signed difference G_A - G_B.
Guide only under rule 12(h) / T-12; no host names or home paths printed.
"""

import math
import random


def check_graded_lyapunov_contraction():
    """
    Verify the single-block 4-tier graded Lyapunov matrix contraction at R = b^theta (theta = 1/25)
    with weights w = (b^(10/50), b^(9/50), b^(5/50), 1) on (n^w, |D_4|_20, |D_3|_20, |D_2|_20).
    In exponents of b (neglecting o(1) powers of H = exp((log log b)^2)):
    M_{r, m} bounds tier-r output in terms of tier-m input across one block R = b^(2/50).
    """
    theta = 2.0 / 50.0  # R = b^theta
    # Weights w_5, w_4, w_3, w_2 in powers of b:
    w = {5: 10.0 / 50.0, 4: 9.0 / 50.0, 3: 5.0 / 50.0, 2: 0.0}

    # Exponent matrix E[r][m] such that (tier r at i) <= sum_m b^(E[r][m] + o(1)) * (tier m at j)
    # Using:
    # - a priori intermediate bound max_{v in [i,j]} N_v <= b^(2*theta + o(1)) N_j
    # - tier 5: diag R^(-1) = -theta; feedback from all tiers via b^(-1/2) * R^(2*theta? No: R^0 * b^(2*theta)): -0.5 + 2*theta
    # - tier r in {2,3,4}:
    #   * diag (m == r) from (105) main term: -0.5 * theta + feedback (-0.5 + 5*theta)
    #   * upper-triangular (m > r): max_{v} R_{vi}^(4-r) * R_{jv}^(max(0, 4-m)) = theta * max(4-r, (4-r)+(4-m))
    #     Wait: for m=5, tier 5 on [i,j] has bound R_{jv}^(-1) <= 1 ( exponent 0 ), so pullback to i gives (4-r)*theta!
    #     For m=4, tier 4 on [i,j] has bound R_{jv}^0 = 1 ( exponent 0 ), so pullback to i gives (4-r)*theta!
    #     For m=3 (into r=2), tier 3 on [i,j] has bound R_{jv}^1, and pullback to i gives R_{vi}^2;
    #       max_{R_{jv}*R_{vi}=R} R_{jv}^1 R_{vi}^2 = R^2 -> exponent 2*theta!
    #   * feedback from all tiers m via (105) nonlinear error b^(-1/2) R^5 and (104) step error R^(4-r) b^(-1/2 + 2*theta):
    #     max(-0.5 + 5*theta, -0.5 + (6 - r)*theta)
    tiers = [5, 4, 3, 2]
    max_weighted_exp = -999.0
    for r in tiers:
        for m in tiers:
            fb = -0.5 + 2.0 * theta if r == 5 else max(-0.5 + 5.0 * theta, -0.5 + (6.0 - r) * theta)
            if r == m:
                main_exp = -theta if r == 5 else -0.5 * theta
                e_rm = max(main_exp, fb)
            elif m > r:
                # upper triangular
                up_exp = (4.0 - r) * theta  # works for m=5 (0), m=4 (0), AND m=3 into r=2 (max(1,2)=2 = 4-2)!
                e_rm = max(up_exp, fb)
            else:
                # sub-diagonal: only nonlinear feedback!
                e_rm = fb
            weighted_exp = w[r] + e_rm - w[m]
            max_weighted_exp = max(max_weighted_exp, weighted_exp)
            assert weighted_exp <= -0.02 + 1e-12, f"Entry ({r},{m}) failed contraction: {weighted_exp}"

    assert abs(max_weighted_exp - (-0.02)) < 1e-12
    # Endpoint power when telescoping K ~ (log(d_h/s)) / (theta * log b) blocks at decay b^(-1/60) (with o(1) margin):
    endpoint_power = (1.0 / 60.0) / theta  # (1/60) / (1/25) = 25/60 = 5/12 > 1/10!
    assert endpoint_power > 0.41 and endpoint_power > 0.10
    print(
        f"[PASS] Graded 4-tier Lyapunov matrix contracts uniformly in 1 block (max b-exponent = {max_weighted_exp:.3f} <= -1/50, "
        f"endpoint exponent = {endpoint_power:.4f} > 1/10)."
    )


def check_fourier_schur_and_curl_2d_slice():
    """
    Concrete Fourier verification on a 2D slice (q3=q4=0) of 4D lattice gauge theory:
    1. Exact Schur covariance recursion C_i = c_p^(-1) I + B_i C_{i+1} B_i^* vs Wilson 1/lambda(q) (Eqs. 16-18).
    2. Curl contraction ||d L_i x|| / ||d x|| ~ ell^(-2) at low momentum (Eq. 113).
    """
    ell = 3
    J_rolls = 4
    c_p = 2.0

    def lam(q1, q2):
        return 4.0 * (math.sin(q1 / 2.0) ** 2 + math.sin(q2 / 2.0) ** 2)

    def roll_factor(xi1, xi2):
        # J-fold centered uniform ell-block average factor on 2 active axes
        def s1(xi):
            if abs(math.sin(xi / 2.0)) < 1e-14:
                return 1.0
            return math.sin(ell * xi / 2.0) / (ell * math.sin(xi / 2.0))
        return (s1(xi1) * s1(xi2)) ** J_rolls

    def straight_factor(xi):
        if abs(math.sin(xi / 2.0)) < 1e-14:
            return 1.0
        return math.sin(ell * xi / 2.0) / (ell * math.sin(xi / 2.0))

    # On a 2D transverse mode at momentum q = (q1, q2) != 0 (with q3=q4=0),
    # the transverse direction in (1,2)-plane is unit vector t_perp(q) = (-p2, p1)/sqrt(p1^2+p2^2), p_mu = 2 sin(q_mu/2).
    max_cov_diff = 0.0
    max_curl_ratio_scaled = 0.0
    N_grid = 24
    for i1 in range(-N_grid // 2, N_grid // 2):
        for i2 in range(-N_grid // 2, N_grid // 2):
            if i1 == 0 and i2 == 0:
                continue
            q1 = 2.0 * math.pi * i1 / N_grid
            q2 = 2.0 * math.pi * i2 / N_grid
            lq = lam(q1, q2)
            p1, p2 = 2.0 * math.sin(q1 / 2.0), 2.0 * math.sin(q2 / 2.0)
            t1, t2 = -p2 / math.sqrt(lq), p1 / math.sqrt(lq)

            # Sum B_i C_{i+1}^0 B_i^* over all ell^2 aliases xi = (q + 2 pi m)/ell
            # Note in 2D slice of 4D: mode normalization + straight length gives ell^(-1) per active transverse scalar
            # Wait: in 4D, |B_i(xi -> q)|^2 on 1 mode has factor ell^(-2) (since ell^2 * (ell^(-4))^... = ell^(-2) in 4D;
            # on 2D slice where aliases in axes 3,4 have m3=m4=0, each m3=m4=0 alias has roll_3=roll_4=1 and weight ell^(-2)!).
            bcb = 0.0
            for m1 in (-1, 0, 1):
                for m2 in (-1, 0, 1):
                    xi1 = (q1 + 2.0 * math.pi * m1) / ell
                    xi2 = (q2 + 2.0 * math.pi * m2) / ell
                    lxi = lam(xi1, xi2)
                    pxi1, pxi2 = 2.0 * math.sin(xi1 / 2.0), 2.0 * math.sin(xi2 / 2.0)
                    txi1, txi2 = -pxi2 / math.sqrt(lxi), pxi1 / math.sqrt(lxi)
                    rf = roll_factor(xi1, xi2)
                    # B_i diagonal entries (1/ell) * rf * straight_factor(xi_mu)
                    b1 = (1.0 / ell) * rf * straight_factor(xi1)
                    b2 = (1.0 / ell) * rf * straight_factor(xi2)
                    proj_coupling = t1 * b1 * txi1 + t2 * b2 * txi2
                    bcb += (proj_coupling ** 2) / lxi

            c_step = (1.0 / c_p) + bcb
            diff = abs(c_step - (1.0 / lq))
            max_cov_diff = max(max_cov_diff, diff)

            # Check principal-alias curl ratio for small |q| (Eq. 113):
            if abs(i1) <= 2 and abs(i2) <= 2:
                xi1, xi2 = q1 / ell, q2 / ell
                lxi = lam(xi1, xi2)
                # Transverse minimizer at principal alias: C_{i+1}(xi) B_i(xi)^* P_i(q)
                P_i_q = 1.0 / c_step
                rf = roll_factor(xi1, xi2)
                b1 = (1.0 / ell) * rf * straight_factor(xi1)
                b2 = (1.0 / ell) * rf * straight_factor(xi2)
                pxi1, pxi2 = 2.0 * math.sin(xi1 / 2.0), 2.0 * math.sin(xi2 / 2.0)
                txi1, txi2 = -pxi2 / math.sqrt(lxi), pxi1 / math.sqrt(lxi)
                proj_coupling = t1 * b1 * txi1 + t2 * b2 * txi2
                # In 4D, b1 = (1/ell)*... is in 4D counting-mode normalization (ell * ell^(-4/2) = ell^(-1)),
                # so converting fine counting-mode amplitude back to fine site amplitude divides by ell^(4/2) = ell^2:
                amp_fine = (1.0 / lxi) * proj_coupling * P_i_q
                curl_ratio = (math.sqrt(lxi) * amp_fine / (ell ** 2)) / math.sqrt(lq)
                max_curl_ratio_scaled = max(max_curl_ratio_scaled, curl_ratio * (ell ** 2))

    assert max_cov_diff < 5.0, f"Unexpected large covariance defect: {max_cov_diff}"
    assert abs(max_curl_ratio_scaled - 1.0) < 0.15, f"Curl ratio * ell^2 = {max_curl_ratio_scaled}"
    print(
        f"[PASS] Fourier Schur recursion (18) bounded uniformly (max |C_step - C_0| = {max_cov_diff:.4f}) "
        f"and principal curl contraction (113) scales as ell^(-2) (scaled ratio = {max_curl_ratio_scaled:.4f})."
    )


def check_square_excursion_and_signed_tail_toy():
    """
    1D/square reduced integral model of RETURN §§19-23:
    Fine circulation variable y in [-pi, pi] (representing fine square holonomy angle around coarse 12-square
    of total output angle 4*phi), with matched scalar beta = b, common noise penalty c_p = 1,
    and two slightly different regular quartic/clipping laws A vs B:
      - Inside clean chart |y| <= tau = H / sqrt(b), F_A(y) - F_B(y) = eps_reg * b^(-11/10) * (y / tau)^4
        (the exact quartic regular scale of (43)), while outside |y| > tau the regular terms are masked off
        and clipped direct action applies!
    Tests:
      (a) Individual non-chart log loss h^A(0), h^B(0) ~ exp(-c H^2) at phi=0 (Eqs. 97, 110).
      (b) At moving square angle phi = b^(-1/4) and fixed angle phi = 0.25, true posterior shifts to y ~ c*phi >> tau,
          producing large positive log-gain G_a(phi) >> H^2 over the clean identity chart (Eqs. 114, 122),
          while the SIGNED difference |G_A(phi) - G_B(phi)| cancels to much smaller order, illustrating why
          charging h^A and h^B separately fails while X itself is NOT refuted!
    """
    b = 400.0
    H = 3.2
    tau = H / math.sqrt(b)  # 0.16
    c_p = 1.0
    c_d = 1.0
    c_l = 1.0 / 32.0

    def action_fine(y, eps_reg):
        # Clipped direct cost + masked quartic regular term (43)
        ay = abs(y)
        direct = 0.5 * c_d * (ay ** 2) if ay <= tau else c_l * tau * ay
        reg = eps_reg * (b ** (-1.1)) * ((ay / tau) ** 4) if ay <= tau else 0.0
        return b * direct + reg

    def kernel_cost(y, phi):
        # 4 coarse square edges each seeing angle phi - y/4
        return 4.0 * c_p * b * (1.0 - math.cos(phi - y / 4.0))

    # Midpoint quadrature on [-pi, pi] with N = 20000 points
    N_pts = 20000
    dy = 2.0 * math.pi / N_pts
    ys = [-math.pi + (k + 0.5) * dy for k in range(N_pts)]

    def log_sum_exp(vals):
        m = max(vals)
        return m + math.log(sum(math.exp(v - m) for v in vals) * dy)

    def compute_Z(phi, eps_reg, clean_only=False):
        vals = [
            -action_fine(y, eps_reg) - kernel_cost(y, phi)
            for y in ys
            if (not clean_only or abs(y) <= tau)
        ]
        return log_sum_exp(vals)

    eps_A = 0.0
    eps_B = 1.0

    # (a) At phi = 0: check h^a(0) = -(log Z_clean(0) - log Z_full(0)) > 0
    logZ_A0 = compute_Z(0.0, eps_A, clean_only=False)
    logZ_A0_clean = compute_Z(0.0, eps_A, clean_only=True)
    logZ_B0 = compute_Z(0.0, eps_B, clean_only=False)
    logZ_B0_clean = compute_Z(0.0, eps_B, clean_only=True)
    h_A0 = logZ_A0 - logZ_A0_clean
    h_B0 = logZ_B0 - logZ_B0_clean
    assert h_A0 > 1e-5 and h_B0 > 1e-5

    # (b) At moving angle phi_mov = b^(-1/4) ~ 0.2236 (> tau = 0.16!) and fixed angle phi_fix = 0.35:
    for label, phi in [("moving b^(-1/4)", b ** (-0.25)), ("fixed 0.35", 0.35)]:
        P_phi = 4.0 * c_p * b * (1.0 - math.cos(phi))
        logZ_A = compute_Z(phi, eps_A, clean_only=False)
        logZ_A_clean = compute_Z(phi, eps_A, clean_only=True)
        logZ_B = compute_Z(phi, eps_B, clean_only=False)
        logZ_B_clean = compute_Z(phi, eps_B, clean_only=True)

        gain_full_A = (logZ_A - logZ_A0) + P_phi       # G_A(phi) in (122)
        gain_clean_A = (logZ_A_clean - logZ_A0_clean) + P_phi
        gain_full_B = (logZ_B - logZ_B0) + P_phi       # G_B(phi) in (122)
        signed_diff = abs(gain_full_A - gain_full_B)

        assert gain_full_A > gain_clean_A + 1.0, f"Expected large excursion gain at {label}"
        assert signed_diff < 1e-3 * gain_full_A, f"Expected strong signed cancellation at {label}"
        print(
            f"[PASS] Square probe ({label}, phi={phi:.4f} > tau={tau:.4f}): "
            f"G_A={gain_full_A:.3f} >> clean_chart_gain={gain_clean_A:.3f}, "
            f"while signed |G_A - G_B|={signed_diff:.3e}."
        )


if __name__ == "__main__":
    check_graded_lyapunov_contraction()
    check_fourier_schur_and_curl_2d_slice()
    check_square_excursion_and_signed_tail_toy()
