"""Finite enumeration and exact inequalities for the parity lift of OA60."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter, defaultdict
from itertools import product
import numpy as np

S = tuple(map(int,"0023312112133200"))
def shift(v,i,d=1):
    return tuple(t+d*(i==j) for j,t in enumerate(v))
def color(link):
    v,i=link
    p=sum((t%2)<<j for j,t in enumerate(v))
    return next(m for m in (0,3,5,6) if S[p^m]==i)
bits={}
def bit(a):
    return 1<<bits.setdefault(a,len(bits))

@lru_cache(None)
def incident(link):
    v,i=link
    out=[]
    for j in range(4):
        if i==j:continue
        for x in (v,shift(v,j,-1)):
            face=((x,i),(shift(x,i),j),(shift(x,j),i),(x,j))
            t={color(e):e for e in face}
            assert len(t)==4
            out.append((t[0],t[3],bit(t[5])^bit(t[6])))
    return out
@lru_cache(None)
def neighbors(y):
    return tuple((a if b==y else b,w) for a,b,w in incident(y))

zero=(0,0,0,0)
root=(zero,S[0])
a0=(zero,S[5])
def half(start,n,first=None):
    # endpoint -> list of (first, last predecessor, parity)
    ends=defaultdict(list)
    def step(p,v,r,f,j):
        if not j:
            ends[v].append((f,p,r))
            return
        for u,w in neighbors(v):
            if u!=p:step(v,u,r^w,f,j-1)
    for u,w in neighbors(start):
        if first is None or u==first:step(start,u,w,u,n-1)
    return ends

def by_label(n):
    C=Counter()
    for p,q,_ in incident(a0):
        for y,x in ((p,q),(q,p)):
            A=half(y,n,x); B=half(y,n)
            for v,d in A.items():
                for f,r,s in d:
                    for g,t,j in B[v]:
                        if g!=f and t!=r:C[s^j]+=1
    return C
def exact_norm(n):
    return sum(sum(t*t for t in Counter(s[-1] for s in vs).values())
               for vs in half(root,n).values())

def free(m):
    # Base lattice coords packed at stride 128, low 4 bits for residue, bit 4 switches pair.
    def addr(e):
        v,i=e
        return (32*sum(x*128**j for j,x in enumerate(v))
                +sum((x%2)<<j for j,x in enumerate(v))+16*(color(e)==3))
    offsets={}
    for v in product((0,1),repeat=4):
        p=sum(t<<j for j,t in enumerate(v))
        for mask in (0,3):
            a=(v,S[p^mask])
            offsets[addr(a)%32]=[addr(b)-addr(a) for b,_ in neighbors(a)]
    a,b={addr(root):1},{}
    for i in range(1,m+1):
        d=defaultdict(int)
        for x,t in a.items():
            for off in offsets[x%32]:d[x+off]+=t
        for x,t in b.items():d[x]-=(5+(i==2))*t
        b,a=a,dict(d)
        assert min(a.values())>=0 and sum(a.values())==6*5**(i-1)
        yield sum(t*t for t in a.values())

def packed_norm(m):
    # Endpoint compressed to 64 bits by XOR of labels and endpoint masks.
    # Collisions can only increase the sum of squares.
    tags={}
    @lru_cache(None)
    def tag(a):
        return pow(1000003, tags.setdefault(a,len(tags)+1), 2**64-59)
    @lru_cache(None)
    def moves(y):
        out=[]
        for u,s in neighbors(y):
            parts=[]
            while s:
                z=s&-s
                parts.append(tag(z.bit_length()))
                s^=z
            out.append((u,parts[0]^parts[1]))
        return out
    vec=np.empty(6*5**(m-1),dtype=np.uint64)
    def path(prev,y,w,d):
        if d==0:
            yield w^tag(y);return
        for u,h in moves(y):
            if u!=prev:yield from path(y,u,w^h,d-1)
    n=0
    for v in path(None,root,0,m):
        vec[n]=v
        n+=1
    assert n==len(vec)
    vec.sort()

    # Multiplicities in chunks. The split at a chunk boundary must respect ties.
    ans=i=0
    while i<n:
        j=min(i+400000,n)
        while j<n and vec[j]==vec[j-1]:j+=1
        _,cnt=np.unique(vec[i:j],return_counts=True)
        assert len(vec)<2**30   # sum of squares fits a signed int64
        ans+=int((cnt*cnt).sum())
        i=j
    return ans

def direct(n):
    # No half-walk matching. Carry full parity and close at the start.
    counted=Counter()
    def visit(initial,first,p,v,r,left):
        if not left:
            if v==initial and p!=first:
                counted[r]+=1
            return
        for nxt,s in neighbors(v):
            if nxt!=p:
                visit(initial,first,v,nxt,r^s,left-1)
    for a,b,s in incident(a0):
        for y,x in ((a,b),(b,a)):
            visit(y,x,y,x,s,2*n-1)
    return counted

def price():
    # N and H up to length 12 from label enumeration, by double counting.
    N={}; H={}; fixed={}
    for i in range(2,7):
        c=by_label(i)
        if i<=4:
            assert direct(i)==c
        if i==3:
            # Independent closing probability versus repeating a walk.
            p=Q(sum(v*v for v in c.values()),sum(c.values())**2)
            assert 0<p<1 and p==sum(Q(c[u]*c[v],sum(c.values())**2)
                                     for u in c for v in c if not u^v)
            assert sum(c.values())>sum(v for z,v in c.items() if z&bit(a0))
            print("independent, identical",p,1,flush=True)
        assert sum(c.values())%2==c[0]%2==0
        N[i]=sum(c.values())//2
        H[i]=c[0]//2
        fixed[i]=max(v for s,v in c.items() if s&bit(a0))
        print(2*i,N[i],H[i],fixed[i],flush=True)
    # Length 14 uses OA60 table, H drops one label constraint there.
    N[7]=10214792
    H[7]=22008
    U=dict(enumerate(free(31),1))
    assert U[12]==58260088966154
    print('free31',U[31],flush=True)
    E={i:packed_norm(i) for i in range(7,11)}
    assert E[7]>=exact_norm(7)
    print('lift',E,flush=True)
    b,q,h,D=Q(4,5),Q(199,1000),Q(2,1000),Q(474,100000)
    def total(A):
        return 2*sum(v*q**(2*i) for i,v in A.items())
    def tail(A):
        j=max(A)
        return 2*Q(36,25)*q**(2*j)*A[j]*(5*q)**2/(1-(5*q)**2)
    Z=total(N)+total({i:U[i] for i in range(8,32)})+tail(U)
    Y=total(H)+total({i:E[i] for i in range(8,11)})+tail(E)
    T=total(fixed)+12*total(E)+2*tail(E)
    assert Z<Q(109623,10**6) and Y<Q(33355,10**7) and T<Q(99684,10**7)
    assert 2*Z<1
    M=Y+Z*T/(1-2*Z)
    assert M<D<Y+2*Z*Z/(1-2*Z)
    q0=b/(4+b*b/(6+b*b/8))
    u=h+4*D
    cost=q0*(1+u+u*u/(2*(1-u/3)))
    assert Q(2,3)*(b/4)**2 < q0*q0 and u<1 and cost<q
    print('Z Y T M cost',*(f'{float(x):.12f}' for x in (Z,Y,T,M,cost)))

if __name__=='__main__':
    price()
