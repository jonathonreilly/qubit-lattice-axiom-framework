"""Exact finite tests for the mixed folds, not a Wilson simulation."""
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, prod

t,x,y,z=unit=tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
def add(a,b): return tuple(i+j for i,j in zip(a,b))
def mul(c,a): return tuple(c*i for i in a)
def dot(a,b): return sum(i*j for i,j in zip(a,b))
def period(G,u): return gcd(*(dot(a,u) for a in G))
def volume(G):
    return abs(sum((-1)**sum(i>j for r,i in enumerate(P) for j in P[r+1:])
                   *prod(G[i][j] for i,j in enumerate(P))
                   for P in permutations(range(4))))
def fold(G,u,w):
    h=period(G,u)
    j=next(j for j,a in enumerate(G) if abs(dot(a,u))==h)
    b=G[j]
    H=[add(a,mul(-dot(a,u)//dot(b,u),b)) for i,a in enumerate(G) if i!=j]
    assert all(dot(a,u)==0 for a in H)
    assert all(c%(2*w)==0 for a in H for c in a)
    H.append(mul(2*w,u))
    assert volume(H)*h==volume(G)*2*w*dot(u,u)
    return H
def check(levels,h):
    assert {a%h for a in levels}=={h*i//8 for i in (1,3,5,7)}

for k in range(1,7):
    p=200
    a=8*p*64**(k-1)
    b=16*a
    w=16*b
    s=16*w
    G=[mul(s,e) for e in unit]
    signs=list(product((-1,1),repeat=2))
    check([i*s//8+j*s//4 for i,j in signs],s)
    G=fold(G,add(x,y),w)
    assert period(G,add(x,z))==2*w
    check([i*w//2+j*w//4 for i,j in signs],2*w)
    G=fold(G,add(x,z),b)
    assert period(G,add(t,x))==2*b
    check([i*(s//4+b//4)+j*b//2 for i,j in signs],2*b)
    assert len({(i*s//4+j*b//2)%(2*b) for i,j in signs})==2
    u,v=t,x
    prev=None
    for _ in range(k):
        G=fold(G,add(u,v),a)
        assert period(G,u)==2*a
        M=volume(G)//(2*a)
        assert prev is None or M==2*prev
        prev=M
        B=a//8
        G=fold(G,u,B)
        assert period(G,v)%(2*a)==0
        assert period(G,add(u,v))==2*B
        if B>p: assert (B//2-B//8)>=p
        assert all(c%p==0 for g in G for c in g)
        u,v=v,u
        a//=64
print("depths 1..6: periods, seam collision, volumes and divisibility agree")

I=range(2)
D=[[F(4,7),F(3,7)],[F(3,7),F(4,7)]]
d=F(5,7)
assert all(sum(a*a for a in row)==d*d for row in D)
def bessel(A):
    nu=d*d*sum(sum(row) for row in A)
    norm2=sum(sum(D[i][k]*A[k][l]*D[l][j] for k,l in product(I,repeat=2))**2
              for i,j in product(I,repeat=2))
    assert norm2/nu<=nu
    return norm2/nu==nu
assert bessel([[F(1,3),0],[0,0]])
assert not bessel([[F(1,3),F(1,3)],[0,0]])
for n in (2,4,8,16):
    r=n*n
    assert ((1+F(1,n))**4+(1-F(1,n))**4)/2 <= 1+F(7,r)
    assert r*F(1,n)**2==1
print("Bessel extreme and mixed features, adverse fourth moment agree")
