# Referee B: independent check of Lemma P (section 2.2) and of its table. Standard library only.
from math import log, log1p, exp, expm1, sqrt, sinh, cosh, acosh, asinh
from fractions import Fraction as Fr
import random

def x_of(eta):                       # largest x=1-p0 < 1/2 compatible with  P >= e^-eta and P <= 1-2x(1-x)
    q = -expm1(-eta)
    return q / (1 + sqrt(1 - 2*q))   # = (1-sqrt(1-2q))/2 , stable
def loss_bound(eta): return -1.5*log1p(-x_of(eta))
print("--- the constant 1/91")
for den in (89, 90, 90.25, 91, 92):
    print("eta=1/%-6s q=%.9f x=%.9f  a=%.9f (1/180=%.9f)  1.5 log(1+a)=%.9f  1/120=%.9f  ok=%s"
          % (den, -expm1(-1/den), x_of(1/den), x_of(1/den)/(1-x_of(1/den)), 1/180, loss_bound(1/den), 1/120, loss_bound(1/den) <= 1/120))
# sharp value of 1/eta for the thresholds 1/120 and 1/85
for l in (1/120, 1/85, 0.01179):
    x = -expm1(-l/1.5); eta = -log1p(-2*x*(1-x))
    print("threshold l=%.6f : sharp 1/eta = %.4f" % (l, 1/eta))
print("--- random and adversarial spectra: does -log P <= 1/91 imply l(u) <= 1/120 ?")
random.seed(5); worst = 0; tested = 0
for trial in range(400000):
    n = random.choice((1, 1, 2, 3, 5, 10, 40))
    scale = 10**random.uniform(-5, -0.5)
    q = [min(1.0, scale*random.random()**random.choice((0.2, 1, 4))) for _ in range(n)]
    a = sum(q); P = (1+sum(t*t for t in q))/(1+a)**2
    if -log(P) <= 1/91:
        tested += 1
        l = 1.5*log1p(a) - log1p(sum(t**1.5 for t in q))
        worst = max(worst, l)
print("spectra passing the hypothesis: %d, largest l(u) = %.6f, 1/120 = %.6f" % (tested, worst, 1/120))
print("--- conversions of the tools for one shape, target -log P <= 1/91, and for Phi <= 1/100 on four shapes (1/1500 each)")
for name, eta in (("1/91", 1/91), ("1/1500", 1/1500), ("1/1536", 1/1536)):
    q = -expm1(-eta)
    v = sqrt(-expm1(-eta/2))
    print("target %-7s slab-purity: eps+delta <= 1/%.4f ; return-direction: Q~ <= 1/%.3f, LQ <= 1/%.1f ; window: V0 <= 1/%.3f"
          % (name, 1/v, 2/q, 8/q**2, 1/q))
print("184 Q~<=1  -> -log P <= 1/%.4f ; 66980 LQ<=1 -> 1/%.4f ; 3002 Q~<=1 -> 1/%.3f ; 18024008 LQ<=1 -> 1/%.3f"
      % tuple(-1/log1p(-t) for t in (2/184, sqrt(8/66980), 2/3002, sqrt(8/18024008))))
print("slab 1/13.6 -> -log P <= 1/%.4f ; 1/54.8 -> 1/%.3f ; note's own 1/55 + 1/131072 -> 1/%.3f"
      % tuple(-1/(2*log1p(-v*v)) for v in (1/13.6, 1/54.8, 1/55+1/131072)))
print("--- window-energy, large m: V0 <= 1/cosh^2(sqrt(2/g)) for constant g m^2")
for g in (1/12, 1/4.4, 1/4.35, 1/4.34):
    V0 = 1/cosh(sqrt(2/g))**2
    print("g=1/%.3f V0 <= %.6f = 1/%.2f, -log(1-V0) = 1/%.3f, full heat-bath test needs w D >= %.3f" % (1/g, V0, 1/V0, -1/log1p(-V0), 4*sqrt(2/g)))
def A(m, d):                         # exact recurrence of the note
    a0, a1 = 0.0, 1.0
    for _ in range(m-1): a0, a1 = a1, 2*(1+d)*a1 - a0
    return a1
print("exact finite-m form (choose d with C x d = 1, C = g m^2): V0 <= (C/2)/(A_m^2 + C/2)")
for g in (1/12, 1/4.4):
    for m in (11, 12, 16, 24, 48, 100, 1000):
        C = g*m*m; d = (-1+sqrt(1+4/C))/2           # C(1+d)d = 1
        V0 = (C/2)/(A(m, d)**2 + C/2)
        print("  g=1/%.1f m=%4d d=%.6f V0<=1/%.3f  -log(1-V0)<=1/%.3f %s" % (1/g, m, d, 1/V0, -1/log1p(-V0), "ok" if -log1p(-V0) <= 1/91 else "NOT below 1/91"))
print("--- (E4) => gap: the iteration of Theorem E, redone")
def sigma(l, kap):                   # inverse of h(s)=kap log(1+s)-log(1+s^kap) on [0,1]
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo+hi)/2
        if kap*log1p(mid)-log1p(mid**kap) < l: lo = mid
        else: hi = mid
    return hi
l = 1/120; u = 1
for step in range(5):
    b = l
    for k in range(3):
        assert b < 0.5*log(2)
        b = 2*b + 2*log1p(sigma(b, 1.5)**1.5)
    s3 = sigma(b, 1.5)
    l3 = 2*log1p(s3**1.5); lnew = 1.5*log1p(s3*s3)
    print("  from l(%du) <= %.6f: b3 = %.5f, s(2u;(6u)^3) <= %.6f, l3(%du) <= %.5f, l(%du) <= %.6f" % (u, l, b, s3, 3*u, l3, 2*u, lnew))
    l = lnew; u *= 2
