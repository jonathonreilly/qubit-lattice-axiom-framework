"""Row 2323 scalar diagnostic for the two-cut replica extension.

Written independently of row 2320's scripts (not opened).  Floating point:
a guide to signs and normalization only, never a proof step.

Geometry: two copies of a 4D periodic box with sides n = (n0, n1, n2, n3).
Cuts lie in direction `cd` (a short side of even length L = n[cd]).
Cut 1 = bonds from layer L-1 to layer 0.  Cut 2 = bonds from layer L/2-1 to L/2.
A swap at a cut sends a bond starting in copy a to copy 1-a.
"""
import itertools
import math
import sys

import numpy as np
from scipy.sparse.csgraph import connected_components

TOL = 1e-9


def lap_int(n, cd, s1, s2):
    """Integer Laplacian (no mass) of two copies with swaps s1, s2 in {0,1}."""
    V = int(np.prod(n))
    N = 2 * V
    strides = [int(np.prod(n[i + 1:])) for i in range(4)]
    Lc = n[cd]
    A = np.zeros((N, N), dtype=np.int16)
    for a in range(2):
        for x in itertools.product(*[range(k) for k in n]):
            ix = a * V + sum(x[i] * strides[i] for i in range(4))
            for i in range(4):
                y = list(x)
                y[i] = (y[i] + 1) % n[i]
                b = a
                if i == cd:
                    if x[i] == Lc - 1 and s1:
                        b = 1 - a
                    if x[i] == Lc // 2 - 1 and s2:
                        b = 1 - a
                iy = b * V + sum(y[k] * strides[k] for k in range(4))
                A[ix, ix] += 1
                A[iy, iy] += 1
                A[ix, iy] -= 1
                A[iy, ix] -= 1
    return A


def fourier_eigs(n, m2):
    ks = [2 - 2 * np.cos(2 * np.pi * np.arange(k) / k) for k in n]
    g = np.zeros([len(k) for k in ks]) + m2
    for i, k in enumerate(ks):
        shape = [1, 1, 1, 1]
        shape[i] = len(k)
        g = g + k.reshape(shape)
    return np.sort(g.ravel())


def logdet_pos(ev):
    return float(np.sum(np.log(ev)))


def ncomp(Aint):
    adj = (Aint != 0).astype(int)
    np.fill_diagonal(adj, 0)
    return connected_components(adj, directed=False)[0]


def report(tag, val):
    print(f"{tag}: {val}")
    sys.stdout.flush()


def corners(n, cd, m2, grid):
    V = int(np.prod(n))
    L = n[cd]
    Lint = {(i, j): lap_int(n, cd, i, j) for i in (0, 1) for j in (0, 1)}
    # R2: exact additivity
    mixed = Lint[1, 1].astype(np.int32) - Lint[1, 0] - Lint[0, 1] + Lint[0, 0]
    report(f"[n={n} cd={cd}] R2 max|L11-L10-L01+L00| (exact int)", int(np.abs(mixed).max()))
    H = {k: v.astype(float) + m2 * np.eye(2 * V) for k, v in Lint.items()}
    ev = {k: np.linalg.eigvalsh(v) for k, v in H.items()}
    single = fourier_eigs(n, m2)
    nd = list(n)
    nd[cd] = 2 * L
    doubled = fourier_eigs(nd, m2)
    two = np.sort(np.concatenate([single, single]))
    r1 = max(np.abs(ev[0, 0] - two).max(), np.abs(ev[1, 1] - two).max(),
             np.abs(ev[1, 0] - doubled).max(), np.abs(ev[0, 1] - doubled).max())
    report(f"[n={n}] R1 max spectral mismatch vs Fourier (two copies / doubled)", f"{r1:.3e}")
    comps = {k: ncomp(v) for k, v in Lint.items()}
    report(f"[n={n}] connected components (00,10,01,11)", (comps[0, 0], comps[1, 0], comps[0, 1], comps[1, 1]))
    out = {}
    if m2 > 0:
        ld = {k: logdet_pos(v) for k, v in ev.items()}
        M = ld[1, 1] - ld[1, 0] - ld[0, 1] + ld[0, 0]
        Mf = 4 * logdet_pos(single) - 2 * logdet_pos(doubled)
        report(f"[n={n}] R5 mixed logdet direct M", f"{M:.12f}")
        report(f"[n={n}] R5 mixed logdet Fourier 4ld(B)-2ld(2B)", f"{Mf:.12f}")
        X = H[1, 0] - H[0, 0]
        Y = H[0, 1] - H[0, 0]
        # Gauss-Legendre quadrature of d_s d_t log det = -tr(H^-1 X H^-1 Y)
        xs, ws = np.polynomial.legendre.leggauss(6 if 2 * V <= 1024 else 0) if 2 * V <= 1024 else (np.array([]), np.array([]))
        xs = (xs + 1) / 2
        ws = ws / 2
        q = 0.0
        for si, wi in zip(xs, ws):
            for tj, wj in zip(xs, ws):
                Hst = H[0, 0] + si * X + tj * Y
                Hi = np.linalg.inv(Hst)
                q += wi * wj * (-np.trace(Hi @ X @ Hi @ Y))
        report(f"[n={n}] R5 quadrature of -intint tr(H^-1 X H^-1 Y)", f"{q:.12f}" if len(xs) else "skipped (size)")
        # R3 floor on the grid
        lo, hi = np.inf, -np.inf
        for s in np.linspace(0, 1, grid):
            for t in np.linspace(0, 1, grid):
                Hst = ((1 - s) * (1 - t) * H[0, 0] + s * (1 - t) * H[1, 0]
                       + (1 - s) * t * H[0, 1] + s * t * H[1, 1])
                e = np.linalg.eigvalsh(Hst)
                lo, hi = min(lo, e[0]), max(hi, e[-1])
        report(f"[n={n}] R3 min/max eigenvalue over {grid}x{grid} grid (floor m2={m2}, ceiling m2+16)",
               f"{lo:.12f} / {hi:.12f}")
        # R7 multipliers on the log integral I = -(1/2) ld
        c = 1.7
        I = {k: -0.5 * v for k, v in ld.items()}
        Mi = I[1, 1] - I[1, 0] - I[0, 1] + I[0, 0]
        dI = I[1, 0] - I[0, 0]
        Is = {k: v + 2 * V * math.log(c) for k, v in I.items()}
        It = {k: v + comps[k] * math.log(c) for k, v in I.items()}
        mix = lambda J: J[1, 1] - J[1, 0] - J[0, 1] + J[0, 0]
        report(f"[n={n}] R7 per-site c=1.7: shift of mixed / directional",
               f"{mix(Is) - Mi:.3e} / {(Is[1, 0] - Is[0, 0]) - dI:.3e}")
        report(f"[n={n}] R7 per-torus c=1.7: shift of mixed / directional (expect {2*math.log(c):.12f} / {-math.log(c):.12f})",
               f"{mix(It) - Mi:.12f} / {(It[1, 0] - It[0, 0]) - dI:.12f}")
        out = dict(M=M, Xn=np.linalg.norm(X, 2), Yn=np.linalg.norm(Y, 2),
                   S1=int(np.count_nonzero(np.abs(X).sum(1))), S2=int(np.count_nonzero(np.abs(Y).sum(1))))
    else:
        nul = {k: int(np.sum(np.abs(v) < 1e-8)) for k, v in ev.items()}
        report(f"[n={n}] R4 massless corner nullities (00,10,01,11)", (nul[0, 0], nul[1, 0], nul[0, 1], nul[1, 1]))
        inter = []
        for s, t in [(0.5, 0.0), (0.0, 0.5), (0.5, 0.5), (0.25, 0.75), (1.0, 0.5)]:
            Hst = ((1 - s) * (1 - t) * H[0, 0] + s * (1 - t) * H[1, 0]
                   + (1 - s) * t * H[0, 1] + s * t * H[1, 1])
            e = np.linalg.eigvalsh(Hst)
            inter.append(((s, t), int(np.sum(np.abs(e) < 1e-8)), float(e[np.abs(e) >= 1e-8][0])))
        report(f"[n={n}] R4 interior (s,t), nullity, first positive eigenvalue", inter)
        # mean-zero measure: I = -(1/2) log det' ; pinning: minor removing one site per component
        ldp = {k: logdet_pos(v[np.abs(v) >= 1e-8]) for k, v in ev.items()}
        Imz = {k: -0.5 * v for k, v in ldp.items()}
        Ipin = {}
        for k, Hk in H.items():
            adj = (Lint[k] != 0).astype(int)
            np.fill_diagonal(adj, 0)
            nc, lab = connected_components(adj, directed=False)
            keep = np.ones(2 * V, bool)
            for cc in range(nc):
                keep[np.where(lab == cc)[0][0]] = False
            minor = Hk[np.ix_(keep, keep)]
            Lc = np.linalg.cholesky(minor)
            Ipin[k] = -float(np.sum(np.log(np.diag(Lc))))
            sizes = [int(np.sum(lab == cc)) for cc in range(nc)]
            pred = Imz[k] + 0.5 * sum(math.log(sz) for sz in sizes)
            report(f"[n={n}] R8 corner {k}: pinned I, mean-zero I + (1/2)sum log V_comp, components sizes",
                   f"{Ipin[k]:.12f}, {pred:.12f}, {sizes}")
        mix = lambda J: J[1, 1] - J[1, 0] - J[0, 1] + J[0, 0]
        report(f"[n={n}] R8 mixed (pin) - mixed (mean-zero), expected log(V/2)={math.log(V/2):.12f}",
               f"{mix(Ipin) - mix(Imz):.12f}")
        report(f"[n={n}] massless mixed log integral, mean-zero measure", f"{mix(Imz):.12f}")
    return out


def decay(trans, m2, Ls):
    mu, Lam = m2, m2 + 16.0
    qq = 1 - mu / Lam
    for L in Ls:
        n = [L] + [trans] * 3
        nd = [2 * L] + [trans] * 3
        M = 4 * logdet_pos(fourier_eigs(n, m2)) - 2 * logdet_pos(fourier_eigs(nd, m2))
        S = 2 * 2 * trans ** 3          # copies x layers x transverse sites
        kd = L // 2 - 1                 # circle distance between the two cut neighbourhoods
        bound = (Lam - mu) ** 2 * S * S * qq ** (2 * kd) / mu ** 2
        report(f"[decay trans={trans} m2={m2} L={L}] M (Fourier), |M|, walk bound, ok",
               f"{M:.6e}, {abs(M):.6e}, {bound:.6e}, {abs(M) <= bound}")


if __name__ == "__main__":
    np.set_printoptions(linewidth=200)
    # cubic box L^4 and the B_j shapes (j long sides 2l, cut in a short direction = axis 3)
    l = 4
    for j, grid in [(0, 5), (1, 5), (2, 3), (3, 3)]:
        n = [2 * l] * j + [l] * (4 - j)
        corners(n, 3, 1.0, grid)
    corners([l] * 4, 3, 0.0, 0)
    corners([2 * l, l, l, l], 3, 0.0, 0)
    for m2 in (1.0, 0.25):
        decay(3, m2, [4, 8, 12, 16, 24, 32, 48])
