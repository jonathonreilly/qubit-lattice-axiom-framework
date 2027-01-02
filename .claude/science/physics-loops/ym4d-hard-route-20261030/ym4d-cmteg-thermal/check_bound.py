# Guide only (floating point). Tests the cyclic-trace inequality of section 3 on random
# finite positive transfers with sector blocks, and the two counterexamples of section 5.
import numpy as np
rng = np.random.default_rng(2239)

def tr(A): return np.trace(A)
def mpow(lam, k): return np.diag(lam**k)

def quantities(lam, X, n, w, g, h):
    # lam: eigenvalues of T (top = 1 at index 0, the neutral vacuum), X block-diag in sectors
    Gp = n - 2*w - g
    T = lambda k: mpow(lam, k)
    Z = lam.astype(complex).__pow__(n).sum().real
    Phi = tr(X.conj().T @ T(g) @ X @ T(Gp)).real
    Phi0 = tr(X.conj().T @ T(0) @ X @ T(n-2*w)).real
    M = tr(X @ T(n-w)) / Z
    hp = 2*Gp - n - h
    Q = X.conj().T @ T(g) @ X
    Phi4 = tr(T(hp) @ Q @ T(h) @ Q).real
    F, F0, F4 = Phi/Z, Phi0/Z, Phi4/Z
    C = F - abs(M)**2
    theta = (Z-1)/Z
    r1 = lam[1]   # neutral first excited (indices 1..k0-1 neutral)
    return dict(C=C, F=F, F0=F0, F4=F4, theta=theta, Z=Z, M=M)

def bound(q, r1, g):
    th, F0, F4 = q['theta'], q['F0'], q['F4']
    return r1**g*F0 + th**0.5*F4**0.5 + th*F0 + 2*th**0.75*F0**0.5*F4**0.25

worst = -1e9
for trial in range(4000):
    k0 = rng.integers(3, 7); kf = rng.integers(0, 4); nsec = rng.integers(1, 4)
    dims = [k0] + [kf]*nsec if kf>0 else [k0]
    lamN = np.concatenate([[1.0], np.sort(rng.uniform(0.05, 0.95, k0-1))[::-1]])
    lams = [lamN] + [np.sort(rng.uniform(0.0, 0.99, d))[::-1] for d in dims[1:]]
    lam = np.concatenate(lams)
    D = lam.size
    X = np.zeros((D, D), complex); o = 0
    for d in dims:
        B = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
        X[o:o+d, o:o+d] = B * rng.uniform(0.1, 5); o += d
    w = int(rng.integers(0, 3)); n = int(rng.integers(8, 40))
    gmax = n//2 - 2*w
    if gmax < 0: continue
    g = int(rng.integers(0, gmax+1)); h = int(rng.integers(0, max(0, 2*(n-2*w-g)-n)+1))
    q = quantities(lam, X, n, w, g, h)
    r1 = lamN[1]
    b = bound(q, r1, g)
    worst = max(worst, q['C'] - b)
print("max (C - bound) over random models:", worst)

# Counterexample A (moment): Omega, j, k with r_j = r_k = r; X_jk = X_kj = c, rest 0.
for P in [5, 10, 20, 40]:
    E, a, kappa = 1.0, 0.1, 1.0
    n = int(round(P/a)); w = 2; r = np.exp(-E*a); G = n - 2*w
    c = np.sqrt(kappa * r**(-G) / 2)
    lam = np.array([1.0, r, r]); X = np.zeros((3,3)); X[1,2] = X[2,1] = c
    for g in [10, 50]:
        h = 5
        if 2*(G-g)-n-h < 0: continue
        q = quantities(lam, X, n, w, g, h)
        print(f"A: P={P} g={g} C={q['C']:.4f} theta={q['theta']:.3e} F0={q['F0']:.4f} F4={q['F4']:.3e}")

# Counterexample B (sector): neutral gapped vacuum with mean x0; flux sector degenerate top with mean x1.
for P in [5, 20, 80]:
    a = 0.1; n = int(round(P/a)); w = 1; r = np.exp(-1.0*a)
    lam = np.array([1.0, r, 1.0, r]); X = np.diag([0.0, 0.0, 1.0, 1.0]).astype(complex)
    X[0,1] = X[1,0] = 0.3; X[2,3] = X[3,2] = 0.3
    for g in [5, 100]:
        if g > n//2 - 2*w: continue
        q = quantities(lam, X, n, w, g, 3)
        print(f"B: P={P} g={g} C={q['C']:.4f} theta={q['theta']:.3f}")
