"""Independent perimeters on even rectangular tori: pairing of (type,axis) incidences, slice deletion, ranks over F2."""
import sys,os,random
from itertools import product
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geom import *
def axes_at(v):
    return [i for i in range(4) if colour(v,i) in SEL]
def Bset(v,L):
    m={}
    i,k=axes_at(v)
    for (y,a) in patchperim(v,i,k):
        q=(tuple(c%l for c,l in zip(y,L)),a); m[q]=m.get(q,0)^1
    return [q for q in m if m[q]]
def patchperim(v,i,k):
    """8 perimeter links of the 2x2 patch centred at v in plane (i,k)"""
    r=[]
    for s in(1,-1):
        w=shift(v,i,s)               # midpoint of the side at +-e_i : links along k above and below
        r+=[(w,k),(shift(w,k,-1),k)]
        w=shift(v,k,s); r+=[(w,i),(shift(w,i,-1),i)]
    return r
# consistency with the mark computed from the graph (sum of complementary links of the four plaquettes)
for v in product(range(2),repeat=4):
    vv=tuple(a+4 for a in v)
    i,k=axes_at(vv)
    mk=set();seen=set()
    for ax in (i,k):
        for y in (vv,shift(vv,ax,-1)):
            for (p,t,c,kind) in arcs((y,ax)):
                if kind==('S',vv) and p not in seen: seen.add(p); mk^=set(c)
    assert mk==set(patchperim(vv,i,k))
# pairing: complementary j-link s->s+e_j is met by patches at s+-e_i and s+e_j+-e_k
pair={}
for t in product(range(2),repeat=4):
    s=tuple(a+4 for a in t)
    for j in range(4):
        if colour(s,j) in SEL: continue
        inc=[]
        for v in product(*[range(c-2,c+3) for c in s]):
            i,k=axes_at(v)
            if (s,j) in patchperim(v,i,k): inc.append(v)
        assert len(inc)==4
        low=[v for v in inc if v[j]==s[j]]; up=[v for v in inc if v[j]==s[j]+1]
        assert len(low)==2 and len(up)==2
        d1=[a for a in range(4) if low[0][a]!=low[1][a]]; d2=[a for a in range(4) if up[0][a]!=up[1][a]]
        assert len(d1)==1 and len(d2)==1 and len({d1[0],d2[0],j})==3
        a=tuple(c%2 for c in low[0]); b=tuple(c%2 for c in up[0])
        assert a==tuple(c%2 for c in low[1]) and b==tuple(c%2 for c in up[1])
        assert j in axes_at(low[0]) and j in axes_at(up[0]), 'propagation axis is selected at both types'
        pair.setdefault((a,j),set()).add((b,j)); pair.setdefault((b,j),set()).add((a,j))
assert all(len(x)==1 for x in pair.values()); pair={k:next(iter(x)) for k,x in pair.items()}
assert len(pair)==32 and all(pair[pair[k]]==k and pair[k]!=k for k in pair)
print('pairing of (type, selected axis): fixed-point-free involution on',len(pair),'incidences')
# orient circuits, outgoing axis j(a)
out={}
types=list(product(range(2),repeat=4))
used=set()
for a in types:
    if a in out: continue
    cur=a; j=axes_at(a)[0]
    while cur not in out:
        out[cur]=j
        b,_=pair[(cur,j)]
        o=[x for x in axes_at(b) if x!=j][0]
        cur,j=b,o
def rank(vecs):
    piv={};r=0
    for v in vecs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v;r+=1;break
    return r
random.seed(5)
for L in [(4,4,4,4),(6,4,4,4),(4,6,8,4),(6,6,6,6),(8,6,4,6)]:
    idx={}
    sites=list(product(*[range(l) for l in L]))
    def vec(v):
        x=0
        for q in Bset(v,L): x|=1<<idx.setdefault(q,len(idx))
        return x
    V={v:vec(v) for v in sites}
    full=rank(V.values())
    good=True
    for trial in range(3):
        cut={a:random.randrange(L[out[a]]//2) for a in types}
        kept=[v for v in sites if v[out[tuple(c%2 for c in v)]]//2!=cut[tuple(c%2 for c in v)]]
        rk=rank([V[v] for v in kept]); good&=(rk==len(kept))
    print('L=',L,'sites',len(sites),'rank of all',full,'deficiency',len(sites)-full,'| kept',len(kept),'independent in 3 random slice choices:',good)
