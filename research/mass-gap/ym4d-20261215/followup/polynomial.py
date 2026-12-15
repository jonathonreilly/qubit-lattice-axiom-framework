"""Finite controls for (C1)-(C7). No simulation or large-volume claim."""
from fractions import Fraction as Q
from math import comb, factorial

K=512
k=2*K
R=16*k**3
p=2*k**3*R+1  # lower endpoint only, no need to use primality here
for j in range(3):
    t=Q(1)
    u=k**j*t
    n=p*t
    B=p*n
    x=K*u
    assert B/(2*p)>=x and n>=2*u and (n/u-1)/(2*k**3)>2
    for h in (x,2*x):
        assert n<=p*h<=B
    for b in (B,k**3*B):
        assert n<=b/p<=B
        assert (B-u)/(b-u)>=Q(1,2*k**3)
    # The old interval factor misses the input band at the lower endpoint.
    assert R*n/p<n

def moment(nodes,a):
    return sum(w*z**a for z,w in nodes)

def remainder(z,c,m,a):
    return z**a - sum(comb(a,j)*c**(a-j)*(z-c)**j for j in range(m))

for m in (2,4,6,10):
    for a in (m,m+1,3*m):
        for z in [Q(j,10) for j in range(11)]:
            for c in [Q(0),Q(3,4),Q(1)]:
                assert abs(remainder(z,c,m,a))<=Q(a**m,factorial(m))*(z-c)**m
    c=Q(7,8)
    lam=[(Q(8,9),Q(1)),(Q(5,6),Q(2)),(Q(1,4),Q(1,101))]
    nu=[(c,Q(3)),(c-Q(1,m),Q(1,19))]
    err=max(abs(moment(lam,j)-moment(nu,j)) for j in range(m+1))
    def centered(nodes):
        return sum(w*(z-c)**m for z,w in nodes)
    assert abs(centered(lam)-centered(nu))<=2**m*err
    assert sum(w for z,w in lam if z<=Q(1,4))<=2**m*centered(lam)
# An odd power cannot isolate the tail. A single tiny eigenvalue can hide
# in a large multiplicity if no earlier heat count is used.
for m in (1,3,5):
    assert (Q(1,4)-Q(1,2))**m+(Q(3,4)-Q(1,2))**m==0
for j in range(2,12):
    weight=Q(1,2**j)
    assert 2**j*weight==1 and 2**j*weight**2==weight
print("C1-C7 geometry, interpolation, tail separation and failure controls passed.")
