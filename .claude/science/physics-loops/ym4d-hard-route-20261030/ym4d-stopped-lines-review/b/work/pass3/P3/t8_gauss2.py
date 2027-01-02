# As t8_gauss.py, with the global colour rotation removed: the last temporal link over the origin is fixed to 1 (exact by Haar invariance, bottom wall trivial).
import numpy as np
src=open("work/pass3/P3/t8_gauss.py",encoding="utf-8").read().split("def F(s")[0]
src=src.replace("for x in sites: idx[(s-1,x,0)]=len(idx)","for x in sites[1:]: idx[(s-1,x,0)]=len(idx)")
ns={}; exec(src,ns); build=ns["build"]
def logdet(H):
    w=np.linalg.eigvalsh(H); assert w[0]>1e-8,w[:4]; return np.log(w).sum()
def F(s,h):
    l=[logdet(build(s,a)) for a in (-h,0,h)]
    return 0.5*(l[0]+l[2]-2*l[1])/h**2
for s in (2,3,4):
    a,b=F(s,0.05),F(s,0.1)
    print("s=%d  F = %.6f (h=.05) %.6f (h=.1)  extrapolated %.6f"%(s,a,b,(4*a-b)/3),flush=True)
print("raw output of work/t9/gauss.out: -0.219940, -0.509649, -0.791455")
