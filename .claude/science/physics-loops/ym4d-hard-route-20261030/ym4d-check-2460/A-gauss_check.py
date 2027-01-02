# Guide only (floating point). Checks the comparison-model formulas of
# solution-snapshot.md L502-524: rho_n = 1/cosh(n*omega/2) -> 1/cosh(pi),
# and c0^2 - cS^2 >= c n^-8 for the curl observable.
import math, sys
import numpy as np

def G_half_and_zero(xi2, n):
    # periodic inverse of (-Laplace_t + xi^2) on Z/n, by direct Fourier sum
    k = np.arange(n)
    lam = 2 - 2*np.cos(2*np.pi*k/n) + xi2
    g0 = np.sum(1.0/lam)/n
    gh = np.sum(np.cos(np.pi*k)/lam)/n
    return gh, g0

print("n, rho_n (direct Fourier sum), 1/cosh(n*omega/2), 1/cosh(pi)")
for n in (8, 16, 32, 64, 128, 512):
    xi2 = (2*math.sin(math.pi/n))**2
    gh, g0 = G_half_and_zero(xi2, n)
    om = math.acosh(1 + xi2/2)
    print(n, gh/g0, 1/math.cosh(n*om/2), 1/math.cosh(math.pi))

print()
print("n, v, c0, cS, n^4(c0-cS), n^4(c0+cS), n^8(c0^2-cS^2)")
for n in (8, 12, 16, 24, 32, 48):
    k = np.arange(n)
    s2 = (2*np.sin(np.pi*k/n))**2            # xi_j^2
    X1, X2, X3 = np.meshgrid(s2, s2, s2, indexing="ij")
    xi2 = X1 + X2 + X3
    num = X1 + X2
    sign = np.cos(np.pi*k)[:, None, None]    # (-1)^{k1}
    # time Green function at half period and at zero, per spatial mode
    kt = np.arange(n)
    lt = 2 - 2*np.cos(2*np.pi*kt/n)
    ct = np.cos(np.pi*kt)
    Gh = np.zeros_like(xi2); G0 = np.zeros_like(xi2)
    mask = xi2 > 1e-14
    for a in range(n):
        d = lt[a] + xi2
        d = np.where(mask, d, 1.0)
        Gh += ct[a]/d; G0 += 1.0/d
    Gh /= n; G0 /= n
    Gh = np.where(mask, Gh, 0.0); G0 = np.where(mask, G0, 0.0)
    c0 = np.sum(num*Gh)/n**3
    cS = np.sum(sign*num*Gh)/n**3
    # variance: full 4D sum of (xi1^2+xi2^2)/(full symbol), zero mode dropped
    v = np.sum(num*G0)/n**3
    print(n, round(v, 6), c0, cS, n**4*(c0-cS), n**4*(c0+cS), n**8*(c0*c0-cS*cS))
