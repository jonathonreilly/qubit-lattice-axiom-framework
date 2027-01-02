# Diagnose the flag raised by g2_bounds.py on the (S11) group: which of the three sub-checks fired.
import numpy as np
exec(open('g2_bounds.py').read().split("stats = dict")[0])
rng = np.random.default_rng(25520)
def Cn(Hl, k, w): return (np.abs(Hl @ k) ** 2 * w).sum()
found = 0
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
    # replay the random stream of the main script only as far as needed is not attempted here:
    # instead scan a grid of (c, ell) for this case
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
                print("trial %d m=%d L=%d n=%d eps=%.3g c=%.3g ell=%g | b-B=%.3e B-1=%.3e F-s=%.3e | p=%.6f b=%.6f B=%.6f s=%.6f umin=%.3e umax=%.3e min(lam)=%.3e"
                      % (trial, m, L, n, eps, c, ell, v1, v2, v3, p, b_, Bact, s, u.min(), u.max(), lam.min()))
print("violations found on the grid:", found)
