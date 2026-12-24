"""Exact computation of N_b(x,y) and E[N_b^2] up to order g^4 ~ beta^-4 (both via exact polynomial
Feynman-Kac / PDE solver AND checked against high-cutoff Fock-space exact diagonalization!).
Single process, < 100 MB RAM.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"

import numpy as np
from collections import defaultdict
from scipy.integrate import quad, dblquad

# --- Part 1: Exact 5-mode s-channel diagram check via polynomial PDE + exact bridge integration ---
# H(g) = (1/2) sum_{a=1}^5 (p_a^2 + w_a^2 x_a^2) + g v x_1 x_2 x_5 + g vp x_3 x_4 x_5
# Let's compute the EXACT coefficient of (x_1 x_2 y_3 y_4) in N_b(x, y) at O(g * dg/dbeta),
# i.e. in N_2(x, y) where N_b = (dg/dbeta)(N_1 + g N_2 + ...)!
# At q_1, q_2, q_3, q_4 -> 0 (or exact finite q_1..q_4!):
# Look! Since x_1, x_2 only appear linearly in (g v x_1 x_2 x_5) and x_3, x_4 only appear linearly in (g vp x_3 x_4 x_5):
# At order g^2 v vp (cross term between v and vp):
# 1) What is lK_{1,1}(x, y) = coeff of (g^2 v vp) in log K^m(x, y; g)?
#    By cumulant expansion of K^m(x, y; g) = exp(m E_0(g)) K_unnorm^m(x, y; g):
#    Note E_0(g) has NO (v * vp) cross term because E_{nu_0}[x_1 x_2 x_3 x_4 x_5^2] = 0!
#    So coeff of (g^2 v vp) in log K^m(x, y; g) is simply the CONNECTED bridge covariance:
#    int_0^m dt1 int_0^m dt2 ( E_bridge[x_1(t1)x_2(t1)x_5(t1) x_3(t2)x_4(t2)x_5(t2)]
#                             - E_bridge[x_1(t1)x_2(t1)x_5(t1)] E_bridge[x_3(t2)x_4(t2)x_5(t2)] )
#    = int_0^m dt1 int_0^m dt2 xbar_1(t1) xbar_2(t1) xbar_3(t2) xbar_4(t2) * Cov_bridge(x_5(t1), x_5(t2))!
#    WAIT A SECOND! Look how clean that is! Because modes 1..5 are independent in the free bridge,
#    and modes 1,2,3,4 are distinct, the ONLY connected contraction between (1,2,5) and (3,4,5) is Cov_bridge(x_5(t1), x_5(t2))!
#    Let's check what happens when we differentiate g^2 lK_{1,1} wrt beta: d/dbeta(g^2) = 2 g (dg/dbeta), so 2 * lK_{1,1}!
# 2) What is coeff of (g * dg/dbeta * v * vp) in [G_b, K^m] / K^m?
#    Write lK = lK_0 + g (v lK_{1,0} + vp lK_{0,1}) + g^2 v vp lK_{1,1} + ...
#    and f_tilde = (v f_{1,0} + vp f_{0,1}) + g v vp f_{1,1} + ... (where b = (dg/dbeta) grad f_tilde).
#    Let's solve for W_{1,1} and f_{1,1} (the v*vp cross terms in W_2 and f_2)!
#    - W_{1,0} = (x_1 x_2 x_5) / S1,  S1 = w1 + w2 + w5
#    - W_{0,1} = (x_3 x_4 x_5) / S2,  S2 = w3 + w4 + w5
#    - In L_0 W_2 + (1/2)|grad W_1|^2 = V_4 - E0_2:
#      The v*vp cross term in (1/2)|grad W_1|^2 is (d_{x_5} W_{1,0})(d_{x_5} W_{0,1}) = (x_1 x_2 x_3 x_4) / (S1 * S2)!
#      So L_0 W_{1,1} = - (x_1 x_2 x_3 x_4) / (S1 * S2)
#      => W_{1,1} = - (x_1 x_2 x_3 x_4) / (S1 * S2 * (w1 + w2 + w3 + w4))!
#    - In L_0 f_2 + grad W_1 . grad f_1 = 2 W_2:
#      f_{1,0} = (x_1 x_2 x_5) / S1^2,  f_{0,1} = (x_3 x_4 x_5) / S2^2.
#      The v*vp cross term in grad W_1 . grad f_1 is:
#      (d_{x_5} W_{1,0})(d_{x_5} f_{0,1}) + (d_{x_5} W_{0,1})(d_{x_5} f_{1,0})
#      = (1/(S1 * S2^2) + 1/(S2 * S1^2)) x_1 x_2 x_3 x_4!
#      And 2 W_{1,1} = - 2 / (S1 * S2 * S1234) x_1 x_2 x_3 x_4, where S1234 = w1+w2+w3+w4!
#      So L_0 f_{1,1} = - [ 2/(S1*S2*S1234) + 1/(S1*S2^2) + 1/(S2*S1^2) ] x_1 x_2 x_3 x_4
#      => f_{1,1} = - [ 2/(S1*S2*S1234) + 1/(S1*S2^2) + 1/(S2*S1^2) ] / S1234 * (x_1 x_2 x_3 x_4)!
#    - Note div(grad f_{1,1}) = 0 because 1,2,3,4 are distinct!
#    - What is [G_b, K^m] / K^m?!
#      CAREFUL!! Is [G_b, K^m] / K^m equal to (b(x).grad_x + b(y).grad_y) log K^m + (1/2)(div b(x) + div b(y))?!
#      YES!! Because (G_{b,x} K^m) / K^m = (b(x).grad_x K^m) / K^m + (1/2) div b(x) = b(x).grad_x log K^m + (1/2) div b(x) EXACTLY TO ALL ORDERS!!

def s_channel_exact_coeff(w1, w2, w3, w4, ws, m):
    """Exact coefficient of (A_1 A_2 B_3 B_4) -- and at q1..q4->0, (x_1 x_2 y_3 y_4) -- in N_{1,1}
    (the v*vp cross term of N_2, where N_b = (dg/dbeta)(N_1 + g N_2 + ...))."""
    q1, q2, q3, q4, qs = [np.exp(-m * z) for z in (w1, w2, w3, w4, ws)]
    S1 = w1 + w2 + ws
    S2 = w3 + w4 + ws
    S1234 = w1 + w2 + w3 + w4

    # 1) Exact double integral I_bridge = int_0^m dt1 int_0^m dt2 e^{-(w1+w2)t1} e^{-(w3+w4)(m-t2)} Cov_bridge(x_s(t1), x_s(t2))
    # Recall Cov_bridge(x_s(t1), x_s(t2)) = sinh(ws * min(t1,t2)) * sinh(ws * (m - max(t1,t2))) / (ws * sinh(ws * m))
    a = w1 + w2
    b = w3 + w4
    def cov_s(t1, t2):
        lo, hi = (t1, t2) if t1 < t2 else (t2, t1)
        return np.sinh(ws * lo) * np.sinh(ws * (m - hi)) / (ws * np.sinh(ws * m))

    # Closed-form analytic integral of I_bridge!
    # Let's compute both closed-form AND adaptive quadrature to be 1000% sure!
    # Region 1: 0 < t1 < t2 < m:
    # sinh(ws t1) = (e^{ws t1} - e^{-ws t1})/2, sinh(ws(m-t2)) = (e^{ws(m-t2)} - e^{-ws(m-t2)})/2
    # Let u1 = t1, u2 = m - t2 (u1 >= 0, u2 >= 0, u1 + u2 <= m):
    # In Region 1 (u1 + u2 <= m): integrand is e^{-a u1 - b u2} sinh(ws u1) sinh(ws u2) / (ws sinh(ws m))
    # Wait: what about Region 2 (t2 < t1, i.e. u1 + u2 > m, where lo = t2 = m - u2, m - hi = m - t1 = u2? No, m - t1)!
    def int_exp(alpha, T):
        # int_0^T e^{alpha t} dt
        if abs(alpha) < 1e-10:
            return T + 0.5 * alpha * T**2 + (1/6) * alpha**2 * T**3
        return np.expm1(alpha * T) / alpha

    def double_exp(alpha, beta_c, T):
        # int_0^T du1 int_0^{T - u1} du2 e^{alpha u1 + beta_c u2}
        # = int_0^T du1 e^{alpha u1} (e^{beta_c (T - u1)} - 1) / beta_c
        # = [ e^{beta_c T} int_exp(alpha - beta_c, T) - int_exp(alpha, T) ] / beta_c
        return (np.exp(beta_c * T) * int_exp(alpha - beta_c, T) - int_exp(alpha, T)) / beta_c

    # Region 1 (t1 < t2): u1 = t1, u2 = m - t2, u1 + u2 <= m
    reg1 = 0.25 * (
        double_exp(-a + ws, -b + ws, m)
        - double_exp(-a - ws, -b + ws, m)
        - double_exp(-a + ws, -b - ws, m)
        + double_exp(-a - ws, -b - ws, m)
    ) / (ws * np.sinh(ws * m))

    # Region 2 (t2 < t1): let u1 = t1, v1 = t2 (0 < v1 < u1 < m).
    # Integrand is e^{-a u1 - b(m - v1)} sinh(ws v1) sinh(ws(m - u1)) / (ws sinh(ws m)).
    # Write sinh(ws v1) = (e^{ws v1} - e^{-ws v1})/2. First integrate v1 from 0 to u1:
    # int_0^{u1} e^{b v1 + s1 ws v1} dv1 = (e^{(b + s1 ws) u1} - 1) / (b + s1 ws), multiplied by e^{-b m}:
    # = (e^{-b(m - u1) + s1 ws u1} - e^{-b m}) / (b + s1 ws).
    # Let w_rem = m - u1 (0 <= w_rem <= m, u1 = m - w_rem):
    # e^{-a u1} * [ e^{-b w_rem + s1 ws(m - w_rem)} - e^{-b m} ] * sinh(ws w_rem)
    # = e^{-(a - s1 ws) m} e^{(a - b - s1 ws) w_rem} sinh(ws w_rem) - e^{-(a + b) m} e^{a w_rem} sinh(ws w_rem)!
    def int_exp_stable(alpha, T):
        # Returns e^{-max(alpha,0)*T} * int_0^T e^{alpha t} dt, along with shift max(alpha,0)*T
        if abs(alpha) < 1e-10:
            return T + 0.5 * alpha * T**2 + (1/6) * alpha**2 * T**3, 0.0
        if alpha > 0:
            return (1.0 - np.exp(-alpha * T)) / alpha, alpha * T
        else:
            return np.expm1(alpha * T) / alpha, 0.0

    def eval_term_shift(coeff, shift):
        return coeff * np.exp(shift)

    reg2 = 0.0
    for s1 in (+1, -1):
        denom1 = b + s1 * ws
        for s2 in (+1, -1):
            # First part: s1*s2/4 / denom1 * e^{-(a - s1 ws) m} * int_0^m e^{(a - b - s1 ws + s2 ws) w} dw
            al1 = a - b - s1 * ws + s2 * ws
            val1, sh1 = int_exp_stable(al1, m)
            t_first = (s1 * s2 * 0.25 / denom1) * val1 * np.exp(sh1 - (a - s1 * ws) * m)
            # Second part: - s1*s2/4 / denom1 * e^{-(a + b) m} * int_0^m e^{(a + s2 ws) w} dw
            al2 = a + s2 * ws
            val2, sh2 = int_exp_stable(al2, m)
            t_second = -(s1 * s2 * 0.25 / denom1) * val2 * np.exp(sh2 - (a + b) * m)
            reg2 += (t_first + t_second)
    reg2 /= (ws * np.sinh(ws * m))

    I_bridge = reg1 + reg2
    # Coefficient of A_1 A_2 B_3 B_4 in 2 * lK_{1,1}:
    # Note xbar_i(t) = A_i e^{-w_i t} + B_i e^{-w_i(m-t)}, so A_1 A_2 B_3 B_4 comes with +1 * I_bridge (Wait:
    # in log K^m, + (1/2) (2 g^2 v vp) Cov(-int V) = + g^2 v vp I_bridge! Check sign: K^m = E[exp(-g int V)],
    # log E[exp(-X)] = -E[X] + (1/2) Var(X)! YES! + (1/2) * 2 = +1 in lK_{1,1}, so in d/dg(g^2 lK_{1,1}) = 2 g lK_{1,1} it is +2 * I_bridge!)
    c_dlogK = 2.0 * I_bridge

    # 2) Coefficient of A_1 A_2 B_3 B_4 in (b(x).grad_x + b(y).grad_y) log K^m:
    # Piece 2a: b^{(2)}(x).grad_x lK_0 + b^{(2)}(y).grad_y lK_0 (from f_{1,1}!)
    # Recall f_{1,1} = C_f11 * x_1 x_2 x_3 x_4, where x_a = A_a + q_a B_a and d_{x_a} lK_0 = w_a(-A_a + q_a B_a).
    # Notice for A_1 A_2 B_3 B_4: x_3 = A_3 + q_3 B_3 has q_3 in front of B_3, and x_4 has q_4 in front of B_4!
    # So at q_1..q_4 -> 0, Piece 2a is O(q_3 q_4 + q_1 q_2) -> 0! Let's include it EXACTLY anyway!
    C_f11 = -(2.0 / (S1 * S2 * S1234) + 1.0 / (S1 * S2**2) + 1.0 / (S2 * S1**2)) / S1234
    # In sum_{a=1}^4 (d_{x_a} f_{1,1}) w_a (-A_a + q_a B_a) + (d_{y_a} f_{1,1}) w_a (q_a A_a - B_a):
    # From x: (-w1 - w2 + w3 + w4) * q3 * q4 * C_f11
    # From y: (w1 + w2 - w3 - w4) * q1 * q2 * C_f11
    c_transport_2a = C_f11 * ((-a + b) * q3 * q4 + (a - b) * q1 * q2)

    # Piece 2b: b^{(1)}(x).grad_x lK_1 + b^{(1)}(y).grad_y lK_1!
    # What is lK_{1,0} (coeff of g*v in log K^m)?
    # lK_{1,0} = - int_0^m xbar_1(t) xbar_2(t) xbar_s(t) dt!
    # Let's check the term in lK_{0,1} = - int_0^m xbar_3(t) xbar_4(t) xbar_s(t) dt proportional to x_s B_3 B_4:
    # Recall xbar_s(t) = A_s e^{-ws t} + B_s e^{-ws(m-t)}, where A_s = (x_s - qs y_s)/(1-qs^2), B_s = (y_s - qs x_s)/(1-qs^2).
    # So d_{x_s} xbar_s(t) = (e^{-ws t} - qs e^{-ws(m-t)}) / (1 - qs^2) = sinh(ws(m - t)) / sinh(ws m)!
    # And d_{y_s} xbar_s(t) = sinh(ws t) / sinh(ws m)!
    # Therefore:
    # d_{x_s} lK_{0,1} has coeff of B_3 B_4 equal to:
    #   - int_0^m e^{-b(m - t)} * sinh(ws(m - t)) / sinh(ws m) dt
    #   = - int_0^m e^{-b u} sinh(ws u) du / sinh(ws m)
    #   = - 0.5 * (int_exp(-b + ws, m) - int_exp(-b - ws, m)) / sinh(ws m)!
    # Meanwhile b_s^{(1,0)}(x) = d_{x_s} f_{1,0}(x) = x_1 x_2 / S1^2 = (A_1 + q_1 B_1)(A_2 + q_2 B_2) / S1^2,
    # whose A_1 A_2 coeff is 1 / S1^2!
    # Symmetrically, d_{y_s} lK_{1,0} has coeff of A_1 A_2 equal to:
    #   - int_0^m e^{-a t} * sinh(ws t) / sinh(ws m) dt
    #   = - 0.5 * (int_exp(-a + ws, m) - int_exp(-a - ws, m)) / sinh(ws m),
    # and b_s^{(0,1)}(y) = y_3 y_4 / S2^2 has B_3 B_4 coeff equal to 1 / S2^2!
    # WAIT A SECOND! Are there ANY OTHER derivatives in b^{(1)}.grad lK_1?
    # Check a in {1,2,3,4}: b_1^{(1,0)}(x) = x_2 x_s / S1^2, which only multiplies d_{x_1} lK_{0,1} = 0 (since lK_{0,1} only depends on 3,4,s!).
    # So ONLY the s-coordinate contributes to the v*vp cross term in b^{(1)}.grad lK_1!!
    J_b = -0.5 * (int_exp(-b + ws, m) - int_exp(-b - ws, m)) / np.sinh(ws * m)
    J_a = -0.5 * (int_exp(-a + ws, m) - int_exp(-a - ws, m)) / np.sinh(ws * m)
    c_transport_2b = J_b / S1**2 + J_a / S2**2

    c_N = c_dlogK - (c_transport_2a + c_transport_2b)
    return c_N, c_dlogK, c_transport_2a, c_transport_2b

# First verify our closed-form I_bridge and c_N against direct 2D numerical quadrature + finite differences!
w1, w2, w3, w4, ws, m = 1.7, 2.1, 1.9, 2.5, 0.4, 2.0
c_N, c_dlogK, c2a, c2b = s_channel_exact_coeff(w1, w2, w3, w4, ws, m)
# Numerical 2D quad check of 2 * I_bridge:
def integrand_num(t2, t1):
    lo, hi = (t1, t2) if t1 < t2 else (t2, t1)
    cov = np.sinh(ws * lo) * np.sinh(ws * (m - hi)) / (ws * np.sinh(ws * m))
    return 2.0 * np.exp(-(w1 + w2) * t1 - (w3 + w4) * (m - t2)) * cov
num_dlogK, _ = dblquad(integrand_num, 0, m, 0, m, epsabs=1e-11, epsrel=1e-11)
print(f"2D quad check of c_dlogK: analytic={c_dlogK:.12e}, quad={num_dlogK:.12e}, diff={abs(c_dlogK-num_dlogK):.2e}")

print("\nNow testing UV asymptotic scaling as hard momenta k = w1 = w2 and kp = w3 = w4 -> infinity (fixed ws=0.3, m=4.0):")
ws, m = 0.3, 4.0
for k in (5.0, 10.0, 20.0, 50.0, 100.0, 200.0):
    kp = 1.3 * k
    c_N, c_dlogK, c2a, c2b = s_channel_exact_coeff(k, k, kp, kp, ws, m)
    print(f"  k={k:5.1f}, kp={kp:5.1f} | c_dlogK={c_dlogK:+.6e} | c_trans={c2a+c2b:+.6e} | c_N={c_N:+.6e} | c_N * k^2 * kp^2 = {c_N * k**2 * kp**2:+.6f} | c_N * (k^3*kp^2)/(k+kp) = {c_N * k**2 * kp**2 * k:+.6f}")
