from spectral import *
import time
t0=time.time()
flat=lambda s:0.0
def gfun(c): return lambda s: math.log(1-c/math.log(math.e+math.sqrt(s)))
# radiative tails: massive atom plus eps * constant density
for eps in (1e-2,1e-6,1e-12,1e-24,1e-48):
    pts=atom(1.0,0.0)+density(flat,-30*M//2,-1,math.log(eps))
    analyse(Spec(f"atom m=1 + {eps:g}*flat radiation",pts,0.0),-4*M,11*M)
# massive continuum + tiny radiation of a faster power (s^2 density)
for eps in (1e-6,1e-24):
    pts=density(flat,0,6*M)+density(lambda s:2*math.log(s),-15*M,-1,math.log(eps))
    analyse(Spec(f"cont. above 1 + {eps:g}*s^2 radiation",pts,0.0),-4*M,11*M)
# light atom of tiny weight
for m,eps in ((2**-3,1e-8),(2**-6,1e-16),(2**-6,1e-40),(2**-10,1e-30)):
    pts=atom(1.0,0.0)+atom(m,math.log(eps))
    analyse(Spec(f"atom 1 + {eps:g}*atom m={m:g}",pts,m),-4*M,22*M)
# cascade of three
pts=atom(1.0,0.0)+atom(2**-4,-60.0)+atom(2**-9,-200.0)
analyse(Spec("cascade 1, 2^-4, 2^-9",pts,2.0**-9),-4*M,21*M)
# sharp continuum edge, g-control
for c in (0.3,):
    pts=density(gfun(c),0,8*M)
    analyse(Spec(f"g(c={c}) * 1(s>=1)",pts,1.0),-5*M,11*M)
    pts=density(gfun(c),-20*M,8*M)
    analyse(Spec(f"g(c={c}) alone",pts,0.0),-5*M,14*M)
print("elapsed %.1f s"%(time.time()-t0))
