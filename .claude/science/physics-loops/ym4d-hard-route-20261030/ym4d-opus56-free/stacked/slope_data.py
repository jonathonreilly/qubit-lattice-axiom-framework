# B' from the two-loop data: c_1(N/2)/V^2 e^{N w} = A + B' N + (C + D N) e^{-(w2-w) N/2} + ...   (exact lattice energies)
import re, numpy as np
from slope_fit2 import shells
d={}
for f in ('slope_c1.txt','slope_c1b.txt'):
    for l in open(f):
        m=re.match(r'(\d+)x(\d+)x\d+x\d+ .*c1 = (\S+)',l)
        if m: d[(int(m[2]),int(m[1]))]=float(m[3])
for S in sorted({k[0] for k in d}):
    w=shells(S); Ns=np.array(sorted(n for s,n in d if s==S)); y=np.array([d[(S,n)]/(n*S**3)**2*np.exp(w[0]*n) for n in Ns]); N=Ns.astype(float)
    q=np.exp(-(w[1]-w[0])*N/2) if len(w)>1 else 0*N
    out=[]
    for cols in ([N**0,N],[N**0,N,q],[N**0,N,q,N*q],[N**0,N,q,N*q,q*q]):
        M=np.array(cols).T
        if S==1 and len(cols)>2 or len(Ns)<M.shape[1]: continue
        m=min(len(Ns),M.shape[1]+1); sc=1/y[-m:]; c,_,_,_=np.linalg.lstsq(M[-m:]*sc[:,None],y[-m:]*sc,rcond=None); out.append('%.8f (res %.0e)'%(c[1],abs(M[-m:]@c-y[-m:]).max()/y[-1]))
    print('S=%d  B\' from fits of increasing order:'%S,'  '.join(out))
