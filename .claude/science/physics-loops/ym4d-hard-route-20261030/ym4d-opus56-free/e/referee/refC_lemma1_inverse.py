#!/usr/bin/env python3
"""refC: Lemma 1 (ii),(iii) in a case where the UNaveraged statement fails.
H = N on l^2, F = a^3 + (a*)^3 (symmetric, not essentially self-adjoint).
F(t) = e^{3it} a*^3 + e^{-3it} a^3, so Lambda = tau + diag + what(6) (a^6 + a*^6), what(k) = int w(t) cos(k t) dt.
Solve P_M Lambda u = e_0 and look at ||H^m u|| as M grows: with the bump average it converges, without (what=1) it does not."""
import math
def what(k, a, n=4000):
    s = z = 0.0
    for i in range(n):
        t = a*(-1+2*(i+.5)/n); w = math.exp(-1/(a*a-t*t)) if a*a-t*t > 1e-3*a*a*0+1e-300 else 0.0
        z += w; s += w*math.cos(k*t)
    return s/z
def what_scaled(k, a, n=4000):
    # weight exp(-1/(a^2-t^2)), normalised in log form so that small a is safe
    s = z = 0.0
    for i in range(n):
        t = a*(-1+2*(i+.5)/n); w = math.exp(-1/(a*a-t*t)+1/(a*a)); z += w; s += w*math.cos(k*t)
    return s/z
def run(q, tau, M, ms=(0, 2, 4)):
    # sites n = 6k <= M ; tridiagonal solve
    K = M//6+1
    d = []; e = []
    for k in range(K):
        n = 6*k
        d.append(tau+n*(n-1)*(n-2)+(n+1)*(n+2)*(n+3)); p = 1.0
        for r in range(1, 7): p *= n+r
        e.append(q*math.sqrt(p))
    # Thomas from the top so that u_0 is obtained first
    c = [0.0]*K; c[K-1] = d[K-1]
    for k in range(K-2, -1, -1): c[k] = d[k]-e[k]*e[k]/c[k+1]
    u = [1/c[0]]
    for k in range(1, K): u.append(-e[k-1]*u[-1]/c[k])
    return [math.sqrt(sum((x*(6*k)**m)**2 for k, x in enumerate(u))) for m in ms]+[u[0]]
tau = 1.0
for a in (1.0, 0.5, 0.2, 0.1):
    q = what_scaled(6, a); print("bump average a=%.2f, what(6)=%.9f" % (a, q))
    for M in (600, 6000, 60000, 600000): print("   M=%-7d ||u||=%.8g ||H^2 u||=%.8g ||H^4 u||=%.8g  u_0=%.10g" % ((M,)+tuple(run(q, tau, M))))
print("no average (what=1)")
for M in (600, 606, 6000, 6006, 60000, 600000, 600006): print("   M=%-7d ||u||=%.8g ||H^2 u||=%.8g ||H^4 u||=%.8g  u_0=%.10g" % ((M,)+tuple(run(1.0, tau, M))))
