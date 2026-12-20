"""Small exact algebra for TC116. No physical estimate or simulation."""
from itertools import product
from fractions import Fraction as Q
for L in range(1,9):
    for v in product([-1,0,1],repeat=L):
        av=Q(sum(v),L)
        m=sum(x*x for x in v)
        a=L*av*av
        fluct=sum((x-av)**2 for x in v)
        kinetic=sum((x-y)**2 for x,y in zip(v,v[1:]))
        assert m==a+fluct
        assert fluct<=L*L*kinetic
        assert m<=2*(a+Q(L*L,2)*kinetic)
    if L%2==0:
        v=[(-1)**i for i in range(L)]
        assert sum(v)==0 and sum(x*x for x in v)>0
for r in (Q(i,100) for i in range(101)):
    # Worst power for acceptance lambda^(1+1/n) is n=2.
    assert r**3 >= max(Q(0),1-2*(1-r))**2
# Two-state observer with shared derivative noise: a fresh product
# detects zero mean, a reused sample adds one.
coins=[-1,1]
assert sum(x*y for x,y in product(coins,repeat=2))==0
assert sum(x*x for x in coins)==2
print("TC116 projection, kinetic, acceptance and replica controls pass")
