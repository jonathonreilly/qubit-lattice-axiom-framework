"""GUIDE + independent check of the exact Gaussian cross ratio (row 2328).
Massive lattice scalar on (Z/L)^3 x {0..k}, action (beta/2) sum[(dphi)^2 + (ma)^2 phi^2],
potential of the two boundary slices split half/half (does not touch the cross block).
Check 1: full-lattice Schur complement cross block vs mode formula beta*c2(p), c2=1/U_{k-1}(1+s/2).
Check 2: log cross ratio for pins +-alpha cos(2 pi n1/L) vs 2 beta N_s alpha^2 c2, scaling in L.
"""
import numpy as np, itertools, math
from fractions import Fraction as F

def U(n, c):            # Chebyshev 2nd kind U_n(c)
    a, b = 1, 2*c
    if n == 0: return a
    for _ in range(n-1): a, b = b, 2*c*b - a
    return b

def schur_cross(L, k, ma, beta=1.0):
    Ns = L**3
    idx = lambda t, n: t*Ns + n
    N = (k+1)*Ns
    A = np.zeros((N, N))
    sites = list(itertools.product(range(L), repeat=3))
    pos = {s: i for i, s in enumerate(sites)}
    def add_bond(i, j, w):
        A[i,i]+=w; A[j,j]+=w; A[i,j]-=w; A[j,i]-=w
    for t in range(k+1):
        wsp = 0.5 if t in (0, k) else 1.0      # spatial+mass terms split on boundary slices
        for s in sites:
            i = idx(t, pos[s]); A[i,i] += wsp*ma**2
            for d in range(3):
                s2 = list(s); s2[d] = (s2[d]+1) % L
                add_bond(i, idx(t, pos[tuple(s2)]), wsp)
        if t < k:
            for n in range(Ns): add_bond(idx(t,n), idx(t+1,n), 1.0)
    A *= beta     # S = (1/2) phi^T A phi
    b = list(range(Ns)) + list(range(k*Ns, (k+1)*Ns))
    I = list(range(Ns, k*Ns))
    Abb = A[np.ix_(b,b)]; Abi = A[np.ix_(b,I)]; Aii = A[np.ix_(I,I)]
    Seff = Abb - Abi @ np.linalg.solve(Aii, Abi.T)
    return Seff[:Ns, Ns:], sites    # log K mixed term = - x^T Seff_xy y

for (L, k, ma) in [(4, 2, 0.5), (4, 3, 0.3), (6, 3, 0.4)]:
    C, sites = schur_cross(L, k, ma)
    p = 2*math.pi/L
    v = np.array([math.cos(p*s[0]) for s in sites])
    num = -(v @ C @ v) / (v @ v)          # cross coefficient per unit normalised mode
    s = 4*math.sin(p/2)**2 + ma**2
    c2 = 1.0/U(k-1, 1+s/2)
    print(f"L={L} k={k} ma={ma}: Schur cross={num:.12f}  formula beta*c2={c2:.12f}")

print("\nScaling at fixed physical m r and time r/2 (k=L/2), alpha=1/4 pins, beta=1:")
for mr in (4.0, 8.0, 12.0):
    for L in (8, 16, 32, 64, 128, 256, 512):
        k = L//2; ma = mr/L
        s = 4*math.sin(math.pi/L)**2 + ma**2
        c2 = 1.0/U(k-1, 1+s/2)
        logCR = 2*L**3*(0.25**2)*c2
        w = math.sqrt((2*math.pi)**2 + mr**2)
        asym = 2*(0.25**2)*L**2*w/math.sinh(w/2)
        print(f"  mr={mr:4} L={L:4}: log CR={logCR:.6e}  log CR/L^2={logCR/L**2:.6e}  continuum {asym/L**2:.6e}")
# theta(2k) of the massive field on the cube (all modes), mr = 20, as GUIDE
for mr in (12.0, 20.0):
    for L in (16, 64):
        k = L//2; ma = mr/L; tot = 0.0
        ps = [2*math.pi*j/L for j in range(L)]
        sv = [4*math.sin(q/2)**2 for q in ps]
        for a in sv:
            for b_ in sv:
                for c in sv:
                    w = math.acosh(1 + (a+b_+c+ma**2)/2)
                    tot += -math.log1p(-math.exp(-2*k*w))
        print(f"theta check mr={mr} L={L}: log(1+theta(2k)) = {tot:.3e}")
