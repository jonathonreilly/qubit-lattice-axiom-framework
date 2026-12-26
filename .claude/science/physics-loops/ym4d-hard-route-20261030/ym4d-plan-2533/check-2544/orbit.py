"""Guide only (row 2544). Independent route to INPUT (4)-(10) and its section 8 table.
Bessel functions by my own trapezoid rule for K_nu(x)=int_0^inf exp(-x cosh u) cosh(nu u) du,
no scipy.special, no radial momentum integration. Envelope checked by linear programming."""
import os, sys, random
from math import log
import numpy as np
from mpmath import mp, mpf, exp, cosh, sqrt, matrix, det, findroot
from scipy.optimize import linprog
mp.dps = 40

def K(nu, x):
    x = mpf(x); h = mpf(1)/16; s = exp(-x)/2; k = 1
    while True:
        u = k*h; term = exp(-x*cosh(u))*cosh(nu*u); s += term
        if term < mpf(10)**(-mp.dps-5)*s: break
        k += 1
    return h*s

# orbit of mass m at t=1:  C_m(w) = const * K_3(m w)/(m w)^3   (energy density (E^2-m^2)^{5/2} e^{-wE})
def A(m): return 8*K(3, m)/K(3, 2*m)
def B(m): return K(3, 4*m)/(8*K(3, 2*m))
def y(m): return 6 + 2*m*K(2, 2*m)/K(3, 2*m)

print("check (6): y-2m in [7/2, 6]:", all(mpf(7)/2 <= y(m)-2*m <= 6 for m in [mpf(k)/7 for k in range(1, 120)]))

print("table of INPUT section 8 (d/h, y_a, G_c, G_127, single-orbit gain)")
for dh in ['10', '10.25', '10.5', '10.75', '11']:
    a = mpf(2)**mpf(dh)
    m0 = findroot(lambda m: A(m)-a, (4, 5))
    q = lambda m: (a-64)/(A(m)-64)
    Psi = lambda m: (1-q(m))/64 + q(m)*B(m)
    G = lambda m: 6 + q(m)*(y(m)-6)
    mc = findroot(lambda m: a*Psi(m)-1, (m0+mpf('0.05'), m0+mpf('0.2')))
    m127 = findroot(lambda m: q(m)-mpf(127)/128, (m0+mpf('0.001'), m0+mpf('0.02')))
    gain = -mp.log(a*B(m0))
    worst = -mp.log(a*Psi(m127))
    print(dh, mp.nstr(y(m0), 8), mp.nstr(G(mc), 8), mp.nstr(G(m127), 8), mp.nstr(gain, 7),
          " gain guaranteed at q=127/128:", mp.nstr(worst, 6), " log(4/3)=", mp.nstr(mp.log(mpf(4)/3), 6))

print("sign of the 4x4 minor (rows 1,y,A,B at increasing masses), 60 random rows")
random.seed(2544)
bad = 0
for _ in range(60):
    ms = sorted(mpf(random.uniform(0.05, 9)) for _ in range(4))
    M = matrix([[1, y(m), A(m), B(m)] for m in ms])
    if det(M) >= 0: bad += 1
print("nonnegative minors:", bad)

print("LP check of the envelope (8) on a mass grid, atom at x=0 allowed")
grid = [mpf(0)] + [mpf(k)/200 for k in range(1, 3001)]
def row(m):
    return (mpf(6), mpf(64), mpf(1)/64) if m == 0 else (y(m), A(m), B(m))
mp.dps = 20
rows = [row(m) for m in grid]
Y = np.array([float(r[0]) for r in rows]); AA = np.array([float(r[1]) for r in rows]); BB = np.array([float(r[2]) for r in rows])
scale = AA.max()
mp.dps = 30
for dh, frac in [('10.2', .2), ('10.5', .5), ('10.5', .9), ('11', .7), ('12.5', .95), ('14', .3)]:
    a = mpf(2)**mpf(dh); m0 = findroot(lambda m: A(m)-a, (4, 6)); G0 = 6 + mpf(frac)*(y(m0)-6)
    k = findroot(lambda m: (A(m)-64)*(G0-6)-(a-64)*(y(m)-6), (m0+mpf('0.02')*(1-frac), m0+3*(1-mpf(frac))+mpf('0.01')), solver='anderson', tol=1e-20)
    q = (a-64)/(A(k)-64); Psi = (1-q)/64+q*B(k)
    mG = findroot(lambda m: y(m)-G0, (m0*frac+mpf('0.01'), m0))
    keep = AA <= 200*float(a)
    Aeq = np.vstack([np.ones(keep.sum()), Y[keep]/10, AA[keep]/float(a)]); beq = [1, float(G0)/10, 1]
    hi = linprog(-BB[keep], A_eq=Aeq, b_eq=beq, method='highs'); lo = linprog(BB[keep], A_eq=Aeq, b_eq=beq, method='highs')
    print(f"d/h={dh} frac={frac}: a*B(G)={float(a*B(mG)):.6f} a*LPmin={-0.0+float(a)*lo.fun:.6f}  a*LPmax={-float(a)*hi.fun:.6f} a*Psi={float(a*Psi):.6f}")
