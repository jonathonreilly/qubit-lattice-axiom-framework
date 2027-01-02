"""Strictly positive two-state transfer, eigenvalues 1,y; x=y^D. Two replicas,
sheet exchange of arrival endpoints at cuts 0 and h. Collar w=floor(D/8).
Exact finite sums over pair states (guides)."""
import numpy as np, sys
from numpy.linalg import matrix_power as mp
from budget import grid_half

def setup(y):
    T = np.array([[(1 + y) / 2, (1 - y) / 2], [(1 - y) / 2, (1 + y) / 2]])
    T2 = np.kron(T, T)                          # pair state index 2*a0+a1
    st = [(a0, a1) for a0 in range(2) for a1 in range(2)]
    J = np.zeros((4, 4))
    for i, (a0, a1) in enumerate(st):
        for k, (b0, b1) in enumerate(st):
            J[i, k] = np.log(T[a0, b1] * T[a1, b0]) - np.log(T[a0, b0] * T[a1, b1])
    return T2, J

def run(D, x, ngrid_lo=1e-6):
    y = x ** (1.0 / D); w = D // 8; h = D // 2
    gA = h - 2 * w - 1; gB = D - h - 2 * w - 1
    T2, J = setup(y)
    S, W = grid_half(ngrid_lo, pts=6)
    Tw = mp(T2, w)
    def cut(s):
        Ws = T2 * np.exp(s * J)
        Nm = Tw @ (Ws * J) @ Tw; Dn = Tw @ Ws @ Tw
        return Ws, Nm, Dn          # interior kernels L->R
    cuts = [cut(s) for s in S]
    TA = mp(T2, gA); TB = mp(T2, gB)
    n = len(S); V0 = np.zeros((n, n)); V1 = np.zeros((n, n)); CV = np.zeros((n, n))
    for i in range(n):
        _, N0, D0 = cuts[i]; m0 = N0 / D0
        for k in range(n):
            _, N1, D1 = cuts[k]; m1 = N1 / D1
            # joint law of (L0,R0,L1,R1): D0[L0,R0] TA[R0,L1] D1[L1,R1] TB[R1,L0]
            P = np.einsum('ab,bc,cd,da->abcd', D0, TA, D1, TB); Z = P.sum(); P /= Z
            M0 = m0[:, :, None, None]; M1 = m1[None, None, :, :]
            e0 = (P * M0).sum(); e1 = (P * M1).sum()
            V0[i, k] = (P * M0 ** 2).sum() - e0 ** 2
            V1[i, k] = (P * M1 ** 2).sum() - e1 ** 2
            CV[i, k] = (P * M0 * M1).sum() - e0 * e1
    U = 0.5 * W @ np.sqrt(np.maximum(V0, 0) * np.maximum(V1, 0)) @ W
    halfcov = 0.5 * W @ CV @ W
    fold = np.log((1 + x) ** 2 / (1 + x * x))
    return U, halfcov, fold, (np.abs(CV) <= np.sqrt(np.maximum(V0, 0) * np.maximum(V1, 0)) * (1 + 1e-9) + 1e-300).all()

if __name__ == '__main__':
    for D in [8, 32, 128]:
        for x in [0.01, 0.1, 0.5, 0.9, 0.99]:
            U, hc, fold, cs = run(D, x)
            print(f"D={D} x={x}: U={U:.6f}  (1/2)intCov(m0,m1)={hc:.6f}  fold={fold:.6f}  ratio U/fold={U/fold:.3f} CS={cs}")
            sys.stdout.flush()
