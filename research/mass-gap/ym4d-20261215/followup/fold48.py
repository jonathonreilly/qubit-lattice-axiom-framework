"""HF48 exact checks of skew periods and two reference countermodels."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import gcd, prod

T, X, Y, Z = axes = [tuple(int(i == k) for i in range(4)) for k in range(4)]
def plus(u,v): return tuple(i+j for i,j in zip(u,v))
def mul(t,u): return tuple(t*i for i in u)
def dot(u,v): return sum(i*j for i,j in zip(u,v))
def V(G):
    return abs(sum((-1)**sum(i>j for a,i in enumerate(p) for j in p[a+1:])
                   *prod(G[i][p[i]] for i in range(4)) for p in permutations(range(4))))
def split(G,u):
    b=gcd(*(dot(g,u) for g in G))
    i=next(i for i,g in enumerate(G) if abs(dot(g,u))==b)
    h=mul(dot(G[i],u)//b,G[i])
    A=[plus(g,mul(-dot(g,u)//b,h)) for l,g in enumerate(G) if l!=i]
    assert all(dot(g,u)==0 for g in A)
    assert V(A+[h])==V(G)
    return b,A,h

def untwist(G,indices):
    for i in indices:
        b,A,h=split(G,i)
        G=A+[mul(b,i)]
        assert V(G)==V(A+[h])
    return G

def stage(G,u,b,heights,p,depth=True):
    step=dot(u,u)
    projection,A,h=split(G,u)
    assert projection==b
    assert all(c%p==0 for g in G for c in g)
    assert sorted(i%b for i in heights)==[i*b//8 for i in (1,3,5,7)]
    assert b%(4*step)==0 and b//(4*step)>=2*p
    # Distinct closing periods can have equal covolume.
    plain=mul(b//step,u)
    assert V(A+[plain])==V(G)
    seam=plus(h,mul(-1,plain))
    assert dot(seam,u)==0
    if step==2:
        assert any(c%b!=0 for c in plain)
        assert all(c%b==0 for g in G for c in g)
    G0=untwist(A+[mul(p,u)],axes)
    assert all(sum(c!=0 for c in g)==1 and all(c%p==0 for c in g) for g in G0)
    if not depth: return
    N=A+[mul(2*p,u)]
    assert V(N)*b==V(G)*2*p*step
    return N

s=2**28
a,b,c=(s//(16**i) for i in (1,2,3))
def levels(e,f):
    return [i*e+j*f for i,j in product((-1,1),repeat=2)]
G=[mul(s,u) for u in axes]
H=stage(G,plus(X,Y),s,levels(s//8,s//4),a)
K=stage(H,plus(X,Z),2*a,levels(a//2,a//4),b)
B,A,h=split(K,T)
assert B==s and h==mul(s,T)
j0=18
assert 2**6*j0<c and V(untwist(A+[mul(j0,T)],axes[1:]))==V(K)//s*j0
assert 4**2*4*Q(1,4)==16
print("short: 16 tori with four pair tests, time",B,"spectator volume",V(K)//s)
H=stage(G,T,s,levels(s//4,s//8),a)
K=stage(H,plus(T,X),2*a,levels(a//2,a//4),b)
L=stage(K,plus(T,Y),2*b,levels(b//2,b//4),c)
stage(L,plus(T,Z),2*c,levels(c//2,c//4),c//16,False)
assert 4**3*4*Q(1,8)==32
print("long: 64 tori with four individual records, terminal trace period",c//16)
for h in (2,5,11,37):
    N=h**8
    r=Q(1,h)
    assert (r**8*N)==1 and 1+(N-1)*r*r>h**6
    r=Q(1,h**4)
    assert 1+(N-1)*r*r<2 and N*r==h**4
    # The fourth power price of the square root, with unequal product reference.
    # k_i=gamma(i,i)/mu(i) and sum mu(i)=1 imply sum k_i^2>=N^3*gamma(i,i)^2.
    diag=(1-r)/N**2+r/N
    assert N**3*diag**2>=r*r*N
print("density and product-reference controls agree")
