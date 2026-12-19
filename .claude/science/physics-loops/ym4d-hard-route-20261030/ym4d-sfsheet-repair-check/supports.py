# Enumerate link-connected plaquette sets containing a fixed root plaquette, every used link of degree >= 2
# (mode 'all') or exactly 2 (mode 'reg'), up to size NMAX, in Z^4. Exhaustive decision tree over the faces at
# each processed link. Pruning: size budget, deficient-link bound, and the slab bound F >= 2*sum(spans),
# F >= 4*span+2 (slab lemma, re-derived in the check file).
import sys, itertools
from collections import Counter
MODE=sys.argv[1]; NMAX=int(sys.argv[2]); DIM=4
def add(p,v): return tuple(a+b for a,b in zip(p,v))
E=[tuple(1 if k==i else 0 for k in range(DIM)) for i in range(DIM)]
NE=[tuple(-1 if k==i else 0 for k in range(DIM)) for i in range(DIM)]
def plinks(pl):
    b,(i,j)=pl
    return ((b,i),(add(b,E[j]),i),(b,j),(add(b,E[i]),j))
def lplaqs(l):
    b,i=l; out=[]
    for j in range(DIM):
        if j==i: continue
        ax=(min(i,j),max(i,j))
        out.append((b,ax)); out.append((add(b,NE[j]),ax))
    return out
def verts(pl):
    b,(i,j)=pl
    return (b,add(b,E[i]),add(b,E[j]),add(add(b,E[i]),E[j]))
root=((0,)*DIM,(0,1))
found=Counter(); seen=set(); nodes=[0]
def lb(P,deg,proc):
    # spans
    mn=[10**9]*DIM; mx=[-10**9]*DIM
    for pl in P:
        for v in verts(pl):
            for k in range(DIM):
                if v[k]<mn[k]: mn[k]=v[k]
                if v[k]>mx[k]: mx[k]=v[k]
    sp=[mx[k]-mn[k] for k in range(DIM)]
    b=max(2*sum(sp), max(4*s+2 for s in sp))
    d=sum(1 for l,c in deg.items() if c==1 and l not in proc)
    return max(b, len(P)+(d+3)//4)
def rec(P,excl,deg,proc):
    nodes[0]+=1
    if lb(P,deg,proc)>NMAX: return
    pend=[l for l in deg if l not in proc]
    if not pend:
        key=frozenset(P)
        if key not in seen:
            seen.add(key); found[len(P)]+=1
        return
    # most constrained: deficient first, fewest undecided
    def score(l):
        und=sum(1 for q in lplaqs(l) if q not in P and q not in excl)
        return (0 if deg[l]==1 else 1, und)
    l=min(pend,key=score)
    und=[q for q in lplaqs(l) if q not in P and q not in excl]
    k0=deg[l]
    for r in range(len(und)+1):
        if MODE=='reg' and k0+r!=2: continue
        if k0+r<2: continue
        if len(P)+r>NMAX: break
        for A in itertools.combinations(und,r):
            P2=P|set(A); ex2=excl|(set(und)-set(A)); d2=dict(deg); ok=True
            for q in A:
                for m in plinks(q):
                    d2[m]=d2.get(m,0)+1
                    if MODE=='reg' and d2[m]>2: ok=False
                    if m in proc: ok=False
            if not ok: continue
            rec(P2,ex2,d2,proc|{l})
deg0={m:1 for m in plinks(root)}
rec({root},set(),deg0,frozenset())
print(MODE,NMAX,"nodes",nodes[0],"supports by size through root plaquette:",dict(sorted(found.items())))
