# Guide: real-space projection lower bound for v2 = ||P v||^2 (2x2 square flux variance, one colour)
# v2 >= <da,v>^2/||da||^2 for any link field a. Optimize a over a window; then round to integers (exact Fractions).
import itertools, numpy as np
from fractions import Fraction
def run(r, r34):
    rng=[range(-r,3+r),range(-r,3+r),range(-r34,r34+1),range(-r34,r34+1)]
    links=[(z,mu) for z in itertools.product(*rng) for mu in range(4)]
    idx={l:i for i,l in enumerate(links)}
    E=lambda mu: tuple(1 if k==mu else 0 for k in range(4))
    add=lambda z,w: tuple(a+b for a,b in zip(z,w))
    plaqs={}
    for (z,mu) in links:
        for nu in range(4):
            if nu==mu: continue
            # plaquettes containing link (z,mu): base z (mu<nu or nu<mu) and base z-e_nu
            for base in (z, add(z,tuple(-x for x in E(nu)))):
                a,b=min(mu,nu),max(mu,nu)
                plaqs[(base,a,b)]=1
    P=list(plaqs); 
    rows=[]
    import scipy.sparse as sp
    data=[];ri=[];ci=[]
    for k,(z,m,n) in enumerate(P):
        for (l,s) in (((z,m),1),((add(z,E(m)),n),1),((add(z,E(n)),m),-1),((z,n),-1)):
            if l in idx: data.append(s);ri.append(k);ci.append(idx[l])
    Dm=sp.csr_matrix((data,(ri,ci)),shape=(len(P),len(links)))
    v=np.zeros(len(P))
    for z in [(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,1,0,0)]:
        v[P.index((z,0,1))]=1
    M=(Dm.T@Dm).toarray(); b=Dm.T@v
    x,*_=np.linalg.lstsq(M,b,rcond=None)
    val=b@x
    return val,x,links,idx,Dm,v,P
for r,r34 in [(0,0),(0,1),(1,1),(2,2)]:
    val,*_=run(r,r34); print(r,r34,val)
print('---- optimal a in window (0,1), normalized to boundary link (0,0,0,0),mu=0')
val,x,links,idx,Dm,v,P=run(0,1)
x=x/x[idx[((0,0,0,0),0)]]
for l,i in sorted(idx.items(), key=lambda t:-abs(x[t[1]])):
    if abs(x[i])>1e-3: print(l, round(x[i],4))
