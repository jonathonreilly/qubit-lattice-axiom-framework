"""Color and spectral checks. No continuum limit certified."""
from itertools import permutations,product
from math import comb
from fractions import Fraction as Q

I=range(3)
rot=[]
for p in permutations(I):
    parity=(-1)**sum(p[i]>p[j] for i in I for j in I if i<j)
    for s in product((-1,1),repeat=3):
        if parity*s[0]*s[1]*s[2]==1:
            rot.append([[s[i]*int(p[i]==j) for j in I] for i in I])
assert len(rot)==24
for i,j,a,b in product(I,repeat=4):
    assert sum(M[i][a] for M in rot)==0
    assert sum(M[i][a]*M[j][b] for M in rot)==8*int(i==j and a==b)
# Symmetric singlets of two particles with n non-color modes.
for n in range(1,9):
    traces=[]
    for M in rot:
        t=sum(M[i][i] for i in I)*n
        t2=sum(M[i][j]*M[j][i] for i,j in product(I,repeat=2))*n
        traces.append(Q(t*t+t2,2))
    assert sum(traces)/24==comb(n+1,2)
for E in range(1,30):
    for p in range(E):
        v2=Q(E*E-p*p,4)
        assert v2>0 and 4*(Q(p*p,4)+v2)==E*E
print("rotation projection, two-particle singlets and interior cone checks passed")
