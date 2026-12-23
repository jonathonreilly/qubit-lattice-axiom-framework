# beta -> infinity at fixed D and u: d/du Phi -> G'_D(u) = -(3/2)[16 S_D(u) - S_2D(u)], S_D = sum_{k != 0} (xi p - q/xi)/(xi p + q/xi)
import numpy as np
def S(D,xis):
    e=4*np.sin(np.pi*np.arange(D)/D)**2
    p=np.round((e[:,None]+e[None,:]).ravel(),12); v,c=np.unique(p,return_counts=True)
    P,Q=np.meshgrid(v,v,indexing='ij'); W=np.outer(c,c).astype(float)
    m=(P+Q)>0; P,Q,W=P[m],Q[m],W[m]
    return np.array([(W*(x*P-Q/x)/(x*P+Q/x)).sum() for x in xis])
us=np.array([0.01,0.05,0.1,0.25,0.5,1,1.5,2,3,4,5,6,8,10,14,20])
xis=np.exp(us/2)
print("   D  "+" ".join(f"u={u:<7g}" for u in us)+"  limit 36D^2-22.5")
for D in (2,3,4,5,6,8,10,12,16,24,32):
    g=-1.5*(16*S(D,xis)-S(2*D,xis))
    print(f"{D:4d}  "+" ".join(f"{x:9.4f}" for x in g),f" {36*D*D-22.5:9.1f}")
