"""Test Rank-2 positive kernel on S^1 with true exponential WKB profiles psi_-(th) = Z^{-1/2} exp(-kap (1 - cos th))!
Compute b(th) by exact bidirectional cumulative integral (from 0 on [0, pi/2], from pi on [pi/2, pi], NO FFT division noise!)."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"
import numpy as np
from scipy.integrate import cumulative_trapezoid

n = 2048
th = 2 * np.pi * np.arange(n) / n
h = 1.0 / n
u = 18.0

def periodic_diff(f):
    # 4th-order finite difference wrt th (remember d/dth, whereas dx = dth/(2pi)!!
    # WAIT A SECOND!! CHECK 2*pi FACTOR IN (b * nu)' = d_beta nu!!
    # If measure is dx = dth / (2*pi) and derivative is d/dth:
    # int_0^{2pi} f(th) (d/dth g(th)) dth/(2pi) = - int_0^{2pi} (d/dth f(th)) g(th) dth/(2pi)!
    # So div(b) = d b / dth, AND (d/dth)(b * nu) = d_beta nu => b(th) * nu(th) = int_0^th d_beta nu(s) * d s (WITH d s = dth, NOT dth / (2pi)!!)!
    # OH!! MY!! GOD!! LOOK AT WHAT WAS WRONG IN test_rank2_coex.py AND diag_coex.py:
    # In test_rank2_coex.py, a_cos was FFT amplitude, so sum (a_cos[k]/k) sin(k th) HAD d/dth (b_nu) = dnu (correct 2pi!),
    # Let's check max |(b*nu)' - dnu| directly!
    return (np.roll(f, -2) - 8*np.roll(f, -1) + 8*np.roll(f, 1) - np.roll(f, 2)) / (12.0 * (2*np.pi / n))

for D in (18, 36, 54, 72):
    m = D // 18
    kap = 0.25 * D
    raw_m = np.exp(-kap * (1.0 - np.cos(th)))
    Z = np.sum(raw_m**2) * h
    psi_m = raw_m / np.sqrt(Z)
    psi_p = np.roll(psi_m, n // 2)

    eps = float(np.sum(psi_m * psi_p) * h)
    a = np.exp(-u / D); ap = (D**3) * a
    s_orth = np.sqrt(1.0 - eps**2)
    e0, e1 = psi_m, (psi_p - eps * psi_m) / s_orth
    T2 = np.array([[1.0 + a * eps**2, a * eps * s_orth], [a * eps * s_orth, a * (s_orth**2)]])
    Tp2 = ap * np.array([[eps**2, eps * s_orth], [eps * s_orth, s_orth**2]])
    lam, V2 = np.linalg.eigh(T2); lam = lam[::-1]; V2 = V2[:, ::-1]
    if V2[0, 0] < 0: V2[:, 0] *= -1
    l0, l1 = lam[0], lam[1]; r1 = l1 / l0
    Om = V2[0, 0] * e0 + V2[1, 0] * e1
    Psi1 = V2[0, 1] * e0 + V2[1, 1] * e1
    Tp_eig = V2.T @ Tp2 @ V2
    l0p = Tp_eig[0, 0]
    dOm = (Tp_eig[1, 0] / (l0 - l1)) * Psi1
    nu = Om**2; dnu = 2.0 * Om * dOm

    # Exact integration of d/dth (b * nu) = dnu on [0, pi] (dth = 2*pi/n), starting from 0 on [0, q_turn] and from pi backwards on [q_turn, pi]!
    dth = 2.0 * np.pi / n
    half = n // 2
    # Find minimum of nu on [0, half]:
    q_min = int(np.argmin(nu[:half + 1]))
    b_nu_half = np.zeros(half + 1)
    b_nu_half[:q_min + 1] = cumulative_trapezoid(dnu[:q_min + 1], dx=dth, initial=0.0)
    b_nu_half[q_min:] = -cumulative_trapezoid(dnu[half:q_min - 1:-1], dx=dth, initial=0.0)[::-1]
    b_nu = np.zeros(n)
    b_nu[:half + 1] = b_nu_half
    b_nu[half + 1:] = -b_nu_half[1:half][::-1]
    b = b_nu / nu
    # Exact analytical b' from (b nu)' = dnu => b' = (dnu - b * nu') / nu, where nu' = 2 Om Om' and Om' is exact analytical!
    d_raw_m = -kap * np.sin(th) * psi_m
    d_raw_p = kap * np.sin(th) * psi_p
    de0 = d_raw_m
    de1 = (d_raw_p - eps * d_raw_m) / s_orth
    dOm_th = V2[0, 0] * de0 + V2[1, 0] * de1
    dPsi1_th = V2[0, 1] * de0 + V2[1, 1] * de1
    dnu_th = 2.0 * Om * dOm_th
    bp = (dnu - b * dnu_th) / nu

    Gb_Om = b * dOm_th + 0.5 * bp * Om
    tr_err = np.max(np.abs(Gb_Om - dOm) / Om)

    Km_ker = np.outer(Om, Om) + (r1**m) * np.outer(Psi1, Psi1)
    dPsi1_b = -(Tp_eig[1, 0] / (l0 - l1)) * Om
    r1p = (Tp_eig[1, 1] / l0) - (l0p / (l0**2)) * l1
    dKm_ker = (np.outer(dOm, Om) + np.outer(Om, dOm)
               + m * (r1**(m - 1)) * r1p * np.outer(Psi1, Psi1)
               + (r1**m) * (np.outer(dPsi1_b, Psi1) + np.outer(Psi1, dPsi1_b)))
    dKm_dx = np.outer(dOm_th, Om) + (r1**m) * np.outer(dPsi1_th, Psi1)
    dKm_dy = np.outer(Om, dOm_th) + (r1**m) * np.outer(Psi1, dPsi1_th)
    com_ker = b[:, None] * dKm_dx + 0.5 * bp[:, None] * Km_ker + b[None, :] * dKm_dy + 0.5 * bp[None, :] * Km_ker
    Nb = (dKm_ker - com_ker) / Km_ker
    Pm = Om[:, None] * Km_ker * Om[None, :] * (h**2)
    EN2 = float(np.sum(Pm * (Nb**2)))
    cond_err = float(np.max(np.abs((Pm * Nb).sum(1) / (nu * h))))

    F1 = Psi1 / Om
    SD = r1**D
    EF1_3 = float(np.sum(nu * (F1**3)) * h)
    CUB_ratio = (r1**(2 * D - m) * (EF1_3**2)) / (SD**2)
    k1_k0 = D * (Tp_eig[1, 1] / l1 - l0p / l0)
    print(f"D={D:2d} | tr_err={tr_err:.1e} | cond_err={cond_err:.1e} | k1-k0={k1_k0:10.1f} | (VT) E[N_b^2]={EN2:10.3e} | (CUB)/S(D)^2={CUB_ratio:10.3e}")
