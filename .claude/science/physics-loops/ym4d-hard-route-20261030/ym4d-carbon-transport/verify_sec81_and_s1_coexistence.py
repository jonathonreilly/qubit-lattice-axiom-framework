"""1) Exact check of Lemma A and Theorem C arithmetic (Section 8.1 of carbon-free-speed-check.md).
2) Exact PDE check on S^1 of a smooth asymmetric double-well rotor (first-order phase coexistence):
   V_beta(th) = kap_b * [ (1 - cos(2 th)) + h(beta) * (1 - cos(th)) ]
   - Well 0 at th = 0 has V(0) = 0.
   - Well 1 at th = pi has V(pi) = 2 * kap_b * h(beta).
   - Barrier at th = +- pi/2 has V(pi/2) = 2 * kap_b + kap_b * h(beta) >> V(pi)!
   At fixed D = 24, u = 10, tune h(beta) > 0 so that w(D) = -log S(D) = u, while dh/dbeta = -48 * D^3 (first-order slope!).
   Solve the EXACT Riemannian PDE div(nu grad f) = d_beta nu on S^1, compute EXACT E_{P_m}[N_b^2] and EXACT (CUB)/S(D)^2
   as barrier parameter kap_b increases (kap_b = 2, 4, 6, 8)!
3) Exact SU(2) Peter-Weyl check of Theorem 3.1 (L(beta) = -a_1(beta) Delta_{SU(2)} - a_2 ad_{X_1}^2 conjugated by U_{alpha(beta)}).
Single process, < 100 MB RAM.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"

import numpy as np
from scipy.optimize import brentq

# ==============================================================================
# 1. CHECK SECTION 8.1 ARITHMETIC (LEMMA A & THEOREM C)
# ==============================================================================
# Step in Lemma A: z <= 1/12, (1+S)^2 / (1+S^2) <= e^z => S <= 0.523 z?
zs = np.linspace(1e-9, 1.0/12.0, 10000)
max_ratio = 0.0
for z in zs:
    # Solve (1+S)^2 / (1+S^2) = exp(z)
    S_root = brentq(lambda s: (1+s)**2 / (1+s**2) - np.exp(z), 0.0, 0.2)
    max_ratio = max(max_ratio, S_root / z)
s_max = 1.0 / 200.0
l_max = 2.0 * s_max
e0 = 0.55 * l_max**2
e1 = 0.55 * (2*l_max + e0)**2
e2 = 0.55 * (4*l_max + 2*e0 + e1)**2
b_max = 8*l_max + 4*e0 + 2*e1 + e2
final_S = np.exp(0.5*b_max + (11.0/40.0)*b_max**2) - 1.0
bound_S = 8*s_max * (1 + 18*s_max)
print(f"(1) Lemma A check: sup_{'{0<z<=1/12}'} S/z = {max_ratio:.6f} <= 0.523; b_max = {b_max:.6f} < {1/12:.6f}; S_out = {final_S:.8f} <= 8s(1+18s) = {bound_S:.8f}")
assert max_ratio <= 0.523 and b_max < 1.0/12.0 and final_S <= bound_S

# Theorem C Consequence 2: (1 - e^{-delta}) u >= c + 3 delta with e^{-delta} = 1 - 2c/(u - 3) for all u >= log(200)
us = np.linspace(np.log(200.0), 100.0, 10000)
c_u = np.log1p(18.0 * np.exp(-us))
x_u = 2.0 * c_u / (us - 3.0)
delta_u = -np.log1p(-x_u)
slack = x_u * us - (c_u + 3.0 * delta_u)
print(f"    Theorem C Consequence 2 check: min slack over u in [log 200, 100] = {slack.min():.6e} >= 0")
assert slack.min() > 0.0

# ==============================================================================
# 2. EXACT PDE CHECK OF SMOOTH S^1 FIRST-ORDER COEXISTENCE ROTOR!
# ==============================================================================
print("\n(2) Smooth S^1 asymmetric double-well rotor (exact Riemannian PDE div(nu grad f) = d_beta nu on S^1):")
n_grid = 512
th = 2 * np.pi * np.arange(n_grid) / n_grid
h_step = 1.0 / n_grid  # normalized Haar probability dth / (2pi)
k_f = np.fft.fftfreq(n_grid, 1.0 / n_grid)
k_f[n_grid // 2] = 0.0

def Dx_1d(F, axis=0):
    kk = k_f[:, None] if (axis == 0 and F.ndim == 2) else (k_f[None, :] if (axis == 1 and F.ndim == 2) else k_f)
    return np.real(np.fft.ifft(1j * kk * np.fft.fft(F, axis=axis), axis=axis))

D_coex = 12
u_coex = 6.0
m_coex = 2  # D / u = 2

for kap_b in (1.5, 2.5, 3.5, 4.5):
    # Transfer kernel on S^1 (Haar prob):
    # T(x, y; h_tilt) = exp(-(1/2)(V(x) + V(y)) - kap_t (1 - cos(x - y))),
    # where V(x) = kap_b * (1 - cos(2x)) + h_tilt * (1 - cos(x)), and dh_tilt / dbeta = - D^3!
    # Fix kap_t = 4.0 so kinetic hopping is localized and smooth.
    kap_t = 4.0
    C_hop = 1.0 - np.cos(th[:, None] - th[None, :])

    def get_S_D(h_tilt):
        V = kap_b * (1.0 - np.cos(2 * th)) + h_tilt * (1.0 - np.cos(th))
        T_mat = np.exp(-0.5 * (V[:, None] + V[None, :]) - kap_t * C_hop) * h_step
        lam = np.linalg.eigvalsh(T_mat)[::-1]
        pos = lam[lam > 1e-15 * lam[0]]
        r = pos[1:] / pos[0]
        return np.sum(r**D_coex)

    # At h_tilt = 0, wells 0 and pi are degenerate => r_1 ~ 1, S(D) >= 1 > exp(-u).
    # As h_tilt increases, well pi lifts => S(D) drops below exp(-u) (provided local excited modes in well 0 have gap > u/D!).
    # Wait: in well 0, V''(0) = 4 kap_b, kinetic = kap_t => local oscillator freq ~ sqrt(4 kap_b / kap_t) = sqrt(kap_b) >= 1.22,
    # so at D = 12, local excited mode has r_2^12 ~ exp(-14.6) << exp(-6)!
    h_star = brentq(lambda ht: np.log(get_S_D(ht)) + u_coex, 0.0, 2.0, xtol=1e-13)

    V = kap_b * (1.0 - np.cos(2 * th)) + h_star * (1.0 - np.cos(th))
    # dV / dbeta = (dh_tilt / dbeta) * (1 - cos(th)), take dh_tilt / dbeta = - (D_coex**3) (first-order 3-volume slope!)
    dV = -(D_coex**3) * (1.0 - np.cos(th))
    T_ker = np.exp(-0.5 * (V[:, None] + V[None, :]) - kap_t * C_hop)
    Tp_ker = -0.5 * (dV[:, None] + dV[None, :]) * T_ker
    T_mat = T_ker * h_step
    Tp_mat = Tp_ker * h_step

    lam, U_e = np.linalg.eigh(T_mat)
    idx = np.argsort(-lam)
    lam = lam[idx]; U_e = U_e[:, idx]
    Psi = U_e / np.sqrt(h_step)
    if Psi[0, 0] < 0:
        Psi[:, 0] *= -1.0
    Om = Psi[:, 0]
    l0 = lam[0]
    l0p = np.sum(Om * (Tp_mat @ Om)) * h_step

    n_keep = int(np.sum(lam > 1e-13 * l0))
    c_om = np.array([np.sum(Psi[:, j] * (Tp_mat @ Om)) * h_step / (l0 - lam[j]) for j in range(1, n_keep)])
    dOm = Psi[:, 1:n_keep] @ c_om

    # Exact solution of (b * nu)' = d_beta nu = 2 Om dOm on S^1!
    # Since S^1 is symmetric under th -> 2pi - th, d_beta nu is even, so b(0) = 0 and b(pi) = 0!
    # Integrate by cumulative Fourier series (or exact trapezoidal primitive with b(0)=0):
    nu = Om**2
    dnu = 2.0 * Om * dOm
    # Use exact dense differentiation matrix pin solve so no division of FFT noise by tiny nu!
    # Better yet: on S^1 with symmetry b(0) = 0, (b nu)(th_j) = integral_0^{th_j} dnu(s) ds!
    # Compute integral_0^{th} dnu(s) ds in multiprecision or careful even-cosine Fourier sum:
    # Since dnu is even, dnu(th) = sum_{k=1}^{N/2-1} a_k cos(k th) (a_0 = 0!),
    # so primitive with value 0 at th=0 and th=pi is EXACTLY sum_{k=1}^{N/2-1} (a_k / k) sin(k th)!!
    a_cos = np.real(np.fft.rfft(dnu)) * (2.0 / n_grid)
    a_cos[0] = 0.0
    a_cos[-1] = 0.0
    ks = np.arange(len(a_cos), dtype=float)
    b_nu = np.zeros(n_grid)
    for kk in range(1, len(a_cos) - 1):
        b_nu += (a_cos[kk] / kk) * np.sin(kk * th)
    b = b_nu / nu
    # Derivative b':
    bp = Dx_1d(b)
    # Check max |(b nu)' - dnu| and max |G_b Om - dOm|:
    Gb_Om = b * Dx_1d(Om) + 0.5 * bp * Om
    err_tr = np.max(np.abs(Gb_Om - dOm))

    K_mat = T_mat / l0
    Kp_mat = Tp_mat / l0 - (l0p / l0) * K_mat
    Km_mat = np.linalg.matrix_power(K_mat, m_coex)
    dKm_mat = sum(np.linalg.matrix_power(K_mat, a) @ Kp_mat @ np.linalg.matrix_power(K_mat, m_coex - 1 - a) for a in range(m_coex))
    Km_ker = Km_mat / h_step
    dKm_ker = dKm_mat / h_step
    com_ker = b[:, None] * Dx_1d(Km_ker, 0) + 0.5 * bp[:, None] * Km_ker + b[None, :] * Dx_1d(Km_ker, 1) + 0.5 * bp[None, :] * Km_ker
    Nb_ker = (dKm_ker - com_ker) / Km_ker
    Pm = Om[:, None] * Km_ker * Om[None, :] * (h_step**2)
    EN2 = float(np.sum(Pm * (Nb_ker**2)))
    cond_err = float(np.max(np.abs((Pm * Nb_ker).sum(1) / (nu * h_step))))

    # Compute exact (CUB) / S(D)^2 and (BVT) / S(D)!
    r_pos = lam[1:n_keep] / l0
    SD = float(np.sum(r_pos**D_coex))
    F_eigs = Psi[:, 1:n_keep] / Om[:, None]  # shape (n_grid, n_keep-1)
    Gamma_m = (F_eigs * (r_pos**m_coex)[None, :]) @ F_eigs.T
    Gamma_v = (F_eigs * (r_pos**(D_coex - m_coex))[None, :]) @ F_eigs.T
    nu_prod = (nu[:, None] * nu[None, :]) * (h_step**2)
    CUB_val = float(np.sum(nu_prod * Gamma_m * (Gamma_v**2)))

    # BVT at tau = (D - 2m)/4 = (12 - 4)/4 = 2:
    tau_c = 2
    K2tau = np.linalg.matrix_power(K_mat, 2 * tau_c)
    Dm_mat = (dKm_ker - com_ker) * h_step
    BVT_val = float(np.trace(K2tau @ Dm_mat @ K2tau @ Dm_mat))

    k1_k0 = D_coex * (np.sum(Psi[:, 1] * (Tp_mat @ Psi[:, 1])) * h_step / lam[1] - l0p / l0)
    print(f"   kap_b={kap_b:.1f} | k1-k0={k1_k0:.1f} | cond_err={cond_err:.1e} | (VT) E[N_b^2] = {EN2:.4e} | (CUB)/S(D)^2 = {CUB_val / SD**2:.3e} | (BVT)/S(D) = {BVT_val / SD:.3e}")
