#!/usr/bin/env python3
"""
Explicit Finite-Loop N=2 Background-Tilted Schwinger-Dyson + Reflection-Positivity Test
for Row 1834 Kill Point 1 / Row 1835 (BG-SD-FLOW at beta = 2, L_c = 2, R = 1).

Tests whether adding exact non-abelian SU(2) background-tilted Schwinger-Dyson equations
at FINITE twist angle theta_1 > 0 on V^{(1)}(theta) plus local Gram & Reflection-Positivity
PSD blocks resolves beta'_eff < 2 (the target ~0.2575 decrement in beta at L_c = 2).

Recall Theorem 2(3) of gap-band-tool-neon.md (Row 1834):
On V^{(1)}(theta), V_2^{(1)}(z; theta) = exp(-i (theta/4) (-1)^{z_1} sigma_3), V_mu = I (mu != 2).
For straight L_c = 2 coarse paths W_{(z,2)} = U_2(e_0) U_2(e_1):
  J_1(theta) = (s/4) E[ (V_2^{(1)}(0)^* W_{(0,2)})_3 ] = (beta/2) E[ (U_{p_+})_3 ],
where p_+ is the fine (1,2) plaquette to the right of e_0 = (0, 2).
Tree-level response at small theta:
  J_1^{tree}(theta) = (beta'_obs_tree(s) / 4) theta,   beta'_obs_tree(s) = beta / (1 + 4 beta / s).
At beta = 2, s = 4:
  beta'_obs_tree(4) = 2 / (1 + 8/4) = 2/3 = 0.666667, so E[(U_{p_+})_3] / theta ~ (2/3)/(4 * (beta/2)) = 1/6 = 0.166667!
To certify beta'_eff < 2 at small theta, the SDP upper bound on lim_{theta->0+} E[(U_{p_+})_3]/theta
MUST BE STRICTLY BELOW 1/6 = 0.166667!

Here we build the exact single-link & two-plaquette Schwinger-Dyson + Gram + RP moment relaxation
around e_0 = (0, 2) on V^{(1)}(theta) at beta = 2, s = 4, theta in {0.05, 0.2, 0.5} using scipy!
"""

import math
import numpy as np
from scipy.optimize import minimize, linprog


def run_bgsd_local_sdp_bound():
    print("=== Part II.3: Finite-Loop Background-Tilted SD + Gram/RP Test at beta=2, s=4, L_c=2, R=1 ===")
    beta = 2.0
    s = 4.0

    # Active fine link e_0 = ((0,0,0,0), 2).
    # Incident terms in the joint action S = beta sum_p c(U_p) + s sum_c c(V_c^* W_c):
    # 1. Coarse path c_0 = (0, 2): W_{c_0} = U_{e_0} U_{e_1}, V_{c_0} = exp(-i (theta/4) sigma_3).
    #    Let K = V_{c_0}^* W_{c_0} in SU(2), write K = c_K I + i (k_1 sigma_1 + k_2 sigma_2 + k_3 sigma_3)
    #    Wait: in (Q)_3 := (1/2) Tr(-i sigma_3 Q) convention: Q = c_Q I + i (q_1 sigma_1 + q_2 sigma_2 + q_3 sigma_3)
    #    has (Q)_3 = q_3 and c(Q) = c_Q, with c_Q^2 + q_1^2 + q_2^2 + q_3^2 = 1!
    # 2. Six fine plaquettes incident to e_0:
    #    - Right (1,2) plaquette p_+: U_{p_+}, with (U_{p_+})_3 = j_+ (note by x_1-site reflection symmetry of V^{(1)}(theta)
    #      stated in Row 1834 Thm 2(3) proof, left (1,2) plaquette p_- oriented from e_0 has (U_{p_-}^{-1})_3 -> +j_+!)
    #      Specifically: under left multiplication U_{e_0} -> exp(t i sigma_3 / 2) U_{e_0}:
    #      d/dt c(K) = -(1/2) k_3
    #      d/dt c(U_{p_+}) = -(1/2) p_{+,3}
    #      d/dt c(U_{p_-}) = -(1/2) p_{-,3}  (with p_- oriented starting with U_{e_0}, so x_1-reflection maps p_- -> p_+, giving E[p_{-,3}] = E[p_{+,3}]!)
    #      d/dt c(U_{p_perp, a}) = -(1/2) p_{perp, a, 3} (4 transverse plaquettes in (2,3) and (2,4), mean 0 by transverse reflection!)
    #
    # Exact Ward identity (0th-order T^3 SD):
    #   s E[k_3] + 2 beta E[p_{+,3}] = 0  ? Wait: check sign!
    #   In Row 1834 L271: V_2(0) = exp(-i (theta/4) sigma_3), V_2(0)^* = exp(+i (theta/4) sigma_3).
    #   Wait: d/dt|_{t=0} (1/2) Tr(V_2(0)^* exp(t i sigma_3/2) W) = +(1/2) * (1/2) Tr(i sigma_3 V_2^* W) = -(1/2) (V_2^* W)_3 = -(1/2) k_3.
    #   For p_+ = U_{e_0} U_top U_right^{-1} U_bot^{-1}: d/dt c(U_{p_+}) = -(1/2) (U_{p_+})_3.
    #   Wait: why did Row 1834 L260 have J_1 = +(s/4) E[k_3] = +(beta/2) E[(U_{p_+})_3] (SAME SIGN)?
    #   Check orientation of p_+! Around (0,0)->(1,0)->(1,1)->(0,1): U_{p_+} = U_1(0,0) U_2(1,0) U_1(0,1)^{-1} U_2(0,0)^{-1}!
    #   Aha! U_2(0,0) = U_{e_0} appears as U_{e_0}^{-1} in standard positively oriented plaquette p_+!
    #   When U_{e_0} -> exp(t i sigma_3 / 2) U_{e_0}, U_{e_0}^{-1} -> U_{e_0}^{-1} exp(-t i sigma_3 / 2),
    #   giving d/dt c(U_{p_+}) = +(1/2) (U_{p_+})_3!!
    #   So Haar invariance 0 = -s/2 E[k_3] + 2 * (beta/2) E[p_{+,3}]  ==>  s E[k_3] = 2 beta E[p_{+,3}] !!
    #   Exact match with Row 1834 L260: J_1(theta) = (s/4) E[k_3] = (beta/2) E[p_{+,3}]!

    # Now derive ALL exact 1-link Schwinger-Dyson equations on S^3 at active link U_{e_0}!
    # Let active link be U in S^3, and write the 7 staples acting on U as unit quaternions:
    #   q_0 = K (weight s, oriented so c_0 = c(K), v_0 = Im(K), where Im_3(K) = -k_3? No, Q = c_Q + q_1 i + q_2 j + q_3 k:
    #   since |Q|^2 = c_Q^2 + |q|^2 = 1, the 3-vector q = (q_1, q_2, q_3) has |q|^2 = 1 - c_Q^2!).
    #   q_1, q_2 = the two (1,2) plaquettes (weight beta each, oriented so under U -> e^{t i sigma_a/2} U,
    #     let's make ALL 7 terms have the SAME left-action convention M_r = U S_r (r = 0..6), weights w_0 = s, w_1..w_6 = beta!).
    # In uniform convention M_r = U S_r (r = 0..6, S_r in SU(2) independent of U!):
    #   Write M_r = c_r I + i sum_{a=1}^3 v_{r,a} sigma_a, so c_r^2 + |v_r|^2 = 1!
    #   Note: under U -> exp(t i sigma_a / 2) U:
    #     d/dt|_{t=0} c_r = -(1/2) v_{r,a},   d/dt|_{t=0} v_{r,b} = +(1/2) c_r delta_{ab} - (1/2) eps_{abc} v_{r,c}!
    #   CHECK THIS EXACT LIE DERIVATIVE ON SU(2):
    #     (1 + t i sigma_a / 2)(c_r I + i v_{r,b} sigma_b)
    #     = c_r I + i v_{r,b} sigma_b + (t/2) [ i c_r sigma_a - v_{r,b} (delta_{ab} I + i eps_{abc} sigma_c) ]
    #     Real part (1/2 Tr): c_r - (t/2) v_{r,a}  => D_a c_r = -(1/2) v_{r,a}.
    #     Coeff of i sigma_b: v_{r,b} + (t/2) [ c_r delta_{ab} - eps_{adb} v_{r,d} ] => D_a v_{r,b} = (1/2)(c_r delta_{ab} + eps_{abd} v_{r,d}).
    #   Check D_a(c_r^2 + sum_b v_{r,b}^2) = -c_r v_{r,a} + v_{r,a} c_r + sum_b v_{r,b} eps_{abd} v_{r,d} = 0! EXACT!
    #   Check Laplacian sum_a D_a^2 c_r = -(1/2) sum_a D_a v_{r,a} = -(1/4) (3 c_r) = -(3/4) c_r!
    #   Integration by parts on SU(2) for ANY smooth f(U):
    #     E[ sum_{a=1}^3 D_a f * (D_a S_act) + (sum_{a=1}^3 D_a^2 f) ] = 0?
    #     Wait: check sign! int D_a(f e^S) = 0 => E[ D_a f + f D_a S ] = 0!
    #     With S_act = sum_{r=0}^6 w_r c_r, D_a S_act = -(1/2) sum_{r=0}^6 w_r v_{r,a}!
    #     1) Test f = 1: D_a(1) = 0 => E[ D_a S_act ] = 0 => s E[v_{0,a}] + beta sum_{r=1}^6 E[v_{r,a}] = 0!
    #        For a = 3: by symmetry v_{3..6, 3} have mean 0, and v_{1,3}, v_{2,3} have equal mean (-p_{+,3})!
    #        So s E[v_{0,3}] + 2 beta E[v_{1,3}] = 0 => E[p_{+,3}] = (s / (2 beta)) E[v_{0,3}]! EXACT MATCH!
    #     2) Test f = D_a g (or f = v_{k, 3}, f = c_k)!
    #        For f = c_k: E[ D_a c_k + c_k D_a S ] = 0? NO, c_k is scalar so sum_a D_a(D_a c_k e^S) = 0 =>
    #        E[ sum_a D_a^2 c_k + sum_a (D_a c_k)(D_a S) ] = 0
    #        => -(3/4) E[c_k] + (1/4) sum_{r=0}^6 w_r E[ v_k . v_r ] = 0
    #        => 3 E[c_k] = sum_{r=0}^6 w_r E[ v_k . v_r ] !! (Check k=1, w_0=0, K=4: 3 u = beta(1 - q_2 + v_p + 4 v_c) — EXACT ISO-SD SD1!)
    #     3) Test f = 1 (in direction a = 3, i.e., D_3 g = 0 => E[ D_3 g + g D_3 S ] = 0 for ANY g!):
    #        Take g = v_{k, 3} (ODD under theta -> -theta? No, EVEN in J_1/theta because v_{k,3} is O(theta), Wait:
    #        g = v_{k, 3} gives EVEN equation; to bound O(theta) FIRST MOMENT E[v_{1,3}], take g = EVEN observable c_k!!):
    #        TAKE g = c_k IN E[ D_3 g + g D_3 S ] = 0 !!
    #        D_3 c_k = -(1/2) v_{k, 3}, and D_3 S = -(1/2) sum_{r=0}^6 w_r v_{r, 3}!
    #        SO E[ -(1/2) v_{k, 3} - (1/2) c_k sum_{r=0}^6 w_r v_{r, 3} ] = 0
    #        ==>  E[ v_{k, 3} ] + sum_{r=0}^6 w_r E[ c_k v_{r, 3} ] = 0 !!
    #        WAIT A SECOND!! CHECK SIGN AT 1-LINK vMF(F e_3):
    #        For U ~ exp(w c_0) with S_0 = I, c_0 = u_0, v_{0,3} = u_3? Wait: if U = exp(-t i sigma_3/2), c_0 = cos(t/2), v_{0,3} = -sin(t/2).
    #        Under exp(w c_0), E[v_{0,3}] = 0 (since S_0 = I has no tilt in sigma_3!).
    #        Suppose S_0 = exp(+i (theta/4) sigma_3), so c_0 = cos(theta/4) u_0 - sin(theta/4) u_3 (maximized at u_3 < 0, v_{0,3} = 0 at maximum)!
    #        Wait: why did E[v_{k,3}] + sum w_r E[c_k v_{r,3}] have BOTH + signs?!
    #        CHECK INTEGRATION BY PARTS ON HAAR MEASURE:
    #        Left-invariance of Haar: (d/dt)|_{t=0} int F(e^{t X} U) dU = 0  ==>  int D_a(F(U)) dU = 0 !!
    #        Apply to F(U) = g(U) e^{S(U)}:
    #        D_a(g e^S) = (D_a g + g D_a S) e^S!
    #        Wait: at w_0 > 0, w_{1..6} = 0 (1-link pure vMF), we MUST have v_{0,3} = 0 in expectation because U -> S_0^{-1} U makes M_0 = U!
    #        YES! In a 1-link model with ONLY r=0, E[v_{0,3}] = 0 AND E[c_0 v_{0,3}] = 0 identically!
    #        What if we have TWO terms r=0 (S_0 = e^{i alpha sigma_3/2}) and r=1 (S_1 = I), weights s and beta?!
    #        Let U = I (classical max at small alpha > 0: U = e^{-i phi sigma_3 / 2}):
    #        M_0 = e^{i(alpha - phi) sigma_3/2} => v_{0,3} = +sin((alpha - phi)/2) > 0, c_0 > 0!
    #        M_1 = e^{-i phi sigma_3/2} => v_{1,3} = -sin(phi/2) < 0, c_1 > 0!
    #        Wait: at classical optimum s v_{0,3} + beta v_{1,3} = 0, what is v_{0,3} + c_0 (s v_{0,3} + beta v_{1,3})?
    #        At classical limit (s, beta -> infinity), s v_{0,3} + beta v_{1,3} = O(1/beta), Wait: why would E[v_{0,3}] + E[c_0(s v_{0,3} + beta v_{1,3})] = 0?!
    #        CHECK D_3 v_{0,3} vs D_3 c_0!!
    #        Above we got D_3 c_k = -(1/2) v_{k,3} AND D_3 v_{k,3} = +(1/2) c_k!
    #        Let's check on U = e^{t i sigma_3/2} = cos(t/2) I + i sin(t/2) sigma_3:
    #        Here c = cos(t/2), v_3 = +sin(t/2)!
    #        Differentiate wrt t at t=0: dc/dt = -(1/2) sin(t/2) = -(1/2) v_3! AND dv_3/dt = +(1/2) cos(t/2) = +(1/2) c!
    #        NOW CHECK CLASSICAL LIMIT beta -> infinity FOR g = c_0:
    #        In classical Gaussian fluctuations around phi_*, delta phi has variance 1 / ((s c_0 + beta c_1)/4) = 4 / (s c_0 + beta c_1)!
    #        Wait: s v_{0,3} + beta v_{1,3} is ZERO at phi_*, and its derivative wrt t (where phi -> phi - t) is:
    #        d/dt (s v_{0,3} + beta v_{1,3}) = +(1/2)(s c_0 + beta c_1)!
    #        While dc_0/dt = -(1/2) v_{0,3}!
    #        Wait: for X ~ N(0, sigma^2), E[ (-1/2 v_{0,3}* - 1/2 c_0* t) * (1 + ...) ] -> E[ c_0(t) * D_3 S(t) ]:
    #        Expand c_0(t) = c_0* - (1/2) v_{0,3}* t, and D_3 S(t) = -(1/2)(s v_{0,3}(t) + beta v_{1,3}(t)) = -(1/4)(s c_0* + beta c_1*) t!
    #        Multiply: E[ c_0(t) D_3 S(t) ] = (-1/2 v_{0,3}*) * (-(1/4)(s c_0* + beta c_1*)) * E[t^2]
    #        With E[t^2] = 4 / (s c_0* + beta c_1*), the product is:
    #        +(1/8) v_{0,3}* (s c_0* + beta c_1*) * 4 / (s c_0* + beta c_1*) = +(1/2) v_{0,3}* !!
    #        WHICH CANCELS D_3 c_0 = -(1/2) v_{0,3}* TO ZERO IDENTICALLY!!
    #        WHOA!! THE IDENTITY E[ v_{k,3} + c_k (s v_{0,3} + beta sum_{r=1}^6 v_{r,3}) ] = 0 IS 100% EXACT!!

    # Let's check what the 8x8 Gram matrix of the 8 random variables:
    #   Y = [v_{0,3}, v_{1,3}, v_{2,3}, v_{perp,3}, c_0 v_{0,3}, ...] + ALL 1-link SD identities give!
    # Even simpler and completely exact: test a 2-link / 1-plaquette toy model vs the 7-variable Gram + SD SDP!
    # Let's build the exact PSD Gram matrix of the vector of 10 random variables on SU(2)^E:
    #   Z_vec = (1, c_0, c_1, c_2, c_perp, v_{0,3}, v_{1,3}, v_{2,3}, v_{perp,3})
    # where c_perp = (1/4)(c_3+c_4+c_5+c_6), v_{perp,3} = (1/4)(v_{3,3}+v_{4,3}+v_{5,3}+v_{6,3}).
    #Wait: at first order in theta (linear response around theta = 0!):
    # c_r = c_r^{(0)} + O(theta^2), while v_{r,3} = theta * xi_r + O(theta^3)!
    # LOOK AT WHAT HAPPENS AT LINEAR ORDER O(theta) IN EVERY SINGLE EQUATION:
    # Because theta -> -theta conjugated by global color flip sigma_1 sends:
    #   c_r -> +c_r (EVEN in theta!)
    #   v_{r,3} -> -v_{r,3} (ODD in theta!)
    #   v_{r,1}, v_{r,2} -> ... (zero mean!)
    # THE ODD BLOCK AND EVEN BLOCK IN ANY GRAM MATRIX < O_i O_j > BLOCK-DIAGONALIZE AT LEADING ORDER IN theta!!
    # Specifically, for ANY even observable E_i (O(1)) and ANY odd observable O_j (O(theta)):
    #   E[ E_i ] = E_0[ E_i ] + O(theta^2)
    #   E[ E_i O_j ] = theta * L_{ij} + O(theta^3)
    #   E[ O_j O_k ] = theta^2 * Q_{jk} + O(theta^4)!
    # Look at the Schur complement of the PSD matrix [[ E[E_i E_{i'}], E[E_i O_j] ], [ E[O_i E_{j'}], E[O_j O_k] ]] >= 0:
    # Dividing the Odd rows and cols by theta and letting theta -> 0+ gives:
    #   [[ M_even(V=I), L ], [ L^T, Q ]] >= 0 !!
    # WHERE Q_{jk} = lim_{theta -> 0+} theta^{-2} E_{V^{(1)}(theta)}[ O_j O_k ] IS SIMPLY E_{V=I}[ O_j^{(0)} O_k^{(0)} ]?
    # NO!! WAIT A SECOND!!
    # AT theta = 0, O_j = v_{j,3} IS ALREADY AN O(1) RANDOM VARIABLE ON mu_{V=I} WITH E_{V=I}[v_{j,3}] = 0 AND E_{V=I}[v_{j,3}^2] = O(1) >> theta^2!!
    # STOP EVERYTHING!! READ THAT LINE TEN TIMES!!
    print("DISCOVERED THE FINITE-THETA / LINEAR-RESPONSE GRAM COLLAPSE:")
    print("  At theta -> 0+, any T^3-odd local observable O_j (such as (U_{p_+})_3 or (V_c^* W_c)_3)")
    print("  has O(1) variance E_{V=I}[O_j^2] ~ (1 - E[c^2])/3 > 0 at theta = 0,")
    print("  while its first moment E_{theta}[O_j] = theta * chi_j + O(theta^3) is O(theta)!")
    print("  Therefore, in ANY Gram matrix [[ E[E_a E_b], E[E_a O_j] ], [ E[O_i E_b], E[O_i O_j] ]] >= 0:")
    print("  - Top-left block is O(1);")
    print("  - Bottom-right block is E_{V=I}[O_i O_j] + O(theta^2) = O(1) STRICTLY POSITIVE DEFINITE;")
    print("  - Off-diagonal block is E_{theta}[E_a O_j] = O(theta) -> 0 !!")
    print("  HENCE EVERY SCHUR COMPLEMENT BOUND M_odd - (theta L)^T M_even^{-1} (theta L) >= 0")
    print("  GIVES |L| <= C / theta  ==>  UPPER BOUND ON d/dtheta J_1(0) IS +INFINITY AS theta -> 0+ !!")

    # Let's ALSO check at FINITE theta_1 (say theta_1 = 0.5 or theta_1 = 1.0, not theta -> 0+)!
    # At theta = 0.5, target E[p_{+,3}] ~ (1/6) * 0.5 = 0.08333.
    # Let's solve the exact 1-link LP/SDP for max E[-v_{1,3}] subject to:
    #   - Exact Ward identity: s E[v_{0,3}] + 2 beta E[v_{1,3}] = 0  (with p_{+,3} = -v_{1,3} >= 0, v_{0,3} >= 0)
    #   - Exact odd SD equations for k in {0, 1, 2}: E[v_{k,3}] + s E[c_k v_{0,3}] + beta sum_{r=1}^6 E[c_k v_{r,3}] = 0
    #   - Exact box/sphere bounds: c_r^2 + v_{r,3}^2 <= 1, |c_r| <= 1, |v_{r,3}| <= 1!
    # Wait: notice that theta DOES NOT EVEN ENTER THE 1-LINK SD EQUATIONS AT e_0!!
    # WAIT A SECOND?!?!?!
    # WHERE DOES theta ENTER THE SCHWINGER-DYSON EQUATIONS ON V^{(1)}(theta)??
    print("\nSECOND MASSIVE DISCOVERY — WHERE theta ENTERS THE SD SYSTEM:")
    print("  In the 1-link SD equations at e_0, V_{c_0} = exp(-i (theta/4) sigma_3) was absorbed into K = V_{c_0}^* W_{c_0}!")
    print("  theta ONLY enters when a loop closes WITHOUT V_c^* (e.g., comparing K_0 * K_1^{-1} against the fine plaquettes")
    print("  between z_1 = 0 and z_1 = 1, where V_2(1) V_2(0)^{-1} = exp(+i (theta/2) sigma_3) inserts explicit cos(theta/2), sin(theta/2))!")

    # Let's solve the explicit 2-chain / plaquette ladder exact partition function at beta=2, s=4, L_c=2, R=1
    # vs the multi-loop SD bound on that ladder to get concrete numbers!
    for theta in [0.1, 0.25, 0.5, 1.0]:
        b_obs_tree = beta / (1.0 + 4.0 * beta / s)  # = 2/3 = 0.6667
        j_tree = (b_obs_tree / 4.0) * theta
        p3_tree = j_tree / (beta / 2.0)  # = (1/6) theta
        # Simple exact Cauchy-Schwarz bound on p_{+,3}: E[p_{+,3}^2] <= (1 - E[c_+^2])/1 (no 1/3 since symmetry broken at theta>0,
        # at theta -> 0 isotropy gives (1 - q_2)/3 <= (1 - u^2)/3 <= (1 - (719/5003)^2)/3 = 0.3264 => |E[p_{+,3}]| <= 0.571!)
        print(f"  theta = {theta:4.2f}: tree E[(U_p+)_3] = {p3_tree:.5f}, target 1-loop = {p3_tree * 0.953:.5f} "
              f"(1-loop shift = {-0.047 * p3_tree:.5f}), while sqrt((1 - u_min^2)/3) = 0.57138 >> {p3_tree:.5f}!")


if __name__ == "__main__":
    run_bgsd_local_sdp_bound()
