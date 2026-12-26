#!/usr/bin/env python3
"""GUIDE run (refute only; no proof weight) for row 1995, gap-bntyp-fable, Section 6.

Question: does the collective enhancement of the response that row 1992 found for the worst pair
(pattern a = two flat neighbours in frames that differ by g_x = (-1)^(x_3)) survive when the second
neighbour y_2 is DRAWN from a kernel of the family, as in the hypothesis of Theorem TN, with the pin x
and the slice y still worst case?

Frame: the pin is the flat slice x = h = 1. Cases for theta = beta (x + y_2):
  a   control: y_2 = h^g exactly (pattern a at c = 2 beta; row 1992).
  A0  y = h (same frame), y_2 ~ m_(beta y)                      [free end, n = 1]
  A1  y = h^g,            y_2 ~ m_(beta y) = (m_(beta h))^g      [free end, n = 1]
  A2  y = z = h^g,        y_2 ~ m_(beta (y + z))                 [both-neighbours kernel Q_1^z of Qfam_all]
y_2 is one configuration after ntherm heat-bath sweeps of the stated law (gauge covariance: a sample of
(m_(c h))^g is the g-transform of a sample of m_(c h); g flips the sign of the links of direction 2).
Then m_theta is simulated and a linear link mode z (12-vector at one lattice momentum) is chosen on the
first half of the run and measured on the second half:  V = Var(f_z), D = E|grad f_z|^2, and
    lam_lb = V^2 / D  <=  Lambda(theta),    eps_lb = 4 beta^2 lam_lb.
Because theta is not translation invariant, the mean of the Fourier mode is subtracted at every momentum
(row 1992's script subtracts it at p = 0 only).

CRITERIA (written before the first run):
 T0 control: case a at beta 1.02 on 6^3 must give eps_lb within 4 standard errors of row 1992's
    0.578(5). If not, the modified estimator is wrong and nothing below is used.
 T1 refutation (GUIDE): eps_lb >= 1 by more than 3 standard errors in case A0, A1 or A2 refutes, at GUIDE
    level and for this beta, the scalar typical-second-neighbour hypothesis (Corollary TN-S: the mean of
    Lambda over y_2 is at least the value for one large sample, self-averaging assumed).
 T2 otherwise NOT REFUTED by these modes. This proves nothing: linear Fourier modes only, one or two
    draws of y_2, one torus size, and the matrix hypothesis (TN-a) is a different (entrywise) quantity.
Usage: bntyp_guide.py beta L nsweeps ntherm seed case [case ...]
One thread; numpy only; fixed seeds. Imports the heat bath of ym4d-ec/bn_guide.py (row 1992)."""
import sys, json, time, os, importlib.util, resource
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("bn_guide", os.path.join(here, "..", "ym4d-ec", "bn_guide.py"))
bg = importlib.util.module_from_spec(spec); spec.loader.exec_module(bg)


def masks_for(L):
    xs = np.indices((L, L, L)).sum(axis=0) % 2
    return [xs == 0, xs == 1]


def draw_u(beta, L, c, ntherm, rng):
    """one configuration of m_(c * 1) (uniform field c on the real axis)."""
    th = np.zeros((3, L, L, L, 4)); th[..., 0] = c
    U = rng.normal(size=(L, L, L, 3, 4)); U /= np.sqrt(np.sum(U * U, axis=-1, keepdims=True))
    m = masks_for(L)
    for _ in range(ntherm):
        bg.sweep(U, beta, th, rng, m)
    return U


def theta_for(case, beta, L, ntherm, rng):
    one = np.zeros(4); one[0] = 1.0
    if case == "a":
        y2 = np.zeros((L, L, L, 3, 4)); y2[..., 0] = 1.0; y2[..., 2, :] *= -1.0
    elif case in ("A0", "A1"):
        y2 = draw_u(beta, L, beta, ntherm, rng)
        if case == "A1":
            y2[..., 2, :] *= -1.0
    elif case == "A2":
        y2 = draw_u(beta, L, 2 * beta, ntherm, rng); y2[..., 2, :] *= -1.0
    else:
        raise SystemExit("case must be a, A0, A1 or A2")
    th = beta * (one + y2)                       # (L, L, L, 3, 4)
    return np.moveaxis(th, 3, 0).copy(), y2      # (3, L, L, L, 4)


def run(beta, L, nsweeps, ntherm, th, rng, nseg=8):
    U = rng.normal(size=(L, L, L, 3, 4)); U /= np.sqrt(np.sum(U * U, axis=-1, keepdims=True))
    m = masks_for(L)
    for _ in range(ntherm):
        bg.sweep(U, beta, th, rng, m)
    V = L ** 3; per = nsweeps // nseg; segs = []
    for _ in range(nseg):
        sumC = np.zeros((L, L, L, 12, 12), dtype=complex); sumv = np.zeros((L, L, L, 12), dtype=complex)
        sumS = np.zeros((3, 4, 4)); sumP = 0.0
        for _t in range(per):
            bg.sweep(U, beta, th, rng, m)
            v = np.fft.fftn(U, axes=(0, 1, 2)).reshape(L, L, L, 12)
            sumC += v[..., :, None] * np.conj(v[..., None, :]); sumv += v
            sumS += np.einsum("xyzma,xyzmb->mab", U, U); sumP += bg.plaq_mean(U)
        mv = sumv / per
        C = sumC / (per * V) - mv[..., :, None] * np.conj(mv[..., None, :]) / V
        segs.append((C, sumS / (per * V), mv, sumP / per))
    return segs, U


def select_and_test(segs, L):
    half = len(segs) // 2
    Ctr = np.mean([s[0] for s in segs[:half]], axis=0).reshape(-1, 12, 12)
    Ctr = 0.5 * (Ctr + np.conj(np.swapaxes(Ctr, 1, 2)))
    A = bg.a_matrix(np.mean([s[1] for s in segs[:half]], axis=0))
    ev, evec = np.linalg.eigh(A); Ais = (evec / np.sqrt(ev)) @ evec.T
    wK, vK = np.linalg.eigh(Ctr); iK = int(np.argmax(wK[:, -1])); zK = vK[iK, :, -1]
    wR, vR = np.linalg.eigh(Ais @ Ctr @ Ais); iR = int(np.argmax(wR[:, -1]))
    zR = Ais @ vR[iR, :, -1]; zR = zR / np.linalg.norm(zR)
    out = {}
    for name, (i, z) in dict(K=(iK, zK), R=(iR, zR)).items():
        Vs, Ds, Ls = [], [], []
        for (C, S, mv, P) in segs[half:]:
            Cf = C.reshape(-1, 12, 12)
            num = float(np.real(np.conj(z) @ Cf[i] @ z)); den = float(np.real(np.conj(z) @ bg.a_matrix(S) @ z))
            Vs.append(num); Ds.append(den); Ls.append(num * num / den)
        f = lambda a: (round(float(np.mean(a)), 5), round(float(np.std(a, ddof=1) / np.sqrt(len(a))), 5))
        out[name] = dict(V=f(Vs), D=f(Ds), lam_lb=f(Ls), p=list(map(int, np.unravel_index(i, (L, L, L)))),
                         z_abs=[round(float(abs(x)), 3) for x in z])
    return out


if __name__ == "__main__":
    beta = float(sys.argv[1]); L = int(sys.argv[2]); nsweeps = int(sys.argv[3]); ntherm = int(sys.argv[4])
    seed = int(sys.argv[5])
    for k, case in enumerate(sys.argv[6:]):
        t0 = time.time(); rng = np.random.default_rng(seed + 1000 * k)
        th, y2 = theta_for(case, beta, L, ntherm, rng)
        segs, U = run(beta, L, nsweeps, ntherm, th, rng)
        res = select_and_test(segs, L)
        best = max(res["K"]["lam_lb"][0], res["R"]["lam_lb"][0])
        rec = dict(beta=beta, L=L, case=case, nsweeps=nsweeps, ntherm=ntherm, seed=seed + 1000 * k,
                   mean_y2_dir=[round(float(y2[..., mu, 0].mean()), 4) for mu in range(3)],
                   mean_link_dir=[round(float(np.mean([s[2][0, 0, 0, 4 * mu].real for s in segs])) / L ** 3, 4) for mu in range(3)],
                   plaq=round(float(np.mean([s[3] for s in segs])), 4),
                   modes=res, eps_lb_K=round(4 * beta ** 2 * res["K"]["lam_lb"][0], 4),
                   eps_lb_K_se=round(4 * beta ** 2 * res["K"]["lam_lb"][1], 4),
                   eps_lb_R=round(4 * beta ** 2 * res["R"]["lam_lb"][0], 4),
                   eps_lb_R_se=round(4 * beta ** 2 * res["R"]["lam_lb"][1], 4),
                   seconds=round(time.time() - t0, 1))
        print(json.dumps(rec), flush=True)
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 2 * 2 ** 30, "RSS above 2 GB"
