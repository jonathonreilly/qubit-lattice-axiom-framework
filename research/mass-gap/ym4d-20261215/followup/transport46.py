"""LT46 finite controls. Exact arithmetic except for spectral diagnostics."""
from fractions import Fraction as Q
from itertools import product
from math import log, exp, pi

# Changing a pair-twist representative by moving the cut from a to b.
# Test dp and exactness on an embedded four-box, including a nonempty
# link cochain there. The winding along the affected axis need not agree.
n, a, b, c = 8, 3, 6, 2
axes = range(4)
def move(x,i):
    return tuple((v+(i==k))%n for k,v in enumerate(x))

def link(x,i):
    return int(i==1 and x[1]==c and a<x[0]<=b)

def face(x,i,k):
    return link(x,i)^link(x,k)^link(move(x,i),k)^link(move(x,k),i)

for x,i,k in product(product(range(n),repeat=4),axes,axes):
    if i<k:
        assert face(x,i,k)==int((i,k)==(0,1) and x[1]==c and x[0] in (a,b))
vertex = lambda x: int(x[1]>c)
for x,i in product(product(range(4,7),range(5),range(3),range(3)),axes):
    if x[i]<[6,4,2,2][i]:
        assert vertex(x)^vertex(move(x,i))==link(x,i)
assert sum(link((5,t,0,0),1) for t in range(n))%2
print("Flux coboundary, local vertex restriction and nonlocal winding checked")

count = 0
for s in (16,30,72):
    for j in range(4,s//4+1):
        for sides in product((s,s+2,2*s),repeat=3):
            ratio = Q(1)
            for w in sides:
                f = 1+(1-Q(s,w))/(Q(s,j)-1)
                assert f == (1-Q(j,w))/(1-Q(j,s))
                ratio *= Q(w,s)*f
            assert ratio<=64
            count+=1
print("Rectangle extensions", count)
for x in (Q(1,2),Q(1,4),Q(1,64)):
    y=x*x
    assert (4+16/(1-y))/128<=20
    assert (128*(x/128**2))**2 == x*x/128**2
    v=[x/4,x/3,x/10]
    assert sum(t**2 for t in v)<=sum(v)**2
# Fractional multiplicity invalidates the same remainder inequality.
r = Q(1,5)
assert r*r/2 > (r/2)**2
print("Dyadic excess, telescoping and fractional multiplicity control checked")

for m,q in product((4,7),(4,9,13)):
    n=m*q+m//2
    occupancy=[0]*(q+1)
    for p in product(range(q),repeat=3):
        d=max(min(t*m,n-t*m) for t in p)
        occupancy[d//m]+=1
    assert all(s<=26*(1+k)**2 for k,s in enumerate(occupancy))
    assert sum(Q(s,(k+1)**4) for k,s in enumerate(occupancy))<=52
print("Translated shell sums including nonintegral physical sides checked")
for S in (16,64,256):
    T=S/4
    first=-log(1-exp(-2*pi*T/S))
    sign=log(1+exp(-T/S**2))
    assert min(first,sign)>1/(2*128**2)
    print("S, one massless oscillator, one slow sign",S,round(first,6),round(sign,6))
