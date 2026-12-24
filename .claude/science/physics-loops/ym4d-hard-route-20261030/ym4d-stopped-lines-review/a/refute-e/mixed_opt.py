"""(1414): blocks containing at least one 'component' object, closure imposed on the whole block (no separate last object).
Claim: true sum <= sum_j j eta ((2U+eta)/lambda)^{j-1} = eta/(1-(2U+eta)/lambda)^2.  Hill climbing, with negative controls."""
import adaptive_opt as a, random, math, time, sys
from itertools import product
from collections import Counter
from math import factorial
def evaluate(M,ctrl):
    n,B,orb,s,rho,f=M;k=len(B)
    from itertools import combinations
    gam=min(a.rank([B[i] for i in I])/len(I) for m in range(1,k+1) for I in combinations(range(k),m))
    A=(lambda t:t**gam*rho**.5) if ctrl==2 else (lambda t:max(t**gam,(t**gam*rho)**.5,rho**1.5))
    As=A(s); lam=2*s-1; lamp=1. if ctrl==1 else lam
    # orb entries: (base,ps,w,sh,(root?,special?))
    def price(spec):
        best=sum(w*As**len(ps) for (b,ps,w,sh,(rt,sp)) in orb if rt and sp==spec)
        for l in range(n):
            t=0.
            for (b,ps,w,sh,(rt,sp)) in orb:
                if sp!=spec: continue
                if any((b^c)>>l&1 for c in a.span([B[p] for p in ps])): t+=w*As**len(ps)
            best=max(best,t)
        return best
    u,e=price(False),price(True)
    if e<=0: return None
    sc=f*lam/(u+e); u*=sc;e*=sc
    if (u+e)>=lamp: return None
    bound=e/(1-(u+e)/lamp)**2
    obj=[]
    for (b,ps,w,sh,(rt,sp)) in orb:
        for bits in product((0,1),repeat=len(ps)):
            m=b;vis=Counter()
            for p,c,q in zip(ps,bits,sh):
                if c: m^=B[p]
                vis[p,q]+=1;vis[p,(q+2)%4]+=1;vis[p,(q+1)%4 if c else (q+3)%4]+=1
            obj.append((m,w*sc/2**len(ps),vis,rt,sp))
    if len(obj)>18: return None
    true=0.
    for I in a.minimal(tuple(o[0] for o in obj)):
        if not any(obj[i][3] for i in I) or not any(obj[i][4] for i in I): continue
        w=1.;vis=Counter()
        for i in I: w*=obj[i][1];vis.update(obj[i][2])
        for c in Counter(I).values(): w/=factorial(c)
        true+=w*rho**sum(c-1 for c in vis.values() if c>1)
    return true/bound
def conv(M,rg):
    n,B,orb,s,rho,f=M
    orb=[(b,ps,w,sh,(rt if isinstance(rt,tuple) else (rt,rg.random()<.4))) for (b,ps,w,sh,rt) in orb]
    if not any(o[4][0] for o in orb): orb[0]=orb[0][:4]+((True,orb[0][4][1]),)
    if not any(o[4][1] for o in orb): i=rg.randrange(len(orb)); orb[i]=orb[i][:4]+((orb[i][4][0],True),)
    return (n,B,orb,s,rho,f)
def mutate(M,rg):
    n,B,orb,s,rho,f=M
    if rg.random()<.15:
        orb=list(orb);i=rg.randrange(len(orb));r,p=orb[i][4]
        orb[i]=orb[i][:4]+(((not r,p) if rg.random()<.5 else (r,not p)),); return conv((n,B,orb,s,rho,f),rg)
    flat=(n,B,[o[:4]+(o[4][0],) for o in orb],s,rho,f); keep=[o[4][1] for o in orb]
    N=a.mutate(flat,rg); orb2=[]
    for i,o in enumerate(N[2]):
        sp=keep[i] if i<len(keep) else rg.random()<.4
        orb2.append(o[:4]+((o[4],sp),))
    return conv((N[0],N[1],orb2)+tuple(N[3:]),rg)
secs=float(sys.argv[1])
for ctrl in (0,1,2):
    rg=random.Random(17);best=0;t0=time.time();over=0;ev=0;bm=None
    while time.time()-t0<secs:
        M=conv(a.rnd(rg),rg);v=evaluate(M,ctrl) or 0
        for it in range(600):
            if time.time()-t0>secs: break
            Q=mutate(M,rg);w=evaluate(Q,ctrl);ev+=1
            if w is None: continue
            over+=w>1+1e-9
            if w>v or rg.random()<math.exp((w-v)*200): M,v=Q,w
            if w>best: best=w;bm=Q
        a.minimal.cache_clear()
    print({0:'correct (1414)',1:'control 1 (queries free)',2:'control 2 (no sharing of visits)'}[ctrl],'evaluations',ev,'violations',over,'best ratio %.5f'%best,'s=%.2f rho=%.2f'%(bm[3],bm[4]),[(o[0],o[1],round(o[2],2),o[4]) for o in bm[2]],flush=True)
