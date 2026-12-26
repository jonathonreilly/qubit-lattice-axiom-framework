"""Control 15: invariance of K', F and the affine source A under the five
generators of the 32 signed isometries (reflections of the four axes, swap of
axes 2 and 3), in the midpoint Bloch basis:  M(g k)[g i, g j] = s_i s_j M(k)[i, j],
s_i = -1 when the link is reversed.  This is what makes the 40-orbit reduction
of the column test valid (image trials have the same norms and residuals).
D_0 must be odd under the reflections of axes 0 and 1 and even otherwise.
Criterion (before the run): all deviations below 1e-12."""
import numpy as np
import sys2, blk
S = sys2.System('full', 'c'); lam = 3/128; n = 324
def ops(k):
    K = S.Kmat(k); K1 = S.Kmat(k, (0,)); K2 = S.Kmat(k, (1,))
    F = S.Kmat(k, (0, 0)) + S.Kmat(k, (1, 1)); K12 = S.Kmat(k, (0, 1))
    D0 = -1j*S.Vcal(1, k) + K12
    A0 = -S.Ucal(2, k) + 4*S.Vcal(2, k, (1,)) + S.Kmat(k, (0, 0, 1, 1))
    A = (A0 + A0.conj().T)/2 + 2*lam*(K2 @ D0 @ K1 - K1 @ D0 @ K2)
    return dict(K=K, F=F, A=(A + A.conj().T)/2, D0=D0)
def reflect(a):
    perm = np.zeros(n, dtype=int); sg = np.ones(n)
    for t, (r, mu) in enumerate(blk.ALL_TYPES):
        r2 = list(r); r2[a] = -r2[a]
        if mu == a: r2[a] -= 1; sg[t] = -1
        perm[t] = blk.ALL_INDEX[(blk.split(tuple(r2))[1], mu)]
    return perm, sg, (lambda k: np.array([-k[i] if i == a else k[i] for i in range(4)]))
def swap23():
    perm = np.zeros(n, dtype=int)
    for t, (r, mu) in enumerate(blk.ALL_TYPES):
        perm[t] = blk.ALL_INDEX[((r[0], r[1], r[3], r[2]), {0: 0, 1: 1, 2: 3, 3: 2}[mu])]
    return perm, np.ones(n), (lambda k: np.array([k[0], k[1], k[3], k[2]]))
rng = np.random.default_rng(16)
k = rng.uniform(-np.pi, np.pi, 4)
base = ops(k)
for name, (perm, sg, gk) in [('reflect axis %d' % a, reflect(a)) for a in range(4)] + [('swap axes 2,3', swap23())]:
    img = ops(gk(k))
    out = []
    for q in ('K', 'F', 'A', 'D0'):
        M = img[q][np.ix_(perm, perm)]*np.outer(sg, sg)
        out.append('%s: even %.1e odd %.1e' % (q, np.abs(M - base[q]).max(), np.abs(M + base[q]).max()))
    print(name, ' | '.join(out))
