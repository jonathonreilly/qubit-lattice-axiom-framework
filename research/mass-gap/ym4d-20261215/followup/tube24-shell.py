"""Exact finite incidence and rational tests for SS24; no proof verification."""
from collections import Counter
from fractions import Fraction as F


def shift(v, i, s=1):
    return tuple(x+(s if j==i else 0) for j,x in enumerate(v))


def faces(v):
    return {(shift(v,i,s), tuple(j for j in range(3) if j!=i))
            for i in range(3) for s in (0,1)}


A={(0,0,-1),(0,0,0)}
old=set().union(*(faces(v) for v in A))
central=set.intersection(*(faces(v) for v in A))
assert len(old)==11 and central=={((0,0,0),(0,1))}
B={shift(v,i,s) for v in A for i in range(3) for s in (-1,1)}-A
assert len(B)==10
counts=Counter(f for v in B for f in faces(v)-old)
assert Counter(counts.values())=={1:42,2:4}
for v in B:
    intersect=faces(v)&old
    assert len(intersect)==1
    orig=next(iter(intersect))
    cap=orig[1]==(0,1)
    assert sum(counts[f] for f in faces(v)-old)==(5 if cap else 6)
assert len(old|set(counts))==57
print("two-cube exact spatial shell has 57 faces, incidence counts verified")

K=F(5,6)+4*F(6,7)
J=F(5,6)**3+4*F(6,7)**3
assert K==F(179,42) and J==F(229499,74088)
assert F(22,7)/(K*F(7,6))<F(7,10)
a=F(1,2)-1/K
b=F(1,24)-J/(6*K**4)
assert a==F(95,358) and b==F(988069849,24639016344)
x=F(17,4)
f=2-a*x+b*x*x-x**3/720
df=-a+2*b*x-x*x/240
curv=b-x/240-(10-x)/720
assert f==F(70483855639927,47306911380480)
assert df==F(318113077,1314080871680)
assert curv>0
lower=f-6*abs(df)
assert lower==F(14083028643059,9461382276096)>F(37,25)
assert f<F(3,2) # the displayed lower polynomial alone cannot prove 3/2
print("rational shell energy bound", F(37,25))

c=F(4,5)
c3=4*c**3-3*c
c4=8*c**4-8*c*c+1
assert 1-c4+20*(1-c)+5*c+c4==9
s2=26+10*c3
spr2=26-10*c3
assert s2==F(562,25) and spr2==F(738,25)
assert F(19,4)**2>s2 and F(543,100)**2<spr2
cost=9+F(19,4)-2*F(543,100)
assert cost==F(289,100)
assert 2*F(37,25)-cost==F(7,100)>0
assert 2*F(37,25)-F(11,5)==F(19,25)>0
# Reversing the ratio cannot give the asserted second-moment gain.
assert 9+F(19,4)+2*F(543,100)>2*F(37,25)
print("integrated-collar lower cost exponents", F(7,100), F(19,25))
print("SS24 finite checks passed (not proof verification)")
