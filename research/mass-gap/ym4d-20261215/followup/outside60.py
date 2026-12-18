"""Exact graph and cost checks for OA60. Use Python 3 without -O."""
from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from math import exp, log, log1p, tanh

s=tuple(map(int,'0023312112133200'))
M=(0,3,5,6)
def color(x,i):
    return next(m for m in M if s[x^m]==i)
def parity(v):
    return sum((t%2)<<i for i,t in enumerate(v))
def add(x,i):
    return tuple(v+int(i==j) for j,v in enumerate(x))
def face(x,i,j):
    return ((x,i),(add(x,i),j),(add(x,j),i),(x,j))
def col(e):
    return color(parity(e[0]),e[1])

# Check geometry, orientability and orbit reduction on the infinite lattice.
P=list(product(range(2),repeat=4))
adj=defaultdict(list)
for v in P:
    x=parity(v)
    assert {s[x^m] for m in M} == set(range(4))
    for m in M:
        i=s[x^m]
        assert s[x^m^(1<<i)] == i
    for i,j in combinations(range(4),2):
        f=face(v,i,j)
        assert sorted(map(col,f))==list(M)
        (a,b)=[(idx,edge) for idx,edge in enumerate(f) if col(edge) in (0,3)]
        e,h=[(parity(z[0]),z[1]) for _,z in (a,b)]
        u=1 if (a[0]<2)!=(b[0]<2) else -1
        adj[e].append((h,u)); adj[h].append((e,u))
sign={}
for e in adj:
    if e not in sign:
        sign[e]=1
        queue=[e]
        for h in queue:
            for a,u in adj[h]:
                if a not in sign:sign[a]=sign[h]*u; queue.append(a)
                assert sign[a]==sign[h]*u
assert len(sign)==32
syms=[]
for p in permutations(range(4)):
    for a in range(16):
        g={m:color(a,p[s[m]]) for m in M}
        if {g[3],g[0]}!={0,3}:continue
        def tr(x):
            return a^sum(((x>>i)&1)<<p[i] for i in range(4))
        if all(g[color(x,i)]==color(tr(x),p[i]) for x in range(16) for i in range(4)):
            syms.append((a,p))
assert all(len({(a,p[s[m]]) for a,p in syms})==32 for m in M)
print("geometry: 32 oriented residues,",len(syms),"symmetries")
root=((0,0,0,0),0)
@lru_cache(None)
def neigh(e):
    x,i=e
    out=[]
    for j in range(4):
        if j==i:continue
        for y in (x,tuple(t-(a==j) for a,t in enumerate(x))):
            f=face(y,i,j)
            out.append((next(u for u in f if col(u)==(col(e)^3)),
                        next(u for u in f if col(u)==5)))
    assert len(set(u for u,_ in out))==6
    return out

def joint(n):
    # Two non-backtracking halves from root. At both ends exclude equal edges.
    a=defaultdict(Counter)
    def step(prev,x,start,odd,k):
        if k==n:
            a[x,odd][start,prev]+=1
        else:
            for y,c in neigh(x):
                if y!=prev:step(x,y,start,odd^{c},k+1)
    for t,c in neigh(root):step(root,t,t,frozenset([c]),1)
    merged=defaultdict(Counter)
    for (v,_),d in a.items():merged[v].update(d)
    def count(z):
        return sum(t*r for d in z.values() for (u,v),t in d.items()
                   for (x,y),r in d.items() if u!=x and v!=y)
    return count(merged),count(a)
N={};H={}
for k in range(4,15,2):
    N[k],H[k]=joint(k//2)
print("short walks:",N,"C even:",H)
L=12
Sc={}
A={root:1};B={}
for l in range(1,L+1):
    D=Counter()
    for x,t in A.items():
        for y,_ in neigh(x):D[y]+=t
    D.subtract({x:(5+(l==2))*t for x,t in B.items()})
    B,A=A,+D
    assert sum(A.values())==6*5**(l-1)
    Sc[2*l]=sum(t*t for t in A.values())
print("half-walk squares:",Sc)
assert N=={4:4,6:168,8:1428,10:29440,12:536620,14:10214792}
assert H=={4:0,6:24,8:4,10:360,12:2808,14:22008}
assert Sc[24]==58260088966154
q=Q(187,1000)
tail=sum(2*Sc[k]*q**k for k in range(16,25,2))
tail+=2*Q(36,25)*Sc[24]*q**24*(5*q)**2/(1-(5*q)**2)
Z=tail+sum(2*q**k*v for k,v in N.items())
Y=tail+sum(2*q**k*v for k,v in H.items())
D=Q(142,10000)
M0=Y+2*Z*Z/(1-2*Z)
assert 2*Z<1 and M0<D
b=Q(72,100); h=Q(2,1000)
q0=b/(4+b*b/(6+b*b/8))
assert b*b*Q(2,3)/16 < q0*q0
u=h+4*D
assert u<1
# e^u <= 1 + u + (u^2/2)/(1-u/3) for 0 <= u < 3.
price=q0*(1+u+(u*u/2)/(1-u/3))
assert price<q
print("walk majorants Z, Y, block:",*(f"{float(x):.10f}" for x in (Z,Y,M0)))
print("q0, price upper, q:",*(f"{float(x):.10f}" for x in (q0,price,q)))
# Gapped bit, arbitrarily rare collapsing bit and gapless oscillator.
for B in (64,1024,32768):
    n=2*B
    H0=16*float(D)*B*n**3*exp(-float(h)*B)
    def doubling(r):
        return 2*log1p(r)-log1p(r*r)
    print("B=%d upper=%.8g gapped=%.8g collapsing=%.8g oscillator=%.8g"%
          (B,H0,doubling(exp(-.01*B)),doubling(exp(-1/B)),-log(tanh(B/(2*n)))))

# Exact obstruction price, then local cubical checks for all 216 words of size 4.
rho=Q(0)
for j in range(7,1,-1):rho=Q(4)/(2*j+4*rho)
assert rho==Q(585,889) and 6*rho**4>1
print("p(4) lower:",rho,"6p^4 lower: %.8f"%float(6*rho**4))
axes=frozenset(range(4))
S0=frozenset((0,1,3))
v0=(1,1,0,1)
def step(cell,i,j):
    v,s=cell
    assert i in s and (j==i or j not in s)
    return add(v,j),(s-{i})|{j}
def subs(cell,B):
    v,s=cell
    for i in s:
        yield v,s-{i}
        w=tuple(t-(j==i) for j,t in enumerate(v))
        if B:w=(*w[:3],w[3]%B)
        yield w,s-{i}
def surface(cells,B):
    f=Counter(sq for c in cells for sq in subs(c,B))
    assert max(f.values())==2
    return frozenset(a for a,r in f.items() if r==1)
def adjacency(surface,B):
    e=defaultdict(list)
    for sq in surface:
        for k,edge in enumerate(subs(sq,B)):e[edge].append((sq,(-1)**(k//2+k%2)))
    assert all(len(v)==2 for v in e.values())
    vertices={x for edge in e for x,_ in subs(edge,B)}
    assert len(vertices)-len(e)+len(surface)==0
    q=[next(iter(surface))];seen=set(q);ori={q[0]:1}
    for sq in q:
        for edge in subs(sq,B):
            sign=next(u for face,u in e[edge] if face==sq)
            for other,u in e[edge]:
                if other==sq:continue
                assert ori.setdefault(other,-sign*u*ori[sq])==-sign*u*ori[sq]
                if other not in seen:seen.add(other); q.append(other)
    assert seen==surface
def check_recovery(cells):
    v,s=v0,S0
    caps={((1,1,0,0),s-{3}),(cells[-1][0],s-{3})}
    bd=surface(cells,None)-caps
    for expected in cells[1:]:
        layer={(w,a) for w,a in bd if sum(w)==sum(v)}
        assert len(layer)==4
        i,=[r for r in s if (v,s-{r}) not in layer]
        j,={r for w,a in layer for r in axes if w[r]>v[r]}
        v,s=step((v,s),i,j)
        assert (v,s)==expected
def tube(U,V):
    end=U[-1][0]
    d=end[3]
    B=2*d+16
    assert V[-1][0]==end
    def flip(c):
        v,s=c
        return tuple(end[i]-v[i]+(i in s) for i in range(3))+(v[3]+d+8,),s
    cells=U+[(end[:3]+(d+i,),S0) for i in range(1,9)]
    cells+=[flip(c) for c in V]
    cells+=[(v0[:3]+((2*d+8+i)%B,),S0) for i in range(1,9)]
    bd=surface(cells,B)
    assert len(bd)==4*len(cells)
    adjacency(bd,B)
    lift=bd|{(v[:3]+(v[3]+B,),s) for v,s in bd}
    adjacency(lift,2*B)  # doubled preimage is connected, excludes a one-sheet lift
    return (B,bd)
pool=defaultdict(list)
for choices in product(range(6),repeat=3):
    cells=[(v0,S0)]
    for c in choices:
        _,s=cells[-1];i=sorted(s)[c//2]
        cells.append(step(cells[-1],i,i if c%2==0 else next(iter(axes-s))))
    _,s=cells[-1]
    cells.append(step(cells[-1],3,3) if s==S0 else step(cells[-1],2,next(iter(axes-s))))
    check_recovery(cells)
    frame=[0,1,3]
    for (v,s),(w,r) in zip(cells,cells[1:]):
        if s!=r:frame[frame.index(next(iter(s-r)))]=next(iter(r-s))
    sign=sum(i>j for i,j in combinations(frame,2))%2
    pool[cells[-1][0],sign].append(cells)
tubes={tube(u,words[k-1]) for words in pool.values() for k,u in enumerate(words)}
assert len(tubes)==216
print("tubes:",len(tubes),"distinct, orientable, Euler zero, doubled preimages connected")
