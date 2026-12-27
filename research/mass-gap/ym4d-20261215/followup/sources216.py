"""CR216 exact finite controls. No Wilson decay input."""
from fractions import Fraction as F
from itertools import product
from math import comb, log
for D in (3,6,9,15,30,60):
    hit=F(0)
    flow=F(0)
    ambiguous=F(0)
    for z in range(D):
        n=0
        for x,y in product(range(D),repeat=2):
            intersection={z,x}&{z,y}
            if len(intersection)>1:
                ambiguous+=F(1,D**3)
                decoded=D-1
            else:
                decoded,=intersection
            n+=decoded<D//3
        u=F(n,D**2)
        hit+=u/D
        flow+=u*(1-u)/D
    assert ambiguous==F(D-1,D**2)
    assert hit==(1-ambiguous)/3
    assert flow/hit==ambiguous
    assert flow/hit<=F(8,D)
    # In a single unordered endpoint record, both endpoints positive.
    p=F(1,3)
    assert (p*p*(1-p))/(p*p)==F(2,3)
for d in (2,3,5):
    for M in range(1,6):
        # Independent tags, each atom of a coordinate at most 1/d.
        masses=[F(1,d)]*(d-1)+[F(1,2*d)]*2
        assert sum(masses)==1
        assert sum(x*x for x in masses)**M <= F(1,d**M)
for D in (5,11,100,501):
    for k in range(1,D+1):
        assert log(comb(D,k))/k <= 1+log(D/k)+1e-12
for N in (2,4,8,128):
    p=F(1,N)
    assert p<1-(1-p)**N<=N*p
    assert (1-p)**N<F(1,2)
print("CR216 exact refresh ambiguity, two-view flow, powers and activation costs passed")
