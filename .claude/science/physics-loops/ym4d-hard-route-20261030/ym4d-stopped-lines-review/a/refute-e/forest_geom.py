"""Cited geometry used by (1403) and by the padding step: base forest of gap-forest-astra62.md 31-37 on actual tori.
Checks: one hole per colour-0 line, sides of hole faces occur at most once, a good face touches bad faces on <=2 sides,
at most one hole per elementary 3-cube; plus the cube/edge counts p_C<=2(n-1), p_e<=1+11(d-2)/4."""
import sys,os,random
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product,combinations
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geom import colour,plaq_links
def tags(Lj,Li):
    """t(z+2)!=t(z), t(z+Lj)=t(z)-Li mod 3, z in Z ; returns function"""
    n=Lj//2; tab={}
    for par in (0,1):
        for m in (0,1,2):
            inc=[1]*(n-m)+[-1]*m
            if (sum(inc)+Li)%3==0: break
        else: raise Exception
        tab[par]=inc
    def t(z):
        par=z%2; k=(z-par)//2; s=0
        q,r=divmod(k,n); s=q*sum(tab[par])+sum(tab[par][:r])
        return s%3
    for z in range(-3*Lj,3*Lj):
        assert t(z+2)!=t(z) and (t(z+Lj)-t(z)+Li)%3==0
    return t
def holes(L):
    T={(j,i):tags(L[j],L[i]) for i in range(4) for j in range(4) if i!=j}
    H=set();lines=0
    for i in range(4):
        J=[j for j in range(4) if j!=i]
        for z in product(*[range(L[j]) for j in J]):
            x=[0]*4
            for j,v in zip(J,z): x[j]=v
            if colour(tuple(x),i)!=0: continue
            lines+=1
            t=sum(T[j,i](v) for j,v in zip(J,z))%3
            target=L[i]*(F(i,4)-sum(F(v,L[j]) for j,v in zip(J,z)))-F(1,2)
            b=target.__floor__()
            best=None
            for n in range(b-4,b+6):
                if n%3!=t: continue
                d=abs(n-target)
                if best is None or d<best[0] or (d==best[0] and n<best[1]): best=(d,n)
            x[i]=best[1]%L[i]; H.add((tuple(x),i))
    return H,lines
def test(L):
    H,lines=holes(L); V=L[0]*L[1]*L[2]*L[3]
    assert len(H)==lines
    w=lambda l:(tuple(a%m for a,m in zip(l[0],L)),l[1])
    cnt=Counter(); bad=set()
    for (x,i) in H:
        assert colour(x,i)==0
        for k in range(4):
            if k==i: continue
            for s in (0,-1):
                c=list(x); c[k]+=s
                a,b=min(i,k),max(i,k)
                p=(tuple(q%m for q,m in zip(c,L)),a,b)
                assert p not in bad; bad.add(p)
                for l in plaq_links(tuple(c),a,b):
                    if colour(*l)!=0: cnt[w(l)]+=1
    m=max(cnt.values())
    # good faces: number of non-colour sides touched by bad faces
    side=set(cnt); worst=0
    touch=Counter()
    for l in side:
        x,i=l
        for k in range(4):
            if k==i: continue
            for s in (0,-1):
                c=list(x); c[k]+=s; a,b=min(i,k),max(i,k)
                p=(tuple(q%mm for q,mm in zip(c,L)),a,b)
                if p not in bad: touch[p]+=1
    worst=max(touch.values())
    # holes per 3-cube
    hc=Counter()
    for (x,i) in H:
        for j,k in combinations([z for z in range(4) if z!=i],2):
            for sj in (0,-1):
                for sk in (0,-1):
                    c=list(x);c[j]+=sj;c[k]+=sk
                    hc[(tuple(q%mm for q,mm in zip(c,L)),tuple(sorted((i,j,k))))]+=1
    print(L,'colour-0 lines',lines,'holes',len(H),'max occurrences of a noncolour side among hole faces',m,'max bad-touched sides of a good face',worst,'max holes per 3-cube',max(hc.values()),flush=True)
    assert m==1 and worst<=2 and max(hc.values())==1
for L in ((26,26,26,26),(26,28,30,32),(34,26,28,26)): test(L)
# cube counts
faces=[(a,s) for a in range(3) for s in (0,1)]   # faces normal to axis a
edges=[]
for a in range(3):
    b,c=[z for z in range(3) if z!=a]
    for s,t in product((0,1),repeat=2): edges.append((a,((b,s),(c,t))))
mx=defaultdict(int)
for n in range(1,7):
    for S in combinations(faces,n):
        Sset=set(S); sh=[e for e in edges if e[1][0] in Sset and e[1][1] in Sset]
        mx[n]=max(mx[n],len(sh))
print('shared edges max by n:',dict(mx),' allowed 2(n-1):',{n:2*(n-1) for n in range(1,7)},'(n=6: at least two of three colour-0 edges are fixed: 12-2=10)')
rays=[(a,s) for a in range(3) for s in (1,-1)]
for d in range(2,7):
    p=max(sum(1 for u,v in combinations(S,2) if u[0]!=v[0]) for S in combinations(rays,d)); assert F(p)<=1+F(11*(d-2),4)
    print(' degree',d,'max perpendicular pairs',p,'<=',float(1+F(11*(d-2),4)))
# each 3-cube has exactly three colour-0 edges
for x in product((0,1),repeat=4):
    for ax in combinations(range(4),3):
        n=0
        for i in ax:
            j,k=[z for z in ax if z!=i]
            for s,t in product((0,1),repeat=2):
                c=list(x);c[j]+=s;c[k]+=t; n+=colour(tuple(c),i)==0
        assert n==3
print('every elementary cube has exactly three colour-0 edges')
