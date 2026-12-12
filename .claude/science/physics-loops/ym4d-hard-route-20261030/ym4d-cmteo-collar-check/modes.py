"""Per-transverse-mode odd-channel formulas for the two-cut replica Gaussian.

Odd channel of one real transverse mode: periodic chain of D sites, diagonal
2cosh(om), hopping 1 except hopping c_s=1-2s on bond (0,1) and c_t=1-2t on
bond (h,h+1).  Boundary sites L0=-w, R0=1+w, L1=h-w, R1=h+1+w.
Score per mode: J = -2 psi_0 psi_1 (cut 0), -2 psi_h psi_{h+1} (cut 1).
"""
import numpy as np


def rs(A, B):
    """sinh(A)/sinh(B) for A,B>=0 without overflow (A may be 0)."""
    A = np.asarray(A, float); B = np.asarray(B, float)
    return np.exp(A - B) * (-np.expm1(-2 * A)) / (-np.expm1(-2 * B))


def omega_of_M(M):
    # 2(cosh om - 1) = M
    return np.arccosh1p(M / 2) if hasattr(np, 'arccosh1p') else np.log1p(M / 2 + np.sqrt(M * (1 + M / 4)))


def collar(w, om):
    d = rs((w + 1) * om, w * om)          # endpoint diagonal after eliminating the collar
    kap = rs(om, w * om)                  # coupling endpoint-boundary
    bd = rs((w - 1) * om, w * om)         # reduction of the boundary diagonal
    return d, kap, bd


def segment(g, om):
    return rs((g - 1) * om, g * om), rs(om, g * om)


def geometry(D, w):
    h = D // 2
    gA = h - 2 * w - 1
    gB = D - h - 2 * w - 1
    assert w >= 1 and gA >= 1 and gB >= 1, (D, w, gA, gB)
    return h, gA, gB


def blocks(D, w, om):
    """s,t-independent pieces of the 4x4 boundary precision (L0,R0 | L1,R1)."""
    h, gA, gB = geometry(D, w)
    d, kap, bd = collar(w, om)
    sA, cA = segment(gA, om)
    sB, cB = segment(gB, om)
    base = 2 * np.cosh(om) - bd
    # diag before interior elimination: L0 has collar + gap B, R0 collar + gap A,
    # L1 collar + gap A, R1 collar + gap B
    diag = (base - sB, base - sA, base - sA, base - sB)
    return dict(d=d, kap=kap, diag=diag, cA=cA, cB=cB)


def coeffs(d, kap, c):
    """a,b with mu_0=a.(L,R), mu_1=b.(L,R); P=[[d,-c],[-c,d]]."""
    den = d * d - c * c
    a = (kap * d / den, kap * c / den)
    b = (kap * c / den, kap * d / den)
    return a, b


def interior_block(bl, c):
    """2x2 effective precision on (L,R) of one cut after eliminating its interior,
    without the gap terms. Returns (p00,p11,p01)."""
    d, kap = bl['d'], bl['kap']
    den = d * d - c * c
    return (-kap**2 * d / den, -kap**2 * d / den, -kap**2 * c / den)


def boundary_cov(bl, cs, ct):
    """Return C0 (2x2 on L0,R0), C1 (on L1,R1), C01 (rows L0,R0; cols L1,R1)
    as tuples of arrays, via 2x2 Schur complements. Couplings: R0-L1 (gap A),
    R1-L0 (gap B)."""
    q0 = interior_block(bl, cs)
    q1 = interior_block(bl, ct)
    dL0, dR0, dL1, dR1 = bl['diag']
    # B00 on (L0,R0)
    A00 = dL0 + q0[0]; A11 = dR0 + q0[1]; A01 = q0[2]
    # B11 on (L1,R1)
    E00 = dL1 + q1[0]; E11 = dR1 + q1[1]; E01 = q1[2]
    cA, cB = bl['cA'], bl['cB']
    # B01: rows (L0,R0), cols (L1,R1): L0-R1 = -cB, R0-L1 = -cA
    X = np.zeros(np.broadcast(A00, E00).shape + (2, 2))
    Bm = np.empty(X.shape); Bm[..., 0, 0] = A00; Bm[..., 1, 1] = A11; Bm[..., 0, 1] = A01; Bm[..., 1, 0] = A01
    Em = np.empty(X.shape); Em[..., 0, 0] = E00; Em[..., 1, 1] = E11; Em[..., 0, 1] = E01; Em[..., 1, 0] = E01
    F = np.zeros(X.shape); F[..., 0, 1] = -cB; F[..., 1, 0] = -cA
    Full = np.zeros(X.shape[:-2] + (4, 4))
    Full[..., :2, :2] = Bm; Full[..., 2:, 2:] = Em; Full[..., :2, 2:] = F; Full[..., 2:, :2] = np.swapaxes(F, -1, -2)
    C = np.linalg.inv(Full)
    return C[..., :2, :2], C[..., 2:, 2:], C[..., :2, 2:]


def qf(x, C, y):
    return x[0] * (C[..., 0, 0] * y[0] + C[..., 0, 1] * y[1]) + x[1] * (C[..., 1, 0] * y[0] + C[..., 1, 1] * y[1])


def per_mode(D, w, om, s, t):
    """Per-mode Var(q0), Var(q1), Cov(q0,q1) where q_i = product of the two
    conditional means; scores are -2*psi psi so multiply by 4."""
    bl = blocks(D, w, om)
    cs, ct = 1 - 2 * s, 1 - 2 * t
    C0, C1, C01 = boundary_cov(bl, cs, ct)
    a0, b0 = coeffs(bl['d'], bl['kap'], cs)
    a1, b1 = coeffs(bl['d'], bl['kap'], ct)
    v0 = qf(a0, C0, a0) * qf(b0, C0, b0) + qf(a0, C0, b0) ** 2
    v1 = qf(a1, C1, a1) * qf(b1, C1, b1) + qf(a1, C1, b1) ** 2
    cv = qf(a0, C01, a1) * qf(b0, C01, b1) + qf(a0, C01, b1) * qf(b0, C01, a1)
    return v0, v1, cv


# ---------- brute force on the full chain (independent path) ----------
def chain_prec(D, om, s, t):
    h = D // 2
    A = np.diag(np.full(D, 2 * np.cosh(om)))
    for u in range(D):
        v = (u + 1) % D
        hop = 1.0
        if u == 0:
            hop = 1 - 2 * s
        if u == h:
            hop = 1 - 2 * t
        A[u, v] -= hop; A[v, u] -= hop
    return A


def brute(D, w, om, s, t):
    """Var/Cov of conditional means of psi0 psi1 and psi_h psi_{h+1} by direct
    Gaussian conditioning on the exterior, plus the exact Cov of the scores'
    products from the full Green function."""
    h = D // 2
    A = chain_prec(D, om, s, t)
    G = np.linalg.inv(A)
    I0 = [u % D for u in range(-w + 1, w + 1)]
    I1 = [u % D for u in range(h - w + 1, h + w + 1)]
    I = I0 + I1
    E = [u for u in range(D) if u not in I]
    # conditional mean of interior: mu_I = -A_II^{-1} A_IE x_E  (linear map Mmap)
    AII = A[np.ix_(I, I)]; AIE = A[np.ix_(I, E)]
    Mmap = -np.linalg.solve(AII, AIE)
    CE = G[np.ix_(E, E)]
    i0, i1 = I.index(0), I.index(1)
    j0, j1 = I.index(h), I.index((h + 1) % D)
    def var_prod(p, q, r, u):
        # Cov( (Mp.x)(Mq.x), (Mr.x)(Mu.x) ) for x~N(0,CE)
        P, Q, R, U = Mmap[p], Mmap[q], Mmap[r], Mmap[u]
        return (P @ CE @ R) * (Q @ CE @ U) + (P @ CE @ U) * (Q @ CE @ R)
    v0 = var_prod(i0, i1, i0, i1)
    v1 = var_prod(j0, j1, j0, j1)
    cv = var_prod(i0, i1, j0, j1)
    exact = G[0, h] * G[1, (h + 1) % D] + G[0, (h + 1) % D] * G[1, h]
    # which interior-0 coordinates does Mmap use? (locality check)
    used0 = [E[k] for k in np.nonzero(np.abs(Mmap[i0]) + np.abs(Mmap[i1]) > 1e-14)[0]]
    return v0, v1, cv, exact, sorted(used0)
