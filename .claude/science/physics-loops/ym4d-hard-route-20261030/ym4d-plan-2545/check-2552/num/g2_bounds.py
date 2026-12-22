# G2: the finite inequalities (S5), (S7) with its floor and selective form, the identity behind (S9),
# (S11)-(S12), (S13), (S14), on random finite chains with slow and fast mixing.
# Data path: dense linear algebra on matrices; operators on kernels are built as m^2 x m^2 matrices.
# Failure criterion (fixed before the run): any inequality violated by more than 1e-9 (absolute, on
# quantities of order one), or an identity off by more than 1e-8 relative.
import numpy as np
rng = np.random.default_rng(25520)
TOL = 1e-9

def rand_U(m, eps):
    # symmetric, entrywise positive, positive semidefinite; eps small = slow mixing
    G = rng.random((m, m)) + 0.05
    P = G @ G.T
    P = P / np.linalg.eigvalsh(P).max()
    d = 0.5 + rng.random(m)
    U = (1 - eps) * np.diag(d) + eps * P
    return U / np.linalg.eigvalsh(U).max()

def mpow(U, k): return np.linalg.matrix_power(U, k)
def tnorm(W): return np.abs(np.linalg.eigvalsh((W + W.conj().T) / 2)).sum()
def psd_sqrt(R):
    w, V = np.linalg.eigh((R + R.conj().T) / 2); w = np.clip(w, 0, None)
    return (V * np.sqrt(w)) @ V.conj().T
def nuc(M): return np.linalg.svd(M, compute_uv=False).sum()


import mpmath as mp
def hp_s11(U, Gs, n, tail, L, c, ell, digits=80):
    """Recompute p, b, B = ||C v||^2 and s = S/Y for one instance with mpmath at the given precision.
    The double-precision inputs U, Gs, c, ell are taken as exact numbers."""
    mp.mp.dps = digits
    m = U.shape[0]
    Um = mp.matrix(U.tolist())
    def mpw(M, e):
        R = mp.eye(m)
        for _ in range(e): R = R * M
        return R
    k = mpw(Um, n); Bp = mpw(Um, L + n); Bm = mpw(Um, L - n)
    lam, Q = mp.eigsy(Um)
    As = [k * mp.matrix(G.tolist()) * mpw(Um, tail) for G in Gs]
    ZY = sum(abs(A[i, j]) ** 2 for A in As for i in range(m) for j in range(m))
    a0 = [A / mp.sqrt(ZY) for A in As]
    def fmat(f):
        D = mp.zeros(m)
        for i in range(m): D[i, i] = f(lam[i] ** n)
        return Q * D * Q.T
    g = lambda u: min(mp.mpf(1), mp.mpf(c) / u) if u > 0 else mp.mpf(1)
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
    return p, b, B, S, F
hp_log = []
hp_fail = []
def F_pre_flag(p, b, s):
    bc = min(b, 1.0)
    return max(np.sqrt(p * bc) - np.sqrt(max((1 - p) * (1 - bc), 0)), 0.0) ** 2 - s > TOL
stats = dict(S5a=0, S5b=0, S7=0, PS=0, floor=0, sel=0, S9=0, S11a=0, S11b=0, S11=0, S12=0, S13=0, S14=0, strip=0)
detail = {}
worst = {k: -np.inf for k in stats}   # worst = largest (lhs - rhs) seen; must stay <= TOL
ratios = []
tight = dict(S5a=0.0, S11=0.0)        # how close to equality the bounds get (best ratio lhs/rhs)

def chk(name, lhs, rhs):
    stats[name] += 1
    worst[name] = max(worst[name], lhs - rhs)

ncase = 0
for trial in range(400):
    m = int(rng.integers(3, 7))
    eps = float(10 ** rng.uniform(-2.5, 0))
    U = rand_U(m, eps)
    L = int(2 * rng.integers(3, 9))            # even, as in the source
    n = int(rng.integers(1, L // 3 + 1))
    lam, E = np.linalg.eigh(U); lam = np.clip(lam, 0, None)
    k = mpow(U, n); D0 = mpow(U, L); Bp = mpow(U, L + n); Bm = mpow(U, L - n)
    Z = np.trace(mpow(U, 2 * L))
    ncomp = int(rng.integers(1, 3))
    # a marked kernel: n blank steps, insertions inside, blank steps at the far end (>= n+1 of them)
    s_ins = int(rng.integers(1, max(2, L - 2 * n - 1)))        # length of the marked interior piece
    s_ins = min(s_ins, L - 2 * n - 1)
    def interior(seed_complex=True):
        G = np.eye(m, dtype=complex)
        for _ in range(s_ins):
            q = rng.standard_normal((m, m)) + (1j * rng.standard_normal((m, m)) if seed_complex else 0)
            G = G @ (q * U)
        return G
    Gs = [interior() for _ in range(ncomp)]
    tail = L - n - s_ins                                      # blank steps after the insertions, >= n+1
    A = np.array([k @ G @ mpow(U, tail) for G in Gs])
    ZY = (np.abs(A) ** 2).sum(); Y = ZY / Z
    Ak = A @ k
    w_xr = Bm / Bp
    S = (np.abs(Ak) ** 2 * w_xr).sum() / Z
    s = S / Y
    ratios.append(s)
    a0 = A / np.sqrt(ZY)                                       # unit kernel, components stacked
    rhoA = sum(a.conj().T @ a for a in a0)                     # far-row density, trace one
    # ---------- (S5): lists with signed coefficients, common auxiliary cut d
    d = n + s_ins + int(rng.integers(0, max(1, (L - 1) // 2 - n - s_ins + 1)))
    if 2 * d < L:
        nl = int(rng.integers(1, 5))
        Hs = []
        for i in range(nl):
            pre = int(rng.integers(0, d))
            q = rng.standard_normal((m, m)) + 1j * rng.standard_normal((m, m))
            Hs.append(mpow(U, pre) @ (q * U) @ mpow(U, d - pre - 1))
        Hs.append(mpow(U, d))                                  # the empty word
        b = rng.choice([-1.0, 1.0], size=len(Hs)) * rng.random(len(Hs))
        X = sum(bi * H.conj().T @ H for bi, H in zip(b, Hs))
        Wm = mpow(U, L - d) @ X @ mpow(U, L - d)
        q_ = L - 2 * d
        lhs = tnorm(Wm) ** 2 / Z ** 2
        mid = np.trace(X @ mpow(U, q_) @ X @ mpow(U, q_)).real / Z
        last = np.trace(X @ X @ mpow(U, 2 * q_)).real / Z
        chk('S5a', lhs, mid); chk('S5b', mid, last)
        tight['S5a'] = max(tight['S5a'], lhs / mid if mid > 0 else 0)
    # ---------- (S7): reference density sigma, e, the list H = W0 sqrt(sigma)
    # sigma from an unmarked kernel with a perturbation, so e ranges from small to order one
    mix = float(rng.random()) ** 3
    Vk = k @ mpow(U, s_ins) @ mpow(U, tail)
    sig0 = Vk.conj().T @ Vk; sig0 = sig0 / np.trace(sig0).real
    sigma = (1 - mix) * rhoA + mix * sig0
    e = nuc(rhoA - sigma)
    rA = psd_sqrt(rhoA); rS = psd_sqrt(sigma)
    chk('PS', np.linalg.norm(rA - rS) ** 2, e)                 # Powers-Stormer
    # polar factor: a0 (stacked ncomp*m x m) = W0 sqrt(rhoA)
    a_st = a0.reshape(ncomp * m, m)
    Uu, sv, Vh = np.linalg.svd(a_st, full_matrices=False)
    W0 = Uu @ Vh                                               # isometry (generic full column rank)
    Hst = W0 @ rS
    Hl = Hst.reshape(ncomp, m, m)
    def Cnorm2(Hlist): return (np.abs(Hlist @ k) ** 2 * w_xr).sum()
    def Dnorm2(Hlist): return (np.abs(Hlist) ** 2).sum() - Cnorm2(Hlist)
    chk('S7', np.sqrt(max(1 - s, 0)), np.sqrt(max(Dnorm2(Hl), 0)) + np.sqrt(e))
    # floor
    bmin = w_xr.min()
    chk('floor', bmin * np.trace(k @ k @ rhoA).real, s)
    # selective: right projection P
    rk = int(rng.integers(1, m)); Qm, _ = np.linalg.qr(rng.standard_normal((m, m)) + 1j * rng.standard_normal((m, m)))
    Pp = Qm[:, :rk] @ Qm[:, :rk].conj().T
    drop = np.sqrt(((np.abs(a0 @ (np.eye(m) - Pp))) ** 2).sum())
    chk('sel', drop, np.sqrt(np.trace((np.eye(m) - Pp) @ sigma).real + e))
    chk('sel', abs(np.sqrt(Cnorm2(a0)) - np.sqrt(Cnorm2(a0 @ Pp))), drop)
    # ---------- (S9): sum |d_ij - b|^2 |a0_ij|^2 = ||A' - bA||^2/(ZY)
    if tail - n >= 1:
        Apr = np.array([mpow(U, 2 * n) @ G @ mpow(U, tail - n) for G in Gs])
        bb = float(rng.random())
        pos = lam > 1e-12 * lam.max()
        a0e = np.array([E.T @ a @ E for a in a0])              # matrix entries in the U basis
        u = lam ** n
        dij = np.where(pos[None, :], u[:, None] / np.where(pos, u, 1.0)[None, :], 0.0)
        lhs9 = (np.abs(dij[None] - bb) ** 2 * np.abs(a0e) ** 2).sum()
        rhs9 = (np.abs(Apr - bb * A) ** 2).sum() / ZY
        stats['S9'] += 1; worst['S9'] = max(worst['S9'], abs(lhs9 - rhs9) / max(rhs9, 1e-300) - 1e-8 + TOL)
    # ---------- (S11)/(S12): scalar test with cap g, scale c, price ell
    gam = (np.abs(a0) ** 2).sum(axis=0)                        # the predicted square on (x,z)
    u = lam ** n
    for rep in range(6):
        c = float(np.exp(rng.uniform(np.log(max(u.min(), 1e-12)), np.log(u.max()) + 0.5)))
        ell = float(10 ** rng.uniform(-2, 2))
        gu = np.minimum(1.0, c / np.maximum(u, 1e-300)); gu[u <= 0] = 1.0
        wu = np.minimum(1.0, u / c)
        gM = (E * gu) @ E.T; wM = (E * wu) @ E.T
        mom = lambda rho, f: np.trace(rho @ (E * f) @ E.T).real
        mg, mg2, mw, mw2 = mom(rhoA, gu), mom(rhoA, gu ** 2), mom(rhoA, wu), mom(rhoA, wu ** 2)
        hc = c * c * Bm / Bp
        Jl = (ell / (ell + hc) * gam).sum()
        if mg2 <= 0: continue
        p = mg ** 2 / mg2
        b_ = ell / mg2 * max(mw ** 2 / Jl - mw2, 0.0)
        # the actual retained square of the trial vector v = a0 g / sqrt(mg2)
        v = (a0 @ gM) / np.sqrt(mg2)
        Bact = Cnorm2(v)
        if b_ - Bact > worst['S11a']: detail['S11a'] = (trial, m, L, n, eps, c, ell, p, b_, Bact, s, mg2, mw, mw2, Jl)
        if b_ - Bact > TOL or F_pre_flag(p, b_, s):
            php, bhp, Bhp, shp, Fhp = hp_s11(U, Gs, n, tail, L, c, ell)
            hp_log.append((trial, c, ell, float(b_ - Bact), float(bhp - Bhp), float(Fhp - shp), float(mg2)))
            b_, Bact = float(bhp), float(Bhp)                  # replace the rounded values by the 80-digit ones
            if bhp - Bhp > 0 or Fhp - shp > 0: hp_fail.append(trial)
        chk('S11a', b_, Bact)                                  # b <= ||C v||^2
        chk('S11b', Bact, 1.0)
        F = max(np.sqrt(p * min(b_, 1)) - np.sqrt(max((1 - p) * (1 - min(b_, 1)), 0)), 0.0) ** 2
        if F - s > worst['S11']: detail['S11'] = (trial, m, L, n, eps, c, ell, p, b_, Bact, s, mg2, mw, mw2, Jl)
        chk('S11', F, s)
        tight['S11'] = max(tight['S11'], F / s if s > 0 else 0)
        # (S12): the same with no-mark moments and error e
        mgV, mg2V, mwV, mw2V = mom(sigma, gu), mom(sigma, gu ** 2), mom(sigma, wu), mom(sigma, wu ** 2)
        for f, fa in ((mgV, mg), (mg2V, mg2), (mwV, mw), (mw2V, mw2)):
            chk('S12', abs(f - fa), e)
        p_lo = max(mgV - e, 0) ** 2 / (mg2V + e)
        Jbar = min(1.0, Jl * float(1 + rng.random()))
        b_lo = min(1.0, ell / (mg2V + e) * max(max(mwV - e, 0) ** 2 / Jbar - mw2V - e, 0))
        chk('S12', p_lo, p); chk('S12', b_lo, min(b_, 1.0) if b_ <= 1 else 1.0)
        F_lo = max(np.sqrt(p_lo * b_lo) - np.sqrt(max((1 - p_lo) * (1 - b_lo), 0)), 0.0) ** 2
        chk('S12', F_lo, s)
        if p_lo + b_lo > 1:
            chk('S12', (p_lo + b_lo - 1) ** 2, F_lo)           # margin zeta gives zeta^2
    # ---------- (S13), (S14): operators on kernels, single component only (m^2 x m^2)
    if ncomp == 1 and m <= 5:
        a = a0[0]
        vec = lambda Hm: Hm.reshape(-1)                        # (x,z) row-major
        I = np.eye(m)
        tau = float(rng.uniform(0.3, 1.0)); eta = float(rng.uniform(0.02, 0.5))
        pos = lam > 1e-12 * lam.max(); u = lam ** n
        dij = np.where(pos[None, :] & pos[:, None], u[:, None] / np.where(pos, u, 1.0)[None, :], np.inf)
        keep = (np.abs(dij - tau) <= eta)
        # Pi: H -> E (keep * (E^T H E)) E^T ; as matrix on vec(H)
        EE = np.kron(E, E)                                     # vec(E M E^T) = (E kron E) vec(M)
        Pi = EE @ np.diag(keep.reshape(-1).astype(float)) @ EE.T
        theta = np.linalg.norm((np.eye(m * m) - Pi) @ vec(a))
        c = float(np.exp(rng.uniform(np.log(max(u.min(), 1e-9)), np.log(u.max()))))
        ell = float(10 ** rng.uniform(-1, 1))
        hc = c * c * Bm / Bp
        R = np.diag((ell / (ell + hc)).reshape(-1))
        Nn = psd_sqrt(sigma) @ np.diag(rng.random(m)) @ psd_sqrt(sigma) + np.diag(rng.random(m)) * 0.2
        Nn = Nn / max(1.0, np.linalg.eigvalsh((Nn + Nn.conj().T) / 2).max())   # positive contraction
        NR = np.kron(I, Nn.T)                                  # vec(H N) = (I kron N^T) vec(H)
        Jl = (vec(a).conj() @ R @ vec(a)).real
        Mop = Pi @ (R - NR) @ Pi; ev = np.linalg.eigvalsh((Mop + Mop.conj().T) / 2)
        dN = max(ev.max(), 0.0)
        chk('S13', Jl, min(1.0, np.trace(sigma @ Nn).real + dN + 2 * theta + e))
        # C as a matrix: vec(H) -> vec((H k) * sqrt(w_xr))
        Cm = np.diag(np.sqrt(w_xr).reshape(-1)) @ np.kron(I, k.T)
        Tm = Cm.conj().T @ Cm
        chk('S14', 0.0, np.linalg.eigvalsh(np.eye(m * m) - Tm).min())          # C is a contraction
        Mop2 = Pi @ (NR - Tm) @ Pi; ev2 = np.linalg.eigvalsh((Mop2 + Mop2.conj().T) / 2)
        chk('S14', np.trace(sigma @ Nn).real - max(ev2.max(), 0.0) - 2 * theta - e, s)
        # strip compression: |<a,Ma> - <Pi a, M Pi a>| <= 2 theta for a contraction M
        Mc = R - NR
        chk('strip', abs((vec(a).conj() @ Mc @ vec(a)) - ((Pi @ vec(a)).conj() @ Mc @ (Pi @ vec(a)))), 2 * theta)
    ncase += 1

print("cases", ncase, " S/Y range %.4f .. %.4f, median %.4f" % (min(ratios), max(ratios), float(np.median(ratios))))
fail = False
for kname in stats:
    flag = worst[kname] > TOL
    fail |= flag
    print("%-6s tests %5d  largest (lhs - rhs) %+.3e  %s" % (kname, stats[kname], worst[kname], "VIOLATED" if flag else "ok"))
print("closest approach to equality: (S5) first inequality lhs/rhs max %.4f ; (S11) F/(S/Y) max %.4f" % (tight['S5a'], tight['S11']))
for kk, vv in detail.items():
    print("worst", kk, "trial %d m=%d L=%d n=%d eps=%.3g c=%.4g ell=%.4g p=%.9f b=%.9f B=%.9f s=%.9f mg2=%.3e mw=%.3e mw2=%.3e J=%.3e" % vv)
print("double-precision flags on (S11) recomputed with 80 digits:", len(hp_log))
for h in hp_log:
    print("  trial %d c=%.4g ell=%.4g mg2=%.3e : double b-B=%+.3e ; 80-digit b-B=%+.3e, F-S/Y=%+.3e" % (h[0], h[1], h[2], h[6], h[3], h[4], h[5]))
print("80-digit violations:", len(hp_fail))
fail = fail or len(hp_fail) > 0
print("criterion", "MET (failure)" if fail else "NOT met")
