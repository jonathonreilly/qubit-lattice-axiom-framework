# GUIDE only: at which finite stage does a massless field fail (18) with r=3/2, C=4, and (24),(33)?
import math
def second(p,T): return T**-p-2*(T+1)**-p+(T+2)**-p     # N at reflected separation T for a t^-p two-point function
def run(p,t0,d,r=1.5,C=4.0,kmax=400):
    v=[second(p,2*(t0+i*d)) for i in range(kmax+2)]; l=[v[i]-v[i+1] for i in range(kmax+1)]
    out=[]
    for k in range(1,60):
        lhs=l[0]+sum(r**(2*i)*l[i] for i in range(1,k))+r**(2*(k-1))*v[k]
        rhs=C*(l[0]+(1-1/r)**2*sum(r**(2*i)*l[i] for i in range(1,k)))
        out.append(lhs<=rhs)
    ok=[k+1 for k,b in enumerate(out) if b]; bad=[k+1 for k,b in enumerate(out) if not b]
    return v,l,(max(ok) if ok else 0),(min(bad) if bad else None),v[1]/v[0]
print("t^-p two-point function; F at time t0 (difference with step 1); near walls every d; far wall forgotten")
for name,p in (("F_12, free photon",4),("two-photon stress X",8)):
    for t0,d in ((1,1),(1,2),(1,4),(4,1),(16,1),(64,1),(256,1)):
        v,l,kok,kbad,ratio=run(p,t0,d)
        print(" %-22s t0=%3d d=%d : v_1/v_0=%.4f ; (18) r=3/2,C=4 holds up to k=%s, first failure k=%s"%(name,t0,d,ratio,kok,kbad))
for R in (1.01,1.05,1.2,1.5):
    for name,p in (("F_12",4),("X",8)):
        s=0; k=None
        for i in range(0,20000):
            vi=second(p,2.0*(1+i)); vj=second(p,2.0*(2+i))
            lg=2*i*math.log(R)+math.log(max(vi-vj,1e-300)); s+=math.exp(min(lg,300))
            if s>2*second(p,2.0): k=i+1; break
        print(" (24) R=%.2f %-5s: partial sum first exceeds 2N_0 at k=%s"%(R,name,k))
