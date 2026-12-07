"""Genuine rewired 4D graphs, no Fourier, no collar formulas.
Variables: phi[b, x0, x1, x2, x3], b = sheet. Axis 0 is the short axis (period D)."""
import numpy as np, itertools, sys
from numpy.polynomial.legendre import leggauss
import modes


def torus_prec(shape, ma2):
    N = int(np.prod(shape)); idx = np.arange(N).reshape(shape)
    A = np.zeros((N, N)); A[np.diag_indices(N)] = ma2 + 2 * len(shape)
    for mu in range(len(shape)):
        nb = np.roll(idx, -1, axis=mu)
        A[idx.ravel(), nb.ravel()] -= 1; A[nb.ravel(), idx.ravel()] -= 1
    return A


def F(shape, ma2):
    sign, ld = np.linalg.slogdet(torus_prec(shape, ma2)); assert sign > 0
    return -0.5 * ld


def replica_prec(D, Ls, ma2, s, t):
    """Two sheets of a (D,Ls) torus; bonds from layer 0->1 and h->h+1 interpolated."""
    shape = (D,) + tuple(Ls); n = int(np.prod(shape)); h = D // 2
    idx = np.arange(n).reshape(shape)
    A = np.zeros((2 * n, 2 * n)); A[np.diag_indices(2 * n)] = ma2 + 8
    dS = np.zeros_like(A); dT = np.zeros_like(A)
    for b in range(2):
        off = b * n
        for mu in range(4):
            src = idx; dst = np.roll(idx, -1, axis=mu)
            if mu == 0:
                mask = np.ones(shape, bool); mask[0] = False; mask[h] = False
                src = src[mask]; dst = dst[mask]
            A[off + src.ravel(), off + dst.ravel()] -= 1; A[off + dst.ravel(), off + src.ravel()] -= 1
    for (layer, par, dM) in [(0, s, dS), (h, t, dT)]:
        src = idx[layer].ravel(); dst = idx[(layer + 1) % D].ravel()
        for b in range(2):
            for bp in range(2):
                wgt = (1 - par) if b == bp else par
                dw = -1.0 if b == bp else 1.0   # d(weight)/d(par)
                A[b * n + src, bp * n + dst] -= wgt; A[bp * n + dst, b * n + src] -= wgt
                dM[b * n + src, bp * n + dst] -= dw; dM[bp * n + dst, b * n + src] -= dw
    return A, dS, dT, idx, n


def corner_test(D, mr):
    ma2 = (mr / D) ** 2
    out = []
    for j in range(4):
        Ls = [2 * D] * j + [D] * (3 - j)
        Fj = F((D,) + tuple(Ls), ma2); Fj1 = F((2 * D,) + tuple(Ls), ma2)
        cs = []
        for (s, t) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
            A = replica_prec(D, Ls, ma2, s, t)[0]
            sign, ld = np.linalg.slogdet(A); assert sign > 0
            cs.append(-0.5 * ld)
        target = [2 * Fj, Fj1, Fj1, 2 * Fj]
        err = max(abs(a - b) / abs(b) for a, b in zip(cs, target))
        # mode prediction of 2F_j - F_{j+1}
        ks = [np.arange(L) for L in Ls]
        M = ma2 + sum(4 * np.sin(np.pi * k / L) ** 2 for k, L in zip(np.meshgrid(*ks, indexing='ij'), Ls))
        om = modes.omega_of_M(M.ravel())
        pred = np.sum(np.log(1 / np.tanh(D * om / 2)))
        out.append((j, err, 2 * Fj - Fj1, pred))
    return out


def mixed_integral(D, Ls, mr, n=12):
    ma2 = (mr / D) ** 2
    x, wt = leggauss(n); x = (x + 1) / 2; wt = wt / 2
    tot = 0.0
    for si, ws in zip(x, wt):
        for ti, wt_ in zip(x, wt):
            A, dS, dT, _, _ = replica_prec(D, Ls, ma2, si, ti)
            Ai = np.linalg.inv(A)
            tot += ws * wt_ * 0.5 * np.sum((Ai @ dS) * (Ai @ dT).T)
    Fj = F((D,) + tuple(Ls), ma2); Fj1 = F((2 * D,) + tuple(Ls), ma2)
    return tot, 2 * (2 * Fj - Fj1)


def conditional_test(D, Ls, mr, w, s, t):
    ma2 = (mr / D) ** 2; h = D // 2
    A, dS, dT, idx, n = replica_prec(D, Ls, ma2, s, t)
    G = np.linalg.inv(A)
    lay = lambda L: [b * n + v for b in range(2) for v in idx[L % D].ravel()]
    I0 = sum((lay(u) for u in range(-w + 1, w + 1)), [])
    I1 = sum((lay(u) for u in range(h - w + 1, h + w + 1)), [])
    I = I0 + I1; Iset = set(I)
    E = [k for k in range(2 * n) if k not in Iset]
    # score J = x^T Q x with Q = -dS/2 - ... : J0 = d(log weight)/ds = -(1/2) x^T dS x
    Q0 = -0.5 * dS; Q1 = -0.5 * dT
    Mmap = np.zeros((2 * n, len(E)))          # full-coordinate conditional mean map
    Mmap[I] = -np.linalg.solve(A[np.ix_(I, I)], A[np.ix_(I, E)])
    Mmap[E] = np.eye(len(E))
    CE = G[np.ix_(E, E)]
    R0 = Mmap.T @ Q0 @ Mmap; R1 = Mmap.T @ Q1 @ Mmap
    v0 = 2 * np.trace(R0 @ CE @ R0 @ CE); v1 = 2 * np.trace(R1 @ CE @ R1 @ CE)
    cm = 2 * np.trace(R0 @ CE @ R1 @ CE)
    cj = 2 * np.trace(Q0 @ G @ Q1 @ G)
    # which exterior coordinates does m0 depend on?
    used = np.nonzero(np.abs(R0).sum(0) > 1e-12)[0]
    layers_used = sorted({int(np.argwhere(idx == (E[k] % n))[0][0]) for k in used})
    # mode prediction
    ks = np.meshgrid(*[np.arange(L) for L in Ls], indexing='ij')
    M = ma2 + sum(4 * np.sin(np.pi * k / L) ** 2 for k, L in zip(ks, Ls))
    om = modes.omega_of_M(M.ravel())
    p0, p1, pc = modes.per_mode(D, w, om, s, t)
    return dict(v0=v0, v1=v1, covm=cm, covJ=cj, pv0=4 * p0.sum(), pv1=4 * p1.sum(), pcov=4 * pc.sum(),
                layers_used=layers_used, expected=sorted({(-w) % D, (1 + w) % D}))


if __name__ == '__main__':
    np.set_printoptions(precision=6)
    for D, mr in [(3, 1.5), (4, 2.0), (4, 0.7)]:
        for row in corner_test(D, mr):
            print(f"corner D={D} mr={mr} j={row[0]} max rel err={row[1]:.2e}  2F_j-F_j+1={row[2]:.12e} modes={row[3]:.12e}")
    sys.stdout.flush()
    for D, Ls, mr in [(4, (4, 4, 4), 2.0), (3, (3, 6, 6), 1.0), (5, (2, 3, 4), 1.0)]:
        tot, tgt = mixed_integral(D, Ls, mr)
        print(f"mixed integral D={D} Ls={Ls} mr={mr}: quad={tot:.12e} 2(2F-F')={tgt:.12e} ratio={tot/tgt:.10f}")
        sys.stdout.flush()
    for D, Ls, mr, w in [(8, (4, 4, 4), 3.0, 1), (12, (3, 4, 5), 2.0, 1), (16, (2, 3, 3), 4.0, 2)]:
        for (s, t) in [(0.0, 0.0), (0.2, 0.7), (0.5, 0.5), (0.9, 0.05)]:
            r = conditional_test(D, Ls, mr, w, s, t)
            print(f"cond D={D} Ls={Ls} w={w} s,t={s},{t}: CovJ={r['covJ']:.10e} Cov(m0,m1)={r['covm']:.10e} "
                  f"v0={r['v0']:.10e} modes={r['pv0']:.10e} v1={r['v1']:.10e} modes={r['pv1']:.10e} "
                  f"CS ok={abs(r['covJ']) <= np.sqrt(r['v0']*r['v1'])*(1+1e-12)} m0 layers={r['layers_used']} expect {r['expected']}")
            sys.stdout.flush()
