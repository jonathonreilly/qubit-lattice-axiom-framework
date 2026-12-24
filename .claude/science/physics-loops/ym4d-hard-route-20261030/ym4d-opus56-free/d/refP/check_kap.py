# Referee P. Line 1676: "Fix kap such that the variance is 1".  Variance of <phi,Y> (phi = om_2 1_q, colour i) on the infinite base is
# 2s * s * V(s)/w, so kap = kap(w); W (hence w) may depend on N (line 1642).  Repair: keep kap fixed; then the argument of f is
# sigma X with sigma^2 = 1/w, and the first Hermite coefficient is sigma P(|X|<1/sigma), bounded below for w in [c_2, C_2].
import math
def P(z): return math.erf(z/math.sqrt(2))
def f1_quad(sig,n=40000,L=9.0):
    h=2*L/n; t=0
    for i in range(n):
        x=-L+(i+.5)*h; t+=x*max(-1,min(1,sig*x))*math.exp(-x*x/2)*h
    return t/math.sqrt(2*math.pi)
for w in (0.1,0.25,0.5,1,2,4,10):
    s=1/math.sqrt(w); print('w=%5.2f sigma=%.3f  f_1 = %.4f  (quadrature %.4f)'%(w,s,s*P(1/s),f1_quad(s)))
