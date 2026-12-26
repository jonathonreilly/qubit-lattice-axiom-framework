"""Negative controls for adaptive.py: the same models with two wrong prices; violations show that the test can detect errors."""
"""Brute force test of the adaptive bound CCIII.1 on random binary models.
X=F_2^n.  Patches P=0..k-1 with marks B_P spanning K (possibly dependent).  An orbit (visible offer) has a base mark, a list of
patches with one hidden fair bit each, a weight (sum over all bit choices), and for each hidden bit 3 visits on the 4 vertices of the patch
(entrance, exit fixed, middle vertex depends on the bit).  Multiplier g = prod_u rho^{(visits-1)_+}.
True sum: all minimal zero-sum multisets through a root, weights prod w / prod mult! * g(total visits).
Price: (1387) with the sups computed exactly in the model (first and intermediate offers separately)."""
import random,sys
from itertools import product,combinations_with_replacement
from math import factorial
from collections import Counter,defaultdict
def span(vs):
    S={0}
    for v in vs:
        if v not in S: S|={a^v for a in S}
    return S
def rank(vs):
    r=0;S={0}
    for v in vs:
        if v not in S: S|={a^v for a in S}; r+=1
    return r
def subspaces(K):
    """all subspaces of the set K (closed under xor)"""
    out={frozenset([0])}; frontier=[frozenset([0])]
    while frontier:
        nf=[]
        for S in frontier:
            for v in K:
                if v not in S:
                    T=frozenset(S|{a^v for a in S})
                    if T not in out: out.add(T); nf.append(T)
        frontier=nf
    return out
def run(seed,verbose=False,rho=0.687,ctrl=0):
    rg=random.Random(seed)
    n=rg.choice([3,4,4,5]); k=rg.choice([1,2,2,3])
    B=[rg.randrange(1,2**n) for _ in range(k)]
    K=span(B)
    # worst rank/number-of-patches ratio
    s=rg.uniform(.55,.95)
    gam=min(rank([B[i] for i in I])/len(I) for m in range(1,k+1) for I in combos(range(k),m))
    A=(lambda t:t**gam*rho**.5) if ctrl==2 else (lambda t:max(t**gam,(t**gam*rho)**.5,rho**1.5))
    no=rg.randrange(4,8)
    orb=[]
    for i in range(no):
        a=rg.choice([0,0,1,1,2]) ; a=min(a,k)
        ps=[rg.randrange(k) for _ in range(a)]
        base=rg.randrange(2**n); w=rg.expovariate(1.0)
        shared=[rg.randrange(4) for _ in ps]
        orb.append((base,ps,w,shared,rg.random()<.5))
    if not any(o[4] for o in orb): return None
    # realised objects
    obj=[]
    for i,(base,ps,w,sh,rt) in enumerate(orb):
        for bits in product((0,1),repeat=len(ps)):
            m=base; vis=Counter()
            for p,b,e in zip(ps,bits,sh):
                if b: m^=B[p]
                vis[p,e]+=1; vis[p,(e+2)%4]+=1; vis[p,(e+1)%4 if b else (e+3)%4]+=1
            obj.append((m,w/2**len(ps),vis,rt,i))
    if len(obj)>26: return None
    def g(vis): 
        e=sum(c-1 for c in vis.values() if c>1); return rho**e
    # scale weights so that 2U<lambda comfortably or near the pole
    lam=2*s-1
    lamp=1.0 if ctrl==1 else lam
    def sums(filt,t):
        return sum(w*A(t)**len(ps) for (base,ps,w,sh,rt) in orb if filt(base,ps,rt))
    def inter(l,cond=lambda q:True):
        # offers through coordinate l: orbits with some realisation odd at l
        tot=[0,0]
        for (base,ps,w,sh,rt) in orb:
            S=span([B[p] for p in ps])
            if any((base^a)>>l&1 for a in S) and cond(base): tot[0 if not ps else 1]+=w*A(s)**len(ps)
        return tot
    # quotient classes modulo K
    def cls(x): return min(x^a for a in K)
    U2=[max(inter(l)[c] for l in range(n)) for c in(0,1)]
    f=rg.choice([.3,.6,.9,.97])*lam/max(sum(U2),1e-12)
    orb2=[(b,p,w*f,sh,rt) for (b,p,w,sh,rt) in orb]; orb[:]=orb2
    obj=[(m,w*f,v,rt,i) for (m,w,v,rt,i) in obj]
    U2=[max(inter(l)[c] for l in range(n)) for c in(0,1)]
    classes={cls(x) for x in range(2**n)}
    J2=[max(inter(l,lambda b,y=y:cls(b)==y)[c] for l in range(n) for y in classes) for c in(0,1)]
    U1=[sum(w*A(s)**len(ps) for (b,ps,w,sh,rt) in orb if rt and (len(ps)>0)==bool(c)) for c in(0,1)]
    C1=[sum(w*A(s)**len(ps) for (b,ps,w,sh,rt) in orb if rt and (len(ps)>0)==bool(c) and cls(b)==0) for c in(0,1)]
    # singletons and last prices: exact sups in the model (with the last object's own multiplier)
    Z=sum(w*g(v) for (m,w,v,rt,i) in obj if rt and m==0)
    last=defaultdict(float)
    for (m,w,v,rt,i) in obj: last[m]+=w*g(v)
    Dp=Mp=D=M=0.0
    for S in subspaces(K):
        d=len(S).bit_length()-1
        seen=set()
        for h in range(2**n):
            c0=min(h^a for a in S)
            if c0 in seen: continue
            seen.add(c0); space=[c0^a for a in S]
            if not any(all(x>>l&1 for x in space) for l in range(n)): continue
            e=sum(last[x] for x in space)/len(space)/s**d
            if cls(c0)==0:
                M=max(M,e)
                if d==0: Mp=max(Mp,e)
            else:
                D=max(D,e)
                if d==0: Dp=max(Dp,e)
    M=max(M,D);Mp=max(Mp,Dp);E=M-D;Ep=Mp-Dp
    b=E/lamp;Bb=(D+(J2[0]+J2[1])*b)/(lamp-U2[0]-U2[1])
    if U2[0]>=1: return None
    bp=Ep;Bp=(Dp+J2[0]*bp+U2[1]*Bb+J2[1]*b)/(1-U2[0])
    price=Z+U1[0]*Bp+C1[0]*bp+U1[1]*Bb+C1[1]*b
    # true sum over minimal zero-sum multisets through the root
    true=0.0; N=len(obj)
    for size in range(1,n+2):
        for I in combinations_with_replacement(range(N),size):
            if not any(obj[i][3] for i in I): continue
            x=0
            for i in I: x^=obj[i][0]
            if x: continue
            if size>1:
                ok=True
                ms=[obj[i][0] for i in I]
                # minimal: no proper nonempty zero subset
                S={0}
                for q in ms[:-1]:
                    if q in S: ok=False;break
                    S|={a^q for a in S}
                if not ok: continue
            w=1.0;vis=Counter()
            for i in I: w*=obj[i][1]; vis.update(obj[i][2])
            for c in Counter(I).values(): w/=factorial(c)
            true+=w*g(vis)
    return true,price,s,gam
def combos(it,m):
    from itertools import combinations
    return combinations(it,m)

if __name__=='__main__':
    for ctrl in (0,1,2):
        cnt=bad=0;worst=0
        for seed in range(0,4000):
            r=run(seed,rho=random.Random(seed+10**6).uniform(.15,.95),ctrl=ctrl)
            if r is None or r[1]<=0: continue
            cnt+=1;q=r[0]/r[1];worst=max(worst,q);bad+=q>1+1e-9
        print({0:'correct price',1:'control 1: queries not charged (lambda=1)',2:'control 2: discount without sharing of visits'}[ctrl],'models',cnt,'violations',bad,'max ratio %.4f'%worst,flush=True)
