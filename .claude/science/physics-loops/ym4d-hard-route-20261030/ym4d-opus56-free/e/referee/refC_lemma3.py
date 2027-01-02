#!/usr/bin/env python3
"""refC: checks of the three harmonic-measure estimates in Lemma 3 (b = 1/16, B = 8(X+1)).
Standard library only."""
import math, cmath
b = 1/16.

def gauss_legendre(n):
    xs, ws = [], []
    for i in range(1, n+1):
        x = math.cos(math.pi*(i-0.25)/(n+0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n+1):
                p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
            dp = n*(x*p1-p0)/(x*x-1)
            dx = p1/dp
            x -= dx
            if abs(dx) < 1e-15: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs, ws
GX, GW = gauss_legendre(40)
def quad(f, a, c, pieces=1):
    s = 0.0
    for p in range(pieces):
        lo = a+(c-a)*p/pieces; hi = a+(c-a)*(p+1)/pieces
        m, h = (lo+hi)/2, (hi-lo)/2
        s += h*sum(w*f(m+h*x) for x, w in zip(GX, GW))
    return s

print("(1) half plane, slit [-b,b], point is, B<=s<=2B:  min of B*(2/pi)atan(b/s)")
for X in (1, 2, 10, 100, 1e4, 1e6):
    B = 8*(X+1)
    v = min(B*(2/math.pi)*math.atan(b/(B*(1+k/100.))) for k in range(101))
    print("   X=%-9g B*omega_min=%.6f" % (X, v))

def green_disc(z, y, rho):           # y real
    return math.log(abs((rho*rho - z*y)/(rho*(z-y))))

def solve(A, r):
    n = len(r); M = [row[:]+[r[i]] for i, row in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(i+1, n):
            f = M[k][i]/M[i][i]
            for j in range(i, n+1): M[k][j] -= f*M[i][j]
    x = [0]*n
    for i in range(n-1, -1, -1):
        x[i] = (M[i][n]-sum(M[i][j]*x[j] for j in range(i+1, n)))/M[i][i]
    return x

def true_omega(X, rho, N=8, Q=64):
    """harmonic measure of the slit at X in the disc |z|<rho (equilibrium density, Chebyshev expansion)"""
    phis = [math.pi*(i+0.5)/N for i in range(N)]
    ths = [math.pi*(q+0.5)/Q for q in range(Q)]
    A = []
    for ph in phis:
        row = []
        x = b*math.cos(ph)
        for n in range(N):
            sing = math.log(2/b) if n == 0 else math.cos(n*ph)/n
            smooth = sum(math.log(abs(rho - x*b*math.cos(t)/rho))*math.cos(n*t) for t in ths)/Q
            row.append(sing+smooth)
        A.append(row)
    a = solve(A, [1.0]*N)
    return sum(sum(a[n]*math.cos(n*t) for n in range(N))*green_disc(X, b*math.cos(t), rho) for t in ths)/Q

print("(2) disc |z|<B/2, slit [-b,b], point X")
print("   X        min Green(X,y)   sup potential/(2b)  log B+1+log(1/b)   u(X)/sup u   true omega   true omega*log(2+B)")
for X in (1, 1.5, 2, 5, 10, 100, 1e3, 1e4, 1e6):
    B = 8*(X+1); rho = B/2
    gm = min(green_disc(X, -b+2*b*k/200., rho) for k in range(201))
    # sup of the potential: on the slit; compute at points of the slit with the exact log integral
    def pot_on_slit(x):
        L = lambda d: d*math.log(d)-d if d > 0 else 0.0
        sing = -(L(b-x)+L(b+x))
        sm = quad(lambda y: math.log(abs(rho-x*y/rho)), -b, b)
        return sing+sm
    sup = max(pot_on_slit(-b+2*b*k/200.) for k in range(201))
    uX = quad(lambda y: green_disc(X, y, rho), -b, b)
    om = true_omega(X, rho)
    print("   %-8g %.6f        %.6f            %.6f          %.6f     %.6f     %.4f" % (X, gm, sup/(2*b), math.log(B)+1+math.log(1/b), uX/sup, om, om*math.log(2+B)))

print("(3) half plane, slit i[B,2B]: scaled potential U(t)=int_1^2 log|(t+is)/(t-is)| ds")
def U(t):
    # antiderivative of log|s - c| for complex c : Re((s-c)log(s-c)-(s-c)); write |t+is|=|s - i t|, |t-is| = |s + i t|
    def P(s, c):
        w = s-c
        if abs(w) == 0: return 0.0
        return (w*cmath.log(w)-w).real
    c1, c2 = 1j*t, -1j*t   # t+is = i(s - i t) ; t - is = -i(s + i t)
    # the segment s in [1,2] could meet the cut of log only if c is real in (1,2): treat separately
    def J(c):
        if abs(c.imag) < 1e-14 and 1 < c.real < 2:
            L = lambda d: d*math.log(d)-d
            return L(c.real-1)+L(2-c.real)
        return P(2, c)-P(1, c)
    return J(c1)-J(c2)
best = max((U(complex(x/50., y/200.)), x/50., y/200.) for x in range(0, 101) for y in range(1, 801))
print("   sup U = %.6f at t=(%.3f,%.3f)  (so potential <= %.4f B)" % (best+(best[0],)))
for e in (1e-6, 1e-3, 0.1, 0.5, 0.9):
    print("   eta/B=%-7g U(i eta)/(2 eta log2) = %.9f" % (e, U(complex(0, e))/(2*e*math.log(2))))

print("(4) explicit exponent: kappa = c eta/(B^2 log(2+B)), smallest c over X")
cmin = 1e9
for k in range(0, 121):
    X = 10**(k/20.); B = 8*(X+1)
    w1 = (2/math.pi)*math.atan(b/(2*B)); w2 = 1/(math.log(B)+1+math.log(1/b)); w3 = 2*math.log(2)/(best[0]*B)
    cmin = min(cmin, w1*w2*w3*B*B*math.log(2+B))
print("   c = %.6f > 0" % cmin)
print("(5) last step: 1/128 + e^-5 = %.7f <= 1/64 = %.7f : %s" % (1/128+math.exp(-5), 1/64., 1/128+math.exp(-5) <= 1/64.))
print("(6) sample functions F(t,z)=((1-exp(i lam (t-z)))/2)^n : |F(0,X)| <= eta K + delta^kappa ?")
ok = True; worst = 0
for X in (1, 2, 5, 20):
    B = 8*(X+1)
    w1 = (2/math.pi)*math.atan(b/(2*B)); w2 = 1/(math.log(B)+1+math.log(1/b)); w3 = 2*math.log(2)/(best[0]*B)
    for n in (1, 2, 5, 20, 100):
        for lam in (math.pi/X, 0.3, 1.0):
            if lam*b > math.pi/2: continue
            delta = abs(math.sin(lam*b))**n
            K = max(1.0, lam*math.sqrt(n*n/4.+n/4.))
            val = abs(math.sin(lam*X/2))**n
            for eta in (1/(128*K), 1/(8*K), 1/(2*K)):
                bound = eta*K+delta**(w1*w2*w3*eta)
                ok &= val <= bound+1e-12; worst = max(worst, val/bound)
print("   all satisfied:", ok, " worst ratio %.4f" % worst)
