# Guide only (floating point, a toy model, not the gauge law, not a proof step).
# 2D Ising model on (Z/M) x (Z/T), T = 4. Two rows at time distance T/2.
# d_TV between the joint law of the two rows and the law with the second row
# shifted by one site, as the spatial period M grows at fixed T.
import sys, itertools
import numpy as np

def tv_two_rows(M, K):
    n = 1 << M
    idx = np.arange(n)
    S = ((idx[:, None] >> np.arange(M)[None, :]) & 1) * 2.0 - 1.0   # n x M spins
    intra = np.sum(S * np.roll(S, -1, axis=1), axis=1)               # sum_x s_x s_{x+1}
    T = np.exp(K * (S @ S.T) + 0.5 * K * (intra[:, None] + intra[None, :]))
    T2 = T @ T
    del T
    P = T2 * T2.T            # weight of (row0 = a, row2 = b) on the 4-row torus
    del T2
    P /= P.sum()
    # shift second row by one site: b -> sigma b
    shifted = ((idx << 1) & (n - 1)) | (idx >> (M - 1))
    tv = 0.5 * np.abs(P - P[:, shifted]).sum()
    return tv

for K in (0.2, 0.3, 0.6):
    out = []
    for M in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
        out.append((M, tv_two_rows(M, K)))
    print("K =", K, " ".join("M=%d:%.4f" % t for t in out))
    sys.stdout.flush()
