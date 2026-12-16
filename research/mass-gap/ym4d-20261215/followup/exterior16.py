"""Power and binary heat tests. No numerical inference to Wilson dynamics."""
from fractions import Fraction as Q
from itertools import product
from math import log


def powers(e,b):
    l = Q(8,7)+e
    r = 1+b
    g = -Q(5,7)
    assert 0 < b <= e/2
    assert Q(3,4)*e/(Q(8,7)+e/4) > b
    assert Q(12,7)+e/2 >= r-g
    assert 3*b-2*e < 0
    assert max(3+g-2*l, 2+b-2*l, 3-3*l, r-l,
               3-l+19*(r-l), 4+2*g-l-2*r, 4+g-2*l-r,
               4+g-3*l, 4-l-r+20*(r-l), 2-l-r, 4-l-4*r,
               2-2*l) == -2*e


def labels(c):
    # Reversible uniform sign kernel with eigenvalues 1,c.
    law = {(x,y):sum((1+a*b*c)*(2+a*x)*(2+b*y)/64
                     for a,b in product((-1,1), repeat=2))
           for x,y in product((-1,1), repeat=2)}
    assert sum(law.values()) == 1
    cov = sum(x*y*p for (x,y),p in law.items())
    chi = 4*sum(p*p for p in law.values())
    assert cov == c/4 and chi == 1+c*c/16 <= 1+c*c
    mi = sum(float(p)*log(4*p) for p in law.values())
    assert float(cov**2)/2-1e-14 <= mi <= log(chi)+1e-14
    if not c:
        assert mi == 0
    print("correlation", c, "noisy covariance", cov, "collision", chi)


for e,bscale in product((Q(9,1000), Q(1,1000), Q(1,99999)), (2,3,1000)):
    powers(e,e/bscale)
for c in (Q(0), Q(1,10), Q(3,4), Q(1)):
    labels(c)
print("powers and independent control passed")
