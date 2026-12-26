# GUIDE ONLY (floating point). Second run of TEST C (chain behind (23)) with toy transfers whose spectral ratio is close to one,
# so that every compared quantity is far above the rounding floor. The first run (guide_recipes.log) had one comparison at the
# rounding floor (M(b-4w) - M(b) below 1e-16), which says nothing either way.
import numpy as np, math, itertools
rng = np.random.default_rng(250301)
def affinity(p):
    K = np.sqrt(p); Mx = K @ K.T; return float(np.sum(Mx*Mx))
print('Expect: (i) A(p_S) <= exp(-D(b)); (ii) |A(p_S) - exp(-D(b))| <= 2 sqrt(2 l1); (iii) l1 <= 2 sqrt(M(b-4w)-M(b)) sqrt(M(b-4w))/M(b);')
print('        (iv) squared L2 difference of one gap factor = M(b-4w) - M(b) (relative error below 1e-9).')
allok = True
for (n, w, b) in [(2, 1, 8), (2, 1, 12), (2, 1, 20), (2, 1, 40), (3, 1, 8), (3, 1, 16), (3, 1, 28), (2, 2, 12), (2, 2, 24), (2, 2, 48)]:
    for rep in range(3):
        T = np.eye(n)
        for i in range(n):
            for j in range(i):
                T[i, j] = T[j, i] = rng.uniform(0.05, 0.25)
        lam, vecs = np.linalg.eigh(T); assert lam[0] > 0
        R = T/lam[-1]; v = np.abs(vecs[:, -1])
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
        ok = (A_S <= eD*(1 + 1e-12)) and (abs(A_S - eD) <= 2*math.sqrt(2*l1)) and (l1 <= 2*math.sqrt(dM)*math.sqrt(M(b - 4*w))/M(b)*(1 + 1e-9)) and (abs(l2sq - dM) <= 1e-9*dM)
        allok &= ok
        if rep == 0:
            print('   n=%d w=%d b=%2d ratio=%.3f : A(p_S)=%.8f exp(-D)=%.8f l1=%.3e L2^2=%.6e dM=%.6e ok=%s' % (n, w, b, lam[-2]/lam[-1], A_S, eD, l1, l2sq, dM, ok))
print('all 30 cases satisfy (i)-(iv):', allok)
