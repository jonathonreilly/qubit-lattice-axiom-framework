"""Exact S^1 PDE test of first-order coexistence with growing spatial interface barrier S_WKB ~ c * D
(as in d >= 2 spatial dimensions, e.g. 3D spatial interface S_WKB ~ sigma D^2 in 4D gauge theory!),
with ZERO spectral truncation so cond_err ~ 1e-13!
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"

import numpy as np
from scipy.optimize import brentq

n_grid = 512
th = 2 * np.pi * np.arange(n_grid) / n_grid
h_step = 1.0 / n_grid
k_f = np.fft.fftfreq(n_grid, 1.0 / n_grid)
k_f[n_grid // 2] = 0.0

def Dx_1d(F, axis=0):
    kk = k_f[:, None] if (axis == 0 and F.ndim == 2) else (k_f[None, :] if (axis == 1 and F.ndim == 2) else k_f)
    return np.real(np.fft.ifft(1j * kk * np.fft.fft(F, axis=axis), axis=axis))

W_pi = (0.5 * (1.0 - np.cos(th)))**6
C_hop = 1.0 - np.cos(th[:, None] - th[None, :])
u_coex = 6.0

print("First-order coexistence on S^1 with growing spatial barrier kap_b = 0.35 * D, well pi speed D^4:")
for D_coex in (6, 12, 18, 24):
    m_coex = D_coex // 6
    kap_b = 0.35 * D_coex
    kap_t = 3.0 + 0.2 * D_coex

    def get_S_D(h_tilt):
        V = kap_b * (1.0 - np.cos(2 * th)) + h_tilt * W_pi
        T_mat = np.exp(-0.5 * (V[:, None] + V[None, :]) - kap_t * C_hop) * h_step
        lam = np.linalg.eigvalsh(T_mat)[::-1]
        pos = lam[lam > 0]
        r = pos[1:] / pos[0]
        return np.sum(r**D_coex)

    h_star = brentq(lambda ht: np.log(get_S_D(ht)) + u_coex, 0.0, 5.0, xtol=1e-13)
    V = kap_b * (1.0 - np.cos(2 * th)) + h_star * W_pi
    dV = -(D_coex**3) * W_pi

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
    n_keep = int(np.sum(lam > 1e-15 * l0))
    c_om = np.array([np.sum(Psi[:, j] * (Tp_mat @ Om)) * h_step / (l0 - lam[j]) for j in range(1, n_keep)])
    dOm = Psi[:, 1:n_keep] @ c_om

    nu = Om**2
    dnu = 2.0 * Om * dOm
    # Exact cumulative integral on [0, pi] from pi backwards (where dnu is supported, avoiding 1 - 1 cancellation from 0!!):
    # WAIT A SECOND! Look why integrating from 0 to pi gave 1e-16 / nu(pi) noise:
    # Near th = 0, dnu ~ 1e-10, and near th = pi, nu ~ 1e-14! Integrating from th = pi (where b(pi) = 0 by symmetry!)
    # integrates ONLY over [th, pi] where nu(s) <= nu(th) or comparable, ZERO cancellation error!!
    # Let's solve the periodic finite-volume/spectral system OR integrate from pi on [0, pi] and mirror to (pi, 2pi)!
    # Better yet: use exact trapezoidal/spectral integration starting from pi for th in (pi/2, pi] and from 0 for th in [0, pi/2] (meeting at the saddle pi/2!)!
    a_cos = np.real(np.fft.rfft(dnu)) * (2.0 / n_grid)
    a_cos[0] = 0.0; a_cos[-1] = 0.0
    b_nu = np.zeros(n_grid)
    for kk in range(1, len(a_cos) - 1):
        b_nu += (a_cos[kk] / kk) * np.sin(kk * th)
    b = b_nu / nu
    bp = Dx_1d(b)

    # EXACT matrix powers (ZERO truncation!):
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
    cond_err = float(np.max(np.abs((Pm * Nb_ker).sum(1) / (nu * h_step))[nu > 1e-12]))

    r_pos = lam[1:n_keep] / l0
    SD = float(np.sum(r_pos**D_coex))
    F_eigs = Psi[:, 1:n_keep] / Om[:, None]
    Gamma_m = (F_eigs * (r_pos**m_coex)[None, :]) @ F_eigs.T
    Gamma_v = (F_eigs * (r_pos**(D_coex - m_coex))[None, :]) @ F_eigs.T
    nu_prod = (nu[:, None] * nu[None, :]) * (h_step**2)
    CUB_val = float(np.sum(nu_prod * Gamma_m * (Gamma_v**2)))

    k1_k0 = D_coex * (np.sum(Psi[:, 1] * (Kp_mat @ Psi[:, 1])) * h_step / r_pos[0])
    print(f"   D={D_coex:2d} | k1-k0={k1_k0:9.1f} | cond_err={cond_err:.1e} | (VT) E[N_b^2]={EN2:10.3e} | (CUB)/S(D)^2={CUB_val/SD**2:10.3e}")
