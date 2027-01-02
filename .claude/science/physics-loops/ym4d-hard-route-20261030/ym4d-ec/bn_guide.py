#!/usr/bin/env python3
"""GUIDE run (refute only; not a proof step) for row 1992, gap-ec-fable.

Model: the both-neighbours law of Theorem BN on a 3D periodic lattice,
    m_theta(dw) ~ exp( sum_e <theta_e, w_e> + beta * sum_p Re(w_p) ),  w_e unit quaternions,
with the uniform field theta_e = c * 1 (c <= 2 beta). This is the conditional law of one
time slice (temporal gauge) when both time neighbours are the flat slice, scaled by c/(2 beta).

Test functions: f = sum_e <z_e, w_e>, z_e = z_mu * n_a / sqrt(V) (uniform in space, V = L^3 sites,
sum_mu z_mu^2 = 1, n_a a coordinate axis of R^4).  Then
    Var(f)          = z^T C^a z,   C^a_{mu nu} = Cov(M[mu,a], M[nu,a]) / V,   M[mu,a] = sum_x w_{x,mu,a}
    E|grad f|^2     = sum_mu z_mu^2 (1 - E[Q[mu,a]]/V),   Q[mu,a] = sum_x w_{x,mu,a}^2.
Since K >= Var(f) and Gamma <= E|grad f|^2 / Var(f) for every theta and f:
    eps = 4 beta^2 K / Gamma >= 4 beta^2 * max Var(f) * max ( Var(f') / E|grad f'|^2 ).

CRITERIA (written before the first run):
 C0 control: at c = 0, Var(f) = 1/4 and E|grad f|^2 = 3/4 exactly (Elitzur). A deviation of more
    than 4 standard errors means the code is wrong and nothing below is used.
 C1 refutation (GUIDE): if eps_test := 4 beta^2 Kmax * Rmax >= 1 by more than 3 standard errors on the
    largest lattice run, with Kmax = max over (c, a, z) of Var(f) and Rmax = max of Var(f)/E|grad f|^2,
    then hypothesis (BN) of Theorem BN is refuted at GUIDE level at this beta.
 C2 otherwise: NOT REFUTED by these test functions. This proves nothing.

REVISION before the production runs (after a 4^3 smoke test, kept in bn_guide_smoke.out): the top
eigenvalue of a sampled 3 x 3 matrix is biased upward, and the test functions were only uniform in
space. The production analysis is momentum resolved: for every lattice momentum p the 12 x 12
Hermitian matrix C(p) = E[v(p) v(p)^*]/V, v(p) = sum_x e^(-i p x) w_x (12 = 3 directions x 4
components; the mean is subtracted at p = 0), and S = E[w w^T] per direction (4 x 4). For a mode z
(12-vector at momentum p, norm 1): Var(f) = z^* C(p) z and E|grad f|^2 = z^* (1 - S) z.
  Kmax = max_p top eigenvalue of C(p);  Rmax = max_p top eigenvalue of (1-S)^(-1/2) C(p) (1-S)^(-1/2).
Both maxima are biased upward by sampling noise. The bias is calibrated by the c = 0 run, where
C(p) = 1/4 and S = 1/4 exactly (Elitzur), so Kmax = 1/4 and Rmax = 1/3 exactly. The criteria C0-C2
are unchanged, with C0 read on the unbiased averages (mean diagonal of C, S) and the c = 0 values of
Kmax, Rmax reported as the size of the bias.
SECOND REVISION (after a 6^3 timing run with 100 sweeps per segment gave Kmax = 0.49 at c = 0, pure
bias): the run is cut in 8 segments. The modes (p_K, z_K) and (p_R, z_R) are chosen on the first 4
segments (training). Their variance and gradient energy are then measured on each of the last 4
segments (test). For a mode fixed in advance these are unbiased, so K_sel and R_sel are unbiased
lower bounds for K and 1/Gamma at this field, with the standard error over the 4 test segments.
C1 is read on eps_sel = 4 beta^2 max(K_sel) max(R_sel).
Field patterns: u: theta = c * 1 on all links. a: theta = c * 1 on directions 0, 1 and 0 on
direction 2. f: theta = c * (i, j, k) on directions (0, 1, 2); the field configuration itself has
every plaquette equal to -1, so the field and the plaquette term are fully frustrated.

Usage: bn_guide.py beta L nsweeps ntherm seed pattern c1 c2 ...
One thread; numpy only; fixed seeds.
"""
import sys, json, time
import numpy as np


def qmul(p, q):
    a1, v1 = p[..., :1], p[..., 1:]
    a2, v2 = q[..., :1], q[..., 1:]
    a = a1 * a2 - np.sum(v1 * v2, axis=-1, keepdims=True)
    v = a1 * v2 + a2 * v1 + np.cross(v1, v2)
    return np.concatenate([a, v], axis=-1)


def qconj(p):
    out = p.copy()
    out[..., 1:] *= -1.0
    return out


def sh(A, nu, s):
    """A(x + s e_nu)."""
    return np.roll(A, -s, axis=nu)


def local_field(U, mu, beta, th):
    """F with conditional density of w = U[...,mu,:] proportional to exp(<F, w>)."""
    Um = U[..., mu, :]
    F = np.zeros_like(Um)
    for nu in range(3):
        if nu == mu:
            continue
        Un = U[..., nu, :]
        # forward staple: U_nu(x) U_mu(x+nu) conj(U_nu(x+mu))
        F += qmul(qmul(Un, sh(Um, nu, 1)), qconj(sh(Un, mu, 1)))
        # backward staple: conj(U_nu(x-nu)) U_mu(x-nu) U_nu(x-nu+mu)
        Unb = sh(Un, nu, -1)
        F += qmul(qmul(qconj(Unb), sh(Um, nu, -1)), sh(Unb, mu, 1))
    F *= beta
    F += th[mu]
    return F


def sample_vmf(F, rng):
    """Sample unit quaternions with density exp(<F, w>) on S^3, one per row of F (n, 4)."""
    n = F.shape[0]
    kap = np.sqrt(np.sum(F * F, axis=1))
    x = np.empty(n)
    todo = np.arange(n)
    while todo.size:
        k = kap[todo]
        r = rng.random(todo.size)
        small = k < 1e-9
        ks = np.where(small, 1.0, k)
        xx = 1.0 + np.log(r + (1.0 - r) * np.exp(-2.0 * ks)) / ks
        xx = np.where(small, 2.0 * r - 1.0, xx)
        xx = np.clip(xx, -1.0, 1.0)
        u = rng.random(todo.size)
        acc = u * u <= 1.0 - xx * xx
        x[todo[acc]] = xx[acc]
        todo = todo[~acc]
    v = rng.normal(size=(n, 3))
    v /= np.sqrt(np.sum(v * v, axis=1, keepdims=True))
    w = np.empty((n, 4))
    w[:, 0] = x
    w[:, 1:] = np.sqrt(np.maximum(0.0, 1.0 - x * x))[:, None] * v
    # rotate the pole (1,0,0,0) to F/|F|; for |F| = 0 any direction is right
    Fh = np.where(kap[:, None] > 1e-12, F / np.maximum(kap, 1e-300)[:, None], np.array([1.0, 0, 0, 0]))
    return qmul(w, Fh)


def sweep(U, beta, th, rng, masks):
    for mu in range(3):
        for m in masks:
            F = local_field(U, mu, beta, th)
            new = sample_vmf(F[m], rng)
            Um = U[..., mu, :]
            Um[m] = new


def plaq_mean(U):
    tot = 0.0
    for mu in range(3):
        for nu in range(mu + 1, 3):
            Um, Un = U[..., mu, :], U[..., nu, :]
            P = qmul(qmul(Um, sh(Un, mu, 1)), qmul(qconj(sh(Um, nu, 1)), qconj(Un)))
            tot += P[..., 0].mean()
    return tot / 3.0


def field(pattern, c):
    th = np.zeros((3, 4))
    if pattern == "u":
        th[:, 0] = c
    elif pattern == "a":
        th[0, 0] = c; th[1, 0] = c
    elif pattern == "f":
        th[0, 1] = c; th[1, 2] = c; th[2, 3] = c
    else:
        raise SystemExit("pattern must be u, a or f")
    return th


def run(beta, L, nsweeps, ntherm, seed, pattern, c, nseg=8):
    rng = np.random.default_rng(seed)
    th = field(pattern, c)
    U = rng.normal(size=(L, L, L, 3, 4))
    U /= np.sqrt(np.sum(U * U, axis=-1, keepdims=True))
    xs = np.indices((L, L, L)).sum(axis=0) % 2
    masks = [xs == 0, xs == 1]
    for _ in range(ntherm):
        sweep(U, beta, th, rng, masks)
    V = L ** 3
    per = nsweeps // nseg
    segs = []
    ser = np.empty(nsweeps)
    for sgi in range(nseg):
        sumC = np.zeros((L, L, L, 12, 12), dtype=complex)
        sumv = np.zeros(12)
        sumS = np.zeros((3, 4, 4))
        sumP = 0.0
        for t in range(per):
            sweep(U, beta, th, rng, masks)
            v = np.fft.fftn(U, axes=(0, 1, 2)).reshape(L, L, L, 12)
            sumC += v[..., :, None] * np.conj(v[..., None, :])
            sumv += v[0, 0, 0].real
            sumS += np.einsum("xyzma,xyzmb->mab", U, U)
            sumP += plaq_mean(U)
            ser[sgi * per + t] = v[0, 0, 0].real.sum()
        C = sumC / (per * V)
        mv = sumv / per
        C[0, 0, 0] -= np.outer(mv, mv) / V
        S = sumS / (per * V)
        segs.append((C, S, mv / V, sumP / per))
    return segs, ser


def analyse_seg(C, S, L):
    A = np.zeros((12, 12))
    for mu in range(3):
        A[4 * mu:4 * mu + 4, 4 * mu:4 * mu + 4] = np.eye(4) - S[mu]
    ev, evec = np.linalg.eigh(A)
    Ais = (evec / np.sqrt(ev)) @ evec.T
    Cf = C.reshape(-1, 12, 12)
    Cf = 0.5 * (Cf + np.conj(np.swapaxes(Cf, 1, 2)))
    lamK = np.linalg.eigvalsh(Cf)[:, -1]
    lamR = np.linalg.eigvalsh(Ais @ Cf @ Ais)[:, -1]
    iK, iR = int(np.argmax(lamK)), int(np.argmax(lamR))
    diagC = float(np.mean(np.real(np.einsum("paa->pa", Cf))))
    return dict(Kmax=float(lamK[iK]), pK=list(map(int, np.unravel_index(iK, (L, L, L)))),
                Rmax=float(lamR[iR]), pR=list(map(int, np.unravel_index(iR, (L, L, L)))),
                K0=float(lamK[0]), R0=float(lamR[0]), diagC=diagC,
                diagS=float(np.mean([np.trace(S[m]) / 4 for m in range(3)])),
                Dmin=float(ev[0]))


def tau_int(x):
    x = x - x.mean()
    n = len(x)
    v = float(np.mean(x * x))
    if v == 0:
        return 0.5
    tau = 0.5
    for t in range(1, min(n // 4, 2000)):
        rho = float(np.mean(x[:-t] * x[t:])) / v
        tau += rho
        if t >= 6 * tau:
            break
    return tau


def a_matrix(S):
    A = np.zeros((12, 12))
    for mu in range(3):
        A[4 * mu:4 * mu + 4, 4 * mu:4 * mu + 4] = np.eye(4) - S[mu]
    return A


def select_and_test(segs, L):
    half = len(segs) // 2
    Ctr = np.mean([sg[0] for sg in segs[:half]], axis=0).reshape(-1, 12, 12)
    Str = np.mean([sg[1] for sg in segs[:half]], axis=0)
    Ctr = 0.5 * (Ctr + np.conj(np.swapaxes(Ctr, 1, 2)))
    A = a_matrix(Str)
    ev, evec = np.linalg.eigh(A)
    Ais = (evec / np.sqrt(ev)) @ evec.T
    wK, vK = np.linalg.eigh(Ctr)
    iK = int(np.argmax(wK[:, -1])); zK = vK[iK, :, -1]
    wR, vR = np.linalg.eigh(Ais @ Ctr @ Ais)
    iR = int(np.argmax(wR[:, -1])); zR = Ais @ vR[iR, :, -1]; zR = zR / np.linalg.norm(zR)
    Ks, Rs, Ds = [], [], []
    for (C, S, mv, P) in segs[half:]:
        Cf = C.reshape(-1, 12, 12)
        At = a_matrix(S)
        Ks.append(float(np.real(np.conj(zK) @ Cf[iK] @ zK)))
        num = float(np.real(np.conj(zR) @ Cf[iR] @ zR)); den = float(np.real(np.conj(zR) @ At @ zR))
        Rs.append(num / den); Ds.append(den)
    f = lambda a: (round(float(np.mean(a)), 5), round(float(np.std(a, ddof=1) / np.sqrt(len(a))), 5))
    return dict(K_sel=f(Ks), R_sel=f(Rs), D_sel=f(Ds), Ktrain=round(float(wK[iK, -1]), 5), Rtrain=round(float(wR[iR, -1]), 5),
                pK=list(map(int, np.unravel_index(iK, (L, L, L)))), pR=list(map(int, np.unravel_index(iR, (L, L, L)))),
                zK_abs=[round(float(abs(x)), 3) for x in zK], zR_abs=[round(float(abs(x)), 3) for x in zR])


if __name__ == "__main__":
    beta = float(sys.argv[1]); L = int(sys.argv[2]); nsweeps = int(sys.argv[3]); ntherm = int(sys.argv[4])
    seed = int(sys.argv[5]); pattern = sys.argv[6]; cs = [float(a) for a in sys.argv[7:]]
    for i, c in enumerate(cs):
        t0 = time.time()
        segs, ser = run(beta, L, nsweeps, ntherm, seed + 1000 * i, pattern, c)
        rs = [analyse_seg(C, S, L) for (C, S, mv, P) in segs]
        rec = dict(beta=beta, L=L, pattern=pattern, c=c, nsweeps=nsweeps, ntherm=ntherm, seed=seed + 1000 * i,
                   plaq=round(float(np.mean([sg[3] for sg in segs])), 5),
                   mean_w=[round(float(x), 4) for x in np.mean([sg[2] for sg in segs], axis=0)],
                   tau_k0=round(tau_int(ser), 2), seconds=round(time.time() - t0, 1))
        for key in ("K0", "R0", "diagC", "diagS", "Dmin"):
            vals = np.array([r[key] for r in rs])
            rec[key] = (round(float(vals.mean()), 5), round(float(vals.std(ddof=1) / np.sqrt(len(vals))), 5))
        rec.update(select_and_test(segs, L))
        rec["eps_sel_same_field"] = round(4 * beta * beta * rec["K_sel"][0] * rec["R_sel"][0], 4)
        print(json.dumps(rec), flush=True)
