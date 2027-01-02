#!/usr/bin/env python3
"""refC: free-field tests of Theorem VT, Lemma 6 and Corollaries 1, 2, 4.
Canonical real scalar, p_j = :d_0 phi d_j phi:.  [a(k),a*(k')] = (2 pi)^3 2 w delta.
W(E)^2 = ||P_E p_j(0) Om||^2 = (1/3) int int_{w1+w2<=E} w1^2 k2^2 dmu1 dmu2,  dmu = k dw/(4 pi^2)."""
import math
def gl(n):
    xs, ws = [], []
    for i in range(1, n+1):
        x = math.cos(math.pi*(i-0.25)/(n+0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n+1): p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
            dp = n*(x*p1-p0)/(x*x-1); dx = p1/dp; x -= dx
            if abs(dx) < 1e-15: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs, ws
GX, GW = gl(48)
def quad(f, a, b):
    if b <= a: return 0.0
    m, h = (a+b)/2, (b-a)/2
    return h*sum(w*f(m+h*x) for x, w in zip(GX, GW))
c0 = 1/(4*math.pi**2)
def W(E, m):
    if E <= 2*m: return 0.0
    if m == 0: return E**4*math.sqrt(1/(3*16*math.pi**4*1120))
    # substitute w = m cosh u to tame the square roots
    def inner(top): # int k2^3 dw2
        U = math.acosh(max(1.0, top/m)); return quad(lambda u: (m*math.sinh(u))**4, 0, U)
    U = math.acosh((E-m)/m)
    v = quad(lambda u: (m*math.cosh(u))**2*(m*math.sinh(u))**2*inner(E-m*math.cosh(u)), 0, U)
    return math.sqrt(c0*c0*v/3)
def N1(E, m):
    """lower bound for N(E): norm of the one-particle block, kernel w k'_j + w' k_j (rank two)"""
    if E <= m: return 0.0
    if m == 0: return E**4*c0/4/math.sqrt(3)
    U = math.acosh(E/m)
    A = c0*quad(lambda u: (m*math.cosh(u))**2*(m*math.sinh(u))**2, 0, U)
    B = c0*quad(lambda u: (m*math.sinh(u))**4, 0, U)/3
    return math.sqrt(A*B)
print("massless scalar: W(E)=w E^4, w=%.6g ;  8! w^2 = %.6g, 12/(16 pi^4) = %.6g (Wick)" % (W(1, 0), 40320*W(1, 0)**2, 12/(16*math.pi**4)))
print("one-particle bound N(E) >= %.6g E^4 , ratio to w: %.3f" % (N1(1, 0), N1(1, 0)/W(1, 0)))
# Maxwell and SU(2) free gluons: S t^8 = 2/pi^4 per vector
zM = 2/math.pi**4; wM = math.sqrt(zM/40320)
print("Maxwell: t^8 S = %.6g, w = %.6g ; three free gluons: t^8 S = %.6g" % (zM, wM, 3*zM))
def supq(fun, R, m, L, lo=1e-3, hi=1e5, n=700):
    best = 0
    for i in range(n+1):
        E = lo*(hi/lo)**(i/n)
        best = max(best, R**4*fun(E, m)/(1+R*E)**L)
    return best
print("\nupper bound on any admissible eps_L from the gapless free theories (V must fail):  w (4/(L-4))^4/(L/(L-4))^L")
for L in (5, 6, 8, 12):
    x = 4/(L-4.); print("  L=%2d scalar %.4g  Maxwell %.4g" % (L, W(1, 0)*x**4/(1+x)**L, wM*x**4/(1+x)**L))
print("\nmassive scalar m=1:  q(R)=R^4 sup W/(1+RE)^L ; the theorem says q(R) <= eps_L is possible only for R >= 1/(2m)")
for L in (5, 6, 8):
    row = []
    for mR in (0.001, 0.01, 0.1, 0.25, 0.5, 1, 2, 5, 10, 30):
        row.append("%.3g" % supq(W, mR, 1.0, L, 2.0, 1e7))
    print("  L=%d mR=0.001,.01,.1,.25,.5,1,2,5,10,30 : %s" % (L, " ".join(row)))
print("\nlower bound for C_L in Lemma 6 from the one-particle block, massive scalar m=1:  sup N1/(1+RE)^L : sup W/(1+RE)^L")
for L in (5, 6, 8, 10, 12):
    row = []
    for mR in (0.001, 0.1, 1, 10, 100):
        row.append("%.4g" % (supq(N1, mR, 1.0, L, 1.0, 1e7, 1500)/supq(W, mR, 1.0, L, 2.0, 1e7, 1500)))
    print("  L=%2d mR=.001,.1,1,10,100 : %s" % (L, " ".join(row)))
print("\nS(t) for the massive scalar: t^8 S(t) (Corollary 2)")
def S(t, m):
    # S = (1/3) (int w^2 e^{-tw} dmu)(int k^2 e^{-tw} dmu)
    f = lambda g: quad(lambda u: g(u)*math.exp(-t*m*(math.cosh(u)-1))*(m*math.sinh(u))**2, 0, math.acosh(1+60/(t*m)))*c0*math.exp(-t*m)
    return f(lambda u: (m*math.cosh(u))**2)*f(lambda u: (m*math.sinh(u))**2)/3
for t in (0.05, 0.5, 1, 2, 4, 8, 16): print("  mt=%-5g t^8 S = %.5g" % (t, t**8*S(t, 1.0)))
