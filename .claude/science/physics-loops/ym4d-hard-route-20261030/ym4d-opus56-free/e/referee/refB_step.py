# Referee B, item 6.1 and the GUIDE sizes of 4.2.  Standard library only.
from math import log, log1p, exp, expm1, sqrt, pi
# --- (a) root of (307) of transfer.md (Theorem 36) and the threshold it gives in the normalisation of (E4):
#     r F(T;(rT)^3) - F((rT)^4) = r D ,  D <= d_r(s) = log(1+s) - log(1+s^r)/r
def lhs(s, r): return log(1/s)*(1 - 4*s**(r-1)*(1+s)/(1+s**r)) - 3*(1+s)*log1p(s)/s
def root(r):
    lo, hi = 1e-12, 0.5
    # positive for small s, negative later
    for _ in range(200):
        m = sqrt(lo*hi)
        if lhs(m, r) > 0: lo = m
        else: hi = m
    return lo
for r in (1.5, 2.0):
    s = root(r); d = log1p(s) - log1p(s**r)/r
    print("Theorem 36, r = %.2f: s_r = %.6f, r d_r(s_r) = %.6f = 1/%.2f" % (r, s, r*d, 1/(r*d)))
# --- (b) my own derivation of the limit of small steps.  With g_x = log(1+S_x), e_x = -d g_x/dx (x = power),
#     one step u = 1+h of the scale changes  b(kap) = kap g_1 - g_kap  by  h kap [ 3 g_1 + 4 e_kap - e_1 ]
#     (3: per-site monotonicity in three spatial sides of the short box; 4: one enlargement per side of the long box; e_1: the gain).
#     For which b does this stay <= 0 for EVERY spectrum with that b ?  one weight: scan; several weights: random search
def G(ws, x): return log1p(sum(w**x for w in ws))
def E(ws, x):
    S = sum(w**x for w in ws); return sum(w**x*log(1/w) for w in ws if w > 0)/(1+S)
def rate(ws, k, c=4): return k*(3*G(ws, 1) + c*E(ws, k) - E(ws, 1))
def b(ws, k): return k*G(ws, 1) - G(ws, k)
for k in (1.5, 2.0):
    lo, hi = 1e-6, 0.3
    for _ in range(100):
        m = (lo+hi)/2
        if rate([m], k) < 0: lo = m
        else: hi = m
    print("one weight, k = %.2f: step rate vanishes at w = %.6f, b = %.6f = 1/%.2f" % (k, lo, b([lo], k), 1/b([lo], k)))
for c in (3, 3.5, 4):
    lo, hi = 1e-6, 0.3
    for _ in range(100):
        m = (lo+hi)/2
        if rate([m], 1.5, c) < 0: lo = m
        else: hi = m
    print("   (what if only c = %.1f enlargements had to be paid, k = 1.5: 1/%.2f)" % (c, 1/b([lo], 1.5)))
import random
random.seed(3); best = 9
for t in range(300000):
    n = random.choice((2, 2, 3, 4, 8, 20)); w0 = 10**random.uniform(-3, -0.5); ws = [w0*random.random()**random.choice((0.1, 1, 5)) for _ in range(n)]
    if rate(ws, 1.5) >= 0: best = min(best, b(ws, 1.5))
print("k = 1.5, several weights: smallest b with nonnegative rate found = %.6f = 1/%.2f (one weight should be the worst)" % (best, 1/best))
# --- (c) dilute-gas GUIDE: glueball m = 3.78, first excited 2++ 5.6 (5 states), strings with E(b) = sqrt(b^2 - 2 pi/3) in 3 directions; units sqrt(sigma)
def psum(T, b, E0, dim, deg=1):
    N = 6; s = 0.0; w = 2*pi/b
    rng = range(-N, N+1)
    if dim == 3: it = ((i*i+j*j+k*k) for i in rng for j in rng for k in rng)
    else: it = ((i*i+j*j) for i in rng for j in rng)
    for q in it: s += exp(-T*sqrt(E0*E0+w*w*q))
    return deg*s
def F(T, b, strings=True):
    f = psum(T, b, 3.78, 3) + psum(T, b, 5.6, 3, 5)
    if strings:
        e2 = b*b - 2*pi/3
        if e2 <= 0: return float('inf')
        f += 3*psum(T, b, sqrt(e2), 2)
    return f
def solve(fun, target, lo, hi):
    for _ in range(60):
        m = (lo+hi)/2
        if fun(m) > target: lo = m
        else: hi = m
    return hi
e4 = lambda x: 1.5*F(2*x/3, x) - F(x, x)     # x = 3u, largest side
e0 = lambda D: 16*F(D, D) - F(2*D, 2*D)
e1 = lambda D: 2*F(D, 2*D) - F(2*D, 2*D)
for name, fun, ts in (("(E4), side 3u", e4, (1/120, 1/85, 1/70, 0.347, 0.6385)), ("(E0), side D", e0, (0.01, 6.931)), ("(E1), side D", e1, (0.01, 0.693))):
    print(name, "; ".join("threshold %.4g -> %.3f" % (t, solve(fun, t, 1.4475, 8)) for t in ts))
print("change of the side of (E4) from 1/85 to 1/70: %.2f %%" % (100*(1 - solve(e4, 1/70, 1.45, 8)/solve(e4, 1/85, 1.45, 8))))
