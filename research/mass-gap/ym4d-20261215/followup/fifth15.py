"""Position, normalization and power checks. No proof verification."""
from fractions import Fraction as Q
from math import comb

for e in (Q(0),Q(1,100),Q(1,173)):
    l=Q(6,5)+e
    r=1+e/2
    M=Q(6,5)+e/2
    G=Q(2,5)
    assert max(Q(4,5)-l,M-l-G)<=-G
    assert Q(4,5)-l+M>-G
    assert -G-M<=-Q(8,5) and M>11*Q(6,5)/12
    assert max(r-l,1+r-2*l,3-l+19*(r-l))<0
    if e:
        k=int(4/e)+1
        assert 2-k*e/2<0
    assert 3-2*l-Q(3,5)+e/2==-3*e/2
for h in range(1,21):
    assert comb(h,1)==h
    assert sum(comb(h,a) for a in range(h+1))==2**h

for radius in (2,4,8,16,32):
    q=(2*radius+1)**4
    s=t=Q(1)
    for b in range(1,radius+1):
        count=(2*b+1)**4-(2*b-1)**4
        s+=Q(count,(1+b)**3)
        t+=Q(count,(1+b)**6)
    shared=t/q
    independent=(s/q)**2
    assert independent<shared
    assert 1<=shared*q<=65
    assert independent*q*q<=(80*radius)**2
print("combined inequalities, partner cost and shared-label controls passed")
