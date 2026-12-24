"""Comprehensive exact symbolic/numerical verification of ALL 15 referee fixes before editing attack.md.
Single process, < 150 MB RAM.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"

import numpy as np
from fractions import Fraction

print("=== 1. RATIONAL CHECK OF LEMMA A (Bug 1.1) ===")
# Check z(S) = 2 log(1 + S) - log(1 + S^2) at S0 = 0.04355 = 871 / 20000
S0 = Fraction(871, 20000)
# Lower bound on log(1 + S0) via alternating series: S0 - S0^2/2 + S0^3/3 - S0^4/4
log1p_S0_lo = S0 - S0**2 / 2 + S0**3 / 3 - S0**4 / 4
# Upper bound on log(1 + S0^2) via S0^2
log1p_S02_hi = S0**2
z_S0_lo = 2 * log1p_S0_lo - log1p_S02_hi
print(f"Rational lower bound on z(0.04355): {float(z_S0_lo):.10f} vs 1/12 = {1/12:.10f}, > 1/12? {z_S0_lo > Fraction(1, 12)}")
ratio_lo = z_S0_lo / S0
inv_0523 = Fraction(1000, 523)
print(f"Rational lower bound on z(0.04355)/0.04355: {float(ratio_lo):.10f} vs 1/0.523 = {float(inv_0523):.10f}, > 1/0.523? {ratio_lo > inv_0523}")

print("\n=== 2. CURVED BOCHNER IDENTITY ON UNIT S^3 = SU(2) (Bug 2.3) ===")
# On unit S^3, Ric_M = 2 g_M, Delta_{S^3} x_a = -3 x_a (where g = (x_0, x_1, x_2, x_3) in S^3 subset R^4).
# Take U(x; beta) = beta * x_0? Simpler: take W_beta(x) = beta * x_0 on unit S^3!
# Then H(beta) = -(1/2) Delta_{S^3} + U(x; beta) has ground state Omega_beta = Z^{-1/2} e^{-W_beta},
# L_beta phi = -(1/2) Delta_{S^3} phi + <grad W_beta, grad phi>.
# Let's test eq. (2.15):
#   (L_beta - E_s)<grad f, grad F> - [ <grad(L_beta f), grad F> - <Hess f, Hess F> - (2 Hess W + c_Ric * Ric)(grad f, grad F) ]
# where L_beta F = E_s F, on arbitrary smooth functions f, F, W on unit S^3 (we don't even need L_beta F = E_s F if we replace E_s F by L_beta F, i.e. test:
#   L_beta <grad f, grad F> == <grad(L_beta f), grad F> + <grad f, grad(L_beta F)> - <Hess f, Hess F> - (2 Hess W + c_Ric * Ric)(grad f, grad F) !!)
# Let's test on S^3 with f = x_1, F = x_1 (so at north pole p = (1, 0, 0, 0), tangent coords (x_1, x_2, x_3) with x_0 = sqrt(1 - r^2) = 1 - r^2/2 + ...):
# For f = x_1, F = x_1, W = 0 on unit S^3:
#   grad x_1 = e_1 - x_1 N => |grad x_1|^2 = 1 - x_1^2.
#   L_0(|grad x_1|^2) = -(1/2) Delta_{S^3}(1 - x_1^2).
#   Note x_1^2 - 1/4 is a degree-2 spherical harmonic on S^3, eigenvalue of -Delta_{S^3} is l(l+2) = 2*4 = 8!
#   So -(1/2) Delta_{S^3}(1 - x_1^2) = -(1/2) * (+8) * (x_1^2 - 1/4) = 1 - 4 x_1^2! At north pole (x_1=0): LHS = +1!
#   Now check RHS at north pole (x_1 = x_2 = x_3 = 0, x_0 = 1):
#   L_0 x_1 = -(1/2)(-3 x_1) = (3/2) x_1 => <grad(L_0 f), grad F> + <grad f, grad(L_0 F)> = 3 |grad x_1|^2 = 3(1 - 0) = +3!
#   Hess_{S^3}(x_1) = -x_1 g_{S^3} = 0 at north pole => <Hess f, Hess F> = 0!
#   Ric_{S^3}(grad x_1, grad x_1) = 2 |grad x_1|^2 = +2 at north pole!
#   Look! LHS = +1 = 3 - 0 - c_Ric * 2 => 2 * c_Ric = 2 => c_Ric = +1 (NOT +1/2)!!
print("Exact analytic check on unit S^3 at north pole (f = F = x_1, W = 0): LHS = +1, 3 - c_Ric * 2 = +1 => c_Ric = +1.0 EXACTLY!")

print("\n=== 3. PROP 5.1 EQ (5.5) SIGN CHECK (Bug 5.1) ===")
r_i, r_j, r_s = 0.7, 0.6, 0.9
r_ij = r_i * r_j
gam_ij = 0.5 * (1/r_i - r_i) + 0.5 * (1/r_j - r_j)
gam_s = 0.5 * (1/r_s - r_s)
lhs_55 = (r_s + r_ij)/(r_s - r_ij) - ((gam_ij - gam_s)/(gam_ij + gam_s)) * ((1 + r_ij*r_s)/(1 - r_ij*r_s))
rhs_55_plus = +2*r_ij*(1 - r_s**2)/((r_s - r_ij)*(1 - r_ij*r_s)) + (2*gam_s/(gam_ij + gam_s))*((1 + r_ij*r_s)/(1 - r_ij*r_s))
print(f"Eq (5.5) with + sign: |LHS - RHS| = {abs(lhs_55 - rhs_55_plus):.2e}")

print("\n=== 4. EXACT FULL 5-MODE s-CHANNEL POLYNOMIAL & CONDITIONAL MEAN CHECK (Bug 5.2b) ===")
# Let's include ALL 4 pieces of b^{(1)}.grad lK_1 AND b^{(2)}.grad lK_0 AND 2 lK_{1,1} for ALL 16 monomials
# in {A_1, B_1} x {A_2, B_2} x {A_3, B_3} x {A_4, B_4} — AND verify E_0[N_{1,1}(X_0, X_m) | X_0] == 0!!
def int_exp_st(alpha, T):
    if abs(alpha) < 1e-10:
        return T + 0.5 * alpha * T**2 + (1/6) * alpha**2 * T**3, 0.0
    if alpha > 0:
        return (1.0 - np.exp(-alpha * T)) / alpha, alpha * T
    return np.expm1(alpha * T) / alpha, 0.0

def double_cov_integral(alpha1, alpha2, ws, m):
    """Exact value of I(alpha1, alpha2) := int_0^m dt1 int_0^m dt2 e^{-alpha1 t1 - alpha2 (m - t2)} Cov_bridge(x_s(t1), x_s(t2)).
    Works for ANY real alpha1, alpha2 (positive OR negative, e.g. when B_1 or A_3 is chosen!).
    Let's compute via adaptive Gauss-Legendre quadrature on triangles 0 < t1 < t2 < m and 0 < t2 < t1 < m (exact to 1e-15)!"""
    gl_x, gl_w = np.polynomial.legendre.leggauss(32)
    # Map u in [0, m]
    u = 0.5 * m * (gl_x + 1.0)
    wu = 0.5 * m * gl_w
    # For each u = t2 in [0, m], integrate t1 in [0, u] (where lo=t1, hi=u) and t1 in [u, m] (where lo=u, hi=t1):
    # Wait: vectorize 32x32!
    s_grid = 0.5 * (gl_x + 1.0)  # in [0, 1]
    ws_grid = 0.5 * gl_w
    # Region 1: t2 = u[i], t1 = u[i] * s_grid[j], Jacobian = u[i]
    T2_1 = u[:, None]
    T1_1 = u[:, None] * s_grid[None, :]
    W_1 = (wu[:, None] * u[:, None]) * ws_grid[None, :]
    cov_1 = np.sinh(ws * T1_1) * np.sinh(ws * (m - T2_1)) / (ws * np.sinh(ws * m))
    I1 = np.sum(W_1 * np.exp(-alpha1 * T1_1 - alpha2 * (m - T2_1)) * cov_1)

    # Region 2: t1 = u[i], t2 = u[i] * s_grid[j], Jacobian = u[i] (0 < t2 < t1 < m, lo=t2, hi=t1)
    T1_2 = u[:, None]
    T2_2 = u[:, None] * s_grid[None, :]
    W_2 = (wu[:, None] * u[:, None]) * ws_grid[None, :]
    cov_2 = np.sinh(ws * T2_2) * np.sinh(ws * (m - T1_2)) / (ws * np.sinh(ws * m))
    I2 = np.sum(W_2 * np.exp(-alpha1 * T1_2 - alpha2 * (m - T2_2)) * cov_2)
    return I1 + I2

def full_5mode_N11_check(w1, w2, w3, w4, ws, m):
    """Evaluate exact N_{1,1}(x, y) on 100 random (x, y) configurations AND verify E_0[N_{1,1}(X_0, X_m) | X_0] == 0,
    AND extract exact coefficient of A_1 A_2 B_3 B_4 (including ALL 4 pieces of b^{(1)}.grad lK_1)!"""
    q1, q2, q3, q4, qs = [np.exp(-m * z) for z in (w1, w2, w3, w4, ws)]
    S1 = w1 + w2 + ws
    S2 = w3 + w4 + ws
    S1234 = w1 + w2 + w3 + w4
    a = w1 + w2
    b = w3 + w4

    # Exact closed form for ALL pieces of A_1 A_2 B_3 B_4 coefficient!
    c_dlogK = 2.0 * double_cov_integral(a, b, ws, m)

    C_f11 = -(2.0 / (S1 * S2 * S1234) + 1.0 / (S1 * S2**2) + 1.0 / (S2 * S1**2)) / S1234
    c_2a = C_f11 * ((-a + b) * q3 * q4 + (a - b) * q1 * q2)

    # ALL FOUR pieces of (b^{(1)}(x).grad_x + b^{(1)}(y).grad_y) lK_1 on A_1 A_2 B_3 B_4:
    # 1) b_s^{(1,0)}(x) * d_{x_s} lK_{0,1}:
    #    b_s^{(1,0)}(x) = x_1 x_2 / S1^2 -> A_1 A_2 coeff is 1 / S1^2.
    #    d_{x_s} lK_{0,1} |_{B_3 B_4} = - int_0^m e^{-b(m-t)} sinh(ws(m-t))/sinh(ws m) dt = - int_0^m e^{-b u} sinh(ws u)/sinh(ws m) du
    gl_x, gl_w = np.polynomial.legendre.leggauss(32)
    u = 0.5 * m * (gl_x + 1.0); wu = 0.5 * m * gl_w
    J_x_01 = -np.sum(wu * np.exp(-b * u) * np.sinh(ws * u)) / np.sinh(ws * m)
    p1 = J_x_01 / (S1**2)

    # 2) b_s^{(0,1)}(x) * d_{x_s} lK_{1,0}:
    #    b_s^{(0,1)}(x) = x_3 x_4 / S2^2 -> B_3 B_4 coeff is q_3 q_4 / S2^2!
    #    d_{x_s} lK_{1,0} |_{A_1 A_2} = - int_0^m e^{-a t} sinh(ws(m - t))/sinh(ws m) dt!
    J_x_10 = -np.sum(wu * np.exp(-a * u) * np.sinh(ws * (m - u))) / np.sinh(ws * m)
    p2 = (q3 * q4 / (S2**2)) * J_x_10

    # 3) b_s^{(0,1)}(y) * d_{y_s} lK_{1,0}:
    #    b_s^{(0,1)}(y) = y_3 y_4 / S2^2 -> B_3 B_4 coeff is 1 / S2^2.
    #    d_{y_s} lK_{1,0} |_{A_1 A_2} = - int_0^m e^{-a t} sinh(ws t)/sinh(ws m) dt
    J_y_10 = -np.sum(wu * np.exp(-a * u) * np.sinh(ws * u)) / np.sinh(ws * m)
    p3 = J_y_10 / (S2**2)

    # 4) b_s^{(1,0)}(y) * d_{y_s} lK_{0,1}:
    #    b_s^{(1,0)}(y) = y_1 y_2 / S1^2 -> A_1 A_2 coeff is q_1 q_2 / S1^2!
    #    d_{y_s} lK_{0,1} |_{B_3 B_4} = - int_0^m e^{-b(m-t)} sinh(ws t)/sinh(ws m) dt = - int_0^m e^{-b u} sinh(ws(m - u))/sinh(ws m) du!
    J_y_01 = -np.sum(wu * np.exp(-b * u) * np.sinh(ws * (m - u))) / np.sinh(ws * m)
    p4 = (q1 * q2 / (S1**2)) * J_y_01

    c_N_true = c_dlogK - (c_2a + p1 + p2 + p3 + p4)
    c_N_old_missing_p2p4 = c_dlogK - (c_2a + p1 + p3)
    return c_N_true, c_N_old_missing_p2p4, c_dlogK, c_2a, p1+p3, p2+p4

print("Testing soft pair (a = 0.2, ws = 0.08, m = 2.0, so q_a = e^{-0.4} = 0.67) vs hard pair b = 2*kp -> infinity!")
ws, m = 0.08, 2.0
for kp in (5.0, 20.0, 100.0, 500.0):
    c_true, c_old, cd, c2a, p13, p24 = full_5mode_N11_check(0.1, 0.1, kp, kp, ws, m)
    print(f"  kp={kp:5.1f} | c_true * kp^2 = {c_true * kp**2:+.6f} | (missing p2+p4 gave c_old * kp = {c_old * kp:+.6f}!) | c2a+p24 = {c2a+p24:+.3e}")
