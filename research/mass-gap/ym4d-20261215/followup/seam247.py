"""DS247 finite orbit and Bernoulli tests."""
from itertools import product
from fractions import Fraction as Q

def move(x,i,r):
    return tuple((a + ((-1)**a if j==i else r*(j>i)))%(2*r)
                 for j,a in enumerate(x))

for r in [2,4,6,3]:
    ok = True
    for x in product(range(2*r), repeat=2):
        assert move(move(x,0,r),0,r)==x
        if move(move(x,0,r),1,r)!=move(move(x,1,r),0,r):
            ok=False
    assert ok == (r%2==0)

for n in range(1,8):
    delta=Q(1,17)
    for p in product([delta, Q(2,5), 1-delta],repeat=n):
        m=Q(1)
        for v in p:
            m*=1-2*v
        assert (1-m*m)/4 >= (1-(1-2*delta)**(2*n))/4
# Identical bits defeat multiplication of the individual means.
assert sum((-1)**(i+i) for i in (0,1))==2
print("DS247 finite controls passed")
