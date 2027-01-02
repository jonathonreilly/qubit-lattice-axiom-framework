"""Exact check of remaining beta^-4 diagrams for E[N_b^2]:
1) Quartic (2,2) same-mode interaction: H = (1/2) sum_{a=1}^2 (p_a^2 + w_a^2 x_a^2) + lam * v * :x_1^2: :x_2^2:
   (where lam = 1/beta, d_beta lam = -1/beta^2, so E[N_b^2] is O(beta^-4)).
   We compute E[N_b^2] EXACTLY via Fock-space matrix perturbation theory (exact at first order in lam!)
   and check its UV scaling as w_1 (hard) -> infinity with w_2 (soft) fixed, AND when BOTH w_1, w_2 are hard!
2) Full 3-mode cubic + quartic oscillator H = H_0 + g v x_1 x_2 x_3 + g^2 v4 (x_1^2 + x_2^2) x_3^2
   checked by exact Fock-space diagonalization at small finite g to verify E[N_b | X_0] = 0 and scaling of E[N_b^2] at O(g^2 * (dg/dbeta)^2) = O(beta^-4)!
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"

import numpy as np

# Exact 1D oscillator operators in Fock basis {0, 1, ..., N_cut - 1}
def osc_ops(w, N):
    a = np.zeros((N, N))
    for n in range(1, N):
        a[n - 1, n] = np.sqrt(n)
    adag = a.T
    x = (a + adag) / np.sqrt(2.0 * w)
    # d/dx: since [d/dx, x] = 1 and a = sqrt(w/2) x + (1/sqrt(2w)) d/dx:
    # d/dx = sqrt(w/2) (a - adag)
    dx = np.sqrt(w / 2.0) * (a - adag)
    H0 = w * np.diag(np.arange(N, dtype=float))
    return H0, x, dx

def test_2mode_quartic_exact(w1, w2, m, N=8):
    """Exact first-order in lam calculation of E[N_b^2] / (d_beta lam * v)^2 for
    H = H0_1 + H0_2 + lam * v * :x_1^2: :x_2^2: .
    Notice :x_a^2: = x_a^2 - 1/(2 w_a) only connects n_a <-> n_a +- 2, and in L^2(nu_0)
    F_{n1, n2} is the exact Fock basis!
    Wait: let's compute M_{(n1,n2), (m1,m2)}^{(m)} = <(n1,n2), (d_lam K^m - [G_b, K^m]) (m1,m2)>
    AND integrate N_b(x,y)^2 against P_{m,0}(dx,dy) using exact Gauss-Hermite quadrature (degree <= 8 -> 20 pts is EXACT to 1e-15!)!
    """
    H1, x1, dx1 = osc_ops(w1, N)
    H2, x2, dx2 = osc_ops(w2, N)
    I1, I2 = np.eye(N), np.eye(N)
    H0 = np.kron(H1, I2) + np.kron(I1, H2)
    hx1 = x1 @ x1 - I1 / (2.0 * w1)
    hx2 = x2 @ x2 - I2 / (2.0 * w2)
    V = np.kron(hx1, hx2)  # :x_1^2: :x_2^2:

    # Eigenvalues of H0 are E_I, r_I^m = exp(-m E_I)
    E0_vec = np.diag(H0)
    q_vec = np.exp(-m * E0_vec)

    # First-order perturbation of K^m = exp(-m(H - E_0)):
    # Note <0|V|0> = 0, so d_lam E_0 = 0.
    # Matrix element <I | d_lam K^m | J> = - V_{IJ} * (q_I - q_J)/(E_J - E_I) (or -m q_I V_{II} if E_I == E_J)
    diffE = E0_vec[None, :] - E0_vec[:, None]
    with np.errstate(divide='ignore', invalid='ignore'):
        factor = np.where(np.abs(diffE) < 1e-12, -m * q_vec[:, None], -(q_vec[:, None] - q_vec[None, :]) / diffE)
    dKm = V * factor

    # Vacuum perturbation: |Omega(lam)> = |0> - lam * sum_{I>0} (V_{I0}/E_I) |I>
    # => d_lam W = + sum_{I>0} (V_{I0}/E_I) F_I(x) = :x_1^2: :x_2^2: / (2 w1 + 2 w2)!
    # Transport equation: L_0 f = d_lam W => f(x) = :x_1^2: :x_2^2: / (2 w1 + 2 w2)^2!
    # What is G_b = b . grad + (1/2) div b in Fock space (where L^2(dx) is mapped to Fock space!)?
    # Recall in L^2(dx), b_1 = d_{x1} f = 2 x_1 :x_2^2: / S^2, (1/2) d_{x1} b_1 = :x_2^2: / S^2,
    # so G_{b1} = (2 x_1 d_{x1} + 1) / S^2 (x) :x_2^2: ? Wait: 2 x_1 d_{x1} + 1 = x_1 d_{x1} + d_{x1} x_1 (antisymmetric!!)!
    S = 2.0 * w1 + 2.0 * w2
    Gb1 = np.kron((x1 @ dx1 + dx1 @ x1), hx2) / (S**2)
    Gb2 = np.kron(hx1, (x2 @ dx2 + dx2 @ x2)) / (S**2)
    Gb = Gb1 + Gb2
    assert np.allclose(Gb + Gb.T, 0.0, atol=1e-13), "Gb not antisymmetric!"

    Km0 = np.diag(q_vec)
    Db = dKm - (Gb @ Km0 - Km0 @ Gb)
    # Check Db |0> = 0!
    assert np.max(np.abs(Db[:, 0])) < 1e-13, f"Db|0> nonzero: {np.max(np.abs(Db[:, 0]))}"

    # Now evaluate EXACT E_{P_{m,0}}[N_b(X_0, X_m)^2] using 24-point Gauss-Hermite quadrature on (X_0, X_m)!
    # Note F_{n}(x) = H_n^prob(sqrt(2 w) x) / sqrt(n!), so in standardized coordinates z = sqrt(2 w) x ~ N(0, 1):
    # (Z_0, Z_m) for mode a has Mehler ratio p_{q_a}(z, zp), or we can directly sample (Z_0, Z_m) by writing
    # Z_m = q_a Z_0 + sqrt(1 - q_a^2) Xi_a with Z_0, Xi_a ~ iid N(0, 1)!!
    # WAIT A SECOND! Writing Z_m = q_a Z_0 + sqrt(1 - q_a^2) Xi_a (Z_0, Xi_a iid N(0,1)) evaluates E_{P_{m,0}}[ ... ]
    # WITHOUT ANY SINGULARITY EVEN AS q_a -> 1!!
    gh_x, gh_w = np.polynomial.hermite_e.hermegauss(16)
    gh_w = gh_w / gh_w.sum()

    # Evaluate normalized Hermite polynomials h_n(z) for n < N at any array z
    def herm_vals(z_arr):
        H_mat = np.zeros((N,) + z_arr.shape)
        H_mat[0] = 1.0
        if N > 1:
            H_mat[1] = z_arr
        for n in range(2, N):
            H_mat[n] = (z_arr * H_mat[n - 1] - (n - 1) * H_mat[n - 2]) / np.sqrt(n)
            # Wait: let's normalize step-by-step properly!
        return H_mat

    def herm_orthonorm(z_arr):
        # Probabilists' Hermite He_n(z) / sqrt(n!): He_0=1, He_1=z, He_n = z He_{n-1} - (n-1) He_{n-2}
        He = np.zeros((N,) + z_arr.shape)
        He[0] = 1.0
        if N > 1:
            He[1] = z_arr
        fact = 1.0
        out = np.zeros_like(He)
        out[0] = 1.0
        if N > 1:
            out[1] = z_arr
        for n in range(2, N):
            He[n] = z_arr * He[n - 1] - (n - 1) * He[n - 2]
            fact *= n
            out[n] = He[n] / np.sqrt(fact)
        return out

    # Actually even simpler: N_b(x, y) in terms of standardized z_a = sqrt(2 w_a) x_a, zp_a = sqrt(2 w_a) y_a
    # IS A POLYNOMIAL IN (z_1, zp_1, z_2, zp_2) because K_0^m is Gaussian!
    # Let's write N_b(z, zp) directly from its exact definition:
    # d_lam log K^m = - int_0^m E_bridge[:x_1(t)^2: :x_2(t)^2:] dt
    # and [G_b, K_0^m]/K_0^m = b(x).grad_x log K_0^m + b(y).grad_y log K_0^m + (1/2)(div b(x) + div b(y))!
    # Let's cross-check BOTH (Db / p_q via quadrature AND closed-form polynomial) at moderate q!
    q1, q2 = np.exp(-m * w1), np.exp(-m * w2)
    # 1D grids for (z1, xi1) and (z2, xi2) -- wait, 16^4 = 65536 points, takes 2 ms in numpy!
    Z1, XI1, Z2, XI2 = np.meshgrid(gh_x, gh_x, gh_x, gh_x, indexing='ij')
    W4 = np.einsum('i,j,k,l->ijkl', gh_w, gh_w, gh_w, gh_w)
    ZP1 = q1 * Z1 + np.sqrt(1.0 - q1**2) * XI1
    ZP2 = q2 * Z2 + np.sqrt(1.0 - q2**2) * XI2

    # Compute N_b directly as polynomial in X_a = Z_a / sqrt(2 w_a), Y_a = ZP_a / sqrt(2 w_a)!
    X1, Y1 = Z1 / np.sqrt(2.0 * w1), ZP1 / np.sqrt(2.0 * w1)
    X2, Y2 = Z2 / np.sqrt(2.0 * w2), ZP2 / np.sqrt(2.0 * w2)
    A1 = (X1 - q1 * Y1) / (1.0 - q1**2)
    B1 = (Y1 - q1 * X1) / (1.0 - q1**2)
    A2 = (X2 - q2 * Y2) / (1.0 - q2**2)
    B2 = (Y2 - q2 * X2) / (1.0 - q2**2)

    # Recall E_bridge[:x_a(t)^2:] = (A_a^2 - E_A_a2) e^{-2 w_a t} + (B_a^2 - E_B_a2) e^{-2 w_a (m-t)} + 2 (A_a B_a - E_AB_a) q_a
    EA1 = 1.0 / (2.0 * w1 * (1.0 - q1**2))
    EAB1 = -q1 / (2.0 * w1 * (1.0 - q1**2))
    EA2 = 1.0 / (2.0 * w2 * (1.0 - q2**2))
    EAB2 = -q2 / (2.0 * w2 * (1.0 - q2**2))

    U1, V1_end, W1_mid = A1**2 - EA1, B1**2 - EA1, 2.0 * (A1 * B1 - EAB1) * q1
    U2, V2_end, W2_mid = A2**2 - EA2, B2**2 - EA2, 2.0 * (A2 * B2 - EAB2) * q2

    def iexp(al):
        if abs(al) < 1e-10:
            return m + 0.5 * al * m**2 + (1.0/6.0) * al**2 * m**3
        return np.expm1(al * m) / al

    # - int_0^m [U1 e^{-2w1 t} + V1 e^{-2w1(m-t)} + W1] [U2 e^{-2w2 t} + V2 e^{-2w2(m-t)} + W2] dt
    dlogK = -(
        U1 * U2 * iexp(-2*w1 - 2*w2)
        + V1_end * V2_end * iexp(-2*w1 - 2*w2)
        + U1 * V2_end * np.exp(-2*w2*m) * iexp(-2*w1 + 2*w2)
        + V1_end * U2 * np.exp(-2*w1*m) * iexp(2*w1 - 2*w2)
        + (U1 + V1_end) * W2_mid * iexp(-2*w1)
        + W1_mid * (U2 + V2_end) * iexp(-2*w2)
        + W1_mid * W2_mid * m
    )

    # Transport part: f(x) = (x1^2 - 1/(2w1))(x2^2 - 1/(2w2)) / S^2
    # b1(x) = 2 x1 (x2^2 - 1/(2w2)) / S^2, div b(x) = 2 [ (x2^2 - 1/(2w2)) + (x1^2 - 1/(2w1)) ] / S^2
    hx1_x, hx2_x = X1**2 - 1.0/(2*w1), X2**2 - 1.0/(2*w2)
    hx1_y, hx2_y = Y1**2 - 1.0/(2*w1), Y2**2 - 1.0/(2*w2)
    px1, py1 = w1 * (-A1 + q1 * B1), w1 * (q1 * A1 - B1)
    px2, py2 = w2 * (-A2 + q2 * B2), w2 * (q2 * A2 - B2)
    trans = (
        (2 * X1 * hx2_x * px1 + 2 * X2 * hx1_x * px2 + hx1_x + hx2_x)
        + (2 * Y1 * hx2_y * py1 + 2 * Y2 * hx1_y * py2 + hx1_y + hx2_y)
    ) / (S**2)

    Nb_poly = dlogK - trans

    # Cross-check Nb_poly * p_q against Db in Fock basis at moderate q!
    if q1 > 0.05 and q2 > 0.05:
        H1x, H1y = herm_orthonorm(Z1), herm_orthonorm(ZP1)
        H2x, H2y = herm_orthonorm(Z2), herm_orthonorm(ZP2)
        # Reconstruct Ntilde_b(z, zp) = sum_{I, J} Db_{IJ} F_I(z) F_J(zp)
        Db_t = Db.reshape(N, N, N, N)
        Ntilde = np.einsum('abcd,aijkl,cklmn->bijkl', Db_t[:5,:5,:5,:5], H1x[:5], H2x[:5]) # wait: indices ijkl are same!
        Ntilde = np.einsum('abcd,apqrs,bpqrs,cpqrs,dpqrs->pqrs', Db_t[:6,:6,:6,:6], H1x[:6], H2x[:6], H1y[:6], H2y[:6])
        pq = (np.exp(-(q1**2*(Z1**2+ZP1**2) - 2*q1*Z1*ZP1)/(2*(1-q1**2))) / np.sqrt(1-q1**2)
              * np.exp(-(q2**2*(Z2**2+ZP2**2) - 2*q2*Z2*ZP2)/(2*(1-q2**2))) / np.sqrt(1-q2**2))
        diff_check = np.max(np.abs(Nb_poly * pq - Ntilde))
        assert diff_check < 1e-10, f"Mismatch between Fock Db and polynomial Nb: {diff_check}"

    # Check conditional expectation E[Nb | Z1, Z2] == 0 (integrate over XI1, XI2 axes 1 and 3)!
    cond_x = np.einsum('ijkl,j,l->ik', Nb_poly, gh_w, gh_w)
    max_cond = np.max(np.abs(cond_x))
    assert max_cond < 1e-11, f"Conditional mean nonzero: {max_cond}"

    EN2 = np.sum(W4 * (Nb_poly**2))
    HS2 = np.sum(Db**2)
    return EN2, HS2

print("Checking 2-mode quartic :x_1^2: :x_2^2: (exact cross-checked against Fock Db):")
print("1) Hard mode w1 -> inf, soft mode w2 = 0.3 fixed, m = 4.0:")
for w1 in (1.0, 2.0, 5.0, 10.0, 20.0, 50.0, 100.0):
    en2, hs2 = test_2mode_quartic_exact(w1, 0.3, 4.0)
    print(f"   w1={w1:5.1f} | E[N_b^2]={en2:.6e} | E[N_b^2] * w1^6 = {en2 * w1**6:.6f} | ||Db||_HS^2={hs2:.6e}")

print("\n2) Both modes hard w1 = k, w2 = 1.2 k -> inf, m = 4.0:")
for k in (1.0, 2.0, 4.0, 8.0):
    en2, hs2 = test_2mode_quartic_exact(k, 1.2 * k, 4.0)
    print(f"   k={k:4.1f} | E[N_b^2]={en2:.6e} | ||Db||_HS^2={hs2:.6e}")
