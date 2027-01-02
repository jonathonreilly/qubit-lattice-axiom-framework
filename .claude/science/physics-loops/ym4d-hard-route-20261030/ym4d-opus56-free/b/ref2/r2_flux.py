# Referee 2: (1) 7b flux classes: |Z^(S)| <= Z^({P}) for every plane P in S; exact enumeration of Z_2 gauge theory on the 3-torus (2,2,2),(2,2,3) (tree gauge), all 8 twists.
# (2) constants of Proposition 10.
import numpy as np, itertools, math
from fractions import Fraction as F
def tables(dims):
    sites=list(itertools.product(*map(range,dims))); ix={v:i for i,v in enumerate(sites)}; d=3
    sh=lambda v,m: tuple((v[k]+(k==m))%dims[k] for k in range(d))
    # spanning tree
    seen={sites[0]}; tree=set(); stack=[sites[0]]
    while stack:
        v=stack.pop()
        for m in range(d):
            w=sh(v,m)
            if w not in seen: seen.add(w); tree.add((v,m)); stack.append(w)
    links=[(v,m) for v in sites for m in range(d)]; free=[l for l in links if l not in tree]; pos={l:i for i,l in enumerate(free)}
    planes=[(0,1),(0,2),(1,2)]; P=[]
    for v in sites:
        for k,(a,b) in enumerate(planes):
            mask=0
            for l in ((v,a),(sh(v,a),b),(sh(v,b),a),(v,b)):
                if l in pos: mask^=1<<pos[l]
            P.append((mask,k,v[a]==0 and v[b]==0))
    n=len(free); return n,P
def par(x):
    x=x.copy()
    for s in (32,16,8,4,2,1): x^=x>>s
    return (x&1).astype(np.int8)
for dims in ((2,2,2),(2,2,3)):
    n,P=tables(dims); N=1<<n; print("dims",dims,"free links",n)
    # energy split: E0 = sum over plaquettes off the twist stacks, Ek = sum over the stack of plane k
    E0=np.zeros(N,dtype=np.int16); Ek=[np.zeros(N,dtype=np.int16) for _ in range(3)]; x=np.arange(N,dtype=np.int64)
    for mask,k,st in P:
        s=1-2*par(x&mask)
        if st: Ek[k]+=s
        else: E0+=s
    for beta in (0.2,0.5,0.8,1.5):
        Z={}
        for e in itertools.product((0,1),repeat=3):
            en=E0+sum((1-2*e[k])*Ek[k] for k in range(3)); Z[e]=float(np.exp(beta*(en.astype(float)-len(P))).sum())/N
        ZS={S:sum((-1)**sum(a*b for a,b in zip(S,e))*Z[e] for e in Z)/8 for S in Z}
        ok=all(abs(ZS[S])<=ZS[tuple(int(k==j) for j in range(3))]*(1+1e-12) for S in ZS for k in range(3) if S[k])
        print("  beta=%.1f ok=%s"%(beta,ok)," ".join("%s:%.3e"%("".join(map(str,S)),ZS[S]/ZS[(0,0,0)]) for S in sorted(ZS)))
c=F(216,100); l=F(1,300); b=[l]
for _ in range(3): b.append(2*b[-1]+c*b[-1]**2)
print("Prop 10: b_k =",["%.6f"%float(v) for v in b],"b_3<1/36:",b[3]<F(1,36)," (1+cb_3)==(1+cl)^8:",1+c*b[3]==(1+c*l)**8," sum/l^2 = %.3f <270"%float(c*(8*b[0]**2+4*b[1]**2+2*b[2]**2+b[3]**2)/l**2))
print("7b variational: sum_k 16^{-k-1}=1/15 -> threshold 1/1500 by pigeonhole; at D itself 1/1600:",F(1,100)/15==F(1,1500),F(1,100)/16==F(1,1600))
