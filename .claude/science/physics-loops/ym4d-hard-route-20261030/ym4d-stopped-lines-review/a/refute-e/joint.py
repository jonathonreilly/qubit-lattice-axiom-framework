"""(1384)/(1396) for real collections of walks on Z^4: visits g(m_z) at all internal junctions of all paths together,
flags on complete internal runs, exact GF(2) rank of the perimeters of the active patches.
Checks  prod g(m_z) * delta^{heavy} * t^{gamma*active}  <=  A^a H^{b+c}   and rank = #active patches (localized sets)."""
import sys,os,random,math
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geom import *
t0=1+.8245**2/24
def g(j): return 1. if j==0 else 2.**j*t0**(j-1)/math.factorial(j+1)
cache={}
def A_(l):
    if l not in cache: cache[l]=arcs(l)
    return cache[l]
def patch(v):
    m=set();seen=set()
    for i in range(4):
        for y in (v,shift(v,i,-1)):
            if colour(y,i) in SEL:
                for a in A_((y,i)):
                    if a[3]==('S',v) and a[0] not in seen: seen.add(a[0]); m^=set(a[2])
    return m
pc={}
def rank(vs):
    ids={};rows=[]
    for v in vs:
        if v not in pc: pc[v]=patch(v)
        r=0
        for q in pc[v]: r|=1<<ids.setdefault(q,len(ids))
        rows.append(r)
    piv={};rk=0
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; rk+=1; break
    return rk
par={'s':(.74,.87025276,.75733987),'1/2':(.5,.72621143,.60192371),'1/2s':(1/1.48,.83448334,.69636245)}
rng=random.Random(20261223)
def walk(start,n,stay,home):
    """nonbacktracking path with n arcs; 'stay' = bias to continue on the present square, home = attraction to a small box"""
    cur=start;last=None;kind=None;out=[]
    for _ in range(n):
        A=[a for a in A_(cur) if a[0]!=last]
        same=[a for a in A if a[3]==kind and kind and kind[0]=='S']
        if same and rng.random()<stay: a=same[0]
        else:
            w=[math.exp(-home*sum(max(0,abs(c)-1) for c in a[1][0])) for a in A]
            a=rng.choices(A,w)[0]
        out.append((cur,)+a); cur=a[1]; last=a[0]; kind=a[3]
    return out
def analyse(paths,flagp):
    vis=Counter(); act={}; a=b=c=0
    for P in paths:
        for k in range(1,len(P)): vis[P[k][0]]+=1
        i=0
        while i<len(P):
            k=P[i][4]
            if k[0]=='P': i+=1; continue
            j=i
            while j+1<len(P) and P[j+1][4]==k: j+=1
            if i>=1 and j<=len(P)-2:
                n=j-i+1
                if n%4==2: a+=1; act.setdefault(k[1],[0,0,0])[0]+=1
                elif n%2==1:
                    if n%8 in (3,5): c+=1; act.setdefault(k[1],[0,0,0])[2]+=1
                    elif rng.random()<flagp: b+=1; act.setdefault(k[1],[0,0,0])[1]+=1
            i=j+1
    return vis,act,a,b,c
worst={k:(0,None) for k in par}; n=0; defect=0; hist=Counter()
sel0=[((x),i) for x in product((0,1),repeat=4) for i in range(4) if colour(x,i) in SEL]
for trial in range(60000):
    k=rng.randint(1,7); st=rng.choice((.3,.6,.8,.9)); home=rng.choice((0,.5,2,6)); fl=rng.choice((0,.3,1))
    base=rng.choice(sel0); near=[base]+[a[1] for a in A_(base)]
    paths=[walk(rng.choice(near),rng.randint(3,22),st,home) for _ in range(k)]
    vis,act,a,b,c=analyse(paths,fl)
    if not act: continue
    n+=1; r=rank(list(act)); defect+=(r!=len(act)); hist[min(len(act),12)]+=1
    lg=sum(math.log(g(m)) for m in vis.values())
    for nm,(t,de,A) in par.items():
        L=lg+b*math.log(de)+r*math.log(t)*1.0
        L13=lg+b*math.log(de)+len(act)*12/13*math.log(t)
        Rr=a*math.log(A)+(b+c)*2*math.log(de)
        ratio=math.exp(L13-Rr)
        if ratio>worst[nm][0]: worst[nm]=(ratio,(a,b,c,len(act),sum(vis.values())))
        assert L13<=Rr+1e-9,(nm,a,b,c,act)
print('collections with at least one active run:',n,' rank smaller than number of active patches:',defect)
print('active patches histogram',sorted(hist.items()))
print('largest  g*delta^b*t^{(12/13) active} / (A^a H^{b+c}) :',worst)
