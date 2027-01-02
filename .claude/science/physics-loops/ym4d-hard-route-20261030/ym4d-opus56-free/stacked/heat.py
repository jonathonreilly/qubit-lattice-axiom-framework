# GUIDE: is s<H>_s increasing (static sum over the whole circle >= 0)?  -d log L/d log s from the Golden-Thompson/classical side is not enough,
# so use path-integral-free check: spectrum of H on ALL colour-singlet states of the toy H=p^2/2+(x^2y^2+y^2z^2+z^2x^2)/2 on R^3 and of x^2y^2/2 on R^2.
import numpy as np, scipy.sparse as sp, scipy.linalg as la
def osc(n,w):
    a=sp.diags(np.sqrt(np.arange(1,n+6)),1); q=(a+a.T)/np.sqrt(2*w); d=np.sqrt(w/2)*(a-a.T)
    return (q@q).tocsr()[:n,:n],(-.5*d@d).tocsr()[:n,:n]
q,k=osc(70,2.2); 
def sect(p,m): 
    i=np.arange(p,70,2); return q[i][:,i],k[i][:,i],sp.identity(len(i))
ev=[]
for p in (0,1):
    for r in (0,1):
        qa,ka,Ia=sect(p,0); qb,kb,Ib=sect(r,0)
        H=(sp.kron(ka,Ib)+sp.kron(Ia,kb)+.5*sp.kron(qa,qb)).toarray(); ev.append(la.eigvalsh(H))
e=np.sort(np.concatenate(ev)); 
print("x^2y^2/2 on R^2: lowest levels",e[:6])
for s in (.3,.5,1.,2.,3.,5.,8.):
    w=np.exp(-s*(e-e[0])); Z=w.sum(); m=(w*e).sum()/Z; v=(w*e*e).sum()/Z-m*m
    print("s=%.1f  s<H>=%.4f   d/ds(s<H>)=<H>-s Var H=%+.4f"%(s,s*m,m-s*v))
