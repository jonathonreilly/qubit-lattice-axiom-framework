"""Optimum over ALL translation-invariant linear response fields of spatial range R
(kernel M(x), N x N complex, supported in the cube |x_i| <= R), Gaussian measure.

Minimise  Phi(M) = sum_k 4 tr[(dK G)^2],  dK = (A0 M + M^dag A0)/2 - A1/2,
i.e. the least-squares problem  || Lop(M) - b ||^2  with
  Lop(M)(k) = 2 * G^{1/2} sym(A0 M(k)) G^{1/2},   b(k) = G^{1/2} A1 G^{1/2}.
Solved with LSMR on the real vector of the kernel entries.
loss_min(R) = (D/n^3) * min Phi  is the least loss of ANY such field (numerical optimum).
"""
import sys, time
import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr
import trial


def run(D, n, Rs, maxiter=4000, tol=1e-10):
    A0, A1, A0raw, A1raw = trial.full_grid(D, n)
    Kn, N = A0.shape[0], A0.shape[1]
    G = np.linalg.inv(A0)
    G[0, 0, :] = 0
    G[0, :, 0] = 0          # the w mode is absent at k = 0
    wv, V = np.linalg.eigh(G)
    wv = np.clip(wv, 0, None)
    Gh = (V * np.sqrt(wv)[:, None, :]) @ np.conj(np.swapaxes(V, 1, 2))
    b = Gh @ A1 @ Gh
    full = np.einsum("kij,kji->", b, b).real
    f = D / n ** 3
    A0G = A0 @ Gh
    for R in Rs:
        mask = trial.cube_mask(n, R)
        idx = np.nonzero(mask.reshape(-1))[0]
        m = len(idx)
        nun = 2 * m * N * N

        def unpack(v):
            Mx = np.zeros((Kn, N, N), complex)
            Mx[idx] = (v[:nun // 2] + 1j * v[nun // 2:]).reshape(m, N, N)
            return np.fft.fftn(Mx.reshape(n, n, n, N, N), axes=(0, 1, 2)).reshape(Kn, N, N)

        def matvec(v):
            Mk = unpack(v)
            T = Gh @ (A0 @ Mk) @ Gh
            Y = T + np.conj(np.swapaxes(T, 1, 2))
            return np.concatenate([Y.real.ravel(), Y.imag.ravel()])

        def rmatvec(y):
            Y = (y[:Kn * N * N] + 1j * y[Kn * N * N:]).reshape(Kn, N, N)
            Yh = Y + np.conj(np.swapaxes(Y, 1, 2))
            Zk = A0G @ Yh @ Gh                      # adjoint of M -> Gh A0 M Gh  (plus Hermitian part)
            Zx = np.fft.ifftn(Zk.reshape(n, n, n, N, N), axes=(0, 1, 2)).reshape(Kn, N, N) * Kn
            z = Zx[idx].ravel()
            return np.concatenate([z.real, z.imag])

        Lop = LinearOperator((2 * Kn * N * N, nun), matvec=matvec, rmatvec=rmatvec, dtype=float)
        rhs = np.concatenate([b.real.ravel(), b.imag.ravel()])
        t0 = time.time()
        sol = lsmr(Lop, rhs, atol=tol, btol=tol, maxiter=maxiter)
        res = matvec(sol[0]) - rhs
        phi = (res ** 2).sum()
        print("D=%d n=%d R=%d: unknowns %d  iters %d  istop %d  least loss over all range-R fields = %.10f   (full variance term %.6f)  [%.0fs]"
              % (D, n, R, nun, sol[2], sol[1], f * phi, f * full, time.time() - t0), flush=True)


if __name__ == "__main__":
    D, n = int(sys.argv[1]), int(sys.argv[2])
    Rs = [int(x) for x in sys.argv[3].split(",")]
    run(D, n, Rs)
