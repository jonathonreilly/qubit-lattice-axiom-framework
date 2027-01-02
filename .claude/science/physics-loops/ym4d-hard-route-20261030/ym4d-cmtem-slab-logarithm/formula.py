"""Momentum-space evaluation of F_h(n) from MY derived decomposition (row 2318).

F = F_neutral + F_p0_charged + (1/N) sum_{p != 0} sum_{q=+-2} [P_q(p) + B_{h,q}(p)]

with (derived in the note, section 2):
  G_D = (L_D + u)^-1 on sites t = 1..h-1 (Dirichlet), G_N = (L_N + u)^-1 on midpoints t = 1/2..h-1/2
  (path Laplacian, free ends); u = sum_i 4 sin^2(p_i/2); k = p_s, w = 2 sin k, w' = 2 cos k.
  B = q^2 w^2/(4h) sum_X sum_{t,v} (t-v)^2 G_X(t,v)^2 - q^2 cos^2(k/2)/h Tr(G_D J0 G_N J0^T)
      - (1/h) sum_X Tr G_X
  P = q^2/(2h) d/dk [ w sum_X Tr(t^2 G_X) ]
  F_neutral = -(1/(2hN)) [ sum_{p!=0} ( sum_j lamD_j/(lamD_j+u) + 4 sin^2(k/2) Tr G_N ) + (h-1) ]
  F_p0_charged = (h^2-1)(12h^2-13)/(15 h N)
No beta-function coefficient enters.  Floating point: a GUIDE.
"""
import numpy as np


def time_data(h):
    # Dirichlet sites 1..h-1
    tD = np.arange(1, h, dtype=float)
    LD = 2 * np.eye(h - 1) - np.eye(h - 1, k=1) - np.eye(h - 1, k=-1)
    lamD, ED = np.linalg.eigh(LD) if h > 1 else (np.zeros(0), np.zeros((0, 0)))
    # Neumann midpoints 1/2..h-1/2 (path graph Laplacian)
    tN = np.arange(h, dtype=float) + 0.5
    LN = 2 * np.eye(h) - np.eye(h, k=1) - np.eye(h, k=-1)
    LN[0, 0] = 1.0
    LN[-1, -1] = 1.0
    if h == 1:
        LN = np.zeros((1, 1))
    lamN, EN = np.linalg.eigh(LN)
    lamN[np.abs(lamN) < 1e-13] = 0.0
    # J0: midpoints -> sites, (J0 z)_t = z_{t-1/2} + z_{t+1/2}; site t (1..h-1) index t-1;
    # midpoint t-1/2 has index t-1, t+1/2 has index t
    J0 = np.zeros((h - 1, h))
    for a in range(h - 1):
        J0[a, a] = 1.0
        J0[a, a + 1] = 1.0
    d = {}
    for X, t, lam, E in (("D", tD, lamD, ED), ("N", tN, lamN, EN)):
        T1 = E.T @ (t[:, None] * E)
        T2 = E.T @ ((t ** 2)[:, None] * E)
        d[X] = dict(t=t, lam=lam, E=E, T1sq=T1 ** 2, T2d=np.diag(T2).copy())
    d["C2"] = (ED.T @ J0 @ EN) ** 2
    return d


def momenta(n):
    m = np.arange(n)
    p1 = 2 * np.pi * m / n
    p1 = np.where(p1 > np.pi + 1e-12, p1 - 2 * np.pi, p1)
    P = np.stack(np.meshgrid(p1, p1, p1, indexing="ij"), -1).reshape(-1, 3)
    return P


def per_momentum(h, P, q=2.0, td=None):
    """Return arrays B, Pterm, neutral_bracket for each momentum row of P (all must be != 0)."""
    if td is None:
        td = time_data(h)
    k = P[:, 0]
    u = np.sum(4 * np.sin(P / 2) ** 2, axis=1)
    w = 2 * np.sin(k)
    wp = 2 * np.cos(k)
    D, Nn = td["D"], td["N"]
    rD = 1.0 / (D["lam"][None, :] + u[:, None])
    rN = 1.0 / (Nn["lam"][None, :] + u[:, None])
    orb = 0.0
    tr_t2G = 0.0
    tr_t2G2 = 0.0
    for X, r in (("D", rD), ("N", rN)):
        T = td[X]
        orb = orb + 2 * (r ** 2 @ T["T2d"] - np.einsum("pj,jl,pl->p", r, T["T1sq"], r))
        tr_t2G = tr_t2G + r @ T["T2d"]
        tr_t2G2 = tr_t2G2 + r ** 2 @ T["T2d"]
    spin = np.einsum("pj,jl,pl->p", rD, td["C2"], rN)
    cont = rD.sum(1) + rN.sum(1)
    B = q * q * w ** 2 / (4 * h) * orb - q * q * np.cos(k / 2) ** 2 / h * spin - cont / h
    Pt = q * q / (2 * h) * (wp * tr_t2G - w ** 2 * tr_t2G2)
    neu = (rD * D["lam"][None, :]).sum(1) + 4 * np.sin(k / 2) ** 2 * rN.sum(1)
    return B, Pt, neu


def F_formula(n, h, chunk=8192, parts=False):
    N = n ** 3
    td = time_data(h)
    P = momenta(n)
    nz = np.any(np.abs(P) > 1e-12, axis=1)
    P = P[nz]
    sB = sP = sN = 0.0
    for a in range(0, len(P), chunk):
        B, Pt, neu = per_momentum(h, P[a:a + chunk], td=td)
        sB += B.sum()
        sP += Pt.sum()
        sN += neu.sum()
    Fneu = -(sN + (h - 1)) / (2 * h * N)
    Fp0 = (h * h - 1) * (12 * h * h - 13) / (15 * h * N)
    FB = 2 * sB / N
    FP = 2 * sP / N
    F = Fneu + Fp0 + FB + FP
    if parts:
        return dict(F=F, neutral=Fneu, p0=Fp0, B=FB, P=FP)
    return F


if __name__ == "__main__":
    import sys
    n, h = int(sys.argv[1]), int(sys.argv[2])
    print(F_formula(n, h, parts=True))
