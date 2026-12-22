# G5: the finite inequalities (S7), (S11)-(S14) in the LOSSY regime (S/Y small), where G2 did not go.
# Chains: near-product slow chains U = M M^T, M = (half-step spin transfer)^{(x)N} (I + delta R), R >= 0 entrywise;
# U is symmetric, entrywise positive and positive semidefinite. Mark: one step replaced by U F, F a permutation
# (all spins flipped, or a random involution), optionally with random signs. This is the type of mark of the
# source's section 5.1, perturbed so that F no longer commutes with U.
# Failure criterion (fixed before the run): any inequality violated by more than 1e-9 after recomputation of
# flagged cases at 60 digits, or S/Y never below 0.3 (then the run did not reach the regime it is for).
import numpy as np, itertools
import mpmath as mp
import os
BLOCK = int(os.environ.get('G5_BLOCK', '1'))   # block 1: broad sampling; block 2: biased to slow chains with many spins (lossy)
rng = np.random.default_rng(25525 if BLOCK == 1 else 25526)
TOL = 1e-9

def mpow(U, k): return np.linalg.matrix_power(U, k)
def psd_sqrt(R):
    w, V = np.linalg.eigh((R + R.conj().T) / 2); w = np.clip(w, 0, None)
    return (V * np.sqrt(w)) @ V.conj().T
def nuc(M): return np.linalg.svd(M, compute_uv=False).sum()

def chain(N, lam_half, delta):
    u1 = np.array([[1 + lam_half, 1 - lam_half], [1 - lam_half, 1 + lam_half]]) / 2
    M = np.array([[1.0]])
    for _ in range(N): M = np.kron(M, u1)
    m = M.shape[0]
    R = rng.random((m, m))
    M = M @ (np.eye(m) + delta * R)
    U = M @ M.T
    nrm = np.linalg.eigvalsh(U).max()
    return U / nrm, M, nrm

stats = {}; worst = {}
def chk(name, lhs, rhs):
    stats[name] = stats.get(name, 0) + 1
    worst[name] = max(worst.get(name, -np.inf), lhs - rhs)

def hp_recheck(M, nrm, Fsg, n, tail, L, c, ell, digits=60):
    # U is rebuilt as M M^T / nrm from the double matrix M (taken as an exact matrix), so it is exactly
    # positive semidefinite and entrywise positive; the mark kernel is U Fsg, as in the double run.
    mp.mp.dps = digits
    m = M.shape[0]
    Mm = mp.matrix(M.tolist())
    Um = (Mm * Mm.T) / mp.mpf(float(nrm))
    G = Um * mp.matrix(Fsg.tolist())
    def mpw(M, e):
        R = mp.eye(m)
        for _ in range(e): R = R * M
        return R
    k = mpw(Um, n); Bp = mpw(Um, L + n); Bm = mpw(Um, L - n)
    lam, Q = mp.eigsy(Um)
    A = k * G * mpw(Um, tail)
    ZY = sum(abs(A[i, j]) ** 2 for i in range(m) for j in range(m))
    a = A / mp.sqrt(ZY)
    def fmat(f):
        D = mp.zeros(m)
        for i in range(m): D[i, i] = f(max(lam[i], 0) ** n)
        return Q * D * Q.T
    g = lambda u: min(mp.mpf(1), mp.mpf(c) / u) if u > 0 else mp.mpf(1)
    w = lambda u: min(mp.mpf(1), u / mp.mpf(c))
    gM = fmat(g); g2M = fmat(lambda u: g(u) ** 2); wM = fmat(w); w2M = fmat(lambda u: w(u) ** 2)
    def mom(F):
        aF = a * F
        return sum((mp.conj(a[i, j]) * aF[i, j]).real for i in range(m) for j in range(m))
    mg, mg2, mw, mw2 = mom(gM), mom(g2M), mom(wM), mom(w2M)
    Jl = mp.mpf(0); B = mp.mpf(0); S = mp.mpf(0)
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
    return float(b - B), float(F - S)

ratios = []; bestF = []; hp_log = []; hp_fail = 0
rows = []
for trial in range(160 if BLOCK == 1 else 80):
    if BLOCK == 1:
        N = int(rng.integers(1, 6))
        m = 2 ** N
        L = int(2 * rng.integers(3, 8))
        n = int(rng.integers(1, max(2, (L - 2) // 2)))
        n = min(n, (L - 3) // 2) if (L - 3) // 2 >= 1 else 1
        lam_step = float(1 - 10 ** rng.uniform(-3, -0.5))      # per-step decay of the odd mode
        delta = float(rng.choice([0.0, 1e-3, 1e-2, 1e-1])) / m
    else:
        N = int(rng.integers(3, 6))
        m = 2 ** N
        L = int(2 * rng.integers(3, 8))
        n = max(1, (L - 3) // 2 - int(rng.integers(0, 2)))
        lam_step = float(1 - 10 ** rng.uniform(-4, -2))
        delta = float(rng.choice([0.0, 1e-3, 1e-2])) / m
    U, Mfac, nrm = chain(N, np.sqrt(lam_step), delta)
    lam, E = np.linalg.eigh(U); lam = np.clip(lam, 0, None)
    k = mpow(U, n); Bp = mpow(U, L + n); Bm = mpow(U, L - n)
    Z = np.trace(mpow(U, 2 * L))
    # the mark: permutation after one transfer step, with optional signs
    if rng.random() < 0.6:
        perm = np.arange(m)[::-1].copy()                    # flip all spins
    else:
        perm = rng.permutation(m)
    F = np.eye(m)[perm]
    sg = np.diag(rng.choice([-1.0, 1.0], size=m)) if rng.random() < 0.3 else np.eye(m)
    G = U @ F @ sg
    s_ins = 1
    tail = L - n - s_ins
    assert tail >= n + 1
    A = k @ G @ mpow(U, tail)
    ZY = (np.abs(A) ** 2).sum()
    w_xr = Bm / Bp
    S = (np.abs(A @ k) ** 2 * w_xr).sum() / Z
    Y = ZY / Z
    s = S / Y
    ratios.append(s)
    a0 = A / np.sqrt(ZY)
    rhoA = a0.conj().T @ a0
    # (S2): C is a contraction, D >= 0
    def Cn2(H): return (np.abs(H @ k) ** 2 * w_xr).sum()
    # (S3): Y^2 <= S R_-, with J the kernel that leaves out n blank steps at the far end
    Jk = k @ G @ mpow(U, tail - n)
    Rm = (np.abs(Jk) ** 2 * Bp / Bm).sum() / Z
    chk('S3', Y * Y, S * Rm)
    # (S7) with sigma = no-mark density mixed with rhoA
    Vk = k @ U @ mpow(U, tail)
    sig0 = Vk.conj().T @ Vk; sig0 /= np.trace(sig0).real
    mix = float(rng.random())
    sigma = (1 - mix) * rhoA + mix * sig0
    e = nuc(rhoA - sigma)
    rS = psd_sqrt(sigma)
    Uu, sv, Vh = np.linalg.svd(a0, full_matrices=False)
    H = (Uu @ Vh) @ rS
    chk('S7', np.sqrt(max(1 - s, 0)), np.sqrt(max((np.abs(H) ** 2).sum() - Cn2(H), 0)) + np.sqrt(e))
    chk('floor', w_xr.min() * np.trace(k @ k @ rhoA).real, s)
    # (S11)/(S12)
    u = lam ** n
    gam = np.abs(a0) ** 2
    best = 0.0
    for rep in range(12):
        c = float(np.exp(rng.uniform(np.log(max(u[u > 1e-14].min(), 1e-6)), np.log(u.max()) + 0.3)))
        ell = float(10 ** rng.uniform(-3, 3))
        gu = np.minimum(1.0, c / np.maximum(u, 1e-300)); gu[u <= 0] = 1.0
        wu = np.minimum(1.0, u / c)
        gM = (E * gu) @ E.T
        mom = lambda rho, f: np.trace(rho @ (E * f) @ E.T).real
        mg, mg2, mw, mw2 = mom(rhoA, gu), mom(rhoA, gu ** 2), mom(rhoA, wu), mom(rhoA, wu ** 2)
        hc = c * c * Bm / Bp
        Jl = (ell / (ell + hc) * gam).sum()
        if mg2 <= 0: continue
        p = mg ** 2 / mg2
        b_ = ell / mg2 * max(mw ** 2 / Jl - mw2, 0.0)
        v = (a0 @ gM) / np.sqrt(mg2)
        Bact = Cn2(v)
        bc = min(b_, 1.0)
        Fv = max(np.sqrt(p * bc) - np.sqrt(max((1 - p) * (1 - bc), 0)), 0.0) ** 2
        if b_ - Bact > TOL or Fv - s > TOL:
            # flagged in double precision: recompute this instance at 60 digits (all sizes), and use
            # the 60-digit differences for the tally; the random stream is not touched
            db, dF = hp_recheck(Mfac, nrm, F @ sg, n, tail, L, c, ell)
            hp_log.append((trial, m, c, ell, b_ - Bact, db, Fv - s, dF, mg2))
            if db > 0 or dF > 0: hp_fail += 1
            chk('S11a', db, 0.0); chk('S11b', Bact, 1.0); chk('S11', dF, 0.0)
        else:
            chk('S11a', b_, Bact); chk('S11b', Bact, 1.0); chk('S11', Fv, s)
        best = max(best, Fv)
        # (S12) with the no-mark moments
        mgV, mg2V, mwV, mw2V = mom(sigma, gu), mom(sigma, gu ** 2), mom(sigma, wu), mom(sigma, wu ** 2)
        p_lo = max(mgV - e, 0) ** 2 / (mg2V + e)
        b_lo = min(1.0, ell / (mg2V + e) * max(max(mwV - e, 0) ** 2 / min(1.0, Jl * 1.05) - mw2V - e, 0))
        F_lo = max(np.sqrt(p_lo * b_lo) - np.sqrt(max((1 - p_lo) * (1 - b_lo), 0)), 0.0) ** 2
        chk('S12', F_lo, s)
        # (S17) <=> p + b' >= 1 + zeta, tested as an equivalence on the same numbers
        zeta = float(rng.uniform(0.01, 0.5))
        lhs17 = Jl * (ell * mw2 + (1 + zeta) * mg2 - mg ** 2) <= ell * mw ** 2
        bprime = ell / mg2 * (mw ** 2 / Jl - mw2)
        gap = p + bprime - (1 + zeta)
        if abs(gap) > 1e-9:
            chk('S17', float(lhs17 != (gap >= 0)), 0.0)
    bestF.append(best)
    # (S13), (S14) on kernels as vectors
    if m <= 16:
        vec = lambda Hm: Hm.reshape(-1)
        I = np.eye(m)
        tau = float(rng.uniform(0.5, 1.0)); eta = float(rng.uniform(0.02, 0.5))
        pos = lam > 1e-12 * lam.max()
        dij = np.where(pos[None, :] & pos[:, None], u[:, None] / np.where(pos, u, 1.0)[None, :], np.inf)
        keep = (np.abs(dij - tau) <= eta)
        EE = np.kron(E, E)
        Pi = EE @ np.diag(keep.reshape(-1).astype(float)) @ EE.T
        theta = np.linalg.norm((np.eye(m * m) - Pi) @ vec(a0))
        c = float(np.exp(rng.uniform(np.log(max(u[u > 1e-14].min(), 1e-6)), np.log(u.max()))))
        ell = float(10 ** rng.uniform(-1, 1))
        hc = c * c * Bm / Bp
        Rop = np.diag((ell / (ell + hc)).reshape(-1))
        Nn = psd_sqrt(sigma) @ np.diag(rng.random(m)) @ psd_sqrt(sigma) + np.diag(rng.random(m)) * 0.2
        Nn = Nn / max(1.0, np.linalg.eigvalsh((Nn + Nn.T) / 2).max())
        NR = np.kron(I, Nn.T)
        Jl = (vec(a0).conj() @ Rop @ vec(a0)).real
        ev = np.linalg.eigvalsh(Pi @ (Rop - NR) @ Pi)
        chk('S13', Jl, min(1.0, np.trace(sigma @ Nn).real + max(ev.max(), 0.0) + 2 * theta + e))
        Cm = np.diag(np.sqrt(w_xr).reshape(-1)) @ np.kron(I, k.T)
        Tm = Cm.T @ Cm
        chk('S2', 0.0, np.linalg.eigvalsh(np.eye(m * m) - Tm).min())
        chk('S2', np.linalg.eigvalsh(Tm).max(), 1.0)
        ev2 = np.linalg.eigvalsh(Pi @ (NR - Tm) @ Pi)
        chk('S14', np.trace(sigma @ Nn).real - max(ev2.max(), 0.0) - 2 * theta - e, s)
        # the unrestricted supremum in (S7) is at least the loss of the list a0 itself when sigma = rhoA
    rows.append((N, L, n, lam_step, delta * m, s, best))

ratios = np.array(ratios); bestF = np.array(bestF)
print("cases %d ; S/Y range %.5f .. %.5f, median %.4f ; share with S/Y < 0.3: %.2f" %
      (len(ratios), ratios.min(), ratios.max(), float(np.median(ratios)), float((ratios < 0.3).mean())))
fail = False
for kname in sorted(stats):
    flag = worst[kname] > TOL
    fail |= flag
    print("%-6s tests %5d  largest (lhs - rhs) %+.3e  %s" % (kname, stats[kname], worst[kname], "VIOLATED" if flag else "ok"))
print("flags recomputed at 60 digits:", len(hp_log), "; violations at 60 digits:", hp_fail)
for h in hp_log[:10]:
    print("  trial %d m=%d c=%.3g ell=%.3g : double b-B=%+.2e, 60-digit b-B=%+.2e ; double F-s=%+.2e, 60-digit F-s=%+.2e ; m_g2=%.2e" % h)
fail |= hp_fail > 0
fail |= not (ratios.min() < 0.3)
# how much of S/Y the scalar test (S11) recovers when the retained fraction is small or large
for lo, hi in ((0, 0.1), (0.1, 0.3), (0.3, 0.7), (0.7, 0.95), (0.95, 1.01)):
    sel = (ratios >= lo) & (ratios < hi)
    if sel.any():
        print("S/Y in [%.2f, %.2f): %3d cases ; best F over 12 random (c, ell): median %.4f, max of F/(S/Y) %.4f" %
              (lo, hi, int(sel.sum()), float(np.median(bestF[sel])), float((bestF[sel] / ratios[sel]).max())))
print("criterion", "MET (failure)" if fail else "NOT met")
