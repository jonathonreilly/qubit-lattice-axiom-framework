"""Hill climbing on small models to push  true sum / price (1387)  as high as possible; same model class as adaptive.py.
ctrl=0 correct price; ctrl=1: queries not charged (lambda replaced by 1 in the price); ctrl=2: discount without sharing of visits;
ctrl=3: last price for affine spaces of dimension 0 only (no averaging, D:=D', E:=E').  Violations are expected for wrong prices only."""
import random,sys,math,time
from itertools import product,combinations_with_replacement,combinations
from math import factorial
from collections import Counter,defaultdict
from functools import lru_cache
def span(vs):
    S={0}
    for v in vs:
        if v not in S: S|={a^v for a in S}
    return S
def rank(vs): return len(span(vs)).bit_length()-1
@lru_cache(None)
def subspaces(K):
    out={frozenset([0])}; fr=[frozenset([0])]
    while fr:
        nf=[]
        for S in fr:
            for v in K:
                if v not in S:
                    T=frozenset(S|{a^v for a in S})
                    if T not in out: out.add(T); nf.append(T)
        fr=nf
    return tuple(out)
@lru_cache(None)
def cosets(n,K):
    """all affine spaces c+S, S<=K, with some coordinate identically one: (dimension, zero quotient?, tuple)"""
    R=[]
    for S in subspaces(K):
        d=len(S).bit_length()-1; seen=set()
        for h in range(2**n):
            c0=min(h^a for a in S)
            if c0 in seen: continue
            seen.add(c0); sp=tuple(c0^a for a in S)
            m=2**n-1
            for x in sp: m&=x
            if m: R.append((d,c0 in K,sp))
    return R
@lru_cache(None)
def minimal(marks):
    """index multisets (as sorted tuples) of minimal zero-sum collections, by marks only"""
    N=len(marks);res=[]
    r=rank(marks)
    for size in range(1,r+2):
        for I in combinations_with_replacement(range(N),size):
            x=0
            for i in I: x^=marks[i]
            if x: continue
            S={0};ok=True
            for i in I[:-1]:
                q=marks[i]
                if q in S: ok=False;break
                S|={a^q for a in S}
            if ok: res.append(I)
    return res
def evaluate(M,ctrl):
    n,B,orb,s,rho,f=M; k=len(B)
    K=frozenset(span(B)); lam=2*s-1; lamp=1. if ctrl==1 else lam
    gam=min(rank([B[i] for i in I])/len(I) for m in range(1,k+1) for I in combinations(range(k),m))
    A=(lambda t:t**gam*rho**.5) if ctrl==2 else (lambda t:max(t**gam,(t**gam*rho)**.5,rho**1.5))
    As=A(s)
    def inter(l,cond):
        tot=[0.,0.]
        for (base,ps,w,sh,rt) in orb:
            if cond is not None and cls(base)!=cond: continue
            S=span([B[p] for p in ps])
            if any((base^a)>>l&1 for a in S): tot[1 if ps else 0]+=w*As**len(ps)
        return tot
    cls=lambda x:min(x^a for a in K)
    T=[inter(l,None) for l in range(n)]
    mx=max(max(t[0] for t in T)+max(t[1] for t in T),1e-300)
    sc=f*lam/mx
    orb=[(b,p,w*sc,sh,rt) for (b,p,w,sh,rt) in orb]
    U2=[max(t[c] for t in T)*sc for c in (0,1)]
    cl={cls(o[0]) for o in orb}
    Jt=[inter(l,y) for l in range(n) for y in cl]
    J2=[max(t[c] for t in Jt) for c in (0,1)]
    U1=[sum(w*As**len(ps) for (b,ps,w,sh,rt) in orb if rt and (len(ps)>0)==bool(c)) for c in (0,1)]
    C1=[sum(w*As**len(ps) for (b,ps,w,sh,rt) in orb if rt and (len(ps)>0)==bool(c) and b in K) for c in (0,1)]
    obj=[]
    for (base,ps,w,sh,rt) in orb:
        for bits in product((0,1),repeat=len(ps)):
            m=base;vis=Counter()
            for p,b,e in zip(ps,bits,sh):
                if b: m^=B[p]
                vis[p,e]+=1;vis[p,(e+2)%4]+=1;vis[p,(e+1)%4 if b else (e+3)%4]+=1
            obj.append((m,w/2**len(ps),vis,rt))
    if len(obj)>18: return None
    g=lambda vis:rho**sum(c-1 for c in vis.values() if c>1)
    Z=sum(w*g(v) for (m,w,v,rt) in obj if rt and m==0)
    last=[0.]*2**n
    for (m,w,v,rt) in obj: last[m]+=w*g(v)
    Dp=Mp=D=Mm=0.
    for d,z,sp in cosets(n,K):
        e=sum(last[x] for x in sp)/len(sp)/s**d
        if ctrl==3 and d>0: continue
        if z:
            Mm=max(Mm,e); Mp=max(Mp,e) if d==0 else Mp
        else:
            D=max(D,e); Dp=max(Dp,e) if d==0 else Dp
    Mm=max(Mm,D);Mp=max(Mp,Dp);b=(Mm-D)/lamp
    if U2[0]>=1 or lamp-U2[0]-U2[1]<=0: return None
    Bb=(D+(J2[0]+J2[1])*b)/(lamp-U2[0]-U2[1]);bp=Mp-Dp
    Bp=(Dp+J2[0]*bp+U2[1]*Bb+J2[1]*b)/(1-U2[0])
    price=Z+U1[0]*Bp+C1[0]*bp+U1[1]*Bb+C1[1]*b
    if price<=0: return None
    true=0.
    for I in minimal(tuple(o[0] for o in obj)):
        if not any(obj[i][3] for i in I): continue
        w=1.;vis=Counter()
        for i in I: w*=obj[i][1];vis.update(obj[i][2])
        for c in Counter(I).values(): w/=factorial(c)
        true+=w*g(vis)
    return true/price
def rnd(rg):
    n=rg.choice([2,3,3,4]);k=rg.choice([1,2,3])
    B=tuple(rg.randrange(1,2**n) for _ in range(k))
    orb=[]
    for i in range(rg.randrange(2,6)):
        a=rg.choice([0,1,2,3]); ps=tuple(rg.randrange(k) for _ in range(min(a,3)))
        orb.append((rg.randrange(2**n),ps,rg.expovariate(1.),tuple(rg.randrange(4) for _ in ps),rg.random()<.4))
    if not any(o[4] for o in orb): orb[0]=orb[0][:4]+(True,)
    return (n,B,orb,rg.uniform(.55,.97),rg.uniform(.1,.95),rg.uniform(.05,.99))
def mutate(M,rg):
    n,B,orb,s,rho,f=M;orb=list(orb);B=list(B);k=len(B)
    c=rg.randrange(9)
    if c==0: s=min(.99,max(.52,s+rg.gauss(0,.05)))
    elif c==1: rho=min(.99,max(.02,rho+rg.gauss(0,.1)))
    elif c==2: f=min(.995,max(.01,f+rg.gauss(0,.1)))
    elif c==3: B[rg.randrange(k)]=rg.randrange(1,2**n)
    elif c==4 and len(orb)<7: orb.append((rg.randrange(2**n),tuple(rg.randrange(k) for _ in range(rg.choice([0,0,1,2,3]))),rg.expovariate(1.),tuple(rg.randrange(4) for _ in range(3)),rg.random()<.3))
    elif c==5 and len(orb)>1: orb.pop(rg.randrange(len(orb)))
    else:
        i=rg.randrange(len(orb));b,ps,w,sh,rt=orb[i];z=rg.randrange(4)
        if z==0: w*=math.exp(rg.gauss(0,.7))
        elif z==1: b=rg.randrange(2**n)
        elif z==2: ps=tuple(rg.randrange(k) for _ in range(rg.choice([0,1,2,3])));sh=tuple(rg.randrange(4) for _ in range(3))
        else: rt=not rt
        orb[i]=(b,ps,w,sh,rt)
    if not any(o[4] for o in orb): orb[0]=orb[0][:4]+(True,)
    return (n,tuple(B),orb,s,rho,f)
if __name__=='__main__':
    secs=float(sys.argv[1]);nev=0
    for ctrl in (0,1,2,3):
        rg=random.Random(99);best=0;t0=time.time();over=0;ev=0;bm=None;tops=[]
        while time.time()-t0<secs:
            M=rnd(rg);v=evaluate(M,ctrl) or 0
            for it in range(500):
                if time.time()-t0>secs: break
                Q=mutate(M,rg);w=evaluate(Q,ctrl);ev+=1
                if w is None: continue
                over+=w>1+1e-9
                if w>v or rg.random()<math.exp((w-v)*200): M,v=Q,w
                if w>best: best=w;bm=Q
            tops.append(v);minimal.cache_clear()
        print({0:'correct price',1:'control 1 (queries free)',2:'control 2 (no sharing of visits)',3:'control 3 (last price only at points)'}[ctrl],'evaluations',ev,'climbs',len(tops),'violations',over,'best ratio %.6f'%best,flush=True)
        print('   best model n=%d B=%s s=%.3f rho=%.3f load=%.3f orbits=%s'%(bm[0],bm[1],bm[3],bm[4],bm[5],[(o[0],o[1],round(o[2],3),o[3][:len(o[1])],o[4]) for o in bm[2]]))
