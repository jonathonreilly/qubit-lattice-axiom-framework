"""OB41 finite tensor and martingale checks."""
from fractions import Fraction as F
from itertools import product
from math import prod

B = (1, -3, 2)
dB = (-2, 5, 4)
b2 = sum(x*x for x in B)
v2 = sum(x*x for x in dB)
bv = sum(x*y for x,y in zip(B,dB))
for k in (1,2,3,5):
    total = 0
    for multi in product(range(3),repeat=k):
        d = sum(dB[i]*prod(B[j] for q,j in enumerate(multi) if q!=h)
                for h,i in enumerate(multi))
        total += d*d
    expected = k*b2**(k-1)*v2
    if k>1:
        expected += k*(k-1)*b2**(k-2)*bv**2
        assert total > k*b2**(k-1)*v2
    assert expected == total
    print("tensor",k,total)

for b in (1,4,8):
    r = F(4,5)
    law = {}
    for y in product((-1,1),repeat=b+1):
        law[y] = F(1,2)*prod((1+r*x*z)/2 for x,z in zip(y,y[1:]))
    assert sum(law.values()) == 1
    for j in (0,7):
        increments = {y:[r**(j+t)*(x-r*z) for t,(x,z) in
                         enumerate(zip(y,y[1:]))] for y in law}
        def moment(f):
            return sum(w*f(increments[y]) for y,w in law.items())
        for i in range(b):
            for h in range(i):
                assert moment(lambda d:d[i]*d[h]) == 0
        cost = r**(2*j)*(1-r**(2*b))
        assert moment(lambda d:sum(x*x for x in d)) == cost
        assert moment(lambda d:sum(d)**2) == cost
        if b>1:
            assert moment(lambda d:sum(d[:-1])**2) < cost
        for k in (2,3):
            assert moment(lambda d:sum(x*x for x in d)**k) <= (20*k)**k*moment(lambda d:sum(d)**(2*k))
        print("length, wait, squared loss",b,j,cost)
