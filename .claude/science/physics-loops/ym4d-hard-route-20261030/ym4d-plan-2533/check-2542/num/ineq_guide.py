"""Falsifier guide (checker 2542) for (5), (6), (8), (11) of INPUT on explicit spin-two spectra.
Criteria fixed before the run: at every grid time t, with tolerance 1e-7 (absolute on A, d scale):
 (5)  A < d - 6 log(3/2);  (6) A <= L0 + (b(t)+1) * int_{[t,3t]} R dl;
 (8)  A/d <= L_B/d + 1 - exp(-I_B) + I_B/d for B in {8,14,50};  (11) d < b + log b.
Per-orbit Laplace integrals via int_m^inf e^{-tE}(E^2-m^2)^{nu-1/2} dE = c_nu (2m/t)^nu K_nu(mt);
C: nu=3, S_{-1}=F/5: nu=2, S_1: nu=4. Floating point; a guide only."""
from math import log, exp, cosh, lgamma, pi, fsum

def lse(v):
    M = max(v); return M + log(fsum(exp(x - M) for x in v))

def logK(nu, x, n=3000):
    U = 1e-3
    while x*(cosh(U)-1) - nu*U < 60: U *= 1.2
    h = U/n
    return -x + lse([log((0.5 if j in (0, n) else 1.0)*h) - x*(cosh(j*h)-1) + log(cosh(nu*j*h)) for j in range(n+1)])

def logI(nu, m, t):
    if m == 0: return lgamma(2*nu) - 2*nu*log(t)
    return lgamma(nu+0.5) - 0.5*log(pi) + nu*log(2*m/t) + logK(nu, m*t)

def readings(spec, t):
    # spec: list of (log weight, mass); returns log C, log F, log S1 (common 2pi dropped)
    lC = lse([lw + logI(3, m, t) for lw, m in spec])
    lF = log(5) + lse([lw + logI(2, m, t) for lw, m in spec])
    lS = lse([lw + logI(4, m, t) for lw, m in spec])
    return lC, lF, lS

def quantities(spec, t):
    lC, lF, lS = readings(spec, t)
    b = exp(2*log(t) + lC - lF); g = exp(2*log(t) + lS - lC)/7
    U = b*(g - 1 - b); R = max(U - 4, 0)/b
    return lC, b, g, U, R

def run(name, spec, ts):
    bad = 0; L0 = 5*log(4/3) + log(2)
    for t in ts:
        lC1, b1, g1, U1, R1 = quantities(spec, t)
        lC2 = readings(spec, 2*t)[0]; lC3 = readings(spec, 3*t)[0]
        d = lC1 - lC2; A = lC1 + lC3 - 2*lC2
        # integrals over [t,3t] in dl = dt/t, trapezoid with 120 points
        n = 120; us = [t*exp(log(3)*j/n) for j in range(n+1)]
        qs = [quantities(spec, u) for u in us]
        wts = [(0.5 if j in (0, n) else 1.0)*log(3)/n for j in range(n+1)]
        intR = fsum(w*q[4] for w, q in zip(wts, qs))
        ok5 = A < d - 6*log(1.5) + 1e-7
        ok6 = A <= L0 + (b1 + 1)*intR + 1e-7
        ok11 = d < b1 + log(b1) + 1e-7
        ok8 = True
        for B in (8, 14, 50):
            IB = fsum(w*q[4] for w, q in zip(wts, qs) if q[1] >= B)
            LB = (B + 2 + 4/B)*log(2) + log(B/4)
            ok8 &= (A/d <= LB/d + 1 - exp(-IB) + IB/d + 1e-7)
        bad += (not ok5) + (not ok6) + (not ok8) + (not ok11)
        print(f"{name:22s} t={t:<9.4g} d={d:9.4f} A={A:9.4f} b={b1:9.4f} g={g1:9.4f} R={R1:9.4f} intR={intR:9.4f} ok={ok5 and ok6 and ok8 and ok11}")
    return bad

bad = 0
# two atoms: heavy m=1 weight 1, light m=0.02 weight e^{-30} (late crossover to the light orbit)
bad += run("two atoms 1 & 0.02", [(0.0, 1.0), (-30.0, 0.02)], [0.5, 2, 8, 20, 30, 40, 60, 100, 300, 1000])
# heavy m=5 plus tiny massless component of weight e^{-60}
bad += run("m=5 + tiny massless", [(0.0, 5.0), (-60.0, 0.0)], [0.2, 1, 4, 8, 12, 16, 24, 50])
# three atoms cascade
bad += run("cascade 2,0.5,0.05", [(0.0, 2.0), (-15.0, 0.5), (-35.0, 0.05)], [1, 5, 10, 20, 40, 80, 200, 600])
print("violations", bad)
