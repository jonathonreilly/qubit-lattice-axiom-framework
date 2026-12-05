"""GUIDE ONLY (floats). Block-method ceiling with row 2172/2173's exact tables as finite parts and all tails
set to zero, evaluated at the pole of T. Not a proof step: the tables have no Lean receipt and the finite
parts are forced lower bounds only for depths at least those of row 2172."""
from mpmath import mp, besseli, findroot, mpf, exp
mp.dps = 30
S = dict(zip(range(4,24,2),[8,336,2856,58880,1073240,20429584,403582824,8148633600,167916678888,3518381746704]))
Z = dict(zip(range(6,22,2),[48,8,720,5616,44016,369448,3245952,28078880]))
Hflat = {4:2,8:32,10:144,12:1210,14:10288}
def r(b): return besseli(2,b)/besseli(1,b)
def ceiling(beta0):
    t0 = 1+mpf(beta0)**2/24; rho = 2*t0/3; alpha = 1-3*(1-rho)/625; kappa = 2+mpf(7)/10*(1+rho)
    xp = (1/(15625*alpha))**(mpf(1)/6)
    U = sum(c*xp**n for n,c in S.items()) - 48*xp**6
    Zv = sum(c*xp**n for n,c in Z.items()); H = sum(2*c*xp**n for n,c in Hflat.items())
    P = Zv + U*H/(1-2*U)
    return xp*exp(-kappa*P), xp, P, kappa
for b in (0.80,0.81,0.812,0.8125,0.813,0.8135,0.814,0.8145,0.82):
    c,xp,P,k = ceiling(b)
    print(b, "r=%.7f"%r(b), "sup x e^{-kappa P_fin} = %.7f"%c, "xpole=%.7f P_fin=%.6f kappa=%.5f"%(xp,P,k), "blocked" if c<r(b) else "")
print("r(17/20) = %.8f  1/r = %.5f ; r_lo = %.8f"%(r(0.85),1/r(0.85),0.85/(4+0.85**2/6)))
print("beta with r = 1/4.93:", findroot(lambda b: r(b)-1/mpf('4.93'),0.83))
print("beta with r = (1/15600)^(1/6):", findroot(lambda b: r(b)-(mpf(1)/15600)**(mpf(1)/6),0.82))
