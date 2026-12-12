"""One-loop Hessian H_1(p) on the tree slice with the exact minimizing lift.
H_1(p) = 1/2 <tr C U> - 1/2 <tr C V^dag C(k+p) V>, k on a uniform grid.
Returns neutral and charged parts separately.  Guide only (floats)."""
import itertools, time, sys
import numpy as np
import bloch
from blk import NF

Kst = bloch.build_K()
E0 = np.array([1.0, 0, 0, 0])


def lift(p):
    K = Kst.at(p * E0)
    return np.linalg.solve(K, bloch.Qstar(p))


def grid(Ls, shift=(0, 0, 0, 0)):
    axes = [2 * np.pi * (np.arange(L) + s) / L for L, s in zip(Ls, shift)]
    for k in itertools.product(*axes):
        yield np.array(k)


def H1(p, Ls, verbose=False, wave_fn=None, matched=False, shift=(0, 0, 0, 0)):
    alpha = lift(p)
    Vst, Ust = bloch.build_vertices(alpha, p, wave_fn=wave_fn, matched=matched)
    acc = np.zeros(6)
    n = 0
    t0 = time.time()
    for k in grid(Ls, shift):
        C = np.linalg.inv(Kst.at(k))
        Cp = np.linalg.inv(Kst.at(k + p * E0))
        V = Vst.at(k).reshape(NF, 3, NF, 3)
        U = Ust.at(k).reshape(NF, 3, NF, 3)
        tUn = np.trace(C @ U[:, 0, :, 0]).real
        V00 = V[:, 0, :, 0]
        tVn = np.trace(C @ V00.conj().T @ Cp @ V00).real
        tUc = 0.0
        tVc = 0.0
        for c in (1, 2):
            tUc += np.trace(C @ U[:, c, :, c]).real
            for c2 in (1, 2):
                Vb = V[:, c, :, c2]
                tVc += np.trace(C @ Vb.conj().T @ Cp @ Vb).real
        mix = max(np.abs(V[:, 0, :, 1]).max(), np.abs(V[:, 0, :, 2]).max(),
                  np.abs(U[:, 0, :, 1]).max(), np.abs(U[:, 0, :, 2]).max())
        acc += np.array([tUn, tVn, tUc, tVc, mix, 0.0])
        n += 1
    acc /= n
    out = dict(p=p, Ls=tuple(Ls), tUn=acc[0], tVn=acc[1], tUc=acc[2], tVc=acc[3],
               Hn=0.5 * (acc[0] - acc[1]), Hc=0.5 * (acc[2] - acc[3]), mix=acc[4],
               secs=time.time() - t0)
    if verbose:
        print(out, flush=True)
    return out


if __name__ == '__main__':
    L = int(sys.argv[1])
    ps = [float(x) for x in sys.argv[2:]]
    base = H1(0.0, [L] * 4, verbose=True)
    for p in ps:
        r = H1(p, [L] * 4, verbose=True)
        w = 4 * np.sin(p / 2) ** 2
        print('L', L, 'p', p, 'J_par(p) =', (r['Hn'] - base['Hn']) / w,
              'J_perp(p) =', (r['Hc'] - base['Hc']) / w,
              'J(p) =', (r['Hn'] + r['Hc'] - base['Hn'] - base['Hc']) / w, flush=True)
