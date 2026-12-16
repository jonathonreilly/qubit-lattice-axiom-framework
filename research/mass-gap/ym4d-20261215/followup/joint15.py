"""Exact conversion, position and budget controls for joint15."""
from fractions import Fraction as Q
from itertools import product, permutations

# Rotation entries have to multiply both legs before summing the primary color.
# Check the constant-rotation identity including two different intermediate bases.
rot=[]
for p in permutations(range(3)):
    parity=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    for s in product([-1,1], repeat=3):
        if s[0]*s[1]*s[2]==parity:
            rot.append(tuple(tuple(s[i]*int(p[i]==j) for j in range(3)) for i in range(3)))
def transpose(A):
    return tuple(zip(*A))
def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in transpose(B)) for row in A)
for A,B in product(rot, repeat=2):
    for O in rot[::5]:
        assert mul(mul(A,O),transpose(mul(B,O)))==mul(A,transpose(B))

for e in (Q(0), Q(1,100)):
    l,r=Q(6,5)+e,1+e/2
    g=-Q(3,5)+e/2
    direct=r-l
    frame=1-l
    singleton=r-2*l
    first=3+g-2*l-r
    assert max(direct,frame,singleton,first,2-2*l)<0
    assert -l<g and Q(3,5)-l<=g
    assert 1+direct>0 and 3-2*l>0 and 2-l>0

for a in [1,2,4,8,16]:
    for h in [0,1,2,4,8]:
        # Sum of one kernel over a long monotone line through the origin.
        assert sum(Q(1,(1+abs(j-h))**3) for j in range(-a,a+1))<3
print("relative rotation, connector powers, three failed absolute bounds and line sums passed")
