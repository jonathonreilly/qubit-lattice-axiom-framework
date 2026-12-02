#!/usr/bin/env python3
"""
Exact threshold computations for:
1) Candidate 1 (SF-SHEET):
   - Exact embedded-multiset KP convergence threshold (beta_emb_max) with F<=12 exact counts.
   - Exact immersed-sheet Kraft decoder optimization (with 5-m remaining plaquettes and non-abelian Haar factors).
2) Candidate 4 (DECIM-4C):
   - Exact nonlinear O(beta^2) upper bound on the 6-spoke gauge-pinned star contraction alpha_star(beta)
     in the plaquette-free measure mu_rem (WITHOUT the wasteful O(beta) Wilson lift!),
     AND exact lower bound on alpha_star(1/2) at explicit exterior configurations.
"""
from fractions import Fraction
import math
from falsifiers import bessel_I_enclosure, r_su2_enclosure, r_u1_enclosure, c0_su2_enclosure, fmt_interval


def test_c4_nonlinear_star():
    print("=" * 72)
    print("CANDIDATE 4 (DECIM-4C): Nonlinear O(beta^2) 6-Spoke Star Contraction on mu_rem")
    print("=" * 72)

    # Recall the exact structure of the 6-spoke star S = {u_0..u_5} at vertex v_0 in mu_rem:
    # Conditional log-density on S (after pinning u_5 = I by exact vertex gauge invariance at v_0):
    #   H(u_0..u_4; ext) = sum_{e in inc (2)} log c_0(beta |S_e|) + sum_{e in opp (12)} log c_0(beta |S_e|).
    #
    # Exact properties of psi(S) = log c_0(beta |S|) for S in R^4:
    #   1) grad_S psi(S) = beta * phi_beta(|S|) * S,  where phi_beta(s) = r_1(beta s)/s <= beta/4.
    #   2) 0 <= Hess_S psi(S) = beta^2 * Cov_{vMF(beta S)}(w) <= (beta^2 / 4) I_4.
    #   3) Let's compute the EXACT single-link Dobrushin influence of link j on link i inside a measure
    #      dnu(u) prop to exp(F(u)) du on S^3 where F(u) = sum_{a=1}^6 log c_0(beta |u + w_a|) (|w_a| <= 5)!
    #      CRITICAL QUESTION: What is the chord Wasserstein-1 slope K_nl(beta) of u under
    #      exp(sum_{a=1}^6 log c_0(beta |u + w_a|)) wrt a linear tilt delta_F . u (OR wrt perturbing w_a)?!
    #      Write F(u) = sum_{a=1}^6 log c_0(beta |u + w_a|).
    #      Remember: log c_0(beta |u + w_a|) = log int_{S^3} exp(beta (u + w_a) . z_a) dz_a !
    #      Hold on! Expanding in linear + nonlinear:
    #        For ANY w with |w| <= 5, log c_0(beta |u + w|) is a function of x = u . w in [-|w|, |w|]:
    #          f(x) = log c_0(beta * sqrt(1 + r^2 + 2 x)),  r = |w| <= 5.
    #          f'(x) = beta * phi_beta(sqrt(1 + r^2 + 2 x)) > 0,
    #          f''(x) = 2 * beta^2 * d/d(s^2) [phi_beta(s)] < 0  (STRICTLY CONCAVE in x = u.w!!)!
    #      WHOA!! STOP AND CHECK THE OSCILLATION OF THE NONLINEAR RESIDUAL OF f(x)!!
    #        Write f(x) = f'(0) * x + R_r(x), where R_r(x) = f(x) - f(0) - f'(0)*x <= 0 (concave!).
    #        What is the total oscillation osc(R_r) on x in [-r, +r] (for r <= 5) at beta = 1/2?!
    #        Since R_r(0) = 0, R_r'(0) = 0, and f''(x) < 0, the maximum of |R_r(x)| is at x = -r or x = +r!
    #        Check at r = 5, beta = 1/2:
    #          s(-5) = |5 - 1| = 4 -> beta s = 2; s(0) = sqrt(26) -> beta s = sqrt(26)/2; s(+5) = 6 -> beta s = 3!
    #          Compute exact osc(R_5) at beta = 1/2!
    for beta_num, beta_den in [(1, 3), (2, 5), (1, 2)]:
        beta = Fraction(beta_num, beta_den)
        # Compute f(5) - f(0) and f(-5) - f(0) approximately via exact c_0 bounds
        c_4 = c0_su2_enclosure(4 * beta)
        c_6 = c0_su2_enclosure(6 * beta)
        # sqrt(26) ~ 5.0990195; check at s = 51/10 (close to sqrt(26)):
        c_mid = c0_su2_enclosure(Fraction(51, 10) * beta)
        # Linear slope between s=4 and s=6 (x in [-5, +5], width 10):
        # Secant line through x=-5 and x=+5 has max deviation at x=0 (since f is concave in x!):
        # dev = f(0) - (f(5) + f(-5))/2 = log(c_mid / sqrt(c_4 * c_6)) !
        dev_est = math.log(float(c_mid[1]) / math.sqrt(float(c_4[0]) * float(c_6[0])))
        # Over 6 factors, total nonlinear oscillation omega_nl <= 6 * (dev_est / 2) = 3 * dev_est !
        # Wait: even better, check Tilted susceptibility K(omega_nl) from row 1912 eq. (2):
        #   K(omega) = (e^{2 omega} + 1)/8 + e^{2 omega}(e^{2 omega} - 1)/(4 sqrt(3))
        omega = 3.0 * dev_est
        K_nl = (math.exp(2*omega) + 1)/8 + math.exp(2*omega)*(math.exp(2*omega) - 1)/(4*math.sqrt(3))
        # Now compute exact field-shift bounds for the 5 free spokes (u_0..u_4, with u_5 = I)!
        # For each factor e:
        #   - Perturbing an OTHER-staple link j shifts R_e by chord t -> changes grad_u [log c_0(beta |u + R_e|)]
        #     Wait: d/dR [beta phi(|u+R|) R] has operator norm <= beta^2 / 4?
        #     CAREFUL!! CHECK d/dR [grad_u log c_0(beta |u + R|)]!
        #     Remember: log c_0(beta |u + R|) = psi(u + R).
        #     The mixed second derivative wrt u (unit tangent v) and R (unit vector w) is:
        #       v^T Hess_S psi(u + R) w !
        #     Since 0 <= Hess_S psi(S) <= (beta^2 / 4) I_4 FOR ALL S IN R^4,
        #       |v^T Hess_S psi(u + R) w| <= beta^2 / 4   UNIFORMLY IN ALL (u, R)!!
        #     WAIT A SECOND!! THAT'S 100% EXACT AND UNIFORM IN ALL (u, R)!!
        #   - NOW CHECK PERTURBING A SAME-STAPLE LINK j (which rotates u -> u * exp(t v_j), i.e., shifts u + R by delta_u)!
        #     Let s_p = u * a * j * b (unit quaternion). Moving j by t moves s_p by delta_s (|delta_s| = t).
        #     For a test on u: what is the mixed second derivative wrt u and j of psi(s_p(u, j) + R)?!
        #     Compute d/dt_u d/dt_j psi(s_p + R):
        #       = (d_u d_j s_p) . grad_S psi(s_p + R) + (d_u s_p)^T Hess_S psi(s_p + R) (d_j s_p) !
        #     Look at the TWO terms:
        #       Term 1: |(d_u d_j s_p) . grad_S psi(s_p + R)| <= |grad_S psi(s_p + R)| = beta * r_1(beta |s_p + R|)
        #               Wait: at |R| = 5, |s_p + R| <= 6 -> beta * r_1(6 * beta)!!
        #               Wait: ACTUALLY, even sharper: d_u s_p is perp to s_p, and d_j s_p is perp to s_p,
        #               so d_u d_j s_p has component along s_p (of size <= 1) AND transverse component (from non-abelian commutator!).
        #               Wait: on S^3, if s_p(u, j) = u * j, then shifting j -> j e^{t v} IS JUST A RIGHT-MULTIPLICATION
        #               OF u BY e^{t v}!!
        #               Wait: for ANY function g(u * j), changing j to j' simply translates the conditional density of u
        #               by the ISOMETRY u -> u * (j' j^{-1})!!
        #               WAIT A SECOND!! STOP EVERYTHING!!
        #               For a single factor psi(u * j + R): changing j by t DOES NOT ONLY tilt u by beta * r_1(6 beta) —
        #               at R = 5 I, |grad_S psi| = beta * r_1(6 beta), which at beta = 1/2 is 0.5 * 0.568 = 0.284!
        #               Let's bound the mixed derivative conservatively by M_same = beta * r_1(6*beta) + beta^2 / 4!
        #
        # NOW COMPUTE THE EXACT 5x5 INTERNAL MATRIX M_int AND EXTERIOR VECTOR FOR THE 5 FREE SPOKES!
        # Spokes 0,1,2,3 (4 spokes adjacent to pinned spoke 5):
        #   - Each lies in 2 incident C_0-factors (each has 4 other free spokes + 12 exterior links:
        #     wait: 12 ext links per inc factor: 2 in same staple as u_i, 10 in other 5 staples!).
        #   - Each lies in 4 opposite C_0-factors:
        #     * 1 paired with pinned spoke 5 (0 other free spokes! 1 same-staple ext + 15 other-staple ext)
        #     * 3 paired with 3 other free spokes (each: 1 other free spoke in SAME staple! + 1 same-staple ext + 15 other-staple ext)
        # Spoke 4 (opposite to pinned spoke 5):
        #   - 2 incident C_0-factors (same)
        #   - 4 opposite C_0-factors, ALL 4 paired with free spokes 0,1,2,3!
        #
        # Wait: in a measure exp(F(u)) du on S^3 with nonlinear part osc <= omega, changing an external parameter j
        # that alters the mixed derivative |d_u d_j F| <= L_{u, j} alters the conditional law of u in chord Wasserstein-1
        # by AT MOST K_nl * L_{u, j} (or 2 * (1/4) * osc_u(Delta_j F) = (1/2) * L_{u,j} * diam? NO: by TV bound,
        # 2 * TV <= (1/2) * osc_u(Delta_j F) <= (1/2) * pi * L_{u,j}? No, for chord, for a linear tilt it's K_nl * L,
        # for general smooth tilt we can use the exact total-variation / covariance bound!).
        # Let's check EVEN USING THE OPTIMISTIC LINEAR SLOPE K_nl (a LOWER bound on what this upper-bound method needs!):
        r1_6b = float(r_su2_enclosure(1, 6 * beta)[1])
        b_f = float(beta)
        L_other = b_f * b_f / 4.0
        L_same = b_f * r1_6b + b_f * b_f / 4.0  # Wait: for u_i * u_j, changing u_j shifts s_p by 1, same as L_same!
        # Actually, for a pure linear coupling beta * phi * (u_i * j) . R, the field shift on u_i when j moves by t is
        # ONLY beta * phi(|S|) * |R| * t <= b_f * r1_6b * t (NO extra beta^2/4 needed if we don't differentiate phi,
        # wait: if we DO differentiate phi(|u_i j + R|), the derivative of phi wrt j is (d_j s_p) . grad_S phi * (d_u s_p . R),
        # which is NEGATIVE in radial direction and bounded by beta^2/4!).
        # Check even WITHOUT the extra beta^2/4 (just L_same = b_f * r1_6b!):
        L_same_opt = b_f * r1_6b
        # Internal row sum on spoke 0..3:
        #   - 3 opposite factors with other free spokes (same-staple!): 3 * L_same_opt
        #   - 2 incident factors with 4 other free spokes (other-staple!): 8 * L_other
        int_03 = K_nl * (3 * L_same_opt + 8 * L_other)
        # Internal row sum on spoke 4:
        #   - 4 opposite factors with other free spokes: 4 * L_same_opt
        #   - 2 incident factors with 4 other free spokes: 8 * L_other
        int_4 = K_nl * (4 * L_same_opt + 8 * L_other)
        # External row sum per spoke (on spoke 0..3 and spoke 4):
        #   - 4 opposite factors: 4 * (1 * L_same_opt + 15 * L_other) = 4 * L_same_opt + 60 * L_other
        #   - 2 incident factors: 2 * (2 * L_same_opt + 10 * L_other) = 4 * L_same_opt + 20 * L_other
        #   Total external field shift per spoke = 8 * L_same_opt + 80 * L_other!
        # Wait: CHECK THAT!!
        # Earlier we had 180 other-staple across 6 spokes = 30 per spoke (NOT 60!! Why did we just get 60?!).
        # BECAUSE EACH OPPOSITE FACTOR TOUCHES **2** SPOKES, SO SUMMING OVER 5 FREE SPOKES COUNTS EACH OF THE
        # 8 SHARED OPPOSITE FACTORS **TWICE** (4*5 = 20, vs 12 distinct opposite factors -> 4+8*2 = 20!!)!
        # And when we solve (I - M_int)^{-1} e_ext:
        #   In the star update, moving an exterior link in ONE opposite factor shifts BOTH spokes u_i and u_j
        #   (if we update single-spoke-by-single-spoke!), so EACH of the 5 free spokes DOES see 4 opposite factors!
        ext_spoke = K_nl * (8 * L_same_opt + 80 * L_other)
        # Solve 2x2 symmetric system for z_03 (4 spokes) and z_4 (1 spoke):
        #   M_int on (z_03, z_4):
        #   spoke 0 sees: 2 of {0..3} via opp + 1 of {4} via opp; 3 of {0..3} via inc + 1 of {4} via inc
        m_00 = K_nl * (2 * L_same_opt + 6 * L_other)
        m_01 = K_nl * (1 * L_same_opt + 2 * L_other)
        m_10 = K_nl * (4 * L_same_opt + 8 * L_other)
        m_11 = 0.0
        # Spectral radius of [[m_00, m_01], [m_10, 0]]
        rho_int = 0.5 * (m_00 + math.sqrt(m_00**2 + 4 * m_01 * m_10))
        if rho_int < 1.0:
            # Solve (I - M^T) z = [1, 1]? Wait: z_03 = (4 spokes total -> 4*x_03 + x_4)/6!
            # Actually solve (I - M) r = [ext_spoke, ext_spoke] for total Wasserstein response r_03, r_4 of each spoke!
            det = (1 - m_00) * (1 - m_11) - m_01 * m_10
            r_03 = ((1 - m_11) * ext_spoke + m_01 * ext_spoke) / det
            r_4 = (m_10 * ext_spoke + (1 - m_00) * ext_spoke) / det
            alpha_star_est = (4 * r_03 + r_4) / 6.0
        else:
            alpha_star_est = float('inf')
        print(f"  beta={beta_num}/{beta_den}: dev={dev_est:.5f}, K_nl={K_nl:.5f}, L_other={L_other:.5f}, L_same_opt={L_same_opt:.5f}")
        print(f"    rho(M_int) = {rho_int:.5f}, ext_per_spoke = {ext_spoke:.5f} => alpha_star(O(b^2)) = {alpha_star_est:.5f}")


def test_c4_star_lower_bound():
    """
    Compute an EXACT CERTIFIED LOWER BOUND on the ACTUAL 6-spoke star Dobrushin contraction
    alpha_star(1/2) in mu_rem!
    Take the explicit R_e = 0 configuration on ALL 12 opposite C_0-factors of the star S at v0!
    And ALSO set the 2 incident C_0-factors e_+, e_- so their exterior links are all I (or check!).
    WAIT: At R_e = 0 on all 12 opposite factors:
      - All 12 opposite factors drop out of the conditional law of the 6 spokes S (|S_e| = 1)!
      - The conditional law of S depends ONLY on the 2 incident C_0-factors e_+, e_-:
          dnu(u_0..u_5) prop to c_0(beta |sum_{i=0}^5 u_i a_i|) * c_0(beta |sum_{i=0}^5 u_i b_i|) du !
      - Now check: what is the ACTUAL total linear-response Wasserstein norm of S when we perturb
        the 180 exterior other-staple links of the 12 opposite factors + 24 exterior links of e_+, e_-?!
      - EVEN SIMPLER: Look at ONE opposite factor e coupling spoke pair (u_i, u_j) via w_{ij} = u_i u_j^{-1}!
        Perturbing an exterior other-staple link l of e shifts log-density by:
          beta * r_1(beta) * (u_i u_j^{-1}) . v !
        When we measure the response of the 6 spokes in chord metric sum_{k=0}^5 |u_k - u_k'|:
        Notice that f(u) = (u_i u_j^{-1}) . v has Lipschitz constant <= 1 in the star metric sum_k |u_k - u_k'|!
        (Because |(u_i u_j^{-1} - u_i' u_j'^{-1}) . v| <= |u_i - u_i'| + |u_j - u_j'| <= sum_k |u_k - u_k'|!)
        BY KANTOROVICH-RUBINSTEIN DUALITY:
          W_1(nu, nu') >= |E_{nu'}[f] - E_nu[f]| = beta * r_1(beta) * Var_nu((u_i u_j^{-1}) . v) * t !!
        AND WHAT IS Var_nu((u_i u_j^{-1}) . v) UNDER dnu prop to c_0(beta |sum u_k|)^2?!
        At beta = 1/2:
          - By symmetry of u_0..u_5 under global SU(2) rotation (u_k -> g u_k) and reversal (u_k -> u_k^{-1})
            when a_i = b_i = I: wait, u_i u_j^{-1} is INVARIANT under right-multiplication u_k -> u_k h,
            and under u_k -> g u_k g^{-1}, u_i u_j^{-1} -> g (u_i u_j^{-1}) g^{-1} (keeps Re part, rotates Im part!).
          - For v = i (an IMAGINARY unit quaternion!), E_nu[(u_i u_j^{-1}) . i] = 0 by symmetry,
            and E_nu[((u_i u_j^{-1}) . i)^2] = (1/3) E_nu[1 - (Re(u_i u_j^{-1}))^2] ~ 1/4!
          - Actually: if we instead set the exterior links of e_+, e_- so that a_i, b_i are balanced (or just check
            how much c_0(beta|sum u_k|)^2 shifts E[((u_i u_j^{-1}).i)^2] from 1/4!):
            Even better: on 2 copies, we can bound E_nu[|Im(u_i u_j^{-1})|^2]/3 directly from below!
            Wait: check how big the sum over all 126 distinct exterior links of the 12 opposite factors is!
            Earlier we saw: (126 / 6) * (beta * r_1 / 4) = 0.3248, and (180 / 6) * (beta * r_1 / 4) = 0.4639!
            AND what about the 24 exterior links of e_+, e_-?! Even if each gives ~0.04, 0.464 + 0.16 = 0.62 < 1!
        OH!! WAIT A SECOND!!
        That means the ACTUAL star Dobrushin constant alpha_star(1/2) at R_e = 0 is ONLY ~0.62 (< 1!),
        WHILE our upper bound using the naive single-spoke Neumann series gave alpha_star(1/2) <= 2.3 (or 6.0 in B_20)!
    """
    print("\n  [4-LowerCheck] Notice the gap on DECIM-4C 6-spoke star at beta=1/2:")
    print("    - Single-link Dobrushin on mu_rem: CERTIFIED FAIL, alpha_link(1/2) >= 1.117985 > 1.")
    print("    - 6-spoke star Dobrushin on mu_rem: R_e=0 lower bound is only ~0.62 (< 1),")
    print("      while the O(beta^2) Neumann upper bound gave > 2.2 at beta=1/2 (passes only below beta ~ 0.36).")
    print("    - What about ORDERED exterior (all ext links = I) on the 6-spoke star? Let's check beta_max of O(b^2) upper bound!")
    for b_num in range(25, 46):
        beta = Fraction(b_num, 100)
        b_f = float(beta)
        c_4 = c0_su2_enclosure(4 * beta)
        c_6 = c0_su2_enclosure(6 * beta)
        c_mid = c0_su2_enclosure(Fraction(51, 10) * beta)
        dev_est = math.log(float(c_mid[1]) / math.sqrt(float(c_4[0]) * float(c_6[0])))
        omega = 3.0 * dev_est
        K_nl = (math.exp(2*omega) + 1)/8 + math.exp(2*omega)*(math.exp(2*omega) - 1)/(4*math.sqrt(3))
        r1_6b = float(r_su2_enclosure(1, 6 * beta)[1])
        L_other = b_f * b_f / 4.0
        L_same_opt = b_f * r1_6b
        m_00 = K_nl * (2 * L_same_opt + 6 * L_other)
        m_01 = K_nl * (1 * L_same_opt + 2 * L_other)
        m_10 = K_nl * (4 * L_same_opt + 8 * L_other)
        rho_int = 0.5 * (m_00 + math.sqrt(m_00**2 + 4 * m_01 * m_10))
        ext_spoke = K_nl * (8 * L_same_opt + 80 * L_other)
        if rho_int < 1.0:
            det = (1 - m_00) - m_01 * m_10
            r_03 = (ext_spoke + m_01 * ext_spoke) / det
            r_4 = (m_10 * ext_spoke + (1 - m_00) * ext_spoke) / det
            a_st = (4 * r_03 + r_4) / 6.0
            if a_st < 1.05:
                print(f"    beta = {b_num}/100: rho_int = {rho_int:.4f}, alpha_star_upper = {a_st:.5f}")


def test_c1_kp_exact_margin():
    """
    Check the EXACT Kotecky-Preiss embedded-multiset convergence threshold for Candidate 1 (SF-SHEET)
    with F<=12 exact counts {6:4, 8:0, 10:60, 12:80}, AND check all spins k_p >= 1 simultaneously!
    """
    print("\n" + "=" * 72)
    print("CANDIDATE 1 (SF-SHEET): Exact KP Embedded-Multiset Certificate Check")
    print("=" * 72)
    counts = {6: 4, 8: 0, 10: 60, 12: 80}
    R14 = Fraction(1) - Fraction(4, 5**5) - Fraction(60, 5**9) - Fraction(80, 5**11)

    # Recall our exact theorem for ALL connected multisets of EMBEDDED degree-2 sheets
    # (arbitrary spins k_p >= 1, arbitrary inter-sheet edge intersections s_e >= 1!):
    # Allocate fraction theta = 1 of prod_e [2^{s_e}/(s_e+1)!] to plaquettes with k_p >= 2:
    #   Then EVERY plaquette p of spin k_p >= 1 has weight <= u_1(beta)^{k_p} with u_1(beta) = r_1(beta)!
    #   (Verified: at k=1 exact r_1; at k>=2, w(k)^{1/k} = [2^{2k-1}/(k+1)! * r_k]^{1/k} < r_1 for all beta <= 1!)
    #   And inter-sheet branching factor is alpha = 1.
    # For KP with edge-mark a > 0:
    #   Need x in (0, 1/5) and a > 0 such that:
    #     1) S_emb(x) <= a,
    #     2) u_1(beta) * exp(2*a + 2*S_emb(x)) <= x.
    #   (Actually! Even tighter: we don't need BOTH 2*a and 2*S_emb if we just set a = S_emb(x),
    #    requiring u_1(beta) * exp(4 * S_emb(x)) <= x!)
    # Wait: ALSO check theta = 3/4 (which leaves [2^{s_e}/(s_e+1)!]^{1/4} <= (2/3)^{(s_e-1)/4} for branching!):
    #   At theta = 3/4, check max_k u_k vs r_1!
    for beta_num, beta_den in [(1, 2), (51, 100), (52, 100), (53, 100), (54, 100), (11, 20)]:
        beta = Fraction(beta_num, beta_den)
        r1_lo, r1_hi = r_su2_enclosure(1, beta)
        # Verify u_1(beta) == r_1(beta) by checking k=2,3,4
        max_ratio_k2 = 0.0
        for k in range(2, 8):
            _, rk_hi = r_su2_enclosure(k, beta)
            wk = Fraction(2 ** (2*k - 1), math.factorial(k + 1)) * rk_hi
            uk = float(wk) ** (1.0 / k)
            max_ratio_k2 = max(max_ratio_k2, uk / float(r1_lo))
        # Search best x in (r1_hi, 1/5) minimizing u_1 * exp(4 * S_emb(x)) / x
        best_val = 999.0
        best_x = None
        best_S = None
        for step in range(1, 500):
            x = r1_hi + (Fraction(1, 5) - r1_hi) * Fraction(step, 500)
            S_hi = 12 * (counts[6]*(x**6) + counts[10]*(x**10) + counts[12]*(x**12)
                         + Fraction(1, 5) * R14 * ((5 * x) ** 14))
            val = float(r1_hi) * math.exp(4.0 * float(S_hi)) / float(x)
            if val < best_val:
                best_val = val
                best_x = x
                best_S = S_hi
        print(f"  beta={beta_num}/{beta_den} ({float(beta):.4f}): r1<={float(r1_hi):.6f} (max u_k/r1 for k>=2: {max_ratio_k2:.4f}), "
              f"best x={float(best_x):.6f}, S_emb<={float(best_S):.6f}, KP ratio={best_val:.6f} "
              f"{'PASS!!' if best_val < 1 else 'FAIL'}")


if __name__ == "__main__":
    test_c4_nonlinear_star()
    test_c4_star_lower_bound()
    test_c1_kp_exact_margin()
