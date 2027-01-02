# Guide only: largest observed (sqrt V - sqrt Vpi)/sqrt W on random positive kernels.
import numpy as np
rng = np.random.default_rng(7)
best = 0
for trial in range(4000):
    n = int(rng.integers(4, 16)); h = int(rng.integers(1, 4)); D = 2*h
    A = rng.random((n, n))**int(rng.integers(1, 12)); A = (A + A.T)/2; T = A @ A
    T /= np.linalg.eigvalsh(T).max()
    Kh = np.linalg.matrix_power(T, h); KD = np.linalg.matrix_power(T, D); Z = np.trace(KD)
    g = np.sqrt(np.diag(KD)); p = g**2/Z; v = Kh/g[:, None]; Ev = p @ v; V = 1 - Ev @ Ev
    B = rng.integers(0, int(rng.integers(1, n)), size=n); bins = np.unique(B)
    W = sum((p[B==b]*((v[B==b] - (p[B==b]@v[B==b])/p[B==b].sum())**2).sum(1)).sum() for b in bins)
    P = Kh**2/Z
    pi = np.array([[P[np.ix_(B==b, B==c)].sum() for c in bins] for b in bins])
    piX = pi.sum(1); Vpi = 1 - ((piX @ np.sqrt(pi/piX[:, None]))**2).sum()
    if W > 1e-12:
        best = max(best, (np.sqrt(V) - np.sqrt(max(Vpi, 0)))/np.sqrt(W))
print('max observed (sqrtV - sqrtVpi)/sqrtW =', best)
