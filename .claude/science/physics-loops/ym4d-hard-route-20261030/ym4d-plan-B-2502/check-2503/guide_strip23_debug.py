# GUIDE ONLY. Same cases and seed as guide_strip23.py; prints each condition separately for every case that fails any.
import numpy as np, math, itertools
rng = np.random.default_rng(250301)
def affinity(p):
    K = np.sqrt(p); Mx = K @ K.T; return float(np.sum(Mx*Mx))
nfail = 0
for (n, w, b) in [(2, 1, 8), (2, 1, 12), (2, 1, 20), (2, 1, 40), (3, 1, 8), (3, 1, 16), (3, 1, 28), (2, 2, 12), (2, 2, 24), (2, 2, 48)]:
    for rep in range(3):
        T = np.eye(n)
        for i in range(n):
            for j in range(i):
                T[i, j] = T[j, i] = rng.uniform(0.05, 0.25)
        lam, vecs = np.linalg.eigh(T); R = T/lam[-1]; v = np.abs(vecs[:, -1])
        P = lambda k: np.linalg.matrix_power(R, k); M = lambda k: float(np.trace(P(k)))
        g = b//2 - 2*w
        paths = list(itertools.product(range(n), repeat=2*w + 1))
        def wpath(p):
            out = 1.0
            for s, t in zip(p[:-1], p[1:]): out *= R[s, t]
            return out
        Rg = P(g)
        J = np.array([[wpath(p0)*Rg[p0[-1], p1[0]]*wpath(p1)*Rg[p1[-1], p0[0]] for p1 in paths] for p0 in paths]); J /= M(b)
        A_S = affinity(J); eD = M(2*b)/M(b)**2
        Qp = np.array([wpath(p)*v[p[0]]*v[p[-1]] for p in paths]); QQ = np.outer(Qp, Qp)
        Kg = Rg/np.outer(v, v); Kh = P(b//2)/np.outer(v, v)
        f = np.array([[Kg[p0[-1], p1[0]]*Kg[p1[-1], p0[0]] for p1 in paths] for p0 in paths])/M(b)
        fp = np.array([[Kh[p0[w], p1[w]]*Kh[p1[w], p0[w]] for p1 in paths] for p0 in paths])/M(b)
        l1 = float(np.sum(np.abs(f - fp)*QQ))
        ph1 = np.array([[Kg[p0[-1], p1[0]] for p1 in paths] for p0 in paths]); ph1p = np.array([[Kh[p0[w], p1[w]] for p1 in paths] for p0 in paths])
        l2sq = float(np.sum((ph1 - ph1p)**2*QQ)); dM = M(b - 4*w) - M(b)
        c1 = A_S <= eD*(1 + 1e-12); c2 = abs(A_S - eD) <= 2*math.sqrt(2*l1); c3 = l1 <= 2*math.sqrt(dM)*math.sqrt(M(b - 4*w))/M(b)*(1 + 1e-9); c4 = abs(l2sq - dM) <= 1e-9*dM
        if not (c1 and c2 and c3 and c4):
            nfail += 1
            print('n=%d w=%d b=%d rep=%d ratio=%.4f | (i) %s (ii) %s (iii) %s (iv) %s | A_S=%.12f eD=%.12f l1=%.3e l2sq=%.9e dM=%.9e rel(iv)=%.2e' % (n, w, b, rep, lam[-2]/lam[-1], c1, c2, c3, c4, A_S, eD, l1, l2sq, dM, abs(l2sq - dM)/dM))
print('cases failing any condition:', nfail, 'of 30')
