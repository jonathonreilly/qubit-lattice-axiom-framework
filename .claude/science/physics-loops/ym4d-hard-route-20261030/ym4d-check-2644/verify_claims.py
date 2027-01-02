"""
Lightweight single-threaded numerical guide checks for Claims 1-4.
House rule: floating-point numbers are a guide, never a proof step.
Memory: < 50 MB, 1 thread.
"""
import math
import random
import numpy as np

random.seed(2644)
np.random.seed(2644)

print("=== 1. Arithmetic & Constant Guide Checks ===")
# Lemma 2 & Lemma 9 constants
p0 = 2.0 ** (-12)
C0 = 2431.0
D_2n = C0 * (p0 ** 2)
D_4n = C0 * (D_2n ** 2)
contr = C0 * D_4n
c_e = 1.0 / (15.0 * C0)
c_rect = 64.0 * c_e
c_p = 2.0 * c_rect
c_round = 16.0 * c_p
print(f"Lemma 9: D(2n)={D_2n:.6e} (<1.45e-4), D(4n)={D_4n:.6e} (<5.2e-5 < 2^-13={2**-13:.6e})")
print(f"Lemma 9: C0*D(4n)={contr:.6f} (<0.13)")
print(f"Lemma 9: 64/(15*2431)={c_rect:.6f} (<0.0018), 2*that={c_p:.6f} (<0.004), rounded={c_round:.6f} (<0.06)")
assert D_2n < 1.45e-4 and D_4n < 5.2e-5 and contr < 0.13
assert c_rect < 0.0018 and c_p < 0.004 and c_round < 0.06

# Lemma C (C4) constant in blackbody.md
r0 = 1.0 / 96.0
s = r0 / 3.0
c4_sum = 4 * s + 1.0 / 16.0 + 2 * r0 * (1.0 + 4 * s + 1.0 / 16.0)
print(f"Lemma C(C4): at r0=1/96, error factor = {c4_sum:.6f} (< 1/8 = 0.125)")
assert c4_sum < 0.125

# Lemma 12 & Prop 14 constants in box-axioms.md
eta = math.asinh(1.0)
alpha = 2.0 - 2.0 * eta
q = math.exp(-alpha)
cheb_bound = 1.0 + 8.0 * q / ((1.0 - q) ** 2)
diag_radius = (15.0 / 32.0) * (15.0 / 64.0)
speed_check = 80.0 * math.sqrt(3.0)
print(f"Box-axioms Lemma 12: cosh(2)={math.cosh(2):.4f} (<4), series bound={cheb_bound:.4f} (<143)")
print(f"Box-axioms Prop 14: (15/32)*(15/64)={diag_radius:.5f} (>0.1), 80*sqrt(3)={speed_check:.4f} (<140)")
assert math.cosh(2) < 4.0 and cheb_bound < 143.0 and diag_radius > 0.1 and speed_check < 140.0

print("\n=== 2. Claim 1 (Lemma 8): Positive vs Indefinite Transfer Matrices ===")
# Indefinite transfer matrix counterexample from Section 0.1:
# Z(n0,n1,n2,n3) = prod_mu (1 + (-r)^{n_mu})^{prod_{nu != mu} n_nu}
r_val = 0.5
def Z_indef(n0, n1, n2, n3):
    ns = [n0, n1, n2, n3]
    vol = n0 * n1 * n2 * n3
    ans = 1.0
    for mu in range(4):
        ans *= (1.0 + ((-r_val) ** ns[mu])) ** (vol // ns[mu])
    return ans

def lam1_indef(n1, n2, n3):
    # As n0 -> inf, (1 + (-r)^{n0}) -> 1
    ws = [n1, n2, n3]
    area = n1 * n2 * n3
    ans = 1.0
    for i in range(3):
        ans *= (1.0 + ((-r_val) ** ws[i])) ** (area // ws[i])
    return ans

logM_1_4 = math.log(Z_indef(1, 4, 4, 4) / (lam1_indef(4, 4, 4) ** 1))
logM_1_5 = math.log(Z_indef(1, 5, 5, 5) / (lam1_indef(5, 5, 5) ** 1))
rhs_lem8 = (1.0 / (1.0 - 3.0 / 4.0)) * ((5.0 / 4.0) ** 3) * logM_1_4
print(f"Indefinite T counterexample (u=1, L=4, L'=5): log M(1;4^3)={logM_1_4:.4f}, "
      f"log M(1;5^3)={logM_1_5:.4f} > RHS={rhs_lem8:.4f} (violates Lemma 8 as predicted!)")
assert logM_1_5 > rhs_lem8

# Positive transfer matrix test: Z_*(n0,n1,n2,n3) from Section 0.1 & free 4D lattice boson
for A in [2.0, 5.0]:
    def S_fac(a, b, c):
        return (A ** (b * c)) + (A ** (a * c)) + (A ** (a * b))
    def logZ_pos(n0, n1, n2, n3):
        return (n0 * math.log(S_fac(n1, n2, n3))
                + n1 * math.log(S_fac(n0, n2, n3))
                + n2 * math.log(S_fac(n0, n1, n3))
                + n3 * math.log(S_fac(n0, n1, n2)))
    def log_lam1_pos(n1, n2, n3):
        return (math.log(S_fac(n1, n2, n3))
                + n1 * max(n2, n3) * math.log(A)
                + n2 * max(n1, n3) * math.log(A)
                + n3 * max(n1, n2) * math.log(A))
    for u in [1, 2]:
        for L in range(3 * u + 1, 10):
            for Lp in range(L, 13):
                lm_L = logZ_pos(u, L, L, L) - u * log_lam1_pos(L, L, L)
                lm_Lp = logZ_pos(u, Lp, Lp, Lp) - u * log_lam1_pos(Lp, Lp, Lp)
                bound = (1.0 / (1.0 - 3.0 * u / L)) * ((Lp / L) ** 3) * lm_L
                assert lm_Lp <= bound + 1e-10
print("Positive T test on S4-symmetric surface/slab models: 0 violations.")

print("\n=== 3. Claim 3 (box-axioms.md Lemma 9): 4D SU(2) Integrand & Non-Abelian Q8 Diagonal Matrix ===")
def rand_su2():
    v = np.random.randn(4)
    v /= np.linalg.norm(v)
    a, b, c, d = v
    return np.array([[a + 1j * b, c + 1j * d], [-c + 1j * d, a - 1j * b]], dtype=np.complex128)

def phi_su2(U, beta=1.3):
    return math.exp(-beta * (1.0 - 0.5 * np.real(np.trace(U))))

# Test 4D diagonal reflection integrand identity S_{h+1}(X', g' | V_{d_+}(X, g)) == S_h(X, g | X', g')
# using a central inversion-invariant function kap(W) on SU(2)
def kap_mock(U):
    tr = 0.5 * np.real(np.trace(U))
    return math.exp(0.4 * tr + 0.15 * (2 * tr * tr - 1.0))

nx, ny1, ny2 = 4, 3, 2
X = np.empty((nx, ny1, ny2, 2, 2, 2), dtype=np.complex128)
Xp = np.empty((nx, ny1, ny2, 2, 2, 2), dtype=np.complex128)
g_arr = np.empty((nx, ny1, ny2, 2, 2), dtype=np.complex128)
gp_arr = np.empty((nx, ny1, ny2, 2, 2), dtype=np.complex128)
U0 = np.empty((nx, ny1, ny2, 2, 2), dtype=np.complex128)
Unu = np.empty((nx, ny1, ny2, 2, 2), dtype=np.complex128)

for x in range(nx):
    for y1 in range(ny1):
        for y2 in range(ny2):
            for j in range(2):
                X[x, y1, y2, j] = rand_su2()
                Xp[x, y1, y2, j] = rand_su2()
            g_arr[x, y1, y2] = rand_su2()
            gp_arr[x, y1, y2] = rand_su2()
            U0[x, y1, y2] = rand_su2()
            Unu[x, y1, y2] = rand_su2()

def eval_strip_integrand(X_low, g_low, X_high, g_high, U0_s, Unu_s, beta=1.3):
    val = 1.0
    # Transverse (P1) weights
    for arr in (X_low, X_high):
        for x in range(nx):
            for y1 in range(ny1):
                for y2 in range(ny2):
                    U_p = (arr[x, y1, y2, 0]
                           @ arr[x, (y1 + 1) % ny1, y2, 1]
                           @ arr[x, y1, (y2 + 1) % ny2, 0].conj().T
                           @ arr[x, y1, y2, 1].conj().T)
                    val *= math.sqrt(phi_su2(U_p, beta))
    # (P2) plaquettes in (0, j) and (nu, j)
    for x in range(nx):
        xp = (x + 1) % nx
        for y1 in range(ny1):
            for y2 in range(ny2):
                for j in range(2):
                    y1p = (y1 + 1) % ny1 if j == 0 else y1
                    y2p = (y2 + 1) % ny2 if j == 1 else y2
                    # (0, j): lower (x,y) -> +0 (x,y) on high -> +j -> -0 -> -j
                    P_0j = (U0_s[x, y1, y2]
                            @ X_high[x, y1, y2, j]
                            @ U0_s[x, y1p, y2p].conj().T
                            @ X_low[x, y1, y2, j].conj().T)
                    # (nu, j): lower (x,y) -> +nu (x+1,y) on high -> +j -> -nu -> -j
                    P_nuj = (Unu_s[x, y1, y2]
                             @ X_high[xp, y1, y2, j]
                             @ Unu_s[x, y1p, y2p].conj().T
                             @ X_low[x, y1, y2, j].conj().T)
                    val *= phi_su2(P_0j, beta) * phi_su2(P_nuj, beta)
    # (P3) kap factors
    for x in range(nx):
        xp = (x + 1) % nx
        for y1 in range(ny1):
            for y2 in range(ny2):
                A_P = Unu_s[x, y1, y2] @ U0_s[xp, y1, y2].conj().T
                B_Pp = U0_s[x, y1, y2].conj().T @ Unu_s[x, y1, y2]
                val *= kap_mock(A_P @ g_low[x, y1, y2].conj().T)
                val *= kap_mock(g_high[x, y1, y2] @ B_Pp.conj().T)
    return val

# V_{d_+} shifts x -> x+1, so X''[x+1] = X[x] (i.e. np.roll(X, 1, axis=0))
Xpp = np.roll(X, 1, axis=0)
gpp = np.roll(g_arr, 1, axis=0)
# Substitution: U~_nu(x) = U0(x)^{-1}, U~_0(x+1) = Unu(x)^{-1}
U0_tilde = np.zeros_like(U0)
Unu_tilde = np.zeros_like(Unu)
for x in range(nx):
    Unu_tilde[x] = np.swapaxes(U0[x].conj(), -1, -2)
    U0_tilde[(x + 1) % nx] = np.swapaxes(Unu[x].conj(), -1, -2)

lhs_int = eval_strip_integrand(X, g_arr, Xp, gp_arr, U0, Unu)
rhs_int = eval_strip_integrand(Xp, gp_arr, Xpp, gpp, U0_tilde, Unu_tilde)
rel_diff = abs(lhs_int - rhs_int) / abs(lhs_int)
print(f"4D SU(2) diagonal reflection integrand relative error: {rel_diff:.3e}")
assert rel_diff < 1e-13

# Exact matrix test for non-abelian Q8 subset of SU(2) on 2D torus n x n (n=2, so |Q8|^2 = 64 states on slice!)
I2 = np.eye(2, dtype=np.complex128)
s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
Q8 = [I2, -I2, 1j * s1, -1j * s1, 1j * s2, -1j * s2, 1j * s3, -1j * s3]
# Precompute group multiplication and inverse tables for Q8
def mat_idx(M):
    for idx, G_el in enumerate(Q8):
        if np.linalg.norm(M - G_el) < 1e-9:
            return idx
    raise ValueError("Not in Q8")

mul_q8 = [[mat_idx(Q8[a] @ Q8[b]) for b in range(8)] for a in range(8)]
inv_q8 = [mat_idx(Q8[a].conj().T) for a in range(8)]
beta_q8 = 0.9
phi_q8 = [phi_su2(Q8[a], beta_q8) for a in range(8)]
# Exact character decomposition of phi on Q8: 5 irreps (4 1D, 1 2D = fundamental SU(2))
chars_q8 = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, -1, -1, -1, -1],
    [1, 1, -1, -1, 1, 1, -1, -1],
    [1, 1, -1, -1, -1, -1, 1, 1],
    [2, -2, 0, 0, 0, 0, 0, 0],
]
dims_q8 = [1, 1, 1, 1, 2]
c_lam = [sum(phi_q8[g] * chars_q8[ir][g] for g in range(8)) / 8.0 for ir in range(5)]
kap_q8 = [sum(math.sqrt(max(0.0, c_lam[ir]) * dims_q8[ir]) * chars_q8[ir][g] for ir in range(5)) for g in range(8)]
# Verify convolution square (7.1) on Q8
for a in range(8):
    for b in range(8):
        conv = sum(kap_q8[mul_q8[a][inv_q8[g]]] * kap_q8[mul_q8[g][inv_q8[b]]] for g in range(8)) / 8.0
        assert abs(conv - phi_q8[mul_q8[a][inv_q8[b]]]) < 1e-13

# 2D torus n=2: slice has 2 variables (g_0, g_1) in Q8 -> 64 states; 4 strip links in Q8 -> 4096 configs
n_2d = 2
S_mat = np.zeros((64, 64), dtype=np.float64)
for u0_0 in range(8):
    for unu_0 in range(8):
        for u0_1 in range(8):
            for unu_1 in range(8):
                A0 = mul_q8[unu_0][inv_q8[u0_1]]
                A1 = mul_q8[unu_1][inv_q8[u0_0]]
                B0 = mul_q8[inv_q8[u0_0]][unu_0]
                B1 = mul_q8[inv_q8[u0_1]][unu_1]
                for g0 in range(8):
                    kA0 = kap_q8[mul_q8[A0][inv_q8[g0]]]
                    for g1 in range(8):
                        wA = kA0 * kap_q8[mul_q8[A1][inv_q8[g1]]]
                        row = g0 * 8 + g1
                        for gp0 in range(8):
                            kB0 = kap_q8[mul_q8[gp0][inv_q8[B0]]]
                            for gp1 in range(8):
                                col = gp0 * 8 + gp1
                                S_mat[row, col] += wA * kB0 * kap_q8[mul_q8[gp1][inv_q8[B1]]]
S_mat /= (8.0 ** 4)
# V_{d_+} swaps x=0 and x=1 (since n=2)
V_dp = np.zeros((64, 64), dtype=np.float64)
for g0 in range(8):
    for g1 in range(8):
        V_dp[g1 * 8 + g0, g0 * 8 + g1] = 1.0  # (V_{d_+} f)(g'') where g''(x+1)=g(x)

sym_err = np.max(np.abs(S_mat @ V_dp - S_mat.T))
D_mat = S_mat @ S_mat @ V_dp
min_eig_D = np.min(np.linalg.eigvalsh(D_mat))
# For n=2: (n/2)d_- = d_- shifts x -> x-1 (also swap!)
Z_str_diag = np.trace(D_mat @ V_dp) / (8.0 ** 2)  # normalized by slice Haar measure 1/8^2
Z_til_diag = np.trace(D_mat) / (8.0 ** 2)

# Brute-force Z_str on 2x2 torus (2 sites per side -> 4 sites, 8 links -> 8^8 = 16,777,216? Too slow!
# Use standard axis transfer matrix T_str on 2 links + 2 time links -> 64x64!)
T_axis = np.zeros((64, 64), dtype=np.float64)
for x0 in range(8):
    for x1 in range(8):
        r_idx = x0 * 8 + x1
        for xp0 in range(8):
            for xp1 in range(8):
                c_idx = xp0 * 8 + xp1
                val = 0.0
                for t0 in range(8):
                    for t1 in range(8):
                        # Plaquettes: x0 * t1 * xp0^{-1} * t0^{-1} and x1 * t0 * xp1^{-1} * t1^{-1}
                        p0 = mul_q8[mul_q8[x0][t1]][mul_q8[inv_q8[xp0]][inv_q8[t0]]]
                        p1 = mul_q8[mul_q8[x1][t0]][mul_q8[inv_q8[xp1]][inv_q8[t1]]]
                        val += phi_q8[p0] * phi_q8[p1]
                T_axis[r_idx, c_idx] = val / 64.0
Z_str_exact = np.trace(T_axis @ T_axis) / 64.0
print(f"Q8 (subset SU(2)) 2x2 diagonal check: ||S V_d+ - S^T||={sym_err:.2e}, min_eig(D)={min_eig_D:.2e}")
print(f"Q8 Z_str (diag vs exact) = {Z_str_diag:.10f} vs {Z_str_exact:.10f}, Z_til = {Z_til_diag:.10f}")
assert sym_err < 1e-13 and min_eig_D > -1e-12 and abs(Z_str_diag - Z_str_exact) < 1e-12

# Section 0.3 check: straight (Z/8Z)^2 fails diagonal RP across x0+x1=0 mod 8, while tilted double cover passes
M_tor = 8
m2_sc = 0.25
G_str = np.zeros((M_tor, M_tor), dtype=np.float64)
for k0 in range(M_tor):
    for k1 in range(M_tor):
        lam = m2_sc + 4.0 - 2.0 * math.cos(2 * math.pi * k0 / M_tor) - 2.0 * math.cos(2 * math.pi * k1 / M_tor)
        for dx0 in range(M_tor):
            for dx1 in range(M_tor):
                G_str[dx0, dx1] += math.cos(2 * math.pi * (k0 * dx0 + k1 * dx1) / M_tor) / (lam * M_tor * M_tor)
# Test F = phi(0, 3) - phi(4, 7) supported on s = x0 + x1 = 3 mod 8; theta_0(x0,x1) = (-x1, -x0) mod 8
# theta_0(0,3) = (5,0), theta_0(4,7) = (1,4). Diff (0,3)-(5,0) = (-5,3) = (3,3) mod 8; (0,3)-(1,4) = (-1,-1) = (7,7) mod 8
rp_str = 2.0 * (G_str[3, 3] - G_str[7, 7])
print(f"Straight (Z/8Z)^2 diagonal RP test <theta_0(F) F> = {rp_str:.6e} (< 0: straight-torus diagonal RP fails!)")
assert rp_str < -1e-4

print("\n=== 4. Claim 4 (contraction.md): SU(2) Nonabelian Jet Parity Cancellation ===")
# Test Lemma 2.3 / Cor 2.5 on noncommuting su(2) polynomial gauge fields for weight-5 label A
pauli = [1j * s1, 1j * s2, 1j * s3]
def exp_su2(X_alg):
    # X_alg = sum_a c_a (i sigma_a)
    v0 = -0.5 * np.imag(X_alg[0, 1] + X_alg[1, 0])  # wait, use general 2x2 skew-hermitian traceless
    # For X in su(2), X^2 = -omega^2 I where omega = sqrt(det X)
    det = np.real(np.linalg.det(X_alg))
    om = math.sqrt(max(0.0, det))
    if om < 1e-12:
        return I2 + X_alg + 0.5 * (X_alg @ X_alg)
    return math.cos(om) * I2 + (math.sin(om) / om) * X_alg

def k_proj(U):
    return 0.5 * (U - U.conj().T)

# Random polynomial su(2) connection A_mu(z) = L_mu + sum_nu Q_{mu,nu} z_nu + sum_{nu,rho} C_{mu,nu,rho} z_nu z_rho
L_c = np.random.randn(4, 3)
Q_c = np.random.randn(4, 4, 3)
C_c = np.random.randn(4, 4, 4, 3)

def A_conn(z):
    res = []
    for mu in range(4):
        vec = L_c[mu] + Q_c[mu] @ z + np.einsum("nrk,n,r->k", C_c[mu], z, z)
        res.append(vec[0] * pauli[0] + vec[1] * pauli[1] + vec[2] * pauli[2])
    return res

def hol_link(h, x, mu):
    # 4-point Gauss-Legendre ordered product along [x, x + e_mu] of B(y) = h A(h y)
    nodes = [0.0694318442, 0.3300094782, 0.6699905218, 0.9305681558]
    weights = [0.1739274226, 0.3260725774, 0.3260725774, 0.1739274226]
    U = I2.copy()
    e_mu = np.zeros(4)
    e_mu[mu] = 1.0
    for s_node, w_node in zip(nodes, weights):
        y = x + s_node * e_mu
        B_mu = h * A_conn(h * y)[mu]
        U = U @ exp_su2(w_node * B_mu)
    return U

def plaq_k(h, x, mu, nu, use_mirror=False):
    def get_U(pt, d, sign):
        pt = np.array(pt, dtype=float)
        e_d = np.zeros(4)
        e_d[d] = 1.0
        if not use_mirror:
            return hol_link(h, pt, d) if sign == 1 else hol_link(h, pt - e_d, d).conj().T
        else:
            # (theta_0 U)(p, p+e_d) = U(-p-e_d, -p)^{-1}
            if sign == 1:
                return hol_link(h, -pt - e_d, d).conj().T
            else:
                return hol_link(h, -(pt - e_d) - e_d, d)
    p0 = np.array(x, dtype=float)
    em, en = np.zeros(4), np.zeros(4)
    em[mu], en[nu] = 1.0, 1.0
    U_p = get_U(p0, mu, 1) @ get_U(p0 + em, nu, 1) @ get_U(p0 + em + en, mu, -1) @ get_U(p0 + en, nu, -1)
    return k_proj(U_p), get_U

def E_label_A(h, use_mirror=False):
    k01, get_U = plaq_k(h, [0, 0, 0, 0], 0, 1, use_mirror)
    k02_0, _ = plaq_k(h, [0, 0, 0, 0], 0, 2, use_mirror)
    k02_s, _ = plaq_k(h, [0, 0, 1, 0], 0, 2, use_mirror)
    U2 = get_U([0, 0, 0, 0], 2, 1)
    diff = U2 @ k02_s @ U2.conj().T - k02_0
    return -0.5 * np.real(np.trace(k01 @ diff))

for h_val in [0.04, 0.02]:
    f_unmerged = E_label_A(h_val, False)
    f_mirror = E_label_A(h_val, True)
    f_merged = 0.5 * (f_unmerged + f_mirror)
    f_neg = E_label_A(-h_val, False)
    assert abs(f_mirror - f_neg) < 1e-13
    print(f"h={h_val:.2f}: unmerged={f_unmerged:.3e}, merged={f_merged:.3e}")

r_unmerged = abs(E_label_A(0.04, False) / E_label_A(0.02, False))
r_merged = abs((E_label_A(0.04, False) + E_label_A(0.04, True)) / (E_label_A(0.02, False) + E_label_A(0.02, True)))
print(f"Halving h ratio: unmerged={r_unmerged:.2f} (2^5=32), merged={r_merged:.2f} (2^6=64)")
assert 28.0 < r_unmerged < 36.0 and 56.0 < r_merged < 72.0
print("ALL GUIDE CHECKS PASSED.")
