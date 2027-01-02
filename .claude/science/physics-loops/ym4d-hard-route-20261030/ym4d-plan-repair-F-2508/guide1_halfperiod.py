# GUIDE ONLY (floating point; not a proof step).
# Checks Theorem 2 of repair.md on random finite models:
#   joint law P(x,y) = S(x,y)^2 / sum S^2, S real symmetric positive semidefinite.
#   (a) Var(E[g(Y)|X]) <= sum_ij HM(s_i^2,s_j^2) gt_ij^2 / Tr S^2 <= E[gt(X) gt(Y)]
#   (b) filtered law P_k(x,y) ~ S(x,y)^2 k(y):  Var(E[g(Y)|X]) <= sum_ij HM(r_i,r_j) gt_ij^2
#       with rho = k^{1/2} S^2 k^{1/2} / Tr, eigenpairs (r_i, chi_i), gt = g - mean under the Y-marginal.
import numpy as np
rng = np.random.default_rng(2508)
worst_a1 = worst_a2 = worst_b = -1e9
for trial in range(4000):
    m = int(rng.integers(2, 9))
    rk = int(rng.integers(1, m + 1))
    A = rng.normal(size=(m, rk))
    S = A @ A.T                      # PSD, rank rk, entries of both signs
    P = S**2 / np.sum(S**2)
    wx = P.sum(axis=1); wy = P.sum(axis=0)
    g = rng.normal(size=m)
    gt = g - wy @ g
    cond = (P @ gt) / wx             # E[gt(Y) | X = x]
    lhs = wx @ cond**2
    s, phi = np.linalg.eigh(S)
    keep = s > 1e-10 * s.max()
    s = s[keep]; phi = phi[:, keep]
    G = phi.T @ (gt[:, None] * phi)
    s2 = s**2
    HM = 2 * np.outer(s2, s2) / (s2[:, None] + s2[None, :])
    mid = np.sum(HM * G**2) / np.sum(s2)
    rhs = gt @ P @ gt                # E[gt(X) gt(Y)]
    worst_a1 = max(worst_a1, (lhs - mid) / (wy @ gt**2))
    worst_a2 = max(worst_a2, (mid - rhs) / (wy @ gt**2))
    # (b) filtered
    k = np.exp(rng.normal(size=m))
    Pk = S**2 * k[None, :]; Pk /= Pk.sum()
    wxk = Pk.sum(axis=1); wyk = Pk.sum(axis=0)
    gtk = g - wyk @ g
    condk = (Pk @ gtk) / wxk
    lhsk = wxk @ condk**2
    R = np.sqrt(k)[:, None] * S      # k^{1/2} S ; R R^T = k^{1/2} S^2 k^{1/2}
    rho = R @ R.T; rho /= np.trace(rho)
    r, chi = np.linalg.eigh(rho)
    keep = r > 1e-12 * r.max()
    r = r[keep]; chi = chi[:, keep]
    Gk = chi.T @ (gtk[:, None] * chi)
    HMr = 2 * np.outer(r, r) / (r[:, None] + r[None, :])
    midk = np.sum(HMr * Gk**2)
    worst_b = max(worst_b, (lhsk - midk) / (wyk @ gtk**2))
print("max violation / Var(g) (a) Var <= HM-sum      :", worst_a1)
print("max violation / Var(g) (a) HM-sum <= E[gX gY] :", worst_a2)
print("max violation / Var(g) (b) filtered Var <= HM :", worst_b)
print("(a value <= ~1e-12 means no violation found in 4000 random models)")
