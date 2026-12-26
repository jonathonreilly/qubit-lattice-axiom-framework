"""Independent guide (checker, row 2542). Different data path from the author's
midpoint grid: per-orbit Laplace integrals via the Bessel identity
  int_m^inf e^{-tE}(E^2-m^2)^{nu-1/2} dE = Gamma(nu+1/2)/sqrt(pi) (2m/t)^nu K_nu(mt),
with K_n(x) = int_0^inf exp(-x cosh u) cosh(nu u) du evaluated by trapezoid in log space.
Floating point; a guide only, never a proof step."""
from math import log, exp, cosh, lgamma, pi, sqrt, log1p, fsum

def lse(vals):
    M = max(vals)
    return M + log(fsum(exp(v - M) for v in vals))

def logK(nu, x, n=6000):
    # log K_nu(x) for x>0 via trapezoid on [0,U], integrand exp(-x(cosh u-1)) cosh(nu u)
    # choose U with x(cosh U -1) - nu U > 60
    U = 1e-3
    while x*(cosh(U)-1) - nu*U < 60:
        U *= 1.2
    h = U/n
    vals = []
    for j in range(n+1):
        u = j*h
        w = 0.5 if j in (0, n) else 1.0
        vals.append(log(w*h) - x*(cosh(u)-1) + log(cosh(nu*u)))
    return -x + lse(vals)

def logI(nu, m, t):
    # log of int_m^inf e^{-tE}(E^2-m^2)^{nu-1/2} dE
    if m == 0:
        return lgamma(2*nu) - 2*nu*log(t)
    return lgamma(nu+0.5) - 0.5*log(pi) + nu*log(2*m/t) + logK(nu, m*t)

def logC_flat(t, m0):
    # sigma = s ds on s>=m0^2 (rho_2 = flat ds); C = 2pi(2/7)[s0 I_4 + (2/9) I_5], constants dropped
    if m0 == 0:
        return log(2/9) + logI(5, 0, t)
    a = log(m0*m0) + logI(4, m0, t)
    b = log(2/9) + logI(5, m0, t)
    return lse([a, b])

def logC_thin(t, n=3000):
    # rho_2 = e^{-1/s} ds, sigma = s e^{-1/s} ds = 2 m^3 e^{-1/m^2} dm; per orbit I_3 (alpha=5/2 -> nu=3)
    ms = (2.0/t)**(1/3)           # saddle of -1/m^2 - m t
    lo, hi = log(ms) - 1.2, log(ms) + 1.2
    h = (hi-lo)/n
    vals = []
    for j in range(n+1):
        lm = lo + j*h
        m = exp(lm)
        w = 0.5 if j in (0, n) else 1.0
        # dm = m dlm
        vals.append(log(w*h) + lm + 3*lm - 1/(m*m) + logI(3, m, t))
    return lse(vals)

def row(label, t, F):
    p, q, r = F(t), F(2*t), F(3*t)
    d = p - q; A = p + r - 2*q
    print(f"{label:30s} t={t:<7g} d={d:12.5f} A={A:12.5f} A/d={A/d:10.6f} d-A={d-A:11.5f}")

if __name__ == "__main__":
    row("radiation", 1, lambda t: logC_flat(t, 0))
    row("threshold 1 (flat on s>=1)", 512, lambda t: logC_flat(t, 1))
    for t in (16, 512, 4096):
        row("thin e^{-1/s} ds", t, logC_thin)
    for m in (0, 1):
        kap = logC_flat(2, 500) - logC_flat(2, m)
        F = lambda t, m=m, kap=kap: lse([logC_flat(t, 500), kap + logC_flat(t, m)])
        print("log coefficient", kap)
        row(f"500 + tiny {m}", 1, F)
