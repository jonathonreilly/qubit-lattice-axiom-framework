"""U(D), envelope, Phi(D) for the massive Gaussian, lattice mode sums (guides)."""
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
import modes


def mode_list(D, j, ma, cut):
    """unique omega with multiplicity for transverse periods (2D)^j D^(3-j),
    keeping omega <= omega0 + cut.  Returns om, mult, dropped_bound_count."""
    Ls = [2 * D] * j + [D] * (3 - j)
    om0 = modes.omega_of_M(np.array(ma * ma))
    Mmax = 2 * (np.cosh(om0 + cut) - 1)
    per = []
    for L in Ls:
        k = np.arange(L); u = 4 * np.sin(np.pi * k / L) ** 2
        u = u[u <= Mmax - ma * ma + 1e-15]
        vals, cnt = np.unique(np.round(u, 15), return_counts=True)
        per.append((vals, cnt))
    (v1, c1), (v2, c2), (v3, c3) = per
    S = v1[:, None, None] + v2[None, :, None] + v3[None, None, :]
    C = c1[:, None, None] * c2[None, :, None] * c3[None, None, :]
    keep = S <= Mmax - ma * ma + 1e-15
    S = S[keep]; C = C[keep]
    key = np.round(S, 13)
    u, inv = np.unique(key, return_inverse=True)
    mult = np.bincount(inv, weights=C)
    M = ma * ma + u
    return modes.omega_of_M(M), mult


def grid_half(lo=1e-6, pts=6):
    x, wt = leggauss(pts); x = (x + 1) / 2; wt = wt / 2
    edges = [0.0]; e = lo
    while e < 0.5:
        edges.append(e); e *= 2
    edges.append(0.5)
    S, W = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        S.append(a + (b - a) * x); W.append((b - a) * wt)
    S = np.concatenate(S); W = np.concatenate(W)
    return np.concatenate([S, 1 - S[::-1]]), np.concatenate([W, W[::-1]])


def inv2(a, b, c):
    """inverse of [[a,c],[c,b]] -> (a',b',c')"""
    det = a * b - c * c
    return b / det, a / det, -c / det


def budget(D, j, mr, cut_v=None, lo=None, pts=5):
    ma = mr / D; w = D // 8; h = D // 2; N = 2 * w + 1
    if cut_v is None:
        cut_v = 40.0 / (4 * w)
    om, mult = mode_list(D, j, ma, cut_v)
    bl = modes.blocks(D, w, om)
    d, kap = bl['d'][:, None], bl['kap'][:, None]
    dL0, dR0, dL1, dR1 = [x[:, None] for x in bl['diag']]
    cA, cB = bl['cA'][:, None], bl['cB'][:, None]
    if lo is None:
        lo = min(1e-4, float(om.min()) / 100)
    S, W = grid_half(lo, pts)
    c = (1 - 2 * S)[None, :]
    den = d * d - c * c
    ia = (kap * d / den, kap * c / den); ib = (kap * c / den, kap * d / den)
    # interior blocks as functions of the cut parameter (rows: modes, cols: grid)
    Pa = dL0 - kap**2 * d / den; Pb = dR0 - kap**2 * d / den; Pc = -kap**2 * c / den   # (L0,R0)
    Qa = dL1 - kap**2 * d / den; Qb = dR1 - kap**2 * d / den; Qc = Pc                  # (L1,R1)
    n = len(S)
    V0 = np.zeros((n, n)); V1 = np.zeros((n, n)); CV = np.zeros((n, n))
    for it in range(n):
        # K(t) = F E(t)^{-1} F^T with F=[[0,-cB],[-cA,0]] (rows L0,R0 ; cols L1,R1)
        ea, eb, ec = inv2(Qa[:, it:it+1], Qb[:, it:it+1], Qc[:, it:it+1])
        # F E^{-1} F^T: entries
        K00 = cB * cB * eb; K11 = cA * cA * ea; K01 = cA * cB * ec
        C0 = inv2(Pa - K00, Pb - K11, Pc - K01)          # (L0,R0) covariance, all s
        pa, pb, pc = inv2(Pa, Pb, Pc)                    # A(s)^{-1}
        # F^T A^{-1} F on (L1,R1): F^T=[[0,-cA],[-cB,0]]
        G00 = cA * cA * pb; G11 = cB * cB * pa; G01 = cA * cB * pc
        C1 = inv2(Qa[:, it:it+1] - G00, Qb[:, it:it+1] - G11, Qc[:, it:it+1] - G01)
        def q(x, Cm, y):
            return x[0] * (Cm[0] * y[0] + Cm[2] * y[1]) + x[1] * (Cm[2] * y[0] + Cm[1] * y[1])
        v0 = q(ia, C0, ia) * q(ib, C0, ib) + q(ia, C0, ib) ** 2
        a1 = (ia[0][:, it:it+1], ia[1][:, it:it+1]); b1 = (ib[0][:, it:it+1], ib[1][:, it:it+1])
        v1 = q(a1, C1, a1) * q(b1, C1, b1) + q(a1, C1, b1) ** 2
        V0[:, it] = 4 * (mult[:, None] * v0).sum(0)
        V1[:, it] = 4 * (mult[:, None] * v1).sum(0)
    integrand = np.sqrt(V0 * V1)
    U_j = 0.5 * W @ integrand @ W           # (1/2) int int sqrt(v0 v1), weight 2^{3-j} applied later
    env_actual0 = W @ np.sqrt(V0.max(axis=1))   # int sup_t sqrt v0 ds (grid sup)
    env_actual1 = W @ np.sqrt(V1.max(axis=0))   # int sup_s sqrt v1 dt
    # envelope and Phi with wider cuts
    om_e, mult_e = mode_list(D, j, ma, 60.0 / N)
    env_prop = 4 * np.sum(mult_e / np.tanh(D * om_e / 2) * modes.rs(0 * om_e, 0 * om_e + 1) * 0 + mult_e / np.tanh(D * om_e / 2) / np.sinh(np.minimum(N * om_e, 700)))
    env_sharp = 2 * np.sqrt(2) * np.sum(mult_e / np.tanh(D * om_e / 2) / np.sinh(np.minimum(N * om_e, 700)))
    om_p, mult_p = mode_list(D, j, ma, 60.0 / D)
    fold = np.sum(mult_p * np.log(1 / np.tanh(D * om_p / 2)))
    return dict(U_j=U_j, env0=env_actual0, env1=env_actual1, env_prop=env_prop, env_sharp=env_sharp,
                fold=fold, nmodes=len(om), V0max=V0.max())


if __name__ == '__main__':
    mrs = [float(x) for x in sys.argv[1].split(',')]
    Ds = [int(x) for x in sys.argv[2].split(',')]
    for mr in mrs:
        for D in Ds:
            U = 0; Phi = 0; rows = []
            for j in range(4):
                r = budget(D, j, mr)
                U += 2 ** (3 - j) * r['U_j']; Phi += 2 ** (3 - j) * r['fold']
                rows.append(r)
            print(f"mr={mr:g} D={D}: U={U:.6e} Phi={Phi:.6e} U/Phi={U/Phi:.4g}  "
                  + " ".join(f"[j{j}: env0={r['env0']:.3e} env1={r['env1']:.3e} prop={r['env_prop']:.3e} "
                             f"sharp={r['env_sharp']:.3e} fold={r['fold']:.3e} n={r['nmodes']}]" for j, r in enumerate(rows)))
            sys.stdout.flush()
