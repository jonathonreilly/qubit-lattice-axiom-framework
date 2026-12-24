# Check of the numbers in 6.18: SU(2) with n massless adjoint Majorana (Weyl) fermions.
# Two-loop zero of the beta function, Landau-gauge ghost exponent, and Gribov's sum over scales.
from math import pi, log
CA=CR=T=2.0
for n in (4,5):
    b0=11/3*CA-2/3*n*T
    b1=34/3*CA**2-n*T*(10/3*CA+2*CR)
    x=-b0/b1 if b0>0 and b1<0 else None          # x = g*^2/(16 pi^2)
    if x is None: print(n,b0,b1); continue
    alpha=4*pi*x
    gam=2*0.75*CA*x                              # ghost dressing ~ q^{-gam}
    glu=13/6*CA-2/3*n*T                          # gluon anomalous dimension coefficient
    print("n=%d b0=%.4f b1=%.4f g*^2/16pi^2=%.5f alpha*=%.4f gamma=%.5f; check b0=glu+2*ghost: %.4f"%(n,b0,b1,x,alpha,gam,glu+2*0.75*CA))
    # sum over scales with u = g^2 q^2 D(q) = g*^2 (q/Lam)^{2 gam}, weight 3/(16 pi^2)
    N=400000; h=400.0/N
    s=sum(gam*pow(2.718281828459045,-2*gam*(k+0.5)*h) for k in range(N))*h
    print("  sum over the first %.0f e-folds: %.4f (limit 1/2)"%(400,s), " 1-exp(-2*gam*400)=%.4f"%(1-2.718281828459045**(-2*gam*400)))
