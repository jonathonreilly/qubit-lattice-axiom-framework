# Guide for the checker's new argument C-1 only. Funk-Hecke: the g-average of
# 1/(1+lam^2-2 lam n.m) over n is g(m) * (1/2) int P2(x)/(1+lam^2-2 lam x) dx.
# Criterion written first: with kappa = (1-lam^2)/4 (s = 1) the surviving amplitude
# 8*kappa^2*I2(lam) must fall like eps^2 log(1/eps); ratio to that must stay bounded.
import math
def I2(lam,n=200000):
    # substitution 1-x = y^2 resolves the peak at x = 1
    s=0.0; L=math.sqrt(2.0)
    for k in range(n):
        y=L*(k+0.5)/n; x=1-y*y
        s+=(3*x*x-1)/2/(1+lam*lam-2*lam*x)*2*y*L/n
    return s/2
for eps in (0.2,0.1,0.05,0.025,0.0125):
    lam=1+1.5*eps; kap=(1-lam*lam)/4
    A=8*kap*kap*I2(lam)
    print("eps=%.4f amplitude=%.4e ratio=%.4f"%(eps,A,A/(eps*eps*math.log(1/eps))))
