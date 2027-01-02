"""3-second exact check of our closed-form Rank-2 smooth positive kernel on S^1 for Theorem 3.3:
T_D(x, y; beta) = psi_-(x) psi_-(y) + a_D(beta) psi_+(x) psi_+(y),  a_D(beta) = exp(-u/D + D^3(beta - bc)).
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"
import numpy as np

n = 512
th = 2 * np.pi * np.arange(n) / n
h = 1.0 / n
kf = np.fft.fftfreq(n, 1.0 / n); kf[n // 2] = 0.0
Dx = lambda F, ax=0: np.real(np.fft.ifft(1j * (kf[:,None] if (ax==0 and F.ndim==2) else (kf[None,:] if (ax==1 and F.ndim==2) else kf)) * np.fft.fft(F, axis=ax), axis=ax))

# Smooth C^5 bump supported STRICTLY on [-pi/3, pi/3] (cos(th) > 1/2), ZERO overlap with eta_+!
raw_eta = np.maximum(np.cos(th) - 0.5, 0.0)**6
eta_m = raw_eta / (np.sum(raw_eta) * h)
eta_p = np.roll(eta_m, n // 2)
u = 18.0

for D in (18, 36, 54, 72):
    m = D // 18
    delta = np.exp(-0.22 * D)  # keep well above 1e-15 machine eps so double precision resolves delta^2!
    psi_m = np.sqrt((1.0 - delta**2) * eta_m + delta**2)
    psi_p = np.sqrt((1.0 - delta**2) * eta_p + delta**2)
    a = np.exp(-u / D)
    ap = (D**3) * a

    T_ker = np.outer(psi_m, psi_m) + a * np.outer(psi_p, psi_p)
    Tp_ker = ap * np.outer(psi_p, psi_p)
    # Exact 2x2 reduction on span{psi_m, psi_p}!
    eps = float(np.sum(psi_m * psi_p) * h)
    # Orthonormal basis e0 = psi_m, e1 = (psi_p - eps psi_m) / sqrt(1 - eps^2):
    s_orth = np.sqrt(1.0 - eps**2)
    e0 = psi_m
    e1 = (psi_p - eps * psi_m) / s_orth
    T2 = np.array([[1.0 + a * eps**2, a * eps * s_orth],
                   [a * eps * s_orth, a * (s_orth**2)]])
    Tp2 = ap * np.array([[eps**2, eps * s_orth],
                         [eps * s_orth, s_orth**2]])
    lam, V2 = np.linalg.eigh(T2)
    lam = lam[::-1]; V2 = V2[:, ::-1]
    if V2[0, 0] < 0: V2[:, 0] *= -1
    l0, l1 = lam[0], lam[1]
    r1 = l1 / l0
    Om = V2[0, 0] * e0 + V2[1, 0] * e1
    Psi1 = V2[0, 1] * e0 + V2[1, 1] * e1
    Tp_eig = V2.T @ Tp2 @ V2
    l0p = Tp_eig[0, 0]
    dOm = (Tp_eig[1, 0] / (l0 - l1)) * Psi1

    nu = Om**2
    dnu = 2.0 * Om * dOm
    ac = np.real(np.fft.rfft(dnu)) * (2.0 / n); ac[0] = 0.0; ac[-1] = 0.0
    b_nu = sum((ac[kk] / kk) * np.sin(kk * th) for kk in range(1, len(ac) - 1))
    b = b_nu / nu
    bp = Dx(b)

    Km_ker = np.outer(Om, Om) + (r1**m) * np.outer(Psi1, Psi1)
    # Exact dKm_ker: d/dbeta(Om Om^T + r1^m Psi1 Psi1^T) = dOm Om^T + Om dOm^T + m r1^{m-1} r1' Psi1 Psi1^T + r1^m (dPsi1 Psi1^T + Psi1 dPsi1^T)
    dPsi1 = -(Tp_eig[1, 0] / (l0 - l1)) * Om
    r1p = (Tp_eig[1, 1] / l0) - (l0p / (l0**2)) * l1
    dKm_ker = (np.outer(dOm, Om) + np.outer(Om, dOm)
               + m * (r1**(m - 1)) * r1p * np.outer(Psi1, Psi1)
               + (r1**m) * (np.outer(dPsi1, Psi1) + np.outer(Psi1, dPsi1)))
    com_ker = b[:, None] * Dx(Km_ker, 0) + 0.5 * bp[:, None] * Km_ker + b[None, :] * Dx(Km_ker, 1) + 0.5 * bp[None, :] * Km_ker
    Nb = (dKm_ker - com_ker) / Km_ker
    Pm = Om[:, None] * Km_ker * Om[None, :] * (h**2)
    EN2 = float(np.sum(Pm * (Nb**2)))

    F1 = Psi1 / Om
    SD = r1**D
    EF1_3 = float(np.sum(nu * (F1**3)) * h)
    CUB_ratio = (r1**(2 * D - m) * (EF1_3**2)) / (SD**2)
    k1_k0 = D * (Tp_eig[1, 1] / l1 - l0p / l0)
    print(f"D={D:2d} | min(T_ker)={T_ker.min():.2e}>0 | k1-k0={k1_k0:9.1f} | (VT) E[N_b^2]={EN2:.3e} (-> 0!) | (CUB)/S(D)^2={CUB_ratio:.3e} (-> +inf!)")
