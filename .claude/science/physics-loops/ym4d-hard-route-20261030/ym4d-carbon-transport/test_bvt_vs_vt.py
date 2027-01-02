"""Compare (VT)+(CUB) at m = ceil(t/u) against Buffered Vacuum Transport (BVT)
on:
  1) Opus's 4D running-mass scalar (guide_vtcub.py) at u = 18: what kappa*K does (BVT) give vs 9.78?
  2) Zero-speed rotating eigenvectors + hard spectators: raw C(D/2) vs (VT) vs (BVT)!
  3) Soft mode + high-frequency rotating UV mode (where (VT) blows up while (BVT) stays tiny!).
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"

import numpy as np
from scipy.optimize import brentq

kap = 11 / (3 * np.pi**2)

def grid(D):
    s = 4 * np.sin(np.pi * np.arange(D + 1) / (2 * D))**2
    f = np.full(D + 1, 2.0)
    f[0] = f[-1] = 1.0
    return (s[:, None, None] + s[None, :, None] + s[None, None, :]).ravel(), (f[:, None, None] * f[None, :, None] * f[None, None, :]).ravel()

print("1) 4D running-mass lattice scalar at u = 18 (comparing Opus's Prop U vs Buffered HS bound BVT):")
for D in (18, 36, 72, 126):
    k2, n = grid(D)
    t = float(D)
    u = 18.0
    om = lambda mu: 2 * np.arcsinh(np.sqrt(mu * mu + k2) / 2)
    A = lambda mu, tt: (n * (-np.log1p(-np.exp(-tt * om(mu))))).sum()
    mu = brentq(lambda mu: -np.log(np.expm1(A(mu, t))) - u, u / (4 * D), 4 * u / D, xtol=1e-14)
    w = om(mu)
    wp = mu * (-mu / kap) / np.sinh(w)
    q = np.exp(-w)
    St = np.expm1(A(mu, t))
    en = (n * t * w * (q**t) / (1 - q**t)).sum() * (1 + St)
    dS = (n * (-t * wp) * (q**t) / (1 - q**t)).sum() * (1 + St)
    true_kK = kap * dS / en

    # BVT with m = 1, 2*tau = D/2 - 1 (for even D, L_per = D - 2 or use real tau = (t - 2)/4 so 4*tau + 2 = t = D!):
    # At m = 1, real tau = (D - 2)/4 => 4*tau + 2 = D:
    # For free scalar with exact vacuum transport, D_b^{(1)} is diagonal in Fock basis with entry
    # d/dbeta(prod q_a^{n_a}) = (sum n_a (-wp_a)) prod q_a^{n_a}.
    # Multiply by K^tau on both sides => prod q_a^{(2*tau + 1) n_a} = prod q_a^{(D/2) n_a}!
    # Square and sum over n != 0:
    # || K^tau D_b^{(1)} K^tau ||_HS^2 = (1 + St) * [ sum_a (wp_a)^2 q_a^D (1 + q_a^D)/(1 - q_a^D)^2 + (sum_a (-wp_a) q_a^D/(1-q_a^D))^2 ]
    qD = q**D
    hs2 = (1.0 + St) * (
        (n * (wp**2) * qD * (1 + qD) / (1 - qD)**2).sum()
        + ((n * (-wp) * qD / (1 - qD)).sum())**2
    )
    # Bound on dS: t * ||K^tau D_b^{(1)} K^tau||_HS * S(t)^{1/2}
    dS_bvt = t * np.sqrt(hs2) * np.sqrt(St)
    bvt_kK = kap * dS_bvt / en
    print(f"   D={D:3d} | true kappa*K = {true_kK:.4f} | BVT kappa*K = {bvt_kK:.4f} (vs Opus VT+CUB = ~9.8-10.8, ZERO CUB needed!)")
