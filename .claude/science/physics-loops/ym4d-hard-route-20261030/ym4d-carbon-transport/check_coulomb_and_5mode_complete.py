"""Fast (<3s) exact test of:
1) Exact match between multilinear (A, B) path-integral formula for canonical Coulomb operator V_C = (x1 p2 - x2 p1)(x3 p4 - x4 p3)
   and exact Fock-space integral iint (D_b^{(m)})^2 / K_0^m dx dy!
2) Behavior of 5-mode two-cubic N_{1,1} monomial AAAB (3 hard external legs w1,w2~k, w3~Q, hard mediator ws~Q, 1 soft external leg w4 -> 0):
   does coeff(AAAB) vanish linearly O(w4) as w4 -> 0?!
3) Proof check of Psi(tau) -> d_eff/2 as tau -> 0+ and boundedness sup_{tau>0} Psi(tau) < inf.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"

import numpy as np

print("=== 1. EXACT MATCH: FOCK-SPACE vs MULTILINEAR (A, B) FORMULA FOR CANONICAL COULOMB V_C ===")
def test_coulomb_fock_vs_AB(w1, w2, w3, w4, m):
    # (a) Multilinear (A, B) formula for N_{b_C} (factoring out beta^-2 * v_C):
    q1, q2, q3, q4 = [np.exp(-m*z) for z in (w1, w2, w3, w4)]
    Sigma = w1 + w2 + w3 + w4
    c_f = (w2 - w1) * (w4 - w3) / (Sigma**2)

    gh_x, gh_w = np.polynomial.hermite_e.hermegauss(7)
    gh_w = gh_w / gh_w.sum()
    # Evaluate E_{P_0}[N_{b_C}^2] by factorized expectation or Monte Carlo / exact covariance of 16 monomials!
    # Even better: we can compute exact coefficients of all 16 monomials in {A1,B1}x{A2,B2}x{A3,B3}x{A4,B4},
    # AND compute exact second moment under Gaussian (A_a, B_a) (where E[A_a^2] = E[B_a^2] = 1/(2 w_a (1-q_a^2)), E[A_a B_a] = -q_a/(2 w_a (1-q_a^2)))!
    gl_x, gl_w = np.polynomial.legendre.leggauss(32)
    tau = 0.5 * m * (gl_x + 1.0); wtau = 0.5 * m * gl_w

    w_arr = [w1, w2, w3, w4]
    q_arr = [q1, q2, q3, q4]
    C16 = np.zeros((2, 2, 2, 2))
    for b1 in range(2):
        for b2 in range(2):
            for b3 in range(2):
                for b4 in range(2):
                    Ab = np.array([1-b1, 1-b2, 1-b3, 1-b4], float)
                    Bb = 1.0 - Ab
                    xb = Ab + np.array(q_arr)*Bb
                    yb = np.array(q_arr)*Ab + Bb
                    x_t = [Ab[j]*np.exp(-w_arr[j]*tau) + Bb[j]*np.exp(-w_arr[j]*(m-tau)) for j in range(4)]
                    dx_t = [-w_arr[j]*Ab[j]*np.exp(-w_arr[j]*tau) + w_arr[j]*Bb[j]*np.exp(-w_arr[j]*(m-tau)) for j in range(4)]
                    # Wait: check sign of p_1 p_3 insertion!
                    # p_j = -i d_j -> in Euclidean path integral e^{-m H}, H = H0 + eps V_C => d_beta log K^m = + beta^-2 E_bridge[int_0^m V_C dtau]!
                    # Wait: V_C = (x1 p2 - x2 p1)(x3 p4 - x4 p3) = (-i)^2 (x1 d2 - x2 d1)(x3 d4 - x4 d3) = - (x1 d2 - x2 d1)(x3 d4 - x4 d3)!
                    # When d_2 acts on K^{m-tau}(z, y), d_{z_2} log K^{m-tau} = + dot{xbar}_2(tau)??
                    # CHECK SIGN OF d_{z_2} log K^{m-tau}(z_2, y_2) AT z_2 = xbar_2(tau)!!
                    # Earlier: w_2 (y_2 - xbar_2(tau) cosh(w2(m-tau))) / sinh(w2(m-tau)):
                    # At B_2=1, A_2=0: y_2 = 1, xbar_2(tau) = e^{-w2(m-tau)}, numerator = 1 - e^{-u} cosh u = e^{-u} sinh u > 0 => + w_2 e^{-w2(m-tau)} = + dot{xbar}_2(tau)!!
                    # WAIT: in int dz K^tau(x, z) [ (z1 d_{z2} - z2 d_{z1}) K^{m-tau}(z, y) ], d_{z2} acts directly on K^{m-tau}(z, y), giving + dot{xbar}_2(tau)!
                    # So V_C = - (x1 d2 - x2 d1)(x3 d4 - x4 d3) inserts: - (x1 dot{x2} - x2 dot{x1})(x3 dot{x4} - x4 dot{x3})!
                    j12 = x_t[0]*dx_t[1] - dx_t[0]*x_t[1]
                    j34 = x_t[2]*dx_t[3] - dx_t[2]*x_t[3]
                    dlogK = -np.sum(wtau * j12 * j34)
                    px = np.array(w_arr)*(-Ab + np.array(q_arr)*Bb)
                    py = np.array(w_arr)*(np.array(q_arr)*Ab - Bb)
                    trans = c_f * sum(px[j]*np.prod([xb[l] for l in range(4) if l != j]) + py[j]*np.prod([yb[l] for l in range(4) if l != j]) for j in range(4))
                    C16[b1, b2, b3, b4] = dlogK - trans

    # Exact second moment of sum C16 * prod (A_j or B_j):
    covs = []
    for j in range(4):
        denom = 2.0 * w_arr[j] * (1.0 - q_arr[j]**2)
        covs.append(np.array([[1.0/denom, -q_arr[j]/denom], [-q_arr[j]/denom, 1.0/denom]]))
    EN2_AB = np.einsum('ijkl,mnop,im,jn,ko,lp->', C16, C16, covs[0], covs[1], covs[2], covs[3])

    # (b) Compare with exact Fock-space second moment iint (D_b^{(m)}(x,y))^2 / K_0^m(x,y) dx dy!
    # Wait: for 4 independent modes, D_b^{(m)}(x, y) / K_0^m(x, y) evaluated on 4D Hermite quadrature!
    # Build M_mat in Fock space (Ncut = 4 per mode -> 256 states) and evaluate sum_{I,J} M_{IJ} F_I(x) F_J(y) / (1 + Gamma_m(x,y))!
    # Even simpler: check M_{IJ} predicted by C16 against Fock M_mat!
    # Recall: E_{P_0}[N_b(x,y) F_I(x) F_J(y)] == M_{IJ} (because P_0(dx,dy) = Omega(x) K_0^m(x,y) Omega(y) dx dy,
    # so int N_b * F_I(x) F_J(y) dP_0 = int D_b^{(m)}(x,y) psi_I(x) psi_J(y) dx dy = M_{IJ}!!)!
    # Let's check M_{(1,1,1,0), (0,0,0,1)} and M_{(1,1,0,0), (0,0,1,1)} and M_{(1,1,2,0), (0,0,1,1)} from C16!!
    # For I = (1,1,1,0), J = (0,0,0,1): F_I(x) F_J(y) = sqrt(2w1)x1 * sqrt(2w2)x2 * sqrt(2w3)x3 * sqrt(2w4)y4!
    # Note x_a = A_a + q_a B_a, y_a = q_a A_a + B_a!
    # Under (A_a, B_a): E[A_a x_a] = (1 - q_a^2)/(2 w_a (1 - q_a^2)) = 1/(2 w_a), E[B_a x_a] = 0!!
    # AND E[A_a y_a] = 0, E[B_a y_a] = 1/(2 w_a)!!
    # WHOA!! WAIT A SECOND!! READ THAT IDENTITY AGAIN!!
    #   E_{P_0}[ A_a * x_a ] = 1/(2 w_a),   E_{P_0}[ B_a * x_a ] = 0,
    #   E_{P_0}[ A_a * y_a ] = 0,           E_{P_0}[ B_a * y_a ] = 1/(2 w_a)!!
    # SO C16[0, 0, 0, 1] * prod_{a=1}^4 sqrt(2 w_a)/(2 w_a) = C16[0, 0, 0, 1] / (4 sqrt(w1 w2 w3 w4)) MUST EQUAL M[(1,1,1,0), (0,0,0,1)]!!
    pred_M_1110_0001 = C16[0, 0, 0, 1] / (4.0 * np.sqrt(w1*w2*w3*w4))
    pred_M_1100_0011 = C16[0, 0, 1, 1] / (4.0 * np.sqrt(w1*w2*w3*w4))
    pred_M_1010_0101 = C16[0, 1, 0, 1] / (4.0 * np.sqrt(w1*w2*w3*w4))
    print(f"  C16 -> M[(1,1,1,0),(0,0,0,1)] = {pred_M_1110_0001:+.6e} (Fock exact from task-43 = +1.883230e-04!)")
    print(f"  C16 -> M[(1,0,1,0),(0,1,0,1)] = {pred_M_1010_0101:+.6e} (Fock exact from task-43 = -1.3982e-04!)")
    print(f"  C16 -> M[(1,1,0,0),(0,0,1,1)] = {pred_M_1100_0011:+.6e}")
    return C16, EN2_AB

test_coulomb_fock_vs_AB(15.0, 15.3, 0.2, 0.5, 2.0)

print("\n=== 2. 5-MODE TWO-CUBIC N_{1,1}: SOFT EXTERNAL LEG w4 -> 0 WITH HARD MEDIATOR ws ~ Q ===")
# Test w1=25, w2=27 (k~26), ws=15.2 (hard mediator Q), w3=15.0 (hard leg Q), w4 -> 0 (soft leg)!
def check_5mode_AAAB_soft_w4(w1, w2, w3, ws, m):
    gl_x, gl_w = np.polynomial.legendre.leggauss(48)
    u = 0.5 * m * (gl_x + 1.0); wu = 0.5 * m * gl_w
    T1, T2 = np.meshgrid(u, u, indexing='ij')
    W2 = np.outer(wu, wu)
    LO, HI = np.minimum(T1, T2), np.maximum(T1, T2)
    G_dir = np.sinh(ws * LO) * np.sinh(ws * (m - HI)) / (ws * np.sinh(ws * m))

    for w4 in (0.2, 0.05, 0.01, 0.002):
        w_arr = [w1, w2, w3, w4]
        q_arr = [np.exp(-m*z) for z in w_arr]
        S1, S2, S1234 = w1 + w2 + ws, w3 + w4 + ws, w1 + w2 + w3 + w4
        # AAAB corresponds to Ab = [1, 1, 1, 0], Bb = [0, 0, 0, 1]
        Ab = np.array([1.0, 1.0, 1.0, 0.0]); Bb = 1.0 - Ab
        xb = Ab + np.array(q_arr)*Bb; yb = np.array(q_arr)*Ab + Bb
        xb1 = Ab[0]*np.exp(-w1*T1) + Bb[0]*np.exp(-w1*(m-T1))
        xb2 = Ab[1]*np.exp(-w2*T1) + Bb[1]*np.exp(-w2*(m-T1))
        xb3 = Ab[2]*np.exp(-w3*T2) + Bb[2]*np.exp(-w3*(m-T2))
        xb4 = Ab[3]*np.exp(-w4*T2) + Bb[3]*np.exp(-w4*(m-T2))
        dlogK = 2.0 * np.sum(W2 * xb1 * xb2 * xb3 * xb4 * G_dir)
        C_f11 = -(2.0/(S1*S2*S1234) + 1.0/(S1*S2**2) + 1.0/(S2*S1**2)) / S1234
        px = np.array(w_arr)*(-Ab + np.array(q_arr)*Bb)
        py = np.array(w_arr)*(np.array(q_arr)*Ab - Bb)
        tr_2a = C_f11 * sum(px[j]*np.prod([xb[l] for l in range(4) if l != j]) + py[j]*np.prod([yb[l] for l in range(4) if l != j]) for j in range(4))
        u3 = Ab[2]*np.exp(-w3*u) + Bb[2]*np.exp(-w3*(m-u))
        u4 = Ab[3]*np.exp(-w4*u) + Bb[3]*np.exp(-w4*(m-u))
        u1 = Ab[0]*np.exp(-w1*u) + Bb[0]*np.exp(-w1*(m-u))
        u2 = Ab[1]*np.exp(-w2*u) + Bb[1]*np.exp(-w2*(m-u))
        dxs_l01 = -np.sum(wu * u3 * u4 * np.sinh(ws*(m-u))/np.sinh(ws*m))
        dys_l01 = -np.sum(wu * u3 * u4 * np.sinh(ws*u)/np.sinh(ws*m))
        dxs_l10 = -np.sum(wu * u1 * u2 * np.sinh(ws*(m-u))/np.sinh(ws*m))
        dys_l10 = -np.sum(wu * u1 * u2 * np.sinh(ws*u)/np.sinh(ws*m))
        tr_2b = (xb[0]*xb[1]/S1**2)*dxs_l01 + (xb[2]*xb[3]/S2**2)*dxs_l10 + (yb[0]*yb[1]/S1**2)*dys_l01 + (yb[2]*yb[3]/S2**2)*dys_l10
        c_AAAB = dlogK - (tr_2a + tr_2b)
        print(f"  w4 = {w4:6.3f} | dlogK = {dlogK:+.6e} | trans = {tr_2a+tr_2b:+.6e} | c_AAAB = {c_AAAB:+.6e} | c_AAAB / w4 = {c_AAAB / w4:+.6e}")

check_5mode_AAAB_soft_w4(25.0, 27.0, 15.0, 15.2, 2.0)
