# Free scalar checks for Pi(t) = t^4 p_1(t), units t=1, x = m t.  Pure Python.
import math

def Pi(x, n=4000):
    # Pi(x) = -(1/2pi^2) int_0^inf q^2 log(1-exp(-sqrt(q^2+x^2))) dq ; Simpson on [0,Q]
    Q = 60.0 + x
    h = Q/n
    s = 0.0
    for i in range(n+1):
        q = i*h
        w = 1 if i in (0, n) else (4 if i % 2 else 2)
        e = math.sqrt(q*q+x*x)
        if e == 0.0:
            f = 0.0
        else:
            f = -q*q*math.log(-math.expm1(-e))
        s += w*f
    return s*h/3/(2*math.pi**2)

def logM(x, p, tol=45.0):
    # log heat count on a cubic spatial torus of side p (time period 1), mass x
    k0 = 2*math.pi/p
    nmax = int(tol/k0)+1
    # group by n^2
    tot = 0.0
    r1 = {}
    for a in range(-nmax, nmax+1):
        r1[a*a] = r1.get(a*a, 0)+1
    r2 = {}
    for a, c in r1.items():
        for b, d in r1.items():
            r2[a+b] = r2.get(a+b, 0)+c*d
    lim = (tol/k0)**2
    for a, c in r1.items():
        for b, d in r2.items():
            s = a+b
            if s > lim: continue
            e = math.sqrt(x*x+k0*k0*s)
            tot += c*d*(-math.log(-math.expm1(-e)))
    return tot

print("Pi(0) =", Pi(1e-9), " pi^2/90 =", math.pi**2/90, " two photon polarisations:", math.pi**2/45)
print("\nPi(mt) for one free massive scalar")
for x in (0.01, 0.1, 0.5, 1, 2, 3, 5, 8, 10, 15, 20):
    v = Pi(x)
    print("  mt=%6.2f  Pi=%.6e  asympt (x/2pi)^1.5 e^-x=%.3e" % (x, v, (x/(2*math.pi))**1.5*math.exp(-x)))

print("\nmonotonicity used in the proof (t p1 and t^2 p1 decreasing in t), fixed m=1:")
prev = None; ok = True
for i in range(1, 60):
    t = 0.05*1.12**i
    P = Pi(t)
    a = P/t**3; b = P/t**2
    if prev and (a > prev[0]*(1+1e-9) or b > prev[1]*(1+1e-9)): ok = False
    prev = (a, b)
print("  holds on the grid:", ok)

print("\n(257'): log M(1;p^3) >= p^3 (1-p^-2)^3 Pi ; print ratio LHS/RHS (must be >=1)")
worst = 1e99
for x in (0.01, 0.1, 0.5, 1, 2, 4, 8, 12):
    row = []
    P = Pi(x)
    for p in (1.1, 1.5, 2, 3, 5, 8):
        r = logM(x, p)/(p**3*(1-p**-2)**3*P)
        worst = min(worst, r)
        row.append("%.4g" % r)
    print("  mt=%5.2f:" % x, row)
print("  smallest ratio:", worst)

print("\nsize of mt forced by Pi(t)(1+log t)^3 < c, free massive scalar")
def inv(c):
    lo, hi = 1e-9, 200.0
    if Pi(lo) < c: return 0.0
    for _ in range(80):
        mid = 0.5*(lo+hi)
        if Pi(mid, 1500) > c: lo = mid
        else: hi = mid
    return hi
for c in (0.1, 0.01, 1e-3):
    print("  c=%g:" % c, ["t=%g: mt>=%.3f" % (t, inv(c/(1+math.log(t))**3)) for t in (1, 10, 100, 1e4)])
