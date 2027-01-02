# Guide: best admissible window for the square-norm route.  (Z5): K <= F(w) * N2, N2 = root of the remaining sum.
# (O) with K_tail = 0 (full sum), q = 1: K < (1+alpha) log(gamma)/(kappa log 2).  Window: (2-gamma) u >= log 5041.
import math
kap = 11/(3*math.pi**2); L = math.log(5041)
F = lambda w: (1+math.exp(-w))*math.exp(w/2)/w
def need(g, u):
    ws = [u + (g-1)*u*i/400 for i in range(401)]
    return math.log(g)/(kap*math.log(2))/max(F(w) for w in ws)
best = max((need(1+i/2000, L/(1-i/2000)), 1+i/2000) for i in range(1, 1901))  # gamma <= 1.95; beyond that exp overflows and the window is far worse
g = best[1]; u = L/(2-g)
print("largest admissible N2/(1+alpha) over all windows: %.5f at gamma %.4f, u %.3f, gamma u %.3f; F at the top %.2f; allowance K/(1+alpha) %.4f"
      % (best[0], g, u, g*u, F(g*u), math.log(g)/(kap*math.log(2))))
for g in (1.05, 1.1, 1.25, 1.5, 1.75, 1.9):
    u = L/(2-g); print("gamma %.2f u %.3f: N2/(1+alpha) <= %.3e" % (g, u, need(g, u)))
print("example window u=18, gamma=1.5: N2/(1+alpha) <= %.3e" % need(1.5, 18.0))
# same with an order-m norm, (N): prefactor (1+s)^{1/m}(s^{-1/m}+1)/w, m the least power of two >= gamma u
def Fm(w, m): return (1+math.exp(-w))**(1/m)*(math.exp(w/m)+1)/w
for g, u in ((1.1, L/0.9), (1.5, 18.0), (1.75, L/0.25), (1.9, L/0.1)):
    m = 2
    while m < g*u: m *= 2
    ws = [u + (g-1)*u*i/400 for i in range(401)]
    print("order-m norm: gamma %.2f u %.2f m %d: N_m/(1+alpha) <= %.3f" % (g, u, m, math.log(g)/(kap*math.log(2))/max(Fm(w, m) for w in ws)))
