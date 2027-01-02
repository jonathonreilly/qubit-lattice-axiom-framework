# The six double-precision exceedances of b <= ||C v||^2 printed by g2_debug.py (grid scan), recomputed with
# mpmath at 80 digits. Same random stream as g2_debug.py, so the same six instances. U is symmetrized exactly
# before the 80-digit computation, so the instance satisfies the hypotheses exactly (symmetric, positive definite).
# Failure criterion (fixed before the run): any of the six has b - B > 0 or F - S/Y > 0 at 80 digits.
import numpy as np, mpmath as mp
exec(open('g2_bounds.py').read().split("stats = dict")[0])
rng = np.random.default_rng(25520)
def Cn(Hl, k, w): return (np.abs(Hl @ k) ** 2 * w).sum()
def hp(U, Gs, n, tail, L, c, ell, digits=80):
    mp.mp.dps = digits
    m = U.shape[0]
    Um = mp.matrix(U.tolist()); Um = (Um + Um.T) / 2
    def mpw(M, e):
        R = mp.eye(m)
        for _ in range(e): R = R * M
        return R
    k = mpw(Um, n); Bp = mpw(Um, L + n); Bm = mpw(Um, L - n)
    lam, Q = mp.eigsy(Um)
    assert min(lam) > 0
    def cm(G):
        return mp.matrix([[mp.mpc(complex(G[i, j]).real, complex(G[i, j]).imag) for j in range(m)] for i in range(m)])
    # the insertion matrices G were built in double precision as products of (q o U); they are taken as exact
    As = [k * cm(G) * mpw(Um, tail) for G in Gs]
    ZY = sum(abs(A[i, j]) ** 2 for A in As for i in range(m) for j in range(m))
    a0 = [A / mp.sqrt(ZY) for A in As]
    def fmat(f):
        D = mp.zeros(m)
        for i in range(m): D[i, i] = f(lam[i] ** n)
        return Q * D * Q.T
    g = lambda u: min(mp.mpf(1), mp.mpf(c) / u)
    w = lambda u: min(mp.mpf(1), u / mp.mpf(c))
    gM = fmat(g); g2M = fmat(lambda u: g(u) ** 2); wM = fmat(w); w2M = fmat(lambda u: w(u) ** 2)
    def mom(F):
        t = mp.mpf(0)
        for a in a0:
            aF = a * F
            t += sum((mp.conj(a[i, j]) * aF[i, j]).real for i in range(m) for j in range(m))
        return t
    mg, mg2, mw, mw2 = mom(gM), mom(g2M), mom(wM), mom(w2M)
    Jl = mp.mpf(0); B = mp.mpf(0); S = mp.mpf(0)
    for a in a0:
        vg = a * gM * k; ak = a * k
        for i in range(m):
            for j in range(m):
                hc = mp.mpf(c) ** 2 * Bm[i, j] / Bp[i, j]
                Jl += mp.mpf(ell) / (mp.mpf(ell) + hc) * abs(a[i, j]) ** 2
                B += abs(vg[i, j]) ** 2 * Bm[i, j] / Bp[i, j]
                S += abs(ak[i, j]) ** 2 * Bm[i, j] / Bp[i, j]
    B = B / mg2
    p = mg ** 2 / mg2
    b = mp.mpf(ell) / mg2 * max(mw ** 2 / Jl - mw2, 0)
    bc = min(b, 1)
    F = max(mp.sqrt(p * bc) - mp.sqrt(max((1 - p) * (1 - bc), 0)), 0) ** 2
    return float(b - B), float(F - S), float(mg2)
found = 0; bad = 0
for trial in range(400):
    m = int(rng.integers(3, 7)); eps = float(10 ** rng.uniform(-2.5, 0)); U = rand_U(m, eps)
    L = int(2 * rng.integers(3, 9)); n = int(rng.integers(1, L // 3 + 1))
    lam, E = np.linalg.eigh(U); lam = np.clip(lam, 0, None)
    k = mpow(U, n); Bp = mpow(U, L + n); Bm = mpow(U, L - n); Z = np.trace(mpow(U, 2 * L))
    ncomp = int(rng.integers(1, 3))
    s_ins = int(rng.integers(1, max(2, L - 2 * n - 1))); s_ins = min(s_ins, L - 2 * n - 1)
    Gs = []
    for _ in range(ncomp):
        G = np.eye(m, dtype=complex)
        for _ in range(s_ins):
            q = rng.standard_normal((m, m)) + 1j * rng.standard_normal((m, m)); G = G @ (q * U)
        Gs.append(G)
    tail = L - n - s_ins
    A = np.array([k @ G @ mpow(U, tail) for G in Gs]); ZY = (np.abs(A) ** 2).sum()
    w_xr = Bm / Bp; s = (np.abs(A @ k) ** 2 * w_xr).sum() / ZY
    a0 = A / np.sqrt(ZY); rhoA = sum(a.conj().T @ a for a in a0)
    gam = (np.abs(a0) ** 2).sum(axis=0); u = lam ** n
    for c in np.exp(np.linspace(np.log(max(u.min(), 1e-12)), np.log(u.max()) + 0.5, 9)):
        for ell in (0.01, 0.1, 1, 10, 100):
            gu = np.minimum(1.0, c / np.maximum(u, 1e-300)); wu = np.minimum(1.0, u / c)
            mom = lambda f: np.trace(rhoA @ (E * f) @ E.T).real
            mg, mg2, mw, mw2 = mom(gu), mom(gu ** 2), mom(wu), mom(wu ** 2)
            hc = c * c * Bm / Bp; Jl = (ell / (ell + hc) * gam).sum()
            p = mg ** 2 / mg2; b_ = ell / mg2 * max(mw ** 2 / Jl - mw2, 0.0)
            v = (a0 @ ((E * gu) @ E.T)) / np.sqrt(mg2); Bact = Cn(v, k, w_xr)
            bc = min(b_, 1.0)
            F = max(np.sqrt(p * bc) - np.sqrt(max((1 - p) * (1 - bc), 0)), 0.0) ** 2
            v1, v2, v3 = b_ - Bact, Bact - 1, F - s
            if max(v1, v2, v3) > 1e-9 and found < 6:
                found += 1
                db, dF, mg2hp = hp(U, Gs, n, tail, L, float(c), float(ell))
                bad += (db > 0) or (dF > 0)
                print("trial %d m=%d L=%d n=%d c=%.3g ell=%g m_g2=%.2e | double b-B=%+.3e ; 80-digit b-B=%+.3e, F-S/Y=%+.3e"
                      % (trial, m, L, n, c, ell, mg2hp, v1, db, dF))
    if found >= 6: break
print("instances recomputed:", found, "; violations at 80 digits:", bad)
print("criterion", "MET (failure)" if bad else "NOT met")
