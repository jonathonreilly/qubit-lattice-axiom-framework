#!/usr/bin/env python3
"""refC: Lemma 4 on F = phi(f), xi = Omega, free massless scalar, f(t,x)=exp(-i kappa t) g(t) s(|x|),
g, s bumps of radius 1/16 (support inside |t|+|x|<1/8).  d=||F Om||=||f^+||, ||F* Om||=||f^-||, K=||w f^+||/||f^+||.
For F = N^{-1/2} sum_a phi_a(f) on N copies all three numbers are the same (it is one free field), so N drops out."""
import math
r0 = 1/16.; n = 400
ts = [r0*(-1+2*(i+.5)/n) for i in range(n)]; gw = [math.exp(-1/(1-(t/r0)**2)) for t in ts]; dt = 2*r0/n
def ghat(w): return sum(g*math.cos(w*t) for g, t in zip(gw, ts))*dt
def shat(k):
    h = r0/n; s = 0.0
    for i in range(n):
        r = (i+.5)*h; s += math.exp(-1/(1-(r/r0)**2))*r*r*(math.sin(k*r)/(k*r) if k*r > 1e-9 else 1.0)
    return 4*math.pi*s*h
dw = 1.0; W = [dw*(i+.5) for i in range(1600)]
S2 = [shat(w)**2 for w in W]
G = {}
def gh(w):
    w = abs(w)
    if w not in G: G[w] = ghat(w)
    return G[w]
print("kappa     K        ||f+||/||f-||    log ratio / (K^3 log(2+K))")
best = 0
for kap in (0, 5, 10, 20, 40, 80, 160, 320, 640):
    P = sum(w*s*gh(w-kap)**2 for w, s in zip(W, S2)); M = sum(w*s*gh(w+kap)**2 for w, s in zip(W, S2)); Q = sum(w**3*s*gh(w-kap)**2 for w, s in zip(W, S2))
    K = max(1, math.sqrt(Q/P)); lr = .5*math.log(P/M); best = max(best, lr/(K**3*math.log(2+K)))
    print("%5g  %8.2f  %14.6g   %.3g" % (kap, K, math.exp(lr), lr/(K**3*math.log(2+K))))
print("largest value of the last column: %.3g ; the proof's C is astronomically larger, so no contradiction" % best)
